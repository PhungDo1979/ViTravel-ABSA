#!/usr/bin/env python3
"""
vitravel_collect.py — Thu thập dữ liệu ViTravel-ABSA qua YouTube Data API v3
(Phần II, Phần III và mục 10.7 của Annotation Guidelines v1.3). Xem docs/GUIDE_CRAWLING.md.

  python scripts/vitravel_collect.py init
  python scripts/vitravel_collect.py search --dest HALONG CANTHO --pages 2 [--keywords ...] [--by-year 2019 2026]
  python scripts/vitravel_collect.py finalize
  python scripts/vitravel_collect.py collect [--max-per-video 3000]
  python scripts/vitravel_collect.py clean
  python scripts/vitravel_collect.py apply-review
  python scripts/vitravel_collect.py report
  python scripts/vitravel_collect.py recheck [--score]      # sàng lọc kép: người B xem lại ~20% video
  python scripts/vitravel_collect.py qc [--score]
  python scripts/vitravel_collect.py log                    # tạo/cập nhật meta/qc_log.md
  python scripts/vitravel_collect.py pilot --n 300 [--seed 42] [--max-per-channel 10]

Chỉ dùng thư viện chuẩn (Python >= 3.8). Đặt cùng thư mục với validate_absa.py.
API key: biến môi trường YT_API_KEY (hoặc dòng YT_API_KEY=... trong tệp .env của thư mục làm việc).
"""
import argparse
import csv
import json
import math
import os
import random
import re
import sys
import time
import unicodedata
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta, timezone
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import urlopen

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    from validate_absa import DATA_TIERS, VIDEO_TYPES
except ImportError:
    sys.exit("Không tìm thấy validate_absa.py. Hãy đặt vitravel_collect.py cùng thư mục với validate_absa.py.")

CONFIG = "config.json"
CANDIDATES = "meta/candidates.csv"
VIDEOS = "meta/videos.jsonl"
STATS = "meta/cleaning_stats.csv"
CLEAN = "clean/comments_clean.jsonl"
REMOVED = "clean/removed_for_qc.csv"
REVIEW = "clean/review_pii.csv"
REVIEW_COLS = ["comment_id", "video_id", "destination", "comment_text", "masked_text", "done"]
ID_MAP = "private/id_map.json"            # mã nội bộ <-> mã YouTube
VIDEO_RAW = "private/video_info.json"     # thông tin video từ videos.list (kênh, tiêu đề, mô tả)
CONTEXT = "private/video_context.jsonl"   # tiêu đề/mô tả video đã chốt
COLLECTED = "private/collected.json"      # trạng thái thu thập bình luận từng video
SEARCH_STATE = "private/search_state.json"
QUOTA = "private/quota.json"
MASKS = "private/manual_masks.json"       # bản che tay, khóa = mã bình luận YouTube

DEFAULT_CONFIG = {
    "daily_quota": 10000,
    "max_per_video": 3000,
    "region_code": "VN",
    "relevance_language": "vi",
    "keywords": ["du lịch", "review", "khám phá", "trải nghiệm", "ẩm thực", "lịch trình", "homestay", "resort"],
    "destinations": {
        "HALONG": {"region": "NORTH", "name": "Hạ Long"},
        "SAPA": {"region": "NORTH", "name": "Sa Pa"},
        "NHATRANG": {"region": "CENTRAL", "name": "Nha Trang"},
        "DALAT": {"region": "CENTRAL", "name": "Đà Lạt"},
        "PHUQUOC": {"region": "SOUTH", "name": "Phú Quốc"},
        "CANTHO": {"region": "SOUTH", "name": "Cần Thơ"},
        # Dự phòng cùng miền (mục 2.1): chỉ dùng khi điểm chính thiếu dữ liệu, phải ghi nhận phiên bản.
        "NINHBINH": {"region": "NORTH", "name": "Ninh Bình", "fallback": True},
        "HUE": {"region": "CENTRAL", "name": "Huế", "fallback": True},
        "HCMC": {"region": "SOUTH", "name": "Sài Gòn", "fallback": True},
    },
}
CAND_COLS = ["youtube_id", "url", "destination", "title", "channel", "published", "duration_s",
             "comment_count", "query", "keep", "video_type", "data_tier", "note"]
VIDEO_FIELDS = ["video_id", "channel_id", "destination", "region", "video_type", "published_year",
                "published_month", "collected_date", "data_tier", "has_transcript", "transcript_basis"]
SHORT_SECONDS = 180  # Shorts dài tối đa 3 phút
GOLD_PER_VIDEO = 150  # mục 2.4.5: một video đóng góp tối đa 150 bình luận gold


# ============================================================ tệp
def load_json(path, default):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return default


def save_json(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
    os.replace(tmp, path)


def read_jsonl(path):
    try:
        with open(path, encoding="utf-8") as f:
            return [json.loads(l) for l in f if l.strip()]
    except FileNotFoundError:
        return []


def write_jsonl(path, rows):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    os.replace(tmp, path)


def read_csv(path):
    try:
        with open(path, encoding="utf-8-sig", newline="") as f:
            return list(csv.DictReader(f))
    except FileNotFoundError:
        return []


def write_csv(path, cols, rows):
    # utf-8-sig: Excel mở đúng tiếng Việt
    try:
        with open(path, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
            w.writeheader()
            w.writerows(rows)
    except PermissionError:
        sys.exit(f"Không ghi được {path}. Đóng tệp trong Excel rồi chạy lại.")


def load_config():
    if not os.path.exists(CONFIG):
        sys.exit("Chưa có config.json. Chạy: python scripts/vitravel_collect.py init")
    return load_json(CONFIG, None)


def load_ids():
    return {"videos": {}, "channels": {}, "comments": {}, **load_json(ID_MAP, {})}


def youtube_ids(ids):
    """V001 -> mã YouTube."""
    return {v: k for k, v in ids["videos"].items()}


def nfc(s):
    return unicodedata.normalize("NFC", s or "")


# ============================================================ API + hạn mức
class QuotaOut(Exception):
    pass


class ApiError(Exception):
    def __init__(self, status, reason):
        super().__init__(f"HTTP {status} {reason}")
        self.status, self.reason = status, reason


def quota_day():
    # Hạn mức đặt lại lúc 0h giờ Thái Bình Dương
    try:
        from zoneinfo import ZoneInfo
        return datetime.now(ZoneInfo("America/Los_Angeles")).date().isoformat()
    except Exception:  # Python 3.8 / không có tzdata
        return (datetime.now(timezone.utc) - timedelta(hours=8)).date().isoformat()


def api_key():
    key = os.environ.get("YT_API_KEY")
    if not key and os.path.exists(".env"):
        for line in open(".env", encoding="utf-8"):
            name, _, value = line.partition("=")
            if name.strip() in ("YT_API_KEY", "YOUTUBE_API_KEY"):
                key = value.strip().strip("'\"")
    if not key:
        sys.exit("Chưa đặt YT_API_KEY (xem docs/GUIDE_CRAWLING.md, mục 0).")
    return key


class Api:
    def __init__(self, cfg):
        self.key, self.limit = api_key(), cfg["daily_quota"]

    def used(self):
        q = load_json(QUOTA, {})
        return q.get("used", 0) if q.get("day") == quota_day() else 0

    def call(self, endpoint, cost, **params):
        url = "https://www.googleapis.com/youtube/v3/" + endpoint + "?" + urlencode({**params, "key": self.key})
        for attempt in range(4):
            used = self.used()
            if used + cost > self.limit:
                raise QuotaOut(f"{used}/{self.limit}")
            save_json(QUOTA, {"day": quota_day(), "used": used + cost})  # lỗi cũng tốn hạn mức
            status, reason = 0, "network"
            try:
                with urlopen(url, timeout=30) as r:
                    return json.load(r)
            except HTTPError as e:
                status = e.code
                try:
                    reason = json.load(e)["error"]["errors"][0]["reason"]
                except Exception:
                    reason = ""
            except (URLError, TimeoutError, ConnectionError):
                pass
            if reason in ("quotaExceeded", "dailyLimitExceeded"):
                raise QuotaOut(reason)
            if not (status in (0, 429) or status >= 500 or reason in ("rateLimitExceeded", "backendError", "processingFailure")):
                raise ApiError(status, reason)
            time.sleep(2 ** attempt + random.random())
        raise ApiError(status, reason or "retries_exhausted")


# ============================================================ init
def cmd_init(args):
    for d in ("meta", "clean", "raw", "private"):
        os.makedirs(d, exist_ok=True)
    if os.path.exists(CONFIG):
        print("config.json đã có, giữ nguyên.")
    else:
        save_json(CONFIG, DEFAULT_CONFIG)
        print("Đã tạo config.json.")
    print("Thư mục: meta/ clean/ (cả nhóm), raw/ private/ (chỉ chủ nhiệm, không đưa lên GitHub).")


# ============================================================ search
def parse_duration(iso):
    m = re.fullmatch(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    if not m:
        return ""
    d, h, mi, s = (int(x or 0) for x in m.groups())
    return d * 86400 + h * 3600 + mi * 60 + s


def fetch_video_info(api, ids):
    """videos.list theo lô 50 (1 đơn vị/lô); trả về {youtube_id: info}. Video đã xóa không có trong kết quả."""
    out = {}
    for i in range(0, len(ids), 50):
        r = api.call("videos", 1, part="snippet,contentDetails,statistics", id=",".join(ids[i:i + 50]),
                     fields="items(id,snippet(publishedAt,channelId,channelTitle,title,description),"
                            "contentDetails/duration,statistics/commentCount)")
        for it in r.get("items", []):
            sn = it["snippet"]
            cc = it.get("statistics", {}).get("commentCount")
            out[it["id"]] = {"channel_id": sn["channelId"], "channel": sn.get("channelTitle", ""),
                             "title": nfc(sn.get("title")), "description": nfc(sn.get("description")),
                             "published": sn["publishedAt"],
                             "duration_s": parse_duration(it.get("contentDetails", {}).get("duration")),
                             "comment_count": int(cc) if cc is not None else None}
    return out


def cmd_search(args):
    cfg = load_config()
    api = Api(cfg)
    dests = cfg["destinations"]
    bad = [d for d in args.dest if d not in dests]
    if bad:
        sys.exit(f"Mã điểm đến không có trong config.json: {bad}")
    keywords = args.keywords or cfg["keywords"]
    years = list(range(args.by_year[0], args.by_year[1] + 1)) if args.by_year else [None]
    state = load_json(SEARCH_STATE, {})
    info = load_json(VIDEO_RAW, {})
    rows = read_csv(CANDIDATES)
    by_id = {r["youtube_id"]: r for r in rows}
    n_new = 0
    try:
        for dest in args.dest:
            for kw in keywords:
                for y in years:
                    q = f"{kw} {dests[dest]['name']}"
                    key = f"{dest}|{q}|{y or ''}"
                    st = state.get(key, {"pages": 0, "token": None, "done": False})
                    while not st["done"] and st["pages"] < args.pages:
                        params = dict(part="id", type="video", q=q, maxResults=50, regionCode=cfg["region_code"],
                                      relevanceLanguage=cfg["relevance_language"],
                                      fields="nextPageToken,items/id/videoId")
                        if y:
                            params.update(publishedAfter=f"{y}-01-01T00:00:00Z", publishedBefore=f"{y + 1}-01-01T00:00:00Z")
                        if st["token"]:
                            params["pageToken"] = st["token"]
                        r = api.call("search", 100, **params)
                        ids = [i["id"]["videoId"] for i in r.get("items", []) if i.get("id", {}).get("videoId")]
                        new = [v for v in ids if v not in info]
                        info.update(fetch_video_info(api, new))
                        for vid in ids:
                            if vid in by_id:
                                row = by_id[vid]
                                if row["destination"] != dest and f"cũng khớp {dest}" not in row["note"]:
                                    row["note"] = (row["note"] + f"; cũng khớp {dest}").strip("; ")
                                continue
                            if vid not in info:
                                continue
                            v = info[vid]
                            notes = []
                            if v["duration_s"] != "" and v["duration_s"] <= SHORT_SECONDS:
                                notes.append("ngắn")
                            if not v["comment_count"]:
                                notes.append("không có bình luận")
                            row = {"youtube_id": vid, "url": f"https://www.youtube.com/watch?v={vid}",
                                   "destination": dest, "title": v["title"], "channel": v["channel"],
                                   "published": v["published"][:10], "duration_s": v["duration_s"],
                                   "comment_count": "" if v["comment_count"] is None else v["comment_count"],
                                   "query": q, "keep": "", "video_type": "", "data_tier": "", "note": "; ".join(notes)}
                            rows.append(row)
                            by_id[vid] = row
                            n_new += 1
                        st = {"pages": st["pages"] + 1, "token": r.get("nextPageToken"),
                              "done": not r.get("nextPageToken")}
                        state[key] = st
                        # lưu sau mỗi trang: hết hạn mức giữa chừng không mất kết quả
                        save_json(VIDEO_RAW, info)
                        save_json(SEARCH_STATE, state)
                        write_csv(CANDIDATES, CAND_COLS, rows)
    except QuotaOut as e:
        print(f"Hết hạn mức hôm nay ({e}). Chạy lại sau 15h (giờ VN) để tiếp tục.")
    write_csv(CANDIDATES, CAND_COLS, rows)
    print(f"Thêm {n_new} video ứng viên; tổng {len(rows)} dòng trong {CANDIDATES}. Hạn mức đã dùng: {api.used()}/{api.limit}.")


# ============================================================ finalize
def write_videos(videos):
    write_jsonl(VIDEOS, [{k: v[k] for k in VIDEO_FIELDS} for v in videos])


def cmd_finalize(args):
    cfg = load_config()
    rows = read_csv(CANDIDATES)
    info = load_json(VIDEO_RAW, {})
    missing = [r["youtube_id"] for r in rows if r.get("keep", "").strip().upper() == "Y" and r["youtube_id"] not in info]
    if missing:  # mất private/ hoặc video thêm tay: lấy lại qua videos.list (1 đơn vị/50 video)
        print(f"Lấy thông tin {len(missing)} video chưa có trong {VIDEO_RAW}...")
        info.update(fetch_video_info(Api(cfg), missing))
        save_json(VIDEO_RAW, info)
    errors = []
    kept = []
    for n, r in enumerate(rows, 2):  # dòng 1 là tiêu đề
        if r.get("keep", "").strip().upper() != "Y":
            continue
        r = {k: (r.get(k) or "").strip() for k in CAND_COLS}
        r["video_type"], r["data_tier"], r["destination"] = (r["video_type"].upper(), r["data_tier"].upper(),
                                                             r["destination"].upper())
        if r["destination"] not in cfg["destinations"]:
            errors.append(f"dòng {n}: destination '{r['destination']}' không hợp lệ")
        if r["video_type"] not in VIDEO_TYPES:
            errors.append(f"dòng {n}: video_type '{r['video_type']}' không thuộc {sorted(VIDEO_TYPES)}")
        if r["data_tier"] not in DATA_TIERS:
            errors.append(f"dòng {n}: data_tier '{r['data_tier']}' phải là GOLD hoặc POOL")
        if r["youtube_id"] not in info:
            errors.append(f"dòng {n}: {r['youtube_id']} đã bị xóa hoặc chuyển riêng tư: đổi keep thành N")
        kept.append(r)
    if errors:
        print("\n".join(errors))
        sys.exit(f"{len(errors)} lỗi trong {CANDIDATES}; chưa ghi {VIDEOS}.")
    ids = load_ids()
    collected = load_json(COLLECTED, {})
    videos = []
    for r in kept:
        v = info[r["youtube_id"]]
        vid = ids["videos"].setdefault(r["youtube_id"], f"V{len(ids['videos']) + 1:03d}")
        ch = ids["channels"].setdefault(v["channel_id"], f"CH{len(ids['channels']) + 1:03d}")
        pub = v["published"]
        videos.append({"video_id": vid, "channel_id": ch, "destination": r["destination"],
                       "region": cfg["destinations"][r["destination"]]["region"], "video_type": r["video_type"],
                       "published_year": int(pub[:4]), "published_month": int(pub[5:7]),
                       "collected_date": collected.get(r["youtube_id"], {}).get("date", ""),
                       "data_tier": r["data_tier"], "has_transcript": False, "transcript_basis": "NONE"})
    videos.sort(key=lambda v: v["video_id"])
    save_json(ID_MAP, ids)
    write_videos(videos)
    print(f"Đã ghi {len(videos)} video vào {VIDEOS} "
          f"({sum(v['data_tier'] == 'GOLD' for v in videos)} GOLD, {sum(v['data_tier'] == 'POOL' for v in videos)} POOL).")


# ============================================================ collect
_C = "id,snippet(textDisplay,likeCount,publishedAt,updatedAt)"  # không yêu cầu tên, ảnh, kênh người bình luận


def _rec(c, parent):
    s = c["snippet"]
    return {"id": c["id"], "parent_id": parent, "text": s.get("textDisplay", ""), "like_count": s.get("likeCount"),
            "published_at": s.get("publishedAt"), "updated_at": s.get("updatedAt")}


def collect_video(api, yt, cap):
    out, seen, token = [], set(), None
    while len(out) < cap:
        p = dict(part="snippet,replies", videoId=yt, maxResults=100, order="time", textFormat="plainText",
                 fields=f"nextPageToken,items(snippet(totalReplyCount,topLevelComment({_C})),replies(comments({_C})))")
        if token:
            p["pageToken"] = token
        r = api.call("commentThreads", 1, **p)
        for t in r.get("items", []):
            top = t["snippet"]["topLevelComment"]
            replies = t.get("replies", {}).get("comments", [])
            if t["snippet"].get("totalReplyCount", 0) > len(replies):  # commentThreads chỉ nhúng tối đa 5 trả lời
                replies, rt = [], None
                while True:
                    q = dict(part="snippet", parentId=top["id"], maxResults=100, textFormat="plainText",
                             fields=f"nextPageToken,items({_C})")
                    if rt:
                        q["pageToken"] = rt
                    rr = api.call("comments", 1, **q)
                    replies += rr.get("items", [])
                    rt = rr.get("nextPageToken")
                    if not rt:
                        break
            for c, parent in [(top, "")] + [(x, top["id"]) for x in replies]:
                if c["id"] not in seen:
                    seen.add(c["id"])
                    out.append(_rec(c, parent))
        token = r.get("nextPageToken")
        if not token:
            break
    return out[:cap]


def write_context(videos, rev, info):
    write_jsonl(CONTEXT, [{"video_id": v["video_id"], "youtube_id": rev[v["video_id"]],
                           "title": info[rev[v["video_id"]]]["title"],
                           "description": info[rev[v["video_id"]]]["description"]} for v in videos])


def cmd_collect(args):
    cfg = load_config()
    cap = args.max_per_video or cfg["max_per_video"]
    videos = read_jsonl(VIDEOS)
    if not videos:
        sys.exit(f"Chưa có {VIDEOS}. Chạy finalize trước.")
    rev = youtube_ids(load_ids())
    collected = load_json(COLLECTED, {})
    write_context(videos, rev, load_json(VIDEO_RAW, {}))
    api = Api(cfg)
    n_done = 0
    try:
        for v in videos:
            yt = rev[v["video_id"]]
            if yt in collected or (args.tier and v["data_tier"] != args.tier):
                continue
            try:
                comments = collect_video(api, yt, cap)
            except ApiError as e:
                if e.reason == "commentsDisabled":
                    status = "comments_disabled"
                elif e.status == 404 or e.reason == "videoNotFound":
                    status = "not_found"
                else:
                    print(f"  {v['video_id']}: lỗi {e}, sẽ thử lại lần chạy sau")
                    continue
                print(f"  {v['video_id']} ({v['destination']}): bỏ qua — {status}")
                collected[yt] = {"date": "", "status": status, "n": 0}
                save_json(COLLECTED, collected)
                continue
            # ponytail: video chỉ được ghi khi thu xong; hết hạn mức giữa video thì lần sau thu lại từ đầu video đó
            write_jsonl(f"raw/{yt}.jsonl", comments)
            collected[yt] = {"date": date.today().isoformat(), "status": "ok", "n": len(comments)}
            save_json(COLLECTED, collected)
            v["collected_date"] = collected[yt]["date"]
            write_videos(videos)
            n_done += 1
            print(f"  {v['video_id']} ({v['destination']}): {len(comments)} bình luận")
    except QuotaOut as e:
        print(f"Hết hạn mức hôm nay ({e}). Chạy lại sau 15h (giờ VN); video đã thu được bỏ qua.")
    left = sum(rev[v["video_id"]] not in collected for v in videos)
    print(f"Thu thập xong {n_done} video lần này; còn {left} video chưa thu. Hạn mức đã dùng: {api.used()}/{api.limit}.")


# ============================================================ clean (mục 10.7)
# Sửa các biểu thức dưới đây nếu QC thấy loại nhầm nhiều, rồi chạy lại clean.
URL_RE = re.compile(r"https?://\S+|www\.\S+|\b[\w-]+\.(?:com|vn|net|org|me|ly|gl|io|link)(?:/\S*)?\b", re.I)
EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
PHONE_RE = re.compile(r"(?<!\d)(?:\(?\+?84\)?|0)(?:[\s.\-]?\d){9,10}(?!\d)")  # nhận cả (+84), (84)
# QC 07/12: "kiếm tiền", "casino", "tiền ảo", "vay tiền" đứng một mình và "đăng ký kênh của em" (người xem nói với
# vlogger) loại nhầm 42/72 mẫu spam_ads. Nay chỉ bắt kiếm tiền kiểu rao vặt và lời rủ người khác vào kênh mình.
ADS_RE = re.compile(
    r"(?:kiếm tiền|kiem tien) (?:online|onl|tại nhà|tai nha|trên mạng|qua mạng|bằng điện thoại|mỗi ngày|dễ dàng)|"
    r"thu nhập thụ động|việc làm (?:online|tại nhà)|làm việc tại nhà|inbox ngay|"
    r"sub chéo|sub cheo|sub lại|sub cho (?:mình|em|tui|mk)|"
    r"(?:hãy|mọi người|mn|các bạn|cả nhà|ae|anh em|team|mong)\b[^.!?\n]{0,25}"
    r"(?:đăng ký|đăng kí|dang ky|ghé|ghe|ủng hộ|ung ho|theo dõi) kênh (?:của )?(?:mình|em|tui|mk|minh)|"
    r"ghé (?:qua )?kênh|follow (?:mình|em|mk) (?:nhé|nha|với)|nhận quà|giveaway|"
    r"crypto|forex|cá cược|nhà cái|vay vốn|khách có nhu cầu vay", re.I)
SELL_RE = re.compile(
    r"bên (?:mình|em|tôi|mk|minh) (?:có|nhận|chuyên|cung cấp|bán|cho thuê)|nhận (?:đặt|book|làm) (?:tour|phòng|vé)|"
    r"chuyên (?:cung cấp|tour|cho thuê)|cho thuê|cho thue|giá (?:tốt|rẻ nhất|ưu đãi|sốc)|khuyến mãi|ưu đãi|"
    r"combo|đặt tour|book tour|(?:chuyên|hỗ trợ) đặt (?:phòng|vé)|cung cấp voucher|"
    r"(?:nói|báo) (?:là )?xem kênh[^.!?\n]*được giảm \d", re.I)
CONTACT_RE = re.compile(r"liên hệ|lien he|\blh\b|inbox|\bib\b|zalo|hotline|sđt|\bsdt\b|nhắn tin|fanpage|website", re.I)
SALES_REDIRECT_RE = re.compile(
    r"\bnhắn\s+(?:tin\s+)?(?:ad\b|zalo\s+(?:ad|sđt|sdt|số điện thoại)\b)"
    r"[^!?\n]*\b(?:hỗ trợ|tư vấn)\b", re.I)
# ponytail: chỉ bắt @handle không dấu cách; tên hiển thị kiểu cũ "@Nguyễn Văn A" chỉ che được từ đầu
MENTION_RE = re.compile(r"(?<![\w.])(?:@[\w.\-]+)+")
PII_RE = re.compile(
    r"tên (?:mình|em|tôi|tui|tao|anh|chị) là|(?:mình|em|tôi|tui) tên (?:là )?|số nhà|địa chỉ|"
    r"\b(?:hẻm|ngõ|ngách|kiệt|tổ|ấp|thôn) \d|\bsố \d+\w? (?:đường|phố)|\b(?:phường|quận|p\.|q\.) ?\d", re.I)

VI_CHARS = set("àáảãạăằắẳẵặâầấẩẫậèéẻẽẹêềếểễệìíỉĩịòóỏõọôồốổỗộơờớởỡợùúủũụưừứửữựỳýỷỹỵđ")
VI_NOACCENT = set(
    "dep qua di khong ko minh ban nha nhe roi lam oi co la va cua cho nay ve duoc dc choi gi ma thi nhieu cam "
    "on xinh ngon gia re bien nuoc em anh chi chu bac toi tui mk mn moi nguoi hay thich muon lan nam thang ngay "
    "chua vay sao nhu nao dau day kia hen nhi voi cung de vi neu nen khi tren duoi ngoai trong sau truoc da dang "
    "se van con rat tot xau buon vui that thiet qa wa ak hok hk ntn bn ad".split())
EN_WORDS = set(
    "the and is are was were i you he she we they it this so very beautiful lovely love place want go going "
    "there here of in on my your our what how nice amazing great wonderful thank thanks good best visit trip "
    "country people really just with for from have has can will would not but all".split())


def norm(text):
    return re.sub(r"\s+", " ", text.lower()).strip()


# Rà 30/12: số viết lách ("09.12/ 345 /678", "không chín..."), số tài khoản, trang cá nhân và liên kết lọt luật cũ.
_DIGIT_WORDS = "không|một|mốt|hai|ba|bốn|năm|lăm|sáu|bảy|bẩy|tám|chín"
SPACED_PHONE_RE = re.compile(r"(?<![\d.,/])0(?:[\s.\-/_]{0,3}\d){9}(?![\d/])")
WORD_PHONE_RE = re.compile(rf"\b(?:(?:{_DIGIT_WORDS}|\d)[\s.,\-/]*){{10,}}(?!\w)", re.I)
DATE_RE = re.compile(r"\d{1,2}\s?[/.\-]\s?\d{1,2}\s?[/.\-]\s?(?:19|20)\d\d")
BANK_RE = re.compile(r"(\b(?:stk|số tk|số tài khoản|tài khoản|tk|\w*bank|acb|momo)\b[^\d\n]{0,40})\d(?:[ .\-]?\d){5,}", re.I)
LINK_RE = re.compile(r"https?://\S+|www\.\S+|\b(?:facebook|fb|instagram|tiktok|zalo|youtube)\.(?:com|me)/\S+|\byoutu\.be/\S+", re.I)
SOCIAL_RE = re.compile(r"(\b(?:instagram|insta|ig|zalo|facebook|fb|telegram)\s*[:=]\s*)(?!\[|https?:)[\w.\-]{3,}(?: (?-i:[A-ZĐ])[\w.\-]*){0,4}", re.I)


def _mobile(m):
    digits = re.sub(r"\D", "", m[0])
    return m[0] if DATE_RE.search(m[0]) or digits[1] not in "35789" else "[PHONE]"


def _word_phone(m):
    words = re.findall(rf"{_DIGIT_WORDS}|\d", m[0].lower())
    if len(words) not in (10, 11) or words[0] not in ("không", "0") or not re.search(r"[^\W\d]", m[0]):
        return m[0]
    return "[PHONE]" + m[0][len(m[0].rstrip()):]


def mask_pii(text):
    """Che liên kết, email, số điện thoại, số tài khoản, @tên và trang cá nhân. Script tải lại khi phát hành phải dùng đúng hàm này."""
    text = EMAIL_RE.sub("[EMAIL]", LINK_RE.sub("[LINK]", text))
    text = PHONE_RE.sub("[PHONE]", BANK_RE.sub(r"\1[ACCOUNT]", text))
    text = WORD_PHONE_RE.sub(_word_phone, SPACED_PHONE_RE.sub(_mobile, text))
    return MENTION_RE.sub("[USER]", SOCIAL_RE.sub(r"\1[USER]", text))


def mask_description(text):
    """Như mask_pii, thêm: dòng về tài khoản ngân hàng trong mô tả video bị che vì thường kèm họ tên."""
    return re.sub(r"(?im)^.*(?:\bstk\b|số tài khoản|chủ tk|chủ tài khoản|tài khoản\s*:|\w*bank\b|\bdonate\b|\bmomo\b).*$", "[ACCOUNT]", mask_pii(text))


def other_language(text):
    # ponytail: heuristic đếm từ; chỉ bắt tiếng Anh và chữ không phải Latin. Thay bằng bộ nhận diện ngôn ngữ nếu QC sai > 5%
    letters = [c for c in text.lower() if c.isalpha()]
    if not letters:
        return False
    non_latin = sum(1 for c in letters if not (c.isascii() or c in VI_CHARS))
    if non_latin > len(letters) / 2:
        return True
    toks = re.findall(r"[^\W\d_]+", text.lower())
    vi = sum(1 for t in toks if t in VI_NOACCENT or any(c in VI_CHARS for c in t))
    en = sum(1 for t in toks if t in EN_WORDS)
    return en >= 2 and en > vi


def gibberish(text):
    t = text.strip().lower()
    if " " in t or len(t) < 6 or any(c in VI_CHARS for c in t):
        return False
    if re.fullmatch(r"[a-z0-9]+", t) and re.search(r"[a-z]", t) and re.search(r"\d", t):
        return True  # abcxyz123
    return any(len(set(run)) >= 3 for run in re.findall(r"[bcdfghjklmnpqrstvwxz]{5,}", t))  # asdfghjkl


def removal_reason(text):
    """Lý do loại theo nội dung một bình luận (chưa tính lặp lại); None nếu giữ."""
    if not text.strip():
        return "empty"
    if URL_RE.search(text) and not re.search(r"\w", URL_RE.sub("", text)):
        return "link_only"
    if ADS_RE.search(text):
        return "spam_ads"
    has_phone = PHONE_RE.search(text)
    if SELL_RE.search(text) and (CONTACT_RE.search(text) or has_phone or EMAIL_RE.search(text) or URL_RE.search(text)):
        return "travel_ad_contact"
    if has_phone and SALES_REDIRECT_RE.search(text):
        return "travel_ad_contact"
    # Khối liên hệ của đơn vị kinh doanh, kèm hotline và một kênh chính thức khác.
    if has_phone and re.search(r"\bhotline\b", text, re.I) and (URL_RE.search(text) or EMAIL_RE.search(text)):
        return "travel_ad_contact"
    if other_language(text):
        return "other_language"
    if gibberish(text):
        return "gibberish"
    return None


REASONS = ["duplicate", "repeat_in_video", "repeat_across_videos", "link_only", "spam_ads", "travel_ad_contact",
           "other_language", "gibberish", "empty"]


def absorb_review(ids):
    """Đưa bản che tay trong review_pii.csv vào private/manual_masks.json; trả về các bản che."""
    masks = load_json(MASKS, {})
    rev = {v: k for k, v in ids["comments"].items()}
    for r in read_csv(REVIEW):
        m = nfc((r.get("masked_text") or "").strip())
        if r["comment_id"] not in rev:
            continue
        if m:
            masks[rev[r["comment_id"]]] = m
        elif (r.get("done") or "").strip():  # đã xem, không cần che thêm: "" = giữ bản che tự động
            masks[rev[r["comment_id"]]] = ""
    save_json(MASKS, masks)
    return masks


def cmd_clean(args):
    videos = read_jsonl(VIDEOS)
    ids = load_ids()
    rev = youtube_ids(ids)
    collected = load_json(COLLECTED, {})
    masks = absorb_review(ids)  # apply-review = clean: bản che tay không mất khi chạy lại
    context = {c["video_id"]: c for c in read_jsonl(CONTEXT)}

    raw = []  # (video, record)
    for v in videos:
        yt = rev[v["video_id"]]
        if collected.get(yt, {}).get("status") == "ok":
            raw += [(v, c) for c in read_jsonl(f"raw/{yt}.jsonl")]
    # mã C000001… cấp cho mọi bình luận thô (kể cả bị loại) để mã cha luôn tra được và giữ nguyên khi chạy lại
    for _, c in raw:
        ids["comments"].setdefault(c["id"], f"C{len(ids['comments']) + 1:06d}")
    save_json(ID_MAP, ids)

    long_in_videos = defaultdict(set)
    for v, c in raw:
        t = norm(nfc(c["text"]))
        if len(t) >= 30:
            long_in_videos[t].add(v["video_id"])

    kept, removed, review = [], [], []
    stats = Counter()
    seen_ids, seen_long = set(), set()
    for v, c in raw:
        text = nfc(c["text"]).strip()
        t = norm(text)
        if c["id"] in seen_ids:
            reason = "duplicate"
        elif len(t) >= 30 and len(long_in_videos[t]) >= 3:
            reason = "repeat_across_videos"
        elif len(t) >= 30 and (v["video_id"], t) in seen_long:
            reason = "repeat_in_video"
        else:
            reason = removal_reason(text)
        seen_ids.add(c["id"])
        if len(t) >= 30:
            seen_long.add((v["video_id"], t))
        cid = ids["comments"][c["id"]]
        stats[(v["destination"], "raw")] += 1
        if reason:
            stats[(v["destination"], reason)] += 1
            removed.append({"comment_id": cid, "video_id": v["video_id"], "destination": v["destination"],
                            "reason": reason, "comment_text": text})
            continue
        stats[(v["destination"], "kept")] += 1
        masked = mask_pii(masks.get(c["id"]) or text)
        if masked != text:
            stats[(v["destination"], "pii_masked")] += 1
        if c["id"] not in masks and PII_RE.search(masked):
            review.append({"comment_id": cid, "video_id": v["video_id"], "destination": v["destination"],
                           "comment_text": masked, "masked_text": "", "done": ""})
        ctx = context.get(v["video_id"], {})
        kept.append({"comment_id": cid, "video_id": v["video_id"],
                     "parent_comment_id": ids["comments"].get(c["parent_id"], "") if c["parent_id"] else "",
                     "language": "vi", "comment_text": masked,
                     "video_title": ctx.get("title", ""), "video_description": ctx.get("description", "")})

    write_jsonl(CLEAN, kept)
    write_csv(REMOVED, ["comment_id", "video_id", "destination", "reason", "comment_text"], removed)
    write_csv(REVIEW, REVIEW_COLS, review)
    dests = sorted({d for d, _ in stats})
    cols = ["destination", "raw", "kept"] + REASONS + ["pii_masked"]
    rows = [dict(destination=d, **{k: stats[(d, k)] for k in cols[1:]}) for d in dests]
    rows.append(dict(destination="ALL", **{k: sum(stats[(d, k)] for d in dests) for k in cols[1:]}))
    write_csv(STATS, cols, rows)
    print(f"Giữ {len(kept)}, loại {len(removed)} (xem {REMOVED}); {len(review)} bình luận cần xem tay trong {REVIEW}.")
    for r in rows:
        print("  " + ", ".join(f"{k}={r[k]}" for k in cols if r[k] or k in ("destination", "raw", "kept")))


# ============================================================ report (mục 2.4.5)
SEASON = {12: "Đông", 1: "Đông", 2: "Đông", 3: "Xuân", 4: "Xuân", 5: "Xuân",
          6: "Hạ", 7: "Hạ", 8: "Hạ", 9: "Thu", 10: "Thu", 11: "Thu"}


def cmd_report(args):
    cfg = load_config()
    videos = read_jsonl(VIDEOS)
    rev = youtube_ids(load_ids())
    collected = load_json(COLLECTED, {})
    n_comments = Counter(c["video_id"] for c in read_jsonl(CLEAN))
    source = "đã làm sạch"
    if not n_comments:
        n_comments = Counter({v["video_id"]: collected.get(rev[v["video_id"]], {}).get("n", 0) for v in videos})
        source = "thô (chưa chạy clean)"
    dests = [d for d, x in cfg["destinations"].items() if not x.get("fallback")]
    dests += sorted({v["destination"] for v in videos} - set(dests))
    print(f"Số bình luận: {source}. Gold tính tối đa {GOLD_PER_VIDEO} bình luận mỗi video.")
    for d in dests:
        vs = [v for v in videos if v["destination"] == d]
        gold = [v for v in vs if v["data_tier"] == "GOLD"]
        pool = [v for v in vs if v["data_tier"] == "POOL"]
        cap = {v["video_id"]: min(n_comments[v["video_id"]], GOLD_PER_VIDEO) for v in gold}
        gold_n, pool_n = sum(cap.values()), sum(n_comments[v["video_id"]] for v in pool)
        by_ch = Counter()
        for v in gold:
            by_ch[v["channel_id"]] += cap[v["video_id"]]
        top_share = max(by_ch.values()) / gold_n if gold_n else 0
        years = {v["published_year"] for v in gold}
        seasons = {SEASON[v["published_month"]] for v in gold}
        missing = sorted(VIDEO_TYPES - {v["video_type"] for v in gold})
        print(f"\n== {d}: {len(gold)} GOLD / {len(pool)} POOL video; {len(by_ch)} kênh gold, kênh lớn nhất "
              f"{top_share:.0%}; {len(years)} năm, {len(seasons)} mùa; bình luận gold {gold_n}, pool {pool_n}")
        warn = []
        if not 30 <= len(gold) <= 40:
            warn.append(f"{len(gold)} video GOLD (cần khoảng 30–40)")
        if len(by_ch) < 10:
            warn.append(f"{len(by_ch)} kênh gold (cần ≥ 10)")
        if top_share > 0.20:
            warn.append(f"một kênh chiếm {top_share:.0%} bình luận gold (tối đa 20%)")
        if len(years) < 3:
            warn.append(f"video gold trải {len(years)} năm (cần ≥ 3)")
        if len(seasons) < 4:
            warn.append(f"thiếu mùa: {sorted(set(SEASON.values()) - seasons)}")
        if missing:
            warn.append(f"thiếu loại video gold: {missing}")
        if gold_n < 2500:
            warn.append(f"bình luận gold {gold_n} (cần khoảng 2.500, tối thiểu 1.200)")
        if pool_n < 10000:
            warn.append(f"bình luận pool {pool_n} (cần ≥ 10.000)")
        for v in vs:
            st = collected.get(rev[v["video_id"]], {}).get("status")
            if st and st != "ok":
                warn.append(f"{v['video_id']} {st}: bỏ keep trong candidates.csv rồi chạy lại finalize")
            elif not st:
                warn.append(f"{v['video_id']} chưa thu thập bình luận")
        for w in warn:
            print("  ! " + w)


# ============================================================ qc (docs/GUIDE_CRAWLING.md, bước 4)
QC = "clean/qc_sample.csv"
QC_COLS = ["set", "destination", "comment_id", "reason", "text", "wrong", "aspect", "done", "pii"]
# luật trùng lặp là so khớp chính xác (có kiểm thử): người chấm không thấy bản kia nên không đưa vào mẫu QC
DEDUP = ("duplicate", "repeat_in_video", "repeat_across_videos")


def wilson(k, n, z=1.96):
    """Khoảng tin cậy 95% Wilson cho tỷ lệ k/n."""
    if not n:
        return 0.0, 0.0
    p, d = k / n, 1 + z * z / n
    c, h = (p + z * z / (2 * n)) / d, z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, c - h), min(1.0, c + h)


def kappa(pairs):
    """Cohen's kappa cho các cặp (A, B)."""
    n = len(pairs)
    if not n:
        return None
    po = sum(a == b for a, b in pairs) / n
    ca, cb = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    pe = sum(ca[k] * cb[k] for k in ca) / (n * n)
    return 1.0 if pe == 1 else (po - pe) / (1 - pe)
QC_SCORE = "meta/qc_score.json"


def cmd_qc(args):
    """Rút 100 bình luận bị loại + 100 được giữ mỗi điểm đến; --score chấm tỷ lệ quyết định sai (cột wrong = x)."""
    if args.score:
        # chỉ tính dòng đã chấm (cột done); wrong trống nghĩa là đúng, nên dòng chưa chấm không được coi là đúng
        rows = [r for r in read_csv(QC) if (r.get("done", "x") or "").strip()]
        todo = Counter(k for r in read_csv(QC) if not (r.get("done", "x") or "").strip()
                       for k in ((r["destination"], r["set"]), ("ALL", r["set"])))  # ALL cũng phải báo dòng chưa chấm (G3)
        tot, bad, asp, pii = Counter(), Counter(), Counter(), Counter()
        for r in rows:
            for k in ((r["destination"], r["set"]), ("ALL", r["set"])):  # ALL: gộp 6 điểm đến, khoảng tin cậy hẹp hơn
                tot[k] += 1
                bad[k] += bool(r["wrong"].strip())
                asp[k] += bool((r.get("aspect") or "").strip())
                pii[k] += bool((r.get("pii") or "").strip())
        for k in sorted(set(tot) | set(todo), key=lambda k: (k[0] == "ALL", k)):
            if not tot[k]:
                print(f"  {k[0]:10s} {k[1]:8s} chưa có tỷ lệ sai  ! {todo[k]} dòng chưa chấm")
                continue
            rate, (lo, hi) = bad[k] / tot[k], wilson(bad[k], tot[k])
            print(f"  {k[0]:10s} {k[1]:8s} {tot[k]:4d} mẫu, sai {bad[k]:3d} ({rate:.1%}, KTC95% {lo:.1%}–{hi:.1%})"
                  f"{'  ! ≥ 5%' if rate >= 0.05 else ''}{f'  ! {todo[k]} dòng chưa chấm' if todo[k] else ''}")
        kept_n, kept_pii = tot[("ALL", "kept")], pii[("ALL", "kept")]
        if kept_n:
            lo, hi = wilson(kept_pii, kept_n)
            print(f"  Thông tin cá nhân lọt qua (tập kept): {kept_pii}/{kept_n} (KTC95% {lo:.1%}–{hi:.1%})")
        else:
            print("  Thông tin cá nhân lọt qua (tập kept): chưa có dòng đã chấm.")
        for d in sorted({d for d, s in tot if s == "kept"}):
            print(f"  {d:10s} r (tỷ lệ bình luận có khía cạnh, tập kept) = {asp[(d, 'kept')] / tot[(d, 'kept')]:.0%}")
        wrong = Counter(r["reason"] for r in rows if r["set"] == "removed" and r["wrong"].strip())
        if wrong:
            print("Lý do loại bị sai nhiều nhất:", dict(wrong.most_common()))
        save_json(QC_SCORE, {"date": date.today().isoformat(), "wrong_reasons": dict(wrong),
                             "rows": [{"destination": d, "set": s, "n": tot[(d, s)], "wrong": bad[(d, s)],
                                       "ci95": wilson(bad[(d, s)], tot[(d, s)]), "aspect": asp[(d, s)],
                                       "pii": pii[(d, s)], "unchecked": todo[(d, s)]}
                                      for d, s in sorted(set(tot) | set(todo), key=lambda k: (k[0] == "ALL", k))]})
        return
    if os.path.exists(QC) and not args.force:
        sys.exit(f"{QC} đã có (có thể đã đánh dấu). --force để rút mẫu mới, --score để chấm.")
    rnd = random.Random(args.seed)
    vdest = {v["video_id"]: v["destination"] for v in read_jsonl(VIDEOS)}
    removed, kept = defaultdict(list), defaultdict(list)
    for r in read_csv(REMOVED):
        if r["reason"] not in DEDUP:
            removed[r["destination"]].append(r)
    for c in read_jsonl(CLEAN):
        kept[vdest[c["video_id"]]].append(c)
    out = []
    for d in sorted(set(removed) | set(kept)):
        out += [{"set": "removed", "destination": d, "comment_id": r["comment_id"], "reason": r["reason"],
                 "text": mask_pii(r["comment_text"]), "wrong": ""} for r in rnd.sample(removed[d], min(args.n, len(removed[d])))]
        out += [{"set": "kept", "destination": d, "comment_id": c["comment_id"], "reason": "",
                 "text": c["comment_text"], "wrong": ""} for c in rnd.sample(kept[d], min(args.n, len(kept[d])))]
    write_csv(QC, QC_COLS, out)
    print(f"Đã rút {len(out)} dòng vào {QC}. Đánh x vào cột wrong cho ca quyết định sai, lưu UTF-8, "
          f"rồi chạy: python scripts/vitravel_collect.py qc --score")


# ============================================================ recheck (sàng lọc kép, docs/GUIDE_CRAWLING.md bước 2)
RECHECK = "meta/recheck.csv"
RECHECK_SCORE = "meta/recheck_score.json"
RECHECK_COLS = ["youtube_id", "destination", "url", "title", "channel", "a_keep", "a_video_type", "a_data_tier",
                "a_note", "b_keep", "b_video_type", "b_data_tier", "b_note"]


def is_yes(s):
    return (s or "").strip().upper() == "Y"


def cmd_recheck(args):
    """Rút ~20% video đã sàng lọc mỗi điểm đến + mọi video ghi phân vân cho người B xem lại; --score đếm bất đồng."""
    if args.score:
        rows = read_csv(RECHECK)
        done = [r for r in rows if r["b_keep"].strip()]
        if not done:
            sys.exit(f"Người B chưa điền cột b_keep (Y hoặc N) dòng nào trong {RECHECK}.")
        if len(done) < len(rows):
            print(f"Lưu ý: {len(rows) - len(done)} dòng chưa điền b_keep, chưa được tính.")
        res = {"date": date.today().isoformat(), "checked": len(done), "keep": 0, "video_type": 0, "data_tier": 0}
        for r in done:
            a, b = is_yes(r["a_keep"]), is_yes(r["b_keep"])
            if a != b:
                res["keep"] += 1
            elif a:
                res["video_type"] += r["a_video_type"].strip().upper() != r["b_video_type"].strip().upper()
                res["data_tier"] += r["a_data_tier"].strip().upper() != r["b_data_tier"].strip().upper()
        both = [r for r in done if is_yes(r["a_keep"]) and is_yes(r["b_keep"])]
        res["kappa_keep"] = kappa([(is_yes(r["a_keep"]), is_yes(r["b_keep"])) for r in done])
        res["kappa_video_type"] = kappa([(r["a_video_type"].strip().upper(), r["b_video_type"].strip().upper())
                                         for r in both])
        res["both_keep"] = len(both)
        save_json(RECHECK_SCORE, res)
        print(f"Đã so {res['checked']} video. Bất đồng: giữ/loại {res['keep']}, loại video {res['video_type']}, "
              f"GOLD/POOL {res['data_tier']}. Thống nhất các ca bất đồng, sửa candidates (hoặc file sàng lọc), "
              f"rồi chạy lại finalize.")
        print(f"Cohen's kappa: giữ/loại {res['kappa_keep']:.2f} ({len(done)} video); "
              f"loại video {res['kappa_video_type'] or 0:.2f} ({len(both)} video cả hai giữ).")
        return
    if os.path.exists(RECHECK) and not args.force:
        sys.exit(f"{RECHECK} đã có (có thể B đã điền). --force để rút mẫu mới, --score để so kết quả.")
    # chỉ video đã được xem (keep Y hoặc N); video bị bỏ sẵn (Shorts, không bình luận) không cần xem lại
    seen = [r for r in read_csv(CANDIDATES) if r["keep"].strip().upper() in ("Y", "N")]
    if not seen:
        sys.exit(f"Chưa có video nào được sàng lọc trong {CANDIDATES}.")
    rnd = random.Random(args.seed)
    picked = []
    for d in sorted({r["destination"] for r in seen}):
        rows = [r for r in seen if r["destination"] == d]
        unsure = [r for r in rows if "?" in r["note"] or r["note"].strip().upper().startswith("UNSURE")]
        rest = [r for r in rows if r not in unsure]
        picked += unsure + rnd.sample(rest, min(len(rest), round(len(rows) * args.share)))
    write_csv(RECHECK, RECHECK_COLS, [{"youtube_id": r["youtube_id"], "destination": r["destination"], "url": r["url"],
                                       "title": r["title"], "channel": r["channel"], "a_keep": r["keep"],
                                       "a_video_type": r["video_type"], "a_data_tier": r["data_tier"],
                                       "a_note": r["note"]} for r in picked])
    print(f"Đã rút {len(picked)} video vào {RECHECK}. Người B ẩn các cột a_*, điền b_keep (Y/N), b_video_type, "
          f"b_data_tier, lưu UTF-8, rồi chạy: python scripts/vitravel_collect.py recheck --score")


# ============================================================ log (meta/qc_log.md)
QC_LOG = "meta/qc_log.md"
LOG_END = "<!-- AUTO-END: phần trên do lệnh log tạo; phần dưới tự điền, script không ghi đè -->"
LOG_MANUAL = """
## Ghi chú thủ công

- Quy tắc làm sạch đã sửa và lý do:
- Cảnh báo của report được chấp nhận và lý do:
- Điểm đến dự phòng đã dùng (nếu có):
- Ghi chú khác:
"""


def cmd_log(args):
    """Tạo/cập nhật meta/qc_log.md từ các kết quả đã có; giữ nguyên phần ghi chú thủ công."""
    import io
    from contextlib import redirect_stdout
    cands, videos = read_csv(CANDIDATES), read_jsonl(VIDEOS)
    dates = sorted(v["collected_date"] for v in videos if v.get("collected_date"))
    L = ["# Biên bản thu thập và làm sạch dữ liệu ViTravel-ABSA", "",
         f"Cập nhật tự động lúc {datetime.now():%Y-%m-%d %H:%M} (`python scripts/vitravel_collect.py log`).", "",
         "## 1. Thu thập", "",
         f"- Ngày thu thập bình luận: {dates[0] + ' đến ' + dates[-1] if dates else 'chưa thu thập'}",
         "- Nguồn: YouTube Data API v3", "",
         "| Điểm đến | Ứng viên | Đã xem | Giữ | GOLD | POOL | Kênh GOLD |", "|---|---:|---:|---:|---:|---:|---:|"]
    for d in sorted({r["destination"] for r in cands} | {v["destination"] for v in videos}):
        cd = [r for r in cands if r["destination"] == d]
        vs = [v for v in videos if v["destination"] == d]
        gold = [v for v in vs if v["data_tier"] == "GOLD"]
        L.append(f"| {d} | {len(cd)} | {sum(r['keep'].strip().upper() in ('Y', 'N') for r in cd)} | {len(vs)} | "
                 f"{len(gold)} | {len(vs) - len(gold)} | {len({v['channel_id'] for v in gold})} |")
    L += ["", "## 2. Sàng lọc kép (người B xem lại)", ""]
    r = load_json(RECHECK_SCORE, None)
    L += [f"- Ngày so: {r['date']}; số video B xem lại: {r['checked']}",
          f"- Cohen's kappa: giữ/loại {r.get('kappa_keep') or 0:.2f}; loại video {r.get('kappa_video_type') or 0:.2f} "
          f"(trên {r.get('both_keep', '?')} video cả hai giữ)",
          f"- Bất đồng giữ/loại: {r['keep']} ({r['keep'] / r['checked']:.1%}); "
          f"loại video: {r['video_type']}; GOLD/POOL: {r['data_tier']}"] if r else \
        ["- Chưa có (chạy `recheck` rồi `recheck --score`)."]
    L += ["", "## 3. Làm sạch", ""]
    stats = read_csv(STATS)
    if stats:
        cols = list(stats[0])
        L += ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
        L += ["| " + " | ".join(s[c] for c in cols) + " |" for s in stats]
        L += ["", f"- Số bình luận che tay: {sum(1 for m in load_json(MASKS, {}).values() if m)}"]
    else:
        L.append("- Chưa chạy `clean`.")
    L += ["", "## 4. Kiểm tra mẫu làm sạch", ""]
    q = load_json(QC_SCORE, None)
    if q:
        L += [f"Ngày chấm: {q['date']}", "",
              "Mẫu bị loại không gồm bình luận trùng lặp (so khớp chính xác, có kiểm thử tự động). "
              "ALL = gộp 6 điểm đến. KTC95% = khoảng tin cậy Wilson.", "",
              "| Điểm đến | Tập | Số mẫu | Sai | Tỷ lệ sai | KTC95% | r (có khía cạnh) | Lộ thông tin cá nhân | Chưa chấm |",
              "|---|---|---:|---:|---:|---|---:|---:|---:|"]
        L += [f"| {x['destination']} | {x['set']} | {x['n']} | {x['wrong']} | "
              f"{format(x['wrong'] / x['n'], '.1%') if x['n'] else '—'} | "
              + ("{:.1%}–{:.1%}".format(*x["ci95"]) if x['n'] and x.get("ci95") else "—") + " | "
              f"{format(x['aspect'] / x['n'], '.0%') if x['set'] == 'kept' and x['n'] else '—'} | "
              f"{x.get('pii', '—') if x['set'] == 'kept' and x['n'] else '—'} | {x.get('unchecked', 0)} |"
              for x in q["rows"]]
    else:
        L.append("- Chưa có (chạy `qc` rồi `qc --score`).")
    L += ["", "## 5. Ràng buộc lấy mẫu (kết quả `report`)", ""]
    if videos:
        buf = io.StringIO()
        with redirect_stdout(buf):
            cmd_report(args)
        L += ["```", buf.getvalue().rstrip(), "```"]
    else:
        L.append("- Chưa chạy `finalize`.")
    manual = LOG_MANUAL
    if os.path.exists(QC_LOG):
        old = open(QC_LOG, encoding="utf-8").read()
        if LOG_END in old:
            manual = old.split(LOG_END, 1)[1]
    with open(QC_LOG, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n\n" + LOG_END + manual)
    print(f"Đã cập nhật {QC_LOG}. Mục 'Ghi chú thủ công' ở cuối tệp tự điền; script không ghi đè.")


# ============================================================ pilot (mục 14.1)
def cmd_pilot(args):
    vinfo = {v["video_id"]: v for v in read_jsonl(VIDEOS)}
    # gán nhãn thử lấy từ GOLD: cùng phân bố với tập kiểm tra
    comments = [c for c in read_jsonl(CLEAN) if vinfo[c["video_id"]]["data_tier"] == "GOLD"]
    if not comments:
        sys.exit(f"Chưa có bình luận GOLD trong {CLEAN}. Chạy clean trước.")
    rnd = random.Random(args.seed)
    rnd.shuffle(comments)
    strata = defaultdict(lambda: defaultdict(list))  # điểm đến -> loại video -> bình luận
    for c in comments:
        v = vinfo[c["video_id"]]
        strata[v["destination"]][v["video_type"]].append(c)
    dests = sorted(strata)
    per_video = Counter()
    picked = []
    for i, d in enumerate(dests):
        quota = args.n // len(dests) + (i < args.n % len(dests))
        buckets = [strata[d][t] for t in sorted(strata[d])]
        per_channel = Counter()
        got = 0
        while got < quota and any(buckets):
            for b in buckets:  # lần lượt từng loại video để trải đều
                while b:
                    vid = b[-1]["video_id"]
                    channel = vinfo[vid]["channel_id"]
                    if per_video[vid] < args.max_per_video and (
                        args.max_per_channel is None or per_channel[channel] < args.max_per_channel
                    ):
                        break
                    b.pop()
                if b and got < quota:
                    c = b.pop()
                    per_video[c["video_id"]] += 1
                    per_channel[vinfo[c["video_id"]]["channel_id"]] += 1
                    picked.append(dict(c, annotation_round=0, selection_strategy="STRATIFIED"))
                    got += 1
        if got < quota:
            print(f"  ! {d}: chỉ lấy được {got}/{quota} bình luận")
    out = f"clean/pilot_{args.n}.jsonl"
    write_jsonl(out, picked)
    mix = Counter((vinfo[c["video_id"]]["destination"], vinfo[c["video_id"]]["video_type"]) for c in picked)
    print(f"Đã ghi {len(picked)} bình luận vào {out}.")
    for (d, t), n in sorted(mix.items()):
        print(f"  {d:10s} {t:22s} {n}")


# ============================================================ main
def main():
    ap = argparse.ArgumentParser(description="Thu thập dữ liệu ViTravel-ABSA (xem docs/GUIDE_CRAWLING.md)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("init")
    s = sub.add_parser("search")
    s.add_argument("--dest", nargs="+", required=True)
    s.add_argument("--pages", type=int, default=2)
    s.add_argument("--keywords", nargs="+", help="mặc định: 8 từ khóa trong config.json")
    s.add_argument("--by-year", nargs=2, type=int, metavar=("TỪ_NĂM", "ĐẾN_NĂM"))
    sub.add_parser("finalize")
    c = sub.add_parser("collect")
    c.add_argument("--max-per-video", type=int)
    c.add_argument("--tier", choices=["GOLD", "POOL"], help="chỉ thu video GOLD hoặc POOL (thu GOLD trước để đo sớm)")
    sub.add_parser("clean")
    sub.add_parser("apply-review")
    sub.add_parser("report")
    q = sub.add_parser("qc")
    q.add_argument("--n", type=int, default=100, help="số mẫu mỗi tập (bị loại / được giữ) mỗi điểm đến")
    q.add_argument("--score", action="store_true")
    q.add_argument("--force", action="store_true")
    q.add_argument("--seed", type=int, default=2026)
    rc = sub.add_parser("recheck", help="rút ~20%% video đã sàng lọc cho người B xem lại; --score đếm bất đồng")
    rc.add_argument("--share", type=float, default=0.2)
    rc.add_argument("--score", action="store_true")
    rc.add_argument("--force", action="store_true")
    rc.add_argument("--seed", type=int, default=2026)
    sub.add_parser("log", help="tạo/cập nhật meta/qc_log.md")
    p = sub.add_parser("pilot")
    p.add_argument("--n", type=int, default=300)
    p.add_argument("--max-per-video", type=int, default=10)
    p.add_argument("--max-per-channel", type=int, help="số bình luận tối đa từ một kênh trong mỗi điểm đến")
    p.add_argument("--seed", type=int, default=42)
    a = ap.parse_args()
    {"init": cmd_init, "search": cmd_search, "finalize": cmd_finalize, "collect": cmd_collect, "clean": cmd_clean,
     "apply-review": cmd_clean, "report": cmd_report, "qc": cmd_qc, "recheck": cmd_recheck, "log": cmd_log,
     "pilot": cmd_pilot}[a.cmd](a)


if __name__ == "__main__":
    main()
