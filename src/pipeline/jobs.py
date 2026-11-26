"""discover -> fetch_videos -> collect -> refresh. Every step is resumable and idempotent."""
import hashlib
import unicodedata
import uuid
from datetime import date

from .geo import RULE_VERSION, decide
from .yt import ApiError, QuotaExhausted


def _windows(start, end, months):
    cur = start
    while cur < end:
        m = cur.month - 1 + months
        nxt = date(cur.year + m // 12, m % 12 + 1, 1)
        yield cur, min(nxt, end)
        cur = nxt


# ---------- discover: search.list over destination x group x window strata ----------

def discover(conn, api, cfg, dests, limit=None):
    w, s = cfg["window"], cfg["search"]
    with conn.transaction():
        for d in dests:
            for q in cfg["query"]:
                for name in d["search_names"]:
                    for ws, we in _windows(w["start"], w["end"], w["months"]):
                        for order in s["orders"]:
                            conn.execute(
                                """INSERT INTO search_tasks (destination_id, video_group, query, window_start,
                                   window_end, search_order, config_sha) VALUES (%s,%s,%s,%s,%s,%s,%s)
                                   ON CONFLICT DO NOTHING""",
                                (d["id"], q["group"], q["template"].format(name=name), ws, we, order, cfg["_sha"]))
    done = 0
    while limit is None or done < limit:
        # md5 order = fixed pseudo-random interleave, so a partial run still spreads over all strata
        row = conn.execute(
            """SELECT id, query, window_start, window_end, search_order, page_token, pages FROM search_tasks
               WHERE status = 'pending'
               ORDER BY pages, md5(destination_id || query || window_start::text || search_order) LIMIT 1""").fetchone()
        if not row:
            return
        tid, query, ws, we, order, token, pages = row
        params = dict(part="id", type="video", q=query, maxResults=50, order=order,
                      publishedAfter=f"{ws}T00:00:00Z", publishedBefore=f"{we}T00:00:00Z",
                      regionCode=s["region_code"], relevanceLanguage=s["relevance_language"])
        if token:
            params["pageToken"] = token
        try:
            r = api.call("search", **params)
        except ApiError as e:
            conn.execute("UPDATE search_tasks SET status = 'failed', error = %s WHERE id = %s", (str(e), tid))
            continue
        ids = [i["id"]["videoId"] for i in r.get("items", []) if i["id"].get("videoId")]
        nxt = r.get("nextPageToken")
        finished = not nxt or pages + 1 >= s["max_pages"]
        with conn.transaction():
            for rank, vid in enumerate(ids):
                conn.execute("INSERT INTO search_results (task_id, page, rank, video_id) VALUES (%s,%s,%s,%s) "
                             "ON CONFLICT DO NOTHING", (tid, pages, rank, vid))
                conn.execute("INSERT INTO videos (video_id) VALUES (%s) ON CONFLICT DO NOTHING", (vid,))
            conn.execute("UPDATE search_tasks SET pages = pages + 1, page_token = %s, searched_at = now(), "
                         "status = %s WHERE id = %s", (nxt, "done" if finished else "pending", tid))
        done += 1


# ---------- fetch_videos: official metadata + automatic scope decision ----------

def _video_fields(it):
    sn, cd, st = it["snippet"], it.get("contentDetails", {}), it.get("statistics", {})
    return (sn.get("channelId"), sn.get("title"), sn.get("description"), sn.get("tags"), sn.get("categoryId"),
            sn.get("defaultLanguage"), sn.get("defaultAudioLanguage"), cd.get("duration"), sn.get("publishedAt"),
            st.get("commentCount"))


def fetch_videos(conn, api, cfg, dests):
    while True:
        ids = [r[0] for r in conn.execute(
            "SELECT video_id FROM videos WHERE metadata_status = 'pending' ORDER BY video_id LIMIT 50")]
        if not ids:
            return
        r = api.call("videos", part="snippet,contentDetails,statistics", id=",".join(ids))
        got = {it["id"]: it for it in r.get("items", [])}
        with conn.transaction():
            for vid in ids:
                it = got.get(vid)
                if not it:
                    conn.execute("UPDATE videos SET metadata_status = 'unavailable', fetched_at = now() "
                                 "WHERE video_id = %s", (vid,))
                    continue
                f = _video_fields(it)
                decision, regions, matched, reason = decide(f[1], f[2], f[3], dests, cfg["travel_terms"])
                conn.execute(
                    """UPDATE videos SET channel_id=%s, title=%s, description=%s, tags=%s, category_id=%s,
                       default_language=%s, default_audio_language=%s, duration=%s, published_at=%s, comment_count=%s,
                       metadata_status='ok', fetched_at=now(), refreshed_at=now(),
                       matched_destinations=%s, matched_regions=%s, scope_decision=%s, scope_reason=%s,
                       scope_rule_version=%s WHERE video_id=%s AND scope_reviewed_by IS NULL""",
                    (*f, matched, regions, decision, reason, RULE_VERSION, vid))


# ---------- collect: commentThreads backfill with checkpoint + lease ----------

CLAIM = """
UPDATE videos SET collect_status = 'running', lease_owner = %s, lease_until = now() + interval '10 minutes',
       attempts = attempts + 1, collect_started_at = coalesce(collect_started_at, now())
WHERE video_id = (
  SELECT video_id FROM videos
  WHERE scope_decision = 'in_scope'
    AND ((collect_status IN ('pending', 'retry_wait') AND coalesce(next_run_at, '-infinity') <= now())
         OR (collect_status = 'running' AND lease_until < now()))
  ORDER BY video_id FOR UPDATE SKIP LOCKED LIMIT 1)
RETURNING video_id, page_token, pages"""

UPSERT = """
INSERT INTO comments (comment_id, video_id, parent_comment_id, text, text_sha256, like_count, total_reply_count,
                      published_at, updated_at, collected_at, refreshed_at)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, now(), now())
ON CONFLICT (comment_id) DO UPDATE SET text = EXCLUDED.text, text_sha256 = EXCLUDED.text_sha256,
  like_count = EXCLUDED.like_count, total_reply_count = EXCLUDED.total_reply_count,
  updated_at = EXCLUDED.updated_at, refreshed_at = now(), status = 'available'"""


class LeaseLost(Exception):
    pass


def _sha(text):
    # Guideline 2.6: the released hash is over NFC text, so the re-fetch script can compare
    return hashlib.sha256(unicodedata.normalize("NFC", text).encode()).hexdigest() if text is not None else None


# Partial responses: the API never sends author name/avatar/channel id to us, so none can be stored.
_C = "id,snippet(textDisplay,likeCount,publishedAt,updatedAt)"
THREAD_FIELDS = f"nextPageToken,items(snippet(totalReplyCount,topLevelComment({_C})),replies(comments({_C})))"
COMMENT_FIELDS = "items(id,snippet(textDisplay,likeCount,updatedAt))"


def _comment_rows(thread, vid):
    """Top-level comment plus the replies embedded in the thread (guideline 2.3: replies are
    labelled as independent comments; parent id is kept for tracing/dedup only)."""
    top = thread["snippet"]["topLevelComment"]
    # ponytail: commentThreads embeds only some replies (total_reply_count shows the gap);
    # add a comments.list?parentId= pass if the pilot shows missing replies matter
    replies = thread.get("replies", {}).get("comments", [])
    for c, parent, n_replies in [(top, None, thread["snippet"].get("totalReplyCount"))] + \
                                [(r, top["id"], None) for r in replies]:
        s = c["snippet"]
        text = s.get("textDisplay")
        yield (c["id"], vid, parent, text, _sha(text), s.get("likeCount"), n_replies,
               s.get("publishedAt"), s.get("updatedAt"))


def _end(conn, vid, owner, status, reason):
    conn.execute(
        """UPDATE videos SET collect_status = CASE WHEN %s = 'retry_wait' AND attempts >= 5 THEN 'failed' ELSE %s END,
           stop_reason = %s, lease_owner = NULL, lease_until = NULL,
           next_run_at = CASE WHEN %s = 'retry_wait' THEN now() + attempts * interval '1 hour' END,
           collect_finished_at = CASE WHEN %s IN ('comments_disabled', 'unavailable') THEN now() END
           WHERE video_id = %s AND lease_owner = %s""",
        (status, status, reason, status, status, vid, owner))


def _collect_one(conn, api, vid, token, pages, owner, cap):
    restarted = False
    while True:
        params = dict(part="snippet,replies", videoId=vid, maxResults=100, order="time", textFormat="plainText",
                      fields=THREAD_FIELDS)
        if token:
            params["pageToken"] = token
        try:
            r = api.call("commentThreads", **params)
        except QuotaExhausted:
            conn.execute("UPDATE videos SET collect_status = 'pending', attempts = attempts - 1, lease_owner = NULL, "
                         "lease_until = NULL WHERE video_id = %s AND lease_owner = %s", (vid, owner))
            raise
        except ApiError as e:
            if e.reason == "commentsDisabled":
                return _end(conn, vid, owner, "comments_disabled", e.reason)
            if e.status == 404 or e.reason == "videoNotFound":
                return _end(conn, vid, owner, "unavailable", e.reason)
            if e.status == 400 and token and not restarted:
                # ponytail: assumes a stale page token surfaces as HTTP 400; restart once, upsert dedupes by ID
                token, pages, restarted = None, 0, True
                continue
            return _end(conn, vid, owner, "retry_wait", e.reason or str(e.status))
        nxt = r.get("nextPageToken")
        pages += 1
        stop = None if nxt else "end_of_pages"
        if nxt and cap and pages >= cap:
            stop = "page_cap"  # cut by cap: NOT the full comment set
        with conn.transaction():
            for t in r.get("items", []):
                for row in _comment_rows(t, vid):
                    conn.execute(UPSERT, row)
            cur = conn.execute(
                """UPDATE videos SET page_token = %s, pages = %s, lease_until = now() + interval '10 minutes',
                   collect_status = %s, stop_reason = %s,
                   collect_finished_at = CASE WHEN %s THEN now() END,
                   lease_owner = CASE WHEN %s THEN NULL ELSE lease_owner END
                   WHERE video_id = %s AND lease_owner = %s""",
                (nxt, pages, "completed" if stop else "running", stop, bool(stop), bool(stop), vid, owner))
            if cur.rowcount != 1:
                raise LeaseLost(vid)  # rolls back this page; the new lease holder redoes it
        if stop:
            return
        token = nxt


def collect(conn, api, cfg, max_videos=None):
    cap = cfg["collect"]["max_pages_per_video"]
    n = 0
    while max_videos is None or n < max_videos:
        owner = uuid.uuid4().hex
        row = conn.execute(CLAIM, (owner,)).fetchone()
        if not row:
            return
        n += 1
        _collect_one(conn, api, *row, owner, cap)


# ---------- refresh + purge: YouTube Developer Policies III.E (30-day storage) ----------

def refresh(conn, api, cfg):
    r = cfg["retention"]
    try:
        _refresh_comments(conn, api, r["refresh_after_days"])
        _refresh_videos(conn, api, r["refresh_after_days"])
    finally:
        purge(conn, r["purge_after_days"])  # runs even when quota stops the refresh


def _refresh_comments(conn, api, days):
    while True:
        ids = [x[0] for x in conn.execute(
            "SELECT comment_id FROM comments WHERE status = 'available' "
            "AND refreshed_at < now() - make_interval(days => %s) ORDER BY refreshed_at LIMIT 50", (days,))]
        if not ids:
            return
        got = {c["id"]: c["snippet"] for c in api.call(
            "comments", part="snippet", id=",".join(ids), textFormat="plainText",
            fields=COMMENT_FIELDS).get("items", [])}
        with conn.transaction():
            for cid in ids:
                s = got.get(cid)
                if s is None:  # looked up by ID and not returned: deleted/hidden -> drop content now
                    conn.execute("UPDATE comments SET text = NULL, status = 'unavailable', refreshed_at = now() "
                                 "WHERE comment_id = %s", (cid,))
                else:
                    t = s.get("textDisplay")
                    conn.execute("UPDATE comments SET text = %s, text_sha256 = %s, like_count = %s, updated_at = %s, "
                                 "refreshed_at = now() WHERE comment_id = %s",
                                 (t, _sha(t), s.get("likeCount"), s.get("updatedAt"), cid))


def _refresh_videos(conn, api, days):
    while True:
        ids = [x[0] for x in conn.execute(
            "SELECT video_id FROM videos WHERE metadata_status = 'ok' "
            "AND refreshed_at < now() - make_interval(days => %s) ORDER BY refreshed_at LIMIT 50", (days,))]
        if not ids:
            return
        got = {it["id"]: it for it in api.call(
            "videos", part="snippet,contentDetails,statistics", id=",".join(ids)).get("items", [])}
        with conn.transaction():
            for vid in ids:
                it = got.get(vid)
                if it is None:
                    conn.execute("UPDATE videos SET title = NULL, description = NULL, tags = NULL, "
                                 "metadata_status = 'unavailable', refreshed_at = now() WHERE video_id = %s", (vid,))
                    continue
                f = _video_fields(it)
                # scope decision is NOT recomputed: context drift is tracked, not silently re-labelled
                conn.execute("UPDATE videos SET title = %s, description = %s, tags = %s, comment_count = %s, "
                             "refreshed_at = now() WHERE video_id = %s", (f[1], f[2], f[3], f[9], vid))


def purge(conn, days):
    # ponytail: text_sha256 is kept after purge for drift detection; add it here if the data-use review says no
    conn.execute("UPDATE comments SET text = NULL, status = 'purged' "
                 "WHERE text IS NOT NULL AND refreshed_at < now() - make_interval(days => %s)", (days,))
    conn.execute("UPDATE videos SET title = NULL, description = NULL, tags = NULL, metadata_status = 'purged' "
                 "WHERE title IS NOT NULL AND refreshed_at < now() - make_interval(days => %s)", (days,))


# ---------- stats: the flow numbers the pilot report needs ----------

STATS = {
    "search tasks": "SELECT status, count(*), sum(pages) FROM search_tasks GROUP BY 1 ORDER BY 1",
    "scope": "SELECT coalesce(scope_decision, metadata_status), scope_reason, count(*) FROM videos GROUP BY 1, 2 ORDER BY 1, 2",
    "collection": "SELECT collect_status, stop_reason, count(*), sum(pages) FROM videos "
                  "WHERE scope_decision = 'in_scope' GROUP BY 1, 2 ORDER BY 1, 2",
    "comments per destination (in_scope)":
        # guideline 2.4.5 needs >= 10 channels and >= 3 publish years per destination;
        # collected_over_commentCount < 1 = replies not embedded in commentThreads (see _comment_rows)
        """SELECT d, count(*) videos, count(DISTINCT channel_id) channels,
           count(DISTINCT extract(year FROM published_at)) years, sum(n) comments, sum(nr) replies,
           round(sum(n)::numeric / nullif(sum(comment_count), 0), 2) collected_over_commentCount
           FROM (SELECT v.channel_id, v.comment_count, v.published_at, v.matched_destinations,
                        (SELECT count(*) FROM comments c WHERE c.video_id = v.video_id) n,
                        (SELECT count(*) FROM comments c WHERE c.video_id = v.video_id
                           AND c.parent_comment_id IS NOT NULL) nr
                 FROM videos v WHERE v.scope_decision = 'in_scope') x
           CROSS JOIN unnest(matched_destinations) d GROUP BY d ORDER BY d""",
    "quota today (PT)": "SELECT bucket, sum(units), count(*) FILTER (WHERE status <> 200) errors FROM api_calls "
                        "WHERE quota_day = (now() AT TIME ZONE 'America/Los_Angeles')::date GROUP BY 1",
}


def stats(conn):
    for title, sql in STATS.items():
        print(f"\n== {title}")
        for row in conn.execute(sql):
            print("  ", *row)
