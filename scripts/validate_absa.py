#!/usr/bin/env python3
"""
validate_absa.py — Kiểm tra tự động bộ dữ liệu ABSA bình luận du lịch YouTube
(theo Phần XV của Annotation Guidelines v1.4).

Chỉ dùng thư viện chuẩn của Python (>= 3.8).

Cách dùng:
    python validate_absa.py --labels absa_labels.jsonl --meta comments_meta.jsonl \
        --videos videos.jsonl [--transcripts transcripts.jsonl] [--stats] [--check-sampling] \
        [--suggest-dialect suggestions.jsonl] [--report report.json]

Mã thoát: 0 nếu không có lỗi (ERROR), 1 nếu có lỗi, 2 nếu không đọc được tệp.
Cảnh báo (WARN) không làm thất bại kiểm tra nhưng cần được rà soát thủ công.
"""
import argparse
import json
import math
import re
import sys
import unicodedata
from collections import Counter, defaultdict

# ---------------------------------------------------------------- danh mục nhãn
TOP_FIELDS = ["video_id", "video_title", "video_description", "comment_id", "comment_text",
              "aspect_sentiment", "opinion_spans", "evidence_spans", "links"]
ASPECT_FIELDS = ["aspect_id", "aspect_text", "aspect_category", "target", "sentiment"]
SPAN_FIELDS = {"opinion_spans": ["opinion_id", "text", "start", "end"],
               "evidence_spans": ["evidence_id", "text", "start", "end"]}
LINK_FIELDS = ["aspect_id", "opinion_id", "evidence_id", "sentiment"]

CATEGORIES = {"OVERALL", "SCENERY", "WEATHER", "ENVIRONMENT", "ATTRACTION", "TRANSPORT", "LOCATION",
              "ACCOMMODATION", "CLEANLINESS", "FACILITIES", "FOOD", "SERVICE_QUALITY", "PRICE", "ACTIVITY",
              "SAFETY", "CROWDING", "LOCAL_CULTURE", "VIDEO_QUALITY"}
# Mã đổi tên ở v1.4 (mục 5.7). Chỉ áp dụng cho aspect_category và question_aspects, không cho target.
CATEGORY_RENAMED = {"SERVICE": "SERVICE_QUALITY"}
CATEGORY_GROUP = {
    "OVERALL": "OVERALL", "SCENERY": "NATURE_ENVIRONMENT", "WEATHER": "NATURE_ENVIRONMENT",
    "ENVIRONMENT": "NATURE_ENVIRONMENT",
    "ATTRACTION": "ATTRACTION", "TRANSPORT": "TRANSPORTATION", "LOCATION": "TRANSPORTATION",
    "ACCOMMODATION": "ACCOMMODATION", "CLEANLINESS": "ACCOMMODATION", "FACILITIES": "ACCOMMODATION",
    "FOOD": "FOOD", "SERVICE_QUALITY": "SERVICE_QUALITY", "PRICE": "PRICE", "ACTIVITY": "ACTIVITIES", "SAFETY": "SAFETY",
    "CROWDING": "CROWD", "LOCAL_CULTURE": "LOCAL_CULTURE", "VIDEO_QUALITY": "VIDEO_QUALITY"}
TARGETS = {"DESTINATION", "SERVICE", "VIDEO"}
SENTIMENTS = {"positive", "negative", "neutral", "mixed", "undetermined"}
LINK_SENTIMENTS = {"positive", "negative", "undetermined"}
COMMENT_TYPES = {"OPINION", "VIDEO_OPINION", "QUESTION", "INFORMATION", "OTHER"}
SARCASM = {"YES", "NO"}
CONTEXT_SOURCES = {"TITLE", "DESCRIPTION", "TRANSCRIPT"}
DESTINATIONS = {"HALONG": "NORTH", "SAPA": "NORTH", "NHATRANG": "CENTRAL", "DALAT": "CENTRAL",
                "PHUQUOC": "SOUTH", "CANTHO": "SOUTH"}
VIDEO_TYPES = {"VLOG", "DESTINATION_REVIEW", "FOOD_REVIEW", "ACCOMMODATION_REVIEW", "TRAVEL_GUIDE", "CULTURE"}
DATA_TIERS = {"GOLD", "POOL"}
TRANSCRIPT_BASIS = {"CREATOR_PERMISSION", "CREATIVE_COMMONS", "NONE"}
TRANSCRIPT_SOURCES = {"CREATOR_CAPTION", "ASR"}
META_FIELDS = ["comment_id", "video_id", "parent_comment_id", "language", "comment_type", "sarcasm",
               "dialect_markers", "dialect_terms", "question_aspects", "context_used", "transcript_segment_ids"]
DIALECT_LABELS = {"NORTH", "CENTRAL", "SOUTH", "MIXED", "NONE"}

# Từ điển dấu hiệu phương ngữ (mục 10.11). Khóa: từ viết thường; giá trị: miền.
# Từ điển chỉ dùng để gợi ý và kiểm tra nhất quán; người gán nhãn xác nhận cuối cùng.
DIALECT_LEXICON = {
    # miền Nam
    "mắc": "SOUTH", "hông": "SOUTH", "hổng": "SOUTH", "dữ thần": "SOUTH", "dữ dằn": "SOUTH",
    "quá trời": "SOUTH", "rẻ rề": "SOUTH", "bự": "SOUTH", "vô": "SOUTH", "thiệt": "SOUTH",
    "tui": "SOUTH", "nè": "SOUTH", "ổng": "SOUTH", "bả": "SOUTH", "dìa": "SOUTH",
    # miền Trung
    "răng": "CENTRAL", "rứa": "CENTRAL", "mô": "CENTRAL", "tê": "CENTRAL", "ni": "CENTRAL",
    "nớ": "CENTRAL", "chừ": "CENTRAL", "mạ": "CENTRAL", "chi": "CENTRAL", "hỉ": "CENTRAL", "hè": "CENTRAL",
    # miền Bắc (chủ yếu là tiểu từ khẩu ngữ; tín hiệu yếu hơn vì tiếng Việt phổ thông dựa trên phương ngữ Bắc)
    "nhỉ": "NORTH", "thế": "NORTH", "đấy": "NORTH", "cơ": "NORTH", "giời": "NORTH",
    "chứ lị": "NORTH", "dưng mà": "NORTH",
}
# Từ ghép phổ thông chứa từ trong từ điển: không tính là dấu hiệu phương ngữ.
DIALECT_COMPOUNDS = {
    "mô tả", "mô hình", "mô phỏng", "chi phí", "chi tiết", "chi nhánh", "chi tiêu", "thu chi",
    "thế giới", "thế hệ", "thế mạnh", "thế nào", "như thế", "cơ hội", "cơ sở", "cơ bản", "cơ thể", "cơ quan",
    "mùa hè", "hè này", "vô cùng", "vô lý", "vô tình", "vô địch", "vô số", "vô tư", "hư vô", "răng miệng", "đau răng",
    "tê tái", "tê liệt", "mạ vàng", "ni lông", "mắc kẹt", "mắc lỗi", "mắc mưa", "mắc bệnh", "thiệt hại", "thiệt thòi",
}
WORD_RE = re.compile(r"\w+", re.UNICODE)


def tokenize(text):
    return WORD_RE.findall(unicodedata.normalize("NFC", text).lower())


def find_dialect_terms(text):
    """Trả về danh sách (từ, miền) tìm thấy trong văn bản, đã loại các từ ghép phổ thông."""
    toks = tokenize(text)
    found = []
    for i, t in enumerate(toks):
        two = " ".join(toks[i:i + 2])
        prev = " ".join(toks[max(0, i - 1):i + 1])
        if two in DIALECT_LEXICON:
            found.append(two)
            continue
        if t in DIALECT_LEXICON:
            if two in DIALECT_COMPOUNDS or prev in DIALECT_COMPOUNDS:
                continue
            if i > 0 and " ".join(toks[i - 1:i + 1]) in DIALECT_LEXICON:
                continue  # đã tính trong cụm hai từ
            found.append(t)
    out = []
    for f in found:
        if f not in out:
            out.append(f)
    return out


def dialect_label(terms):
    regions = {DIALECT_LEXICON[t] for t in terms if t in DIALECT_LEXICON}
    if not regions:
        return "NONE"
    return regions.pop() if len(regions) == 1 else "MIXED"


class Report:
    def __init__(self):
        self.items = []

    def add(self, level, file, key, rule, msg):
        self.items.append({"level": level, "file": file, "id": key, "rule": rule, "message": msg})

    def error(self, *a):
        self.add("ERROR", *a)

    def warn(self, *a):
        self.add("WARN", *a)

    def count(self, level):
        return sum(1 for i in self.items if i["level"] == level)


def read_jsonl(path, rep, fname):
    rows = []
    try:
        with open(path, encoding="utf-8") as f:
            for n, line in enumerate(f, 1):
                if not line.strip():
                    continue
                try:
                    rows.append(json.loads(line))
                except json.JSONDecodeError as e:
                    rep.error(fname, f"dòng {n}", "15.1.1", f"JSON không hợp lệ: {e}")
    except OSError as e:
        print(f"Không đọc được {path}: {e}", file=sys.stderr)
        sys.exit(2)
    return rows


def is_int(x):
    return isinstance(x, int) and not isinstance(x, bool)


# ---------------------------------------------------------------- 15.1 tệp nhãn chính
def check_label_record(r, rep):
    cid = r.get("comment_id", "?")
    F = "absa_labels"
    if list(r.keys()) != TOP_FIELDS:
        rep.error(F, cid, "15.1.2", f"Trường cấp cao phải đúng 9 trường theo thứ tự {TOP_FIELDS}; hiện có {list(r.keys())}")
        return
    for k in ["video_id", "video_title", "video_description", "comment_id", "comment_text"]:
        if not isinstance(r[k], str):
            rep.error(F, cid, "15.1.4", f"{k} phải là chuỗi")
    for k in ["aspect_sentiment", "opinion_spans", "evidence_spans", "links"]:
        if not isinstance(r[k], list):
            rep.error(F, cid, "15.1.4", f"{k} phải là mảng (không dùng null)")
            return
    text = r["comment_text"]
    if unicodedata.normalize("NFC", text) != text:
        rep.error(F, cid, "15.1.9", "comment_text chưa ở dạng Unicode NFC")

    # khía cạnh
    aspect_ids = []
    for a in r["aspect_sentiment"]:
        if not isinstance(a, dict) or list(a.keys()) != ASPECT_FIELDS:
            rep.error(F, cid, "15.1.3", f"Phần tử aspect_sentiment phải có đúng 5 thuộc tính {ASPECT_FIELDS}")
            continue
        aspect_ids.append(a["aspect_id"])
        if a["aspect_category"] not in CATEGORIES:
            rep.error(F, cid, "15.1.8", f"aspect_category không hợp lệ: {a['aspect_category']}")
        if a["target"] not in TARGETS:
            rep.error(F, cid, "15.1.8", f"target không hợp lệ: {a['target']}")
        if a["sentiment"] not in SENTIMENTS:
            rep.error(F, cid, "15.1.8", f"sentiment không hợp lệ: {a['sentiment']}")
        if not isinstance(a["aspect_text"], str):
            rep.error(F, cid, "15.1.6", "aspect_text phải là chuỗi")
        elif a["aspect_text"] and a["aspect_text"] not in text:
            rep.error(F, cid, "15.1.6", f"aspect_text không phải chuỗi con của comment_text: {a['aspect_text']!r}")
    if len(set(aspect_ids)) != len(aspect_ids):
        rep.error(F, cid, "15.1.7", "aspect_id bị trùng")

    # span
    span_ids = {}
    for field, keys in SPAN_FIELDS.items():
        ids = []
        for sp in r[field]:
            if not isinstance(sp, dict) or list(sp.keys()) != keys:
                rep.error(F, cid, "15.1.3", f"Phần tử {field} phải có đúng 4 thuộc tính {keys}")
                continue
            sid = sp[keys[0]]
            ids.append(sid)
            s, e = sp["start"], sp["end"]
            if not (is_int(s) and is_int(e)) or s < 0 or e <= s or e > len(text):
                rep.error(F, cid, "15.1.5", f"{sid}: start/end không hợp lệ ({s}, {e})")
                continue
            if text[s:e] != sp["text"]:
                rep.error(F, cid, "15.1.6", f"{sid}: text không khớp comment_text[{s}:{e}] = {text[s:e]!r}")
        if len(set(ids)) != len(ids):
            rep.error(F, cid, "15.1.7", f"ID trùng trong {field}")
        span_ids[field] = set(ids)

    # links
    for l in r["links"]:
        if not isinstance(l, dict) or list(l.keys()) != LINK_FIELDS:
            rep.error(F, cid, "15.1.3", f"Phần tử links phải có đúng 4 thuộc tính {LINK_FIELDS}")
            continue
        if l["aspect_id"] not in aspect_ids:
            rep.error(F, cid, "15.1.7", f"links tham chiếu aspect_id không tồn tại: {l['aspect_id']}")
        if l["opinion_id"] not in span_ids.get("opinion_spans", set()):
            rep.error(F, cid, "15.1.7", f"links tham chiếu opinion_id không tồn tại: {l['opinion_id']}")
        if l["evidence_id"] not in span_ids.get("evidence_spans", set()):
            rep.error(F, cid, "15.1.7", f"links tham chiếu evidence_id không tồn tại: {l['evidence_id']}")
        if l["sentiment"] not in LINK_SENTIMENTS:
            rep.error(F, cid, "11.2", f"links.sentiment chỉ nhận positive/negative/undetermined: {l['sentiment']}")


# ---------------------------------------------------------------- 15.3 nhất quán nhãn
def check_consistency(r, m, rep):
    cid = r["comment_id"]
    F = "absa_labels"
    aspects = [a for a in r["aspect_sentiment"] if isinstance(a, dict) and list(a.keys()) == ASPECT_FIELDS]
    ev = {e["evidence_id"]: e for e in r["evidence_spans"] if isinstance(e, dict) and "evidence_id" in e}
    linked_opinions = set()
    for a in aspects:
        links = [l for l in r["links"] if isinstance(l, dict) and l.get("aspect_id") == a["aspect_id"]]
        ls = [l.get("sentiment") for l in links]
        linked_opinions |= {l.get("opinion_id") for l in links}
        if (a["aspect_category"] == "VIDEO_QUALITY") != (a["target"] == "VIDEO"):
            rep.error(F, cid, "15.3", f"{a['aspect_id']}: VIDEO_QUALITY phải đi với target VIDEO và ngược lại")
        s = a["sentiment"]
        ok = {"positive": bool(ls) and all(x == "positive" for x in ls),
              "negative": bool(ls) and all(x == "negative" for x in ls),
              "mixed": "positive" in ls and "negative" in ls,
              "neutral": not ls,
              "undetermined": all(x == "undetermined" for x in ls)}.get(s, True)
        if not ok:
            rep.error(F, cid, "11.3", f"{a['aspect_id']}: sentiment tổng hợp '{s}' không khớp links {ls}")
        if a["aspect_text"] == "":
            if a["target"] == "VIDEO" or a["sentiment"] == "neutral":
                # cảnh báo, không phải lỗi: quy tắc mới của v1.4, nhãn gán thử theo v1.3 chưa áp dụng
                rep.warn(F, cid, "15.3", f"{a['aspect_id']}: khía cạnh ẩn không được là VIDEO_QUALITY hoặc neutral")
            if not links:
                rep.error(F, cid, "15.3", f"{a['aspect_id']}: khía cạnh ẩn phải có ít nhất một link")
            if m is not None and not m.get("context_used"):
                rep.error(F, cid, "15.3", f"{a['aspect_id']}: khía cạnh ẩn nhưng context_used rỗng")
        else:
            cand = [ev[l["evidence_id"]] for l in links if l.get("evidence_id") in ev] or list(ev.values())
            if not any(a["aspect_text"] in e["text"] for e in cand):
                rep.error(F, cid, "5.2", f"{a['aspect_id']}: aspect_text {a['aspect_text']!r} không nằm trong evidence span nào của khía cạnh")
    if aspects and not r["evidence_spans"]:
        rep.error(F, cid, "7.6", "Có khía cạnh nhưng evidence_spans rỗng")
    for o in r["opinion_spans"]:
        if isinstance(o, dict) and o.get("opinion_id") not in linked_opinions:
            rep.error(F, cid, "11.1", f"{o.get('opinion_id')}: opinion span không thuộc liên kết nào")

    if m is None:
        return
    ct = m.get("comment_type")
    non_video_opinion = any(a["target"] != "VIDEO" and a["sentiment"] != "neutral" for a in aspects)
    if ct in ("QUESTION", "OTHER") and aspects:
        rep.error(F, cid, "15.3", f"comment_type = {ct} thì aspect_sentiment phải rỗng")
    if ct == "VIDEO_OPINION" and not any(a["target"] == "VIDEO" for a in aspects):
        rep.error(F, cid, "15.3", "comment_type = VIDEO_OPINION cần ít nhất một khía cạnh target VIDEO")
    if ct == "OPINION" and not non_video_opinion:
        rep.error(F, cid, "15.3", "comment_type = OPINION cần ít nhất một khía cạnh target khác VIDEO, cảm xúc khác neutral")
    if ct == "INFORMATION" and not aspects:
        rep.warn(F, cid, "9.2", "comment_type = INFORMATION cần ít nhất một khía cạnh neutral")
    if ct == "INFORMATION" and any(a["sentiment"] != "neutral" for a in aspects):
        rep.error(F, cid, "15.3", "comment_type = INFORMATION thì mọi khía cạnh phải neutral")
    # thứ tự ưu tiên 9.2
    if non_video_opinion and ct != "OPINION":
        rep.error(F, cid, "9.2", f"Có ý kiến về điểm đến/dịch vụ nên comment_type phải là OPINION (đang là {ct})")


# ---------------------------------------------------------------- 15.2 liên kết giữa các tệp
def check_meta(m, rep, video_ids):
    cid = m.get("comment_id", "?")
    F = "comments_meta"
    if list(m.keys()) != META_FIELDS:
        rep.error(F, cid, "3.5", f"Trường phải đúng {META_FIELDS}; hiện có {list(m.keys())}")
        return
    if m["video_id"] not in video_ids:
        rep.error(F, cid, "15.2", f"video_id không có trong videos.jsonl: {m['video_id']}")
    if m["comment_type"] not in COMMENT_TYPES:
        rep.error(F, cid, "15.2", f"comment_type không hợp lệ: {m['comment_type']}")
    if m["sarcasm"] not in SARCASM:
        rep.error(F, cid, "15.2", f"sarcasm không hợp lệ: {m['sarcasm']}")
    if m["language"] != "vi":
        rep.warn(F, cid, "2.3", f"language = {m['language']}; chỉ bình luận tiếng Việt được gán nhãn ABSA")
    for k in ["question_aspects", "context_used", "transcript_segment_ids"]:
        if not isinstance(m[k], list):
            rep.error(F, cid, "3.5", f"{k} phải là mảng")
            return
    if m["dialect_markers"] not in DIALECT_LABELS:
        rep.error(F, cid, "10.11", f"dialect_markers không hợp lệ: {m['dialect_markers']}")
    if not isinstance(m["dialect_terms"], list):
        rep.error(F, cid, "10.11", "dialect_terms phải là mảng")
    else:
        if m["dialect_markers"] == "NONE" and m["dialect_terms"]:
            rep.error(F, cid, "10.11", "dialect_markers = NONE thì dialect_terms phải rỗng")
        if m["dialect_markers"] != "NONE" and not m["dialect_terms"]:
            rep.error(F, cid, "10.11", "dialect_markers khác NONE thì phải ghi dialect_terms")
        unknown = [t for t in m["dialect_terms"] if t.lower() not in DIALECT_LEXICON]
        if unknown:
            rep.warn(F, cid, "10.11", f"Từ chưa có trong từ điển phương ngữ (cân nhắc bổ sung): {unknown}")
        known = [t.lower() for t in m["dialect_terms"] if t.lower() in DIALECT_LEXICON]
        if known and not unknown and dialect_label(known) != m["dialect_markers"]:
            rep.error(F, cid, "10.11", f"dialect_markers = {m['dialect_markers']} không khớp miền của các từ {known} (phải là {dialect_label(known)})")
    if m["question_aspects"] and m["comment_type"] != "QUESTION":
        rep.error(F, cid, "15.3", "question_aspects chỉ khác [] khi comment_type = QUESTION")
    bad = [q for q in m["question_aspects"] if q not in CATEGORIES]
    if bad:
        rep.error(F, cid, "9.4", f"question_aspects có mã không hợp lệ: {bad}")
    bad = [c for c in m["context_used"] if c not in CONTEXT_SOURCES]
    if bad:
        rep.error(F, cid, "3.5", f"context_used có giá trị không hợp lệ: {bad}")
    if ("TRANSCRIPT" in m["context_used"]) != bool(m["transcript_segment_ids"]):
        rep.error(F, cid, "15.3", "context_used chứa TRANSCRIPT khi và chỉ khi transcript_segment_ids khác []")


def check_video(v, rep):
    vid = v.get("video_id", "?")
    F = "videos"
    d = v.get("destination")
    if d not in DESTINATIONS:
        rep.error(F, vid, "15.2", f"destination không hợp lệ: {d}")
    elif v.get("region") != DESTINATIONS[d]:
        rep.error(F, vid, "15.2", f"region {v.get('region')} không khớp destination {d} (phải là {DESTINATIONS[d]})")
    if v.get("video_type") not in VIDEO_TYPES:
        rep.error(F, vid, "15.2", f"video_type không hợp lệ: {v.get('video_type')}")
    pm = v.get("published_month")
    if pm is not None and not (is_int(pm) and 1 <= pm <= 12):
        rep.error(F, vid, "3.4", f"published_month không hợp lệ: {pm}")
    if "data_tier" in v and v["data_tier"] not in DATA_TIERS:
        rep.error(F, vid, "3.4", f"data_tier không hợp lệ: {v['data_tier']}")
    if v.get("has_transcript") and v.get("transcript_basis") not in ("CREATOR_PERMISSION", "CREATIVE_COMMONS"):
        rep.error(F, vid, "18.2", "has_transcript = true nhưng transcript_basis không hợp lệ")
    if "transcript_basis" in v and v["transcript_basis"] not in TRANSCRIPT_BASIS:
        rep.error(F, vid, "3.4", f"transcript_basis không hợp lệ: {v['transcript_basis']}")


def check_transcripts(rows, videos, rep):
    segs = {}
    for t in rows:
        sid = t.get("segment_id", "?")
        if sid in segs:
            rep.error("transcripts", sid, "18.4", "segment_id bị trùng")
        segs[sid] = t
        v = videos.get(t.get("video_id"))
        if v is None:
            rep.error("transcripts", sid, "18.4", f"video_id không tồn tại: {t.get('video_id')}")
        elif not v.get("has_transcript"):
            rep.error("transcripts", sid, "18.2", "Video có has_transcript = false nhưng có bản chép lời")
        if t.get("source") not in TRANSCRIPT_SOURCES:
            rep.error("transcripts", sid, "18.4", f"source không hợp lệ: {t.get('source')}")
        s, e = t.get("start_sec"), t.get("end_sec")
        if not (isinstance(s, (int, float)) and isinstance(e, (int, float)) and 0 <= s < e):
            rep.error("transcripts", sid, "18.4", f"Mốc thời gian không hợp lệ ({s}, {e})")
    return segs


# ---------------------------------------------------------------- thống kê (mục 1.7, 2.4.2)
def stats(labels, meta, videos):
    by_dest = defaultdict(lambda: Counter())
    cat = Counter()
    group = Counter()
    sent = Counter()
    target = Counter()
    ctype = Counter()
    for r in labels:
        m = meta.get(r["comment_id"], {})
        v = videos.get(r["video_id"], {})
        d = v.get("destination", "?")
        asp = r["aspect_sentiment"]
        c = by_dest[d]
        c["comments"] += 1
        c["aspects"] += len(asp)
        c["comments_with_aspect"] += 1 if asp else 0
        c["implicit_aspects"] += sum(1 for a in asp if a["aspect_text"] == "")
        c["needs_context"] += 1 if m.get("context_used") else 0
        c["video_aspects"] += sum(1 for a in asp if a["target"] == "VIDEO")
        for a in asp:
            cat[a["aspect_category"]] += 1
            group[CATEGORY_GROUP.get(a["aspect_category"], "?")] += 1
            sent[a["sentiment"]] += 1
            target[a["target"]] += 1
        ctype[m.get("comment_type", "?")] += 1
    out = {"per_destination": {}, "aspect_category": dict(cat), "aspect_group": dict(group),
           "sentiment": dict(sent), "target": dict(target), "comment_type": dict(ctype),
           "rare_categories_lt_100": sorted(k for k in CATEGORIES if cat[k] < 100)}
    # --- phương ngữ, kênh, thời gian
    dialect_by_dest = defaultdict(Counter)
    region_x_dialect = defaultdict(Counter)
    channel_by_dest = defaultdict(Counter)
    year_by_dest = defaultdict(Counter)
    month_by_dest = defaultdict(Counter)
    cat_by_dest = defaultdict(Counter)
    vocab_tokens = defaultdict(list)
    for r in labels:
        m = meta.get(r["comment_id"], {})
        v = videos.get(r["video_id"], {})
        d = v.get("destination", "?")
        dl = m.get("dialect_markers", "?")
        dialect_by_dest[d][dl] += 1
        region_x_dialect[v.get("region", "?")][dl] += 1
        channel_by_dest[d][v.get("channel_id", "?")] += 1
        year_by_dest[d][str(v.get("published_year", "?"))] += 1
        month_by_dest[d][str(v.get("published_month", "?"))] += 1
        for a in r["aspect_sentiment"]:
            cat_by_dest[d][a["aspect_category"]] += 1
        vocab_tokens[d].extend(tokenize(r["comment_text"]))
    out["dialect_by_destination"] = {d: dict(c) for d, c in sorted(dialect_by_dest.items())}
    out["destination_region_x_dialect"] = {k: dict(c) for k, c in sorted(region_x_dialect.items())}
    out["dialect_total"] = dict(sum(dialect_by_dest.values(), Counter()))
    out["channel_concentration"] = {
        d: {"channels": len(c), "max_channel_share": round(max(c.values()) / sum(c.values()), 3)}
        for d, c in sorted(channel_by_dest.items())}
    out["published_year_by_destination"] = {d: dict(c) for d, c in sorted(year_by_dest.items())}
    out["published_month_by_destination"] = {d: dict(c) for d, c in sorted(month_by_dest.items())}
    dests = sorted(cat_by_dest)
    out["aspect_js_divergence"] = {a: {b: round(js_divergence(cat_by_dest[a], cat_by_dest[b]), 3) for b in dests} for a in dests}
    vt = sorted(vocab_tokens)
    out["oov_rate_train_on_row_test_on_col"] = {a: {b: round(oov_rate(vocab_tokens[a], vocab_tokens[b]), 3) for b in vt} for a in vt}
    for d, c in sorted(by_dest.items()):
        n, wa = c["comments"], c["comments_with_aspect"]
        out["per_destination"][d] = {
            **dict(c),
            "r_ratio_with_aspect": round(wa / n, 3) if n else 0,
            "m_aspects_per_opinion_comment": round(c["aspects"] / wa, 3) if wa else 0,
            "implicit_ratio": round(c["implicit_aspects"] / c["aspects"], 3) if c["aspects"] else 0,
            "context_ratio": round(c["needs_context"] / n, 3) if n else 0,
            "meets_2000_aspects": c["aspects"] >= 2000,
        }
    return out


def js_divergence(p_counts, q_counts):
    """Độ phân kỳ Jensen–Shannon (log cơ số 2, trong [0, 1]) giữa hai phân bố category."""
    keys = set(p_counts) | set(q_counts)
    ps, qs = sum(p_counts.values()), sum(q_counts.values())
    if not keys or ps == 0 or qs == 0:
        return 0.0
    eps = 1e-12
    p = {k: p_counts.get(k, 0) / ps for k in keys}
    q = {k: q_counts.get(k, 0) / qs for k in keys}
    mm = {k: (p[k] + q[k]) / 2 for k in keys}
    def kl(a, b):
        return sum(a[k] * math.log2((a[k] + eps) / (b[k] + eps)) for k in keys if a[k] > 0)
    return (kl(p, mm) + kl(q, mm)) / 2


def oov_rate(train_tokens, test_tokens):
    """Tỷ lệ token của tập test không có trong từ vựng của tập train."""
    if not test_tokens:
        return 0.0
    vocab = set(train_tokens)
    return sum(1 for t in test_tokens if t not in vocab) / len(test_tokens)


def check_sampling(labels, meta, videos, rep, min_channels=10, max_channel_share=0.20,
                   max_per_video=150, min_dialect=300):
    """Kiểm tra các ràng buộc lấy mẫu của mục 2.4.5 trên tập GOLD (chỉ cảnh báo)."""
    per_dest_channel = defaultdict(Counter)
    per_video = Counter()
    dialect = Counter()
    for r in labels:
        v = videos.get(r["video_id"], {})
        if v.get("data_tier", "GOLD") != "GOLD":
            continue
        per_dest_channel[v.get("destination", "?")][v.get("channel_id", "?")] += 1
        per_video[r["video_id"]] += 1
        dialect[meta.get(r["comment_id"], {}).get("dialect_markers", "?")] += 1
    for d, c in sorted(per_dest_channel.items()):
        total = sum(c.values())
        if len(c) < min_channels:
            rep.warn("sampling", d, "2.4.5", f"Chỉ có {len(c)} kênh (yêu cầu tối thiểu {min_channels})")
        ch, k = c.most_common(1)[0]
        if k / total > max_channel_share:
            rep.warn("sampling", d, "2.4.5", f"Kênh {ch} chiếm {k / total:.0%} bình luận gold (tối đa {max_channel_share:.0%})")
    for vid, k in per_video.items():
        if k > max_per_video:
            rep.warn("sampling", vid, "2.4.5", f"Video có {k} bình luận gold (tối đa {max_per_video})")
    for g in ("NORTH", "CENTRAL", "SOUTH"):
        if dialect[g] < min_dialect:
            rep.warn("sampling", g, "2.4.5", f"Chỉ có {dialect[g]} bình luận gold có dấu hiệu phương ngữ {g} (mục tiêu tối thiểu {min_dialect})")


def suggest_dialect(labels, meta, path):
    """Ghi gợi ý nhãn phương ngữ để người gán nhãn xác nhận (mục 10.11)."""
    n_diff = 0
    with open(path, "w", encoding="utf-8") as f:
        for r in labels:
            terms = find_dialect_terms(r["comment_text"])
            sug = dialect_label(terms)
            cur = meta.get(r["comment_id"], {}).get("dialect_markers")
            n_diff += int(cur is not None and cur != sug)
            f.write(json.dumps({"comment_id": r["comment_id"], "suggested_dialect_markers": sug,
                                "suggested_dialect_terms": terms, "current_dialect_markers": cur},
                               ensure_ascii=False) + "\n")
    return n_diff


def main():
    ap = argparse.ArgumentParser(description="Kiểm tra bộ dữ liệu ABSA du lịch (Annotation Guidelines v1.4, Phần XV)")
    ap.add_argument("--labels", required=True)
    ap.add_argument("--meta", required=True)
    ap.add_argument("--videos", required=True)
    ap.add_argument("--transcripts")
    ap.add_argument("--stats", action="store_true", help="In thống kê theo điểm đến (r, m, tỷ lệ khía cạnh ẩn, …)")
    ap.add_argument("--check-sampling", action="store_true",
                    help="Kiểm tra ràng buộc lấy mẫu của mục 2.4.5 (số kênh, tỷ lệ kênh, bình luận mỗi video, phương ngữ)")
    ap.add_argument("--suggest-dialect", metavar="OUT.jsonl",
                    help="Ghi gợi ý dialect_markers/dialect_terms từ từ điển phương ngữ để người gán nhãn xác nhận")
    ap.add_argument("--report", help="Ghi báo cáo chi tiết ra tệp JSON")
    args = ap.parse_args()

    rep = Report()
    labels = read_jsonl(args.labels, rep, "absa_labels")
    meta_rows = read_jsonl(args.meta, rep, "comments_meta")
    video_rows = read_jsonl(args.videos, rep, "videos")
    videos = {}
    for v in video_rows:
        if v.get("video_id") in videos:
            rep.error("videos", v.get("video_id"), "3.4", "video_id bị trùng")
        videos[v.get("video_id")] = v
        check_video(v, rep)
    meta = {}
    for m in meta_rows:
        if m.get("comment_id") in meta:
            rep.error("comments_meta", m.get("comment_id"), "15.2", "comment_id bị trùng")
        meta[m.get("comment_id")] = m
        check_meta(m, rep, videos)
    segs = check_transcripts(read_jsonl(args.transcripts, rep, "transcripts"), videos, rep) if args.transcripts else {}

    seen = set()
    for r in labels:
        check_label_record(r, rep)
        if list(r.keys()) != TOP_FIELDS:
            continue
        cid = r["comment_id"]
        if cid in seen:
            rep.error("absa_labels", cid, "15.1.7", "comment_id bị trùng")
        seen.add(cid)
        if r["video_id"] not in videos:
            rep.error("absa_labels", cid, "15.2", f"video_id không có trong videos.jsonl: {r['video_id']}")
        m = meta.get(cid)
        if m is None:
            rep.error("absa_labels", cid, "15.2", "Không có dòng tương ứng trong comments_meta.jsonl")
        elif m.get("video_id") != r["video_id"]:
            rep.error("absa_labels", cid, "15.2", "video_id khác nhau giữa tệp nhãn chính và comments_meta.jsonl")
        if m is not None and list(m.keys()) == META_FIELDS:
            for sid in m["transcript_segment_ids"]:
                if args.transcripts and sid not in segs:
                    rep.error("comments_meta", cid, "15.2", f"transcript_segment_ids tham chiếu đoạn không tồn tại: {sid}")
                elif sid in segs and segs[sid].get("video_id") != r["video_id"]:
                    rep.error("comments_meta", cid, "15.2", f"Đoạn {sid} không thuộc video {r['video_id']}")
        check_consistency(r, m if (m is not None and list(m.keys()) == META_FIELDS) else None, rep)
        if m is not None and isinstance(m.get("dialect_terms"), list):
            low = unicodedata.normalize("NFC", r["comment_text"]).lower()
            for t in m["dialect_terms"]:
                if not re.search(r"(?<!\w)" + re.escape(t.lower()) + r"(?!\w)", low):
                    rep.error("comments_meta", cid, "10.11", f"Từ phương ngữ {t!r} không xuất hiện trong comment_text")
    for cid in meta:
        if cid not in seen:
            rep.warn("comments_meta", cid, "15.2", "Có trong comments_meta.jsonl nhưng không có trong tệp nhãn chính")

    if args.check_sampling:
        check_sampling([r for r in labels if list(r.keys()) == TOP_FIELDS], meta, videos, rep)
    if args.suggest_dialect:
        nd = suggest_dialect([r for r in labels if list(r.keys()) == TOP_FIELDS], meta, args.suggest_dialect)
        print(f"Đã ghi gợi ý phương ngữ vào {args.suggest_dialect}; {nd} bình luận có nhãn hiện tại khác gợi ý (cần xem lại).")

    print(f"Đã kiểm tra {len(labels)} bản ghi nhãn, {len(meta)} dòng metadata, {len(videos)} video"
          + (f", {len(segs)} đoạn bản chép lời" if args.transcripts else "") + ".")
    for it in rep.items:
        print(f"[{it['level']}] {it['file']} {it['id']} (mục {it['rule']}): {it['message']}")
    ne, nw = rep.count("ERROR"), rep.count("WARN")
    print(f"Kết quả: {ne} lỗi, {nw} cảnh báo. " + ("ĐẠT" if ne == 0 else "CHƯA ĐẠT"))

    result = {"errors": ne, "warnings": nw, "items": rep.items}
    if args.stats and ne == 0:
        result["stats"] = stats(labels, meta, videos)
        print(json.dumps(result["stats"], ensure_ascii=False, indent=2))
    elif args.stats:
        print("Bỏ qua thống kê vì còn lỗi.")
    if args.report:
        with open(args.report, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
    sys.exit(0 if ne == 0 else 1)


if __name__ == "__main__":
    main()
