#!/usr/bin/env python3
"""
iaa.py — Độ đồng thuận giữa người gán nhãn (Hướng dẫn v1.4, mục 14.2–14.3) từ JSON xuất của Label Studio.

Dùng cho pilot (6 người cùng gán) và cho phần gán kép của test/train/dev (2 người).

  python3 scripts/iaa.py pilot/exports/*.json --videos meta/videos.jsonl --out meta/iaa_pilot
  python3 scripts/iaa.py pilot/exports/*.json --videos meta/videos.jsonl --exclude C036362 --out meta/iaa_pilot

Đầu vào: một hoặc nhiều tệp Export → JSON. Mỗi tệp có thể là dự án riêng của một người (tên người = tên tệp,
ví dụ B1.json → B1) hoặc một dự án nhiều người (tên = tệp:completed_by). Bình luận ghép theo comment_id.

Đầu ra trong --out:
  report.md          bảng chỉ số để dán vào biên bản / §4.5 bài báo
  iaa.json           toàn bộ số liệu (máy đọc)
  disagreements.csv  từng bình luận: phiếu của mỗi người, điểm bất đồng, gợi ý ưu tiên phân xử
  issues.csv         lỗi cấu trúc từng lượt gán (thiếu thuộc tính, liên kết hỏng, span lệch, ...)

Cách tính (mục 14.2):
  * Trường cấp bình luận: Fleiss κ trên các bình luận có đủ mọi người, Cohen κ trung bình theo cặp, % nhất trí.
  * Span (ASPECT, IMPLICIT_ASPECT, OPINION, EVIDENCE): P/R/F1 theo cặp, khớp chính xác và khớp chồng lấn
    (ghép một-một, cực đại số cặp). F1 đối xứng nên "tính hai chiều rồi lấy trung bình" cho cùng kết quả.
  * aspect_category: Cohen κ trên các khía cạnh ghép được theo span chồng lấn (không đòi cùng category,
    nếu đòi thì κ category luôn bằng 1). Báo thêm κ theo nhóm cấp cao (CATEGORY_GROUP của validate_absa).
  * target, sentiment: Cohen κ trên các khía cạnh căn chỉnh theo mục 14.2 (cùng category, span chồng lấn).
  * link_sentiment: Cohen κ trên các OPINION ghép được theo span chồng lấn.
  * Bộ đầy đủ (khía cạnh, category, target, cực tính, ý kiến): F1 khớp chính xác và khớp chồng lấn.
  * Liên kết (khía cạnh, ý kiến, bằng chứng, cảm xúc liên kết): F1 khớp chính xác và chồng lấn.
κ không xác định (mọi phiếu cùng một nhãn) được ghi "n/a", không ghi 1.

Chỉ dùng thư viện chuẩn Python >= 3.8. Cần nằm cùng thư mục với absa_labelstudio.py và validate_absa.py.
Kiểm thử: python3 scripts/test_iaa.py
"""
import argparse
import csv
import json
import os
import re
import statistics
import sys
import unicodedata
from collections import Counter, defaultdict
from itertools import combinations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from absa_labelstudio import (choice_values, SPAN_TAG, ASPECT, IMPLICIT, OPINION, EVIDENCE,  # noqa: E402
                              ConvertError, resolve_span, annotator_id, split_list, convert_task)
from validate_absa import (CATEGORIES, CATEGORY_GROUP, TARGETS, SENTIMENTS, LINK_SENTIMENTS,  # noqa: E402
                           COMMENT_TYPES, SARCASM, DIALECT_LABELS, Report, check_label_record,
                           check_consistency, check_meta)

SPAN_KINDS = (ASPECT, IMPLICIT, OPINION, EVIDENCE)
REGION_ATTRS = {  # thuộc tính theo vùng: tên → (giá trị hợp lệ, loại vùng được phép mang)
    "aspect_category": (CATEGORIES, (ASPECT, IMPLICIT)),
    "target": (TARGETS, (ASPECT, IMPLICIT)),
    "aspect_sentiment": (SENTIMENTS, (ASPECT, IMPLICIT)),
    "link_sentiment": (LINK_SENTIMENTS, (OPINION,)),
}
COMMENT_FIELDS = {  # trường cấp bình luận bắt buộc: tên → giá trị hợp lệ
    "comment_type": COMMENT_TYPES, "sarcasm": SARCASM, "dialect_markers": DIALECT_LABELS,
    "status": {"DONE", "NEEDS_ADJUDICATION"},
}
UNKNOWN_DEST = "?"


# ============================================================ đọc và phân tích một lượt gán (không dừng khi lỗi)
def trim(text, s, e):
    """Bỏ khoảng trắng hai đầu span; hai người chọn lệch một dấu cách vẫn tính là khớp chính xác."""
    while s < e and text[s].isspace():
        s += 1
    while e > s and text[e - 1].isspace():
        e -= 1
    return s, e


WARN_CODES = {"thuoc_tinh_sai_vung", "thuoc_tinh_mo_coi", "evidence_khong_lien_ket", "phan_xu_thieu_ghi_chu",
              "question_thieu_question_aspects", "nhieu_luot_mot_nguoi", "validator_warn"}


def parse_annotation(task, ann):
    """Trả về (bản ghi, danh sách lỗi). Thiếu thuộc tính thì để None và ghi lỗi, không bỏ cả lượt gán.

    Chỉ kiểm những gì ảnh hưởng tới việc đo đồng thuận; quy tắc schema đầy đủ do schema_issues() chạy
    bằng đúng absa_labelstudio.convert_task và các hàm kiểm tra của validate_absa."""
    d = task["data"]
    cid, text = d["comment_id"], d["comment_text"]
    issues = []
    res = ann.get("result") or []
    span_ids = {r.get("id") for r in res if r.get("type") == "labels"}
    regions, attrs, tl, rels = {}, defaultdict(dict), {}, []
    for r in res:
        typ, name, val, rid = r.get("type"), r.get("from_name"), r.get("value") or {}, r.get("id")
        if typ == "relation":
            rels.append((r.get("from_id"), r.get("to_id")))
        elif typ == "labels" and name == SPAN_TAG:
            labels = val.get("labels") or []
            if len(labels) != 1 or labels[0] not in SPAN_KINDS:
                issues.append(("span_nhieu_nhan", f"vùng {rid}: nhãn {labels}"))
                continue
            try:
                s, e = resolve_span(text, val, f"vùng {rid}")
            except ConvertError as ex:
                issues.append(("span_khong_khop", str(ex)))
                continue
            s, e = trim(text, s, e)
            if s >= e:
                issues.append(("span_rong", f"vùng {rid} ({labels[0]})"))
                continue
            if rid in regions:
                issues.append(("vung_trung_id", f"vùng {rid}"))
            regions[rid] = {"kind": labels[0], "start": s, "end": e}
        elif typ in ("choices", "textarea"):
            content = choice_values(name, val) if typ == "choices" else val.get("text")
            if "start" in val or rid in span_ids:
                attrs[rid][name] = content
            else:
                tl[name] = content

    for rid, g in regions.items():
        for name, (allowed, kinds) in REGION_ATTRS.items():
            v = attrs.get(rid, {}).get(name)
            if g["kind"] not in kinds:
                if v:
                    issues.append(("thuoc_tinh_sai_vung", f"{g['kind']} '{text[g['start']:g['end']]}' mang {name}={v}"))
                continue
            if not v:
                g[name] = None
                issues.append((f"thieu_{name}", f"{g['kind']} '{text[g['start']:g['end']]}'"))
            elif len(v) != 1 or v[0] not in allowed:
                g[name] = None
                issues.append((f"sai_{name}", f"{g['kind']} '{text[g['start']:g['end']]}': {v}"))
            else:
                g[name] = v[0]
    for rid in attrs:
        if rid not in regions and rid in span_ids:
            issues.append(("thuoc_tinh_mo_coi", f"vùng {rid} bị bỏ nhưng còn thuộc tính"))

    adj = defaultdict(set)
    for a, b in rels:
        if a in regions and b in regions:
            if a == b:
                issues.append(("lien_ket_tu_than", f"vùng {a}"))
                continue
            adj[a].add(b)
            adj[b].add(a)
        else:
            issues.append(("lien_ket_hong", f"{a} → {b}: một đầu không tồn tại hoặc đã bị loại"))
    # Khía cạnh neutral/undetermined được nối thẳng với bằng chứng, không cần ý kiến (mục 11.3, 13.6)
    for rid, g in regions.items():
        kinds = {regions[x]["kind"] for x in adj[rid]}
        snippet = f"'{text[g['start']:g['end']]}'"
        if g["kind"] == OPINION:
            if not kinds & {ASPECT, IMPLICIT}:
                issues.append(("opinion_thieu_khia_canh", snippet))
            if EVIDENCE not in kinds:
                issues.append(("opinion_thieu_evidence", snippet))
        elif g["kind"] == EVIDENCE and not kinds:
            issues.append(("evidence_khong_lien_ket", snippet))

    def one(name, allowed):
        v = tl.get(name)
        if not v:
            issues.append((f"thieu_{name}", "nhãn cấp bình luận"))
            return None
        if v[0] not in allowed:
            issues.append((f"sai_{name}", str(v)))
            return None
        return v[0]

    rec = {name: one(name, allowed) for name, allowed in COMMENT_FIELDS.items()}
    rec["dialect_terms"] = split_list(tl.get("dialect_terms"))
    rec["question_aspects"] = tuple(sorted(tl.get("question_aspects") or []))
    rec["context_used"] = tuple(sorted(tl.get("context_used") or []))
    rec["note"] = " ".join(tl.get("note") or []).strip()
    if rec["status"] == "NEEDS_ADJUDICATION" and not rec["note"]:
        issues.append(("phan_xu_thieu_ghi_chu", ""))
    if rec["comment_type"] == "QUESTION" and not rec["question_aspects"]:
        issues.append(("question_thieu_question_aspects", ""))

    rec["regions"] = regions
    rec["adj"] = adj
    rec["has_aspect"] = any(g["kind"] in (ASPECT, IMPLICIT) for g in regions.values())
    rec["seconds"] = ann.get("lead_time")
    return rec, issues


def schema_issues(task, ann, video_ids):
    """Chạy đúng chuỗi export → validate của dự án trên một lượt gán; trả về list (level, code, detail)."""
    try:
        rec, meta, _ = convert_task(task, ann)
    except ConvertError as e:
        return [("ERROR", "export_that_bai", str(e))]
    rep = Report()
    check_label_record(rec, rep)
    check_consistency(rec, meta, rep)
    check_meta(meta, rep, video_ids or {meta["video_id"]})
    low = unicodedata.normalize("NFC", rec["comment_text"]).lower()  # như vòng chính của validate_absa.py
    for t in meta.get("dialect_terms") or []:
        if isinstance(t, str) and not re.search(r"(?<!\w)" + re.escape(t.lower()) + r"(?!\w)", low):
            rep.error("comments_meta", meta["comment_id"], "10.11", f"Từ phương ngữ {t!r} không xuất hiện trong comment_text")
    return [(i["level"], f"validator_{i['rule']}" if i["level"] == "ERROR" else "validator_warn",
             f"[{i['rule']}] {i['message']}") for i in rep.items]


def load(paths, exclude=(), video_ids=None):
    """Trả về (R[người][cid] = bản ghi, thông tin bình luận, lỗi (người, cid, mức, mã, chi tiết))."""
    R, info, issues = defaultdict(dict), {}, []
    for path in paths:
        stem = os.path.splitext(os.path.basename(path))[0]
        with open(path, encoding="utf-8") as f:
            tasks = json.load(f)
        users = {annotator_id(a) for t in tasks for a in t.get("annotations", []) if not a.get("was_cancelled")}
        name = (lambda u: stem) if len(users) <= 1 else (lambda u: f"{stem}:{u}")
        seen_tasks = set()
        for t in tasks:
            d = t.get("data") or {}
            cid = d.get("comment_id")
            if not cid or "comment_text" not in d:
                issues.append((stem, cid or f"task {t.get('id')}", "ERROR", "task_thieu_du_lieu", "không có comment_id/comment_text"))
                continue
            if cid in exclude:
                continue
            if cid in seen_tasks:
                issues.append((stem, cid, "ERROR", "task_trung_comment_id", path))
            seen_tasks.add(cid)
            if cid in info and info[cid]["text"] != d["comment_text"]:
                issues.append((stem, cid, "ERROR", "van_ban_khac_giua_cac_tep", "comment_text khác tệp trước; dùng bản đầu"))
                continue
            info.setdefault(cid, {"text": d["comment_text"], "video_id": d.get("video_id", ""),
                                  "destination": d.get("destination", UNKNOWN_DEST)})
            anns = [a for a in t.get("annotations", []) if not a.get("was_cancelled")]
            if not anns:
                why = "chỉ có bản nháp" if t.get("drafts") else "chưa gán"
                for u in users or {stem}:
                    issues.append((name(u), cid, "ERROR", "chua_nop", why))
                continue
            by_user = defaultdict(list)
            for a in anns:
                by_user[annotator_id(a)].append(a)
            for u in users - set(by_user):
                issues.append((name(u), cid, "ERROR", "chua_nop", "người này chưa gán task này"))
            for u, lst in by_user.items():
                who = name(u)
                if len(lst) > 1:
                    issues.append((who, cid, "WARN", "nhieu_luot_mot_nguoi", f"{len(lst)} lượt; dùng lượt cập nhật sau cùng"))
                a = max(lst, key=lambda x: x.get("updated_at") or x.get("created_at") or "")
                if cid in R[who]:
                    issues.append((who, cid, "ERROR", "trung_nguoi_giua_cac_tep", "dùng lượt gặp trước"))
                    continue
                rec, errs = parse_annotation(t, a)
                R[who][cid] = rec
                issues += [(who, cid, "WARN" if code in WARN_CODES else "ERROR", code, det) for code, det in errs]
                issues += [(who, cid, lv, code, det) for lv, code, det in schema_issues(t, a, video_ids)]
    return dict(R), info, issues


def load_destinations(info, videos_path):
    if not videos_path:
        return
    with open(videos_path, encoding="utf-8") as f:
        vd = {v["video_id"]: v.get("destination", UNKNOWN_DEST) for v in map(json.loads, filter(str.strip, f))}
    for c in info.values():
        if c["destination"] == UNKNOWN_DEST:
            c["destination"] = vd.get(c["video_id"], UNKNOWN_DEST)


# ============================================================ chỉ số
def cohen(pairs):
    """Cohen κ; None nếu không có cặp hoặc κ không xác định (mọi phiếu cùng một nhãn)."""
    pairs = [(a, b) for a, b in pairs if a is not None and b is not None]
    n = len(pairs)
    if not n:
        return None
    po = sum(a == b for a, b in pairs) / n
    ca, cb = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    pe = sum(ca[k] * cb[k] for k in ca) / (n * n)
    return None if pe == 1 else (po - pe) / (1 - pe)


def fleiss(items):
    """Fleiss κ cho danh sách item, mỗi item là list nhãn của đủ n người (n >= 2, như nhau mọi item)."""
    items = [it for it in items if None not in it]
    if not items:
        return None
    n = len(items[0])
    if n < 2 or any(len(it) != n for it in items):
        raise ValueError("Fleiss κ cần cùng số người (>= 2) trên mọi item")
    N, tot = len(items), Counter()
    p_bar = 0.0
    for it in items:
        c = Counter(it)
        tot.update(c)
        p_bar += (sum(v * v for v in c.values()) - n) / (n * (n - 1))
    p_bar /= N
    pe = sum((v / (N * n)) ** 2 for v in tot.values())
    return None if pe == 1 else (p_bar - pe) / (1 - pe)


def overlap(a, b):
    return max(0, min(a[1], b[1]) - max(a[0], b[0]))


def max_matching(A, B, ok):
    """Ghép một-một cực đại giữa A và B theo điều kiện ok(a, b) (Kuhn). Trả về số cặp."""
    nbr = [[j for j, b in enumerate(B) if ok(a, b)] for a in A]
    match_b = [-1] * len(B)

    def aug(i, seen):
        for j in nbr[i]:
            if j not in seen:
                seen.add(j)
                if match_b[j] < 0 or aug(match_b[j], seen):
                    match_b[j] = i
                    return True
        return False

    return sum(aug(i, set()) for i in range(len(A)))


def align(A, B, ok=lambda a, b: True):
    """Ghép tham lam theo độ chồng lấn lớn nhất (để so thuộc tính đúng cặp). A, B: list vùng (dict start/end)."""
    cand = sorted(((overlap((a["start"], a["end"]), (b["start"], b["end"])), i, j)
                   for i, a in enumerate(A) for j, b in enumerate(B)), reverse=True)
    ua, ub, out = set(), set(), []
    for ov, i, j in cand:
        if ov > 0 and i not in ua and j not in ub and ok(A[i], B[j]):
            ua.add(i)
            ub.add(j)
            out.append((A[i], B[j]))
    return out


def prf(tp, na, nb):
    """A là tham chiếu, B là dự đoán. F1 = 2tp/(na+nb) đối xứng giữa hai chiều."""
    p = tp / nb if nb else None
    r = tp / na if na else None
    f = 2 * tp / (na + nb) if na + nb else None
    return p, r, f


def spans(rec, kinds):
    return [g for g in rec["regions"].values() if g["kind"] in kinds]


def sp(g):
    return (g["start"], g["end"])


def tuples(rec):
    """Bộ đầy đủ: (loại khía cạnh, span khía cạnh, category, target, sentiment, span ý kiến)."""
    out = []
    reg = rec["regions"]
    for rid, g in reg.items():
        if g["kind"] not in (ASPECT, IMPLICIT):
            continue
        a_span = sp(g) if g["kind"] == ASPECT else None
        base = (g["kind"], a_span, g["aspect_category"], g["target"], g["aspect_sentiment"])
        ops = [sp(reg[o]) for o in rec["adj"][rid] if reg[o]["kind"] == OPINION]
        out += [base + (o,) for o in ops] or [base + (None,)]
    return out


def links(rec):
    """Liên kết: (span khía cạnh, loại khía cạnh, span ý kiến, span bằng chứng, cảm xúc liên kết)."""
    out = []
    reg, adj = rec["regions"], rec["adj"]
    for o, g in reg.items():
        if g["kind"] != OPINION:
            continue
        asp = [a for a in adj[o] if reg[a]["kind"] in (ASPECT, IMPLICIT)]
        evi = [e for e in adj[o] if reg[e]["kind"] == EVIDENCE]
        out += [(sp(reg[a]), reg[a]["kind"], sp(g), sp(reg[e]), g.get("link_sentiment")) for a in asp for e in evi]
    return out


def ov_or_none(a, b):
    return a == b if a is None or b is None else overlap(a, b) > 0


def tuple_ok_overlap(x, y):
    return x[0] == y[0] and x[2:5] == y[2:5] and ov_or_none(x[1], y[1]) and ov_or_none(x[5], y[5])


def link_ok_overlap(x, y):
    return x[1] == y[1] and x[4] == y[4] and all(overlap(x[k], y[k]) > 0 for k in (0, 2, 3))


def exact_tp(A, B):
    return sum((Counter(A) & Counter(B)).values())


SPAN_SETS = {"ASPECT (tường minh)": (ASPECT,), "IMPLICIT_ASPECT": (IMPLICIT,),
             "Khía cạnh (cả hai loại)": (ASPECT, IMPLICIT), "OPINION": (OPINION,), "EVIDENCE": (EVIDENCE,)}


def pair_counts(ra, rb, cids):
    """Đếm tp/na/nb cho mọi chỉ số span/bộ/liên kết và gom các cặp nhãn đã căn chỉnh, trên tập cids."""
    c = defaultdict(lambda: [0, 0, 0])  # tên chỉ số → [tp, na, nb]
    lab = defaultdict(list)  # tên trường → list (nhãn A, nhãn B)
    for cid in cids:
        a, b = ra[cid], rb[cid]
        for name, kinds in SPAN_SETS.items():
            A, B = spans(a, kinds), spans(b, kinds)
            for mode, tp in (("exact", exact_tp([sp(x) for x in A], [sp(x) for x in B])),
                             ("overlap", max_matching(A, B, lambda x, y: overlap(sp(x), sp(y)) > 0))):
                k = c[(name, mode)]
                k[0] += tp
                k[1] += len(A)
                k[2] += len(B)
        for name, fn, ok in (("Bộ đầy đủ", tuples, tuple_ok_overlap), ("Liên kết", links, link_ok_overlap)):
            A, B = fn(a), fn(b)
            for mode, tp in (("exact", exact_tp(A, B)), ("overlap", max_matching(A, B, ok))):
                k = c[(name, mode)]
                k[0] += tp
                k[1] += len(A)
                k[2] += len(B)
        aa, bb = spans(a, (ASPECT, IMPLICIT)), spans(b, (ASPECT, IMPLICIT))
        for x, y in align(aa, bb):
            lab["aspect_category"].append((x["aspect_category"], y["aspect_category"]))
            lab["category_group"].append((CATEGORY_GROUP.get(x["aspect_category"]), CATEGORY_GROUP.get(y["aspect_category"])))
            lab["aspect_kind"].append((x["kind"], y["kind"]))
        for x, y in align(aa, bb, lambda x, y: x["aspect_category"] is not None
                          and x["aspect_category"] == y["aspect_category"]):
            lab["target"].append((x["target"], y["target"]))
            lab["aspect_sentiment"].append((x["aspect_sentiment"], y["aspect_sentiment"]))
        for x, y in align(spans(a, (OPINION,)), spans(b, (OPINION,))):
            lab["link_sentiment"].append((x["link_sentiment"], y["link_sentiment"]))
        for f in COMMENT_LEVEL:
            lab[f].append((cval(a, f), cval(b, f)))
    return c, lab


COMMENT_LEVEL = ["has_aspect", "comment_type", "sarcasm", "dialect_markers", "context_used", "question_aspects",
                 "status"]


def cval(rec, f):
    v = rec[f]
    return "+".join(v) or "-" if isinstance(v, tuple) else v


ALIGNED_FIELDS = ["aspect_category", "category_group", "target", "aspect_sentiment", "link_sentiment", "aspect_kind"]


def mean(xs):
    xs = [x for x in xs if x is not None]
    return sum(xs) / len(xs) if xs else None


def analyse(R, info, cids_filter=None):
    """Mọi chỉ số trên tập bình luận (lọc theo cids_filter nếu có)."""
    raters = sorted(R)
    out = {"raters": raters, "pairs": {}, "fields": {}, "spans": {}}
    pooled = defaultdict(list)
    for x, y in combinations(raters, 2):
        common = sorted(set(R[x]) & set(R[y]) & (cids_filter if cids_filter is not None else set(info)))
        c, lab = pair_counts(R[x], R[y], common)
        pr = {"n_comments": len(common), "kappa": {}, "agree": {}, "n_aligned": {}, "spans": {}}
        for f, pairs in lab.items():
            pooled[f] += pairs
            valid = [(a, b) for a, b in pairs if a is not None and b is not None]
            pr["kappa"][f] = cohen(valid)
            pr["agree"][f] = sum(a == b for a, b in valid) / len(valid) if valid else None
            pr["n_aligned"][f] = len(valid)
        for k, (tp, na, nb) in c.items():
            pr["spans"]["|".join(k)] = dict(zip(("P", "R", "F1"), prf(tp, na, nb)), tp=tp, na=na, nb=nb)
        out["pairs"][f"{x}~{y}"] = pr

    pairs = list(out["pairs"].values())
    for f in COMMENT_LEVEL + ALIGNED_FIELDS:
        ks = [p["kappa"].get(f) for p in pairs]
        valid_ks = [k for k in ks if k is not None]
        out["fields"][f] = {
            "cohen_mean": mean(ks), "cohen_min": min(valid_ks) if valid_ks else None,
            "cohen_max": max(valid_ks) if valid_ks else None,
            "agree_mean": mean(p["agree"].get(f) for p in pairs),
            "n_aligned": sum(p["n_aligned"].get(f, 0) for p in pairs),
            "pooled_kappa": cohen(pooled[f]),  # gộp mọi cặp, kỳ vọng ngẫu nhiên chung (≈ Fleiss cho dữ liệu cặp)
        }
    # Fleiss κ cấp bình luận: chỉ trên bình luận có đủ mọi người
    pool = cids_filter if cids_filter is not None else set(info)
    full = sorted(c for c in pool if all(c in R[r] for r in raters))
    out["n_full"] = len(full)
    for f in COMMENT_LEVEL:
        items = [[cval(R[r][c], f) for r in raters] for c in full]
        complete = [it for it in items if None not in it]
        out["fields"][f]["fleiss"] = fleiss(complete) if len(raters) >= 2 else None
        out["fields"][f]["unanimous"] = (sum(len(set(it)) == 1 for it in complete), len(complete))
    for key in {k for p in pairs for k in p["spans"]}:
        tp = sum(p["spans"].get(key, {}).get("tp", 0) for p in pairs)
        na = sum(p["spans"].get(key, {}).get("na", 0) for p in pairs)
        nb = sum(p["spans"].get(key, {}).get("nb", 0) for p in pairs)
        out["spans"][key] = {"F1_mean_pairs": mean(p["spans"].get(key, {}).get("F1") for p in pairs),
                             "F1_micro_pooled": prf(tp, na, nb)[2]}
    out["confusions"] = {f: Counter(tuple(sorted((a, b))) for a, b in pooled[f]
                                    if a is not None and b is not None and a != b).most_common(15)
                         for f in ("aspect_category", "target", "aspect_sentiment", "link_sentiment", "comment_type",
                                   "aspect_kind")}
    return out


def per_rater(R, info, overall, issues):
    rows = []
    for r in overall["raters"]:
        mine = [p for k, p in overall["pairs"].items() if r in k.split("~")]
        recs = R[r].values()
        secs = [x["seconds"] for x in recs if isinstance(x.get("seconds"), (int, float))]
        rows.append({
            "rater": r, "n": len(R[r]),
            "has_aspect_rate": sum(x["has_aspect"] for x in recs) / len(R[r]) if R[r] else None,
            "n_aspects": sum(len(spans(x, (ASPECT, IMPLICIT))) for x in recs),
            "needs_adj": sum(x["status"] == "NEEDS_ADJUDICATION" for x in recs),
            "kappa_has_aspect": mean(p["kappa"]["has_aspect"] for p in mine),
            "kappa_comment_type": mean(p["kappa"]["comment_type"] for p in mine),
            "F1_aspect_overlap": mean(p["spans"].get("Khía cạnh (cả hai loại)|overlap", {}).get("F1") for p in mine),
            "F1_tuple_exact": mean(p["spans"].get("Bộ đầy đủ|exact", {}).get("F1") for p in mine),
            "kappa_category": mean(p["kappa"].get("aspect_category") for p in mine),
            "kappa_sentiment": mean(p["kappa"].get("aspect_sentiment") for p in mine),
            "agree_with_majority": majority_agreement(R, r, overall["raters"]),
            "issues": sum(1 for who, _, lv, *_ in issues if who == r and lv == "ERROR"),
            "median_seconds": statistics.median(secs) if secs else None,
            "total_hours": sum(secs) / 3600 if secs else None,
        })
    return rows


def majority_agreement(R, r, raters):
    """Tỷ lệ bình luận mà has_aspect của r trùng đa số những người còn lại (bỏ qua câu hòa)."""
    hit = tot = 0
    for cid, rec in R[r].items():
        votes = [R[o][cid]["has_aspect"] for o in raters if o != r and cid in R[o]]
        yes = sum(votes)
        if not votes or yes * 2 == len(votes):
            continue
        tot += 1
        hit += rec["has_aspect"] == (yes * 2 > len(votes))
    return hit / tot if tot else None


def disagreement_rows(R, info):
    raters = sorted(R)
    rows = []
    for cid, c in sorted(info.items()):
        recs = {r: R[r][cid] for r in raters if cid in R[r]}
        if not recs:
            continue
        ha = [x["has_aspect"] for x in recs.values()]
        yes, n = sum(ha), len(ha)
        cats = {r: sorted({g["aspect_category"] or "?" for g in spans(x, (ASPECT, IMPLICIT))}) for r, x in recs.items()}
        all_cats = Counter(k for v in cats.values() for k in v)
        ct = Counter(x["comment_type"] for x in recs.values())
        flagged = sum(x["status"] == "NEEDS_ADJUDICATION" for x in recs.values())
        balance = 1 - abs(2 * yes - n) / n  # 1 = chia đôi, 0 = nhất trí
        cat_split = sum(1 for k, v in all_cats.items() if 0 < v < yes) / max(1, len(all_cats))
        ct_split = 1 - ct.most_common(1)[0][1] / n
        score = round(2 * balance + cat_split + ct_split + flagged / n, 3)
        rows.append({
            "comment_id": cid, "destination": c["destination"], "video_id": c["video_id"], "score": score,
            "has_aspect_votes": f"{yes}/{n}", "flagged": flagged,
            "comment_type": " ".join(f"{k}:{v}" for k, v in ct.most_common()),
            "categories": " ".join(f"{k}:{v}" for k, v in all_cats.most_common()),
            **{f"{r}": "|".join(cats[r]) if recs[r]["has_aspect"] else "-" for r in recs},
            "notes": " || ".join(f"{r}: {x['note']}" for r, x in recs.items() if x["note"]),
            "text": c["text"],
        })
    rows.sort(key=lambda x: -x["score"])
    for i, row in enumerate(rows):
        row["rank"] = i + 1
    return rows


# ============================================================ báo cáo
def fmt(x, pct=False):
    if x is None:
        return "n/a"
    return f"{100 * x:.1f}%" if pct else f"{x:.3f}"


def verdict(k):
    """Mục 14.4 (nghiệm thu gán thử, đồng thuận giữa người gán): mục tiêu tham khảo khoảng 0,80; dưới 0,60 bắt buộc
    sửa hướng dẫn và gán thử lại. Ngưỡng 0,70 của mục 13.5 là sát hạch từng người so với đáp án, không áp ở đây."""
    if k is None:
        return "n/a"
    if k >= 0.80:
        return "đạt mục tiêu 0,80"
    return "trên mức tối thiểu 0,60" if k >= 0.60 else "**< 0,60: sửa hướng dẫn, gán thử lại**"


FIELD_VN = {"has_aspect": "Có khía cạnh", "comment_type": "comment_type", "sarcasm": "sarcasm",
            "dialect_markers": "dialect_markers", "context_used": "context_used",
            "question_aspects": "question_aspects", "status": "status (cần phân xử)",
            "aspect_category": "aspect_category", "category_group": "category (nhóm cấp cao)",
            "target": "target", "aspect_sentiment": "sentiment (khía cạnh)",
            "link_sentiment": "link_sentiment (ý kiến)", "aspect_kind": "Tường minh / ẩn"}


def qualification(overall, key="KEY"):
    """Sát hạch 13.5: từng người so với đáp án KEY; đạt khi κ target, category, polarity và F1 span ≥ 0,70."""
    rows = []
    for r in overall["raters"]:
        if r == key:
            continue
        p = overall["pairs"].get("~".join(sorted((r, key))))
        if not p:
            continue
        k = [p["kappa"].get(f) for f in ("target", "aspect_category", "aspect_sentiment")]
        f = [p["spans"]["Khía cạnh (cả hai loại)|" + m]["F1"] for m in ("exact", "overlap")]
        ok = lambda fs: all(x is not None and x >= 0.70 for x in k + fs)  # noqa: E731
        rows.append([r, p["n_comments"], *k, *f, ok([f[0]]), ok([f[1]])])
    return rows


def report(overall, by_dest, raters_tab, issues, n_comments, excluded, out):
    L = [f"# Độ đồng thuận giữa người gán nhãn",
         "",
         f"{len(overall['raters'])} người ({', '.join(overall['raters'])}), {n_comments} bình luận, "
         f"{overall['n_full']} bình luận có đủ mọi người."
         + (f" Đã loại: {', '.join(sorted(excluded))}." if excluded else ""),
         "Thống kê trước phân xử. Cách tính: xem đầu `scripts/iaa.py`. κ `n/a` = mọi phiếu cùng một nhãn.",
         ""]
    q = qualification(overall)
    if q:
        L += ["## Sát hạch so với đáp án (mục 13.5)", "",
              "Đạt khi κ target, category, polarity ≥ 0,70 và F1 span khía cạnh ≥ 0,70 tính theo **khớp chồng lấn** "
              "(chốt 16/12). Cột khớp chính xác để tham khảo.", "",
              "| Người | Câu | κ target | κ category | κ polarity | F1 span chính xác | F1 span chồng lấn "
              "| Đạt (chính xác) | Đạt (chồng lấn) |", "|---|---:|---:|---:|---:|---:|---:|---|---|"]
        L += [f"| {r} | {n} | {fmt(a)} | {fmt(b)} | {fmt(c)} | {fmt(d)} | {fmt(e)} | {'đạt' if x else '**chưa**'} "
              f"| {'đạt' if y else '**chưa**'} |" for r, n, a, b, c, d, e, x, y in q]
        L.append("")
    L += ["## Nghiệm thu gán thử (mục 14.4)", "",
         "Đồng thuận giữa người gán. Sát hạch từng người (mục 13.5: κ và F1 span ≥ 0,70 **so với đáp án**) "
         "cần tập đáp án đã phân xử, chạy riêng.", "",
         "| Chỉ số | Giá trị | Kết luận |", "|---|---:|---|"]
    F, S = overall["fields"], overall["spans"]
    for f in ("target", "aspect_category", "aspect_sentiment"):
        L.append(f"| κ {FIELD_VN[f]} (Cohen TB theo cặp) | {fmt(F[f]['cohen_mean'])} | {verdict(F[f]['cohen_mean'])} |")
    for key, label in (("Khía cạnh (cả hai loại)|exact", "F1 span khía cạnh, khớp chính xác"),
                       ("Khía cạnh (cả hai loại)|overlap", "F1 span khía cạnh, chồng lấn"),
                       ("OPINION|overlap", "F1 span ý kiến, chồng lấn"),
                       ("Bộ đầy đủ|exact", "F1 bộ đầy đủ, khớp chính xác")):
        v = S.get(key, {}).get("F1_mean_pairs")
        L.append(f"| {label} | {fmt(v)} | {'báo cáo, mục 14.2' if 'span' in label else 'tham chiếu: ACOS 0,759; MEMD-ABSA 0,685'} |")

    L += ["", "## Trường cấp bình luận", "",
          "| Trường | Fleiss κ | Cohen κ TB (min–max) | κ gộp cặp | Nhất trí cặp | Nhất trí tuyệt đối |",
          "|---|---:|---:|---:|---:|---:|"]
    for f in COMMENT_LEVEL:
        d = F[f]
        u, n = d["unanimous"]
        L.append(f"| {FIELD_VN[f]} | {fmt(d['fleiss'])} | {fmt(d['cohen_mean'])} ({fmt(d['cohen_min'])}–{fmt(d['cohen_max'])}) "
                 f"| {fmt(d['pooled_kappa'])} | {fmt(d['agree_mean'], True)} | {u}/{n} |")

    L += ["", "## Thuộc tính trên khía cạnh / ý kiến đã căn chỉnh", "",
          "category, nhóm, tường minh/ẩn: ghép theo span chồng lấn. target, sentiment: thêm điều kiện cùng category "
          "(mục 14.2). link_sentiment: ghép OPINION chồng lấn. Cặp có giá trị thiếu bị bỏ.", "",
          "| Trường | Cohen κ TB (min–max) | κ gộp cặp | Nhất trí | Số cặp đã căn chỉnh |", "|---|---:|---:|---:|---:|"]
    for f in ALIGNED_FIELDS:
        d = F[f]
        L.append(f"| {FIELD_VN[f]} | {fmt(d['cohen_mean'])} ({fmt(d['cohen_min'])}–{fmt(d['cohen_max'])}) "
                 f"| {fmt(d['pooled_kappa'])} | {fmt(d['agree_mean'], True)} | {d['n_aligned']} |")

    L += ["", "## Span, bộ đầy đủ và liên kết (F1 theo cặp)", "",
          "| Thành phần | F1 chính xác (TB cặp) | F1 chồng lấn (TB cặp) | F1 chính xác (gộp) | F1 chồng lấn (gộp) |",
          "|---|---:|---:|---:|---:|"]
    for name in list(SPAN_SETS) + ["Bộ đầy đủ", "Liên kết"]:
        e, o = S.get(f"{name}|exact", {}), S.get(f"{name}|overlap", {})
        L.append(f"| {name} | {fmt(e.get('F1_mean_pairs'))} | {fmt(o.get('F1_mean_pairs'))} "
                 f"| {fmt(e.get('F1_micro_pooled'))} | {fmt(o.get('F1_micro_pooled'))} |")

    L += ["", "## Theo điểm đến", "",
          "| Điểm đến | Câu | Fleiss κ có khía cạnh | Fleiss κ comment_type | κ category | κ target | κ sentiment "
          "| F1 khía cạnh chồng lấn | F1 bộ chính xác |", "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for dest, (n, a) in sorted(by_dest.items()):
        L.append(f"| {dest} | {n} | {fmt(a['fields']['has_aspect']['fleiss'])} | {fmt(a['fields']['comment_type']['fleiss'])} "
                 f"| {fmt(a['fields']['aspect_category']['cohen_mean'])} | {fmt(a['fields']['target']['cohen_mean'])} "
                 f"| {fmt(a['fields']['aspect_sentiment']['cohen_mean'])} "
                 f"| {fmt(a['spans'].get('Khía cạnh (cả hai loại)|overlap', {}).get('F1_mean_pairs'))} "
                 f"| {fmt(a['spans'].get('Bộ đầy đủ|exact', {}).get('F1_mean_pairs'))} |")

    L += ["", "## Theo người gán", "",
          "Mỗi cột κ/F1 là trung bình của người đó với từng người còn lại. Người lệch hẳn nhóm cần đào tạo lại "
          "trước khi gán tập test.", "",
          "| Người | Câu | Tỷ lệ có khía cạnh | Số khía cạnh | Xin phân xử | Trùng đa số (có khía cạnh) | κ có khía cạnh "
          "| κ comment_type | κ category | κ sentiment | F1 khía cạnh chồng lấn | F1 bộ chính xác | Lỗi cấu trúc "
          "| Trung vị giây/câu | Tổng giờ |",
          "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for r in raters_tab:
        L.append(f"| {r['rater']} | {r['n']} | {fmt(r['has_aspect_rate'], True)} | {r['n_aspects']} | {r['needs_adj']} "
                 f"| {fmt(r['agree_with_majority'], True)} | {fmt(r['kappa_has_aspect'])} | {fmt(r['kappa_comment_type'])} "
                 f"| {fmt(r['kappa_category'])} | {fmt(r['kappa_sentiment'])} | {fmt(r['F1_aspect_overlap'])} "
                 f"| {fmt(r['F1_tuple_exact'])} | {r['issues']} "
                 f"| {'n/a' if r['median_seconds'] is None else round(r['median_seconds'], 1)} "
                 f"| {'n/a' if r['total_hours'] is None else round(r['total_hours'], 2)} |")

    L += ["", "## Nhầm lẫn thường gặp (mục 14.3)", "", "Đếm theo cặp người (6 người = 15 cặp, nên một câu có thể được đếm nhiều lần), sau căn chỉnh.", ""]
    for f, top in overall["confusions"].items():
        if top:
            L.append(f"- **{FIELD_VN[f]}**: " + "; ".join(f"{a} ↔ {b} ({n})" for (a, b), n in top[:8]))

    L += ["", "## Lỗi cấu trúc", "", "Chi tiết trong `issues.csv`. Sửa trong Label Studio rồi xuất lại; "
          "`absa_labelstudio.py export` sẽ từ chối các lượt còn lỗi thiếu thuộc tính hoặc liên kết.", "",
          "`export_that_bai` là lỗi đầu tiên mà export gặp (lượt đó chưa chạy được validator); các mã khác "
          "liệt kê đủ từng vùng. `validator_<mục>` là lỗi của validate_absa.py theo mục trong hướng dẫn.", "",
          "| Mức | Mã lỗi | Số lần | Số lượt gán | Theo người |", "|---|---|---:|---:|---|"]
    by_code = defaultdict(list)
    for who, cid, lv, code, _ in issues:
        by_code[(lv, code)].append((who, cid))
    for (lv, code), lst in sorted(by_code.items(), key=lambda x: (x[0][0] != "ERROR", -len(x[1]))):
        per = Counter(w for w, _ in lst)
        L.append(f"| {lv} | {code} | {len(lst)} | {len(set(lst))} | {', '.join(f'{w} {n}' for w, n in sorted(per.items()))} |")
    if not by_code:
        L.append("| | Không có lỗi | 0 | 0 | |")
    L += ["", "Ưu tiên phân xử: `disagreements.csv` xếp theo điểm bất đồng (chia đôi có/không khía cạnh, lệch category, "
          "lệch comment_type, số người xin phân xử)."]
    with open(os.path.join(out, "report.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Độ đồng thuận giữa người gán nhãn (mục 14.2) từ JSON Label Studio")
    ap.add_argument("exports", nargs="+", help="Tệp Export → JSON, mỗi tệp một người hoặc một dự án nhiều người")
    ap.add_argument("--videos", help="meta/videos.jsonl để lấy điểm đến theo video_id")
    ap.add_argument("--exclude", default="", help="comment_id bỏ qua, cách nhau bằng dấu phẩy (ví dụ câu mẫu đã có đáp án)")
    ap.add_argument("--only", help="tệp danh sách comment_id (mỗi dòng một mã): chỉ tính trên các câu này, ví dụ sát hạch")
    ap.add_argument("--out", required=True, help="Thư mục ghi report.md, iaa.json, disagreements.csv, issues.csv")
    args = ap.parse_args(argv)

    excluded = {c.strip() for c in args.exclude.split(",") if c.strip()}
    video_ids = None
    if args.videos:
        with open(args.videos, encoding="utf-8") as f:
            video_ids = {json.loads(l)["video_id"] for l in f if l.strip()}
    R, info, issues = load(args.exports, excluded, video_ids)
    if args.only:
        keep = {l.strip() for l in open(args.only, encoding="utf-8") if l.strip()}
        info = {k: v for k, v in info.items() if k in keep}
        R = {r: {k: v for k, v in recs.items() if k in keep} for r, recs in R.items()}
        issues = [x for x in issues if x[1] in keep]
        if keep - set(info):
            print(f"! {len(keep - set(info))} mã trong {args.only} không có trong export")
    if len(R) < 2:
        sys.exit(f"Cần ít nhất 2 người gán nhãn, đang có {len(R)}: {sorted(R)}")
    load_destinations(info, args.videos)
    os.makedirs(args.out, exist_ok=True)

    overall = analyse(R, info)
    by_dest = {}
    for dest in sorted({c["destination"] for c in info.values()}):
        cids = {k for k, c in info.items() if c["destination"] == dest}
        by_dest[dest] = (len(cids), analyse(R, info, cids))
    raters_tab = per_rater(R, info, overall, issues)
    text = report(overall, by_dest, raters_tab, issues, len(info), excluded, args.out)

    with open(os.path.join(args.out, "iaa.json"), "w", encoding="utf-8") as f:
        json.dump({"overall": overall, "by_destination": {k: v[1] for k, v in by_dest.items()},
                   "raters": raters_tab, "excluded": sorted(excluded)},
                  f, ensure_ascii=False, indent=1, default=str)
    rows = disagreement_rows(R, info)
    cols = ["rank", "score", "comment_id", "destination", "video_id", "has_aspect_votes", "flagged", "comment_type",
            "categories"] + sorted(R) + ["notes", "text"]
    with open(os.path.join(args.out, "disagreements.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    with open(os.path.join(args.out, "issues.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["annotator", "comment_id", "level", "issue", "detail"])
        w.writerows(sorted(issues))
    print(text)
    print(f"\nĐã ghi {args.out}/report.md, iaa.json, disagreements.csv ({len(rows)} dòng), issues.csv ({len(issues)} dòng).")


if __name__ == "__main__":
    main()
