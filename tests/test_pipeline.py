import os
import sys
import tomllib
from pathlib import Path

import psycopg
import pytest

from pipeline import jobs
from pipeline.geo import decide
from pipeline.yt import ApiError, QuotaExhausted

ROOT = Path(__file__).resolve().parents[1]
DESTS = tomllib.loads((ROOT / "configs/destinations.toml").read_text())["destination"]
sys.path.insert(0, str(ROOT / "annotation"))
from validate_absa import DESTINATIONS  # noqa: E402  stdlib script released with the dataset
TERMS = tomllib.loads((ROOT / "configs/sampling.toml").read_text())["travel_terms"]


def test_destinations_match_guideline_codes():
    # pipeline config and the released validator must agree on destination -> region
    assert {d["id"]: d["region"] for d in DESTS} == DESTINATIONS


def test_geo_decisions():
    assert decide("Review Đà Lạt 2024", "", [], DESTS, TERMS)[:3] == ("in_scope", ["CENTRAL"], ["DALAT"])
    assert decide("Du lịch Phú Quốc", "#halong #nhatrang #sapa", [], DESTS, TERMS)[2] == ["PHUQUOC"]  # title wins
    assert decide("Hạ Long - Sa Pa 5 ngày, du lịch miền Bắc", "", [], DESTS, TERMS)[0] == "multi_destination"
    assert decide("Từ Hà Nội lên Sa Pa bằng xe khách", "", [], DESTS, TERMS)[2] == ["SAPA"]
    assert decide("Tin tức Cần Thơ hôm nay", "", [], DESTS, TERMS)[3] == "no_travel_term"
    assert decide("Du lịch Hội An", "", [], DESTS, TERMS)[3] == "no_destination_match"  # not in the 6


URL = os.environ.get("TEST_DATABASE_URL")
needs_db = pytest.mark.skipif(not URL, reason="TEST_DATABASE_URL not set")
CFG = {"collect": {"max_pages_per_video": 0}}


def comment(cid):
    return {"id": cid, "snippet": {
        "textDisplay": f"text {cid}", "authorChannelId": {"value": "UCraw" + cid}, "likeCount": 1,
        "publishedAt": "2024-01-01T00:00:00Z", "updatedAt": "2024-01-01T00:00:00Z"}}


def thread(cid):
    # comment "c" carries one embedded reply "c.r"
    replies = {"replies": {"comments": [comment(cid + ".r")]}} if cid == "c" else {}
    return {"snippet": {"totalReplyCount": len(replies), "topLevelComment": comment(cid)}, **replies}


# page "t1" repeats comment b: overlap across pages must not duplicate rows
PAGES = {None: (["a", "b"], "t1"), "t1": (["b", "c"], "t2"), "t2": (["d"], None)}


class FakeApi:
    def __init__(self, fail_on=None, error=None):
        self.fail_on, self.error, self.tokens = fail_on, error, []

    def call(self, endpoint, **p):
        assert "author" not in p["fields"].lower()
        if endpoint == "comments":  # refresh lookup: only "a" still exists
            return {"items": [{"id": "a", "snippet": {"textDisplay": "edited", "likeCount": 2}}]}
        assert "author" not in p["fields"].lower()  # never even request commenter identity
        tok = p.get("pageToken")
        self.tokens.append(tok)
        if self.error and tok == self.fail_on:
            raise self.error
        ids, nxt = PAGES[tok]
        return {"items": [thread(i) for i in ids], **({"nextPageToken": nxt} if nxt else {})}


@pytest.fixture
def conn():
    c = psycopg.connect(URL, autocommit=True)
    c.execute("DROP SCHEMA public CASCADE; CREATE SCHEMA public")
    c.execute((ROOT / "infra/schema.sql").read_text())
    c.execute("INSERT INTO videos (video_id, scope_decision) VALUES ('v1', 'in_scope'), ('v2', 'uncertain')")
    yield c
    c.close()


def one(c, sql):
    return c.execute(sql).fetchone()


@needs_db
def test_quota_pause_resumes_from_checkpoint_without_duplicates(conn):
    with pytest.raises(QuotaExhausted):
        jobs.collect(conn, FakeApi(fail_on="t2", error=QuotaExhausted("x")), CFG)
    assert one(conn, "SELECT collect_status, page_token, pages, attempts FROM videos WHERE video_id='v1'") == (
        "pending", "t2", 2, 0)

    api = FakeApi()
    jobs.collect(conn, api, CFG)
    assert api.tokens == ["t2"]  # resumed, not restarted; 'uncertain' v2 never collected
    assert one(conn, "SELECT collect_status, stop_reason, lease_owner FROM videos WHERE video_id='v1'") == (
        "completed", "end_of_pages", None)
    assert one(conn, "SELECT count(*), count(DISTINCT comment_id) FROM comments") == (5, 5)
    assert one(conn, "SELECT parent_comment_id FROM comments WHERE comment_id = 'c.r'") == ("c",)
    cols = [r[0] for r in conn.execute("SELECT column_name FROM information_schema.columns WHERE table_name='comments'")]
    assert not [c for c in cols if "author" in c]


@needs_db
def test_comments_disabled_is_not_zero_comments(conn):
    jobs.collect(conn, FakeApi(fail_on=None, error=ApiError(403, "commentsDisabled")), CFG)
    assert one(conn, "SELECT collect_status, stop_reason FROM videos WHERE video_id='v1'") == (
        "comments_disabled", "commentsDisabled")
    assert one(conn, "SELECT count(*) FROM comments") == (0,)


@needs_db
def test_refresh_drops_deleted_and_purge_expires(conn):
    jobs.collect(conn, FakeApi(), CFG)
    conn.execute("UPDATE comments SET refreshed_at = now() - interval '26 days'")
    conn.execute("UPDATE comments SET refreshed_at = now() - interval '31 days' WHERE comment_id = 'd'")
    jobs.refresh(conn, FakeApi(), {"retention": {"refresh_after_days": 25, "purge_after_days": 30}})
    got = dict(conn.execute("SELECT comment_id, status || ':' || coalesce(text, '-') FROM comments").fetchall())
    # d is due for refresh too, so the ID lookup (not purge) is what removes it
    assert got == {"a": "available:edited", "b": "unavailable:-", "c": "unavailable:-", "c.r": "unavailable:-",
                   "d": "unavailable:-"}
    conn.execute("UPDATE comments SET refreshed_at = now() - interval '31 days' WHERE comment_id = 'a'")
    jobs.purge(conn, 30)
    assert one(conn, "SELECT status, text FROM comments WHERE comment_id = 'a'") == ("purged", None)
