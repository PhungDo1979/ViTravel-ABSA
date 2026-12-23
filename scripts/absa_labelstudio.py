#!/usr/bin/env python3
"""
absa_labelstudio.py — Cầu nối giữa Label Studio và schema của Annotation Guidelines v1.4.

Ba lệnh con:
  config   Tạo tệp cấu hình giao diện gán nhãn (label_config.xml) cho Label Studio.
  tasks    Tạo tệp task (tasks.json) để import vào Label Studio từ dữ liệu đã thu thập.
  export   Chuyển tệp JSON xuất từ Label Studio thành absa_labels.jsonl, comments_meta.jsonl
           và annotation_admin.csv đúng schema (Phần III của hướng dẫn).

Ví dụ:
  python absa_labelstudio.py config --out label_config.xml
  python absa_labelstudio.py tasks --comments raw_comments.jsonl --videos videos.jsonl --out tasks.json
  python absa_labelstudio.py export --ls-export export.json --out-dir pilot/
  python validate_absa.py --labels pilot/absa_labels.jsonl --meta pilot/comments_meta.jsonl --videos videos.jsonl

Chỉ dùng thư viện chuẩn của Python (>= 3.8). Cần đặt cùng thư mục với validate_absa.py
(dùng chung danh mục nhãn để hai script luôn khớp nhau).
"""
import argparse
import csv
import json
import os
import re
import sys
import unicodedata
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    from validate_absa import (CATEGORIES, CATEGORY_RENAMED, TARGETS, COMMENT_TYPES, SARCASM, DIALECT_LABELS,
                               TOP_FIELDS, META_FIELDS)
except ImportError:
    sys.exit("Không tìm thấy validate_absa.py. Hãy đặt absa_labelstudio.py cùng thư mục với validate_absa.py.")

GUIDELINE_VERSION = "1.4"
CATEGORY_ORDER = ["OVERALL", "SCENERY", "WEATHER", "ENVIRONMENT", "ATTRACTION", "TRANSPORT", "LOCATION",
                  "ACCOMMODATION", "CLEANLINESS", "FACILITIES", "FOOD", "SERVICE_QUALITY", "PRICE", "ACTIVITY",
                  "SAFETY", "CROWDING", "LOCAL_CULTURE", "VIDEO_QUALITY"]
assert set(CATEGORY_ORDER) == CATEGORIES

# Tên các thẻ trong cấu hình (from_name trong dữ liệu xuất)
SPAN_TAG = "label"
ASPECT, IMPLICIT, OPINION, EVIDENCE = "ASPECT", "IMPLICIT_ASPECT", "OPINION", "EVIDENCE"


def choice_values(name, val):
    """Giá trị đã chọn; mã khía cạnh của v1.3 được đổi sang tên v1.4 (target giữ nguyên)."""
    v = val.get("choices")
    if v and name in ("aspect_category", "question_aspects"):
        v = [CATEGORY_RENAMED.get(x, x) for x in v]
    return v


# ============================================================ config
def make_config():
    def choices(name, values, per_region=False, multiple=False, required=False):
        attrs = f'name="{name}" toName="text"'
        if per_region:
            attrs += ' perRegion="true"'
        attrs += ' choice="multiple"' if multiple else ' choice="single-radio"'
        if required:
            attrs += ' required="true"'
        opts = "\n".join(f'      <Choice value="{v}"/>' for v in values)
        return f'    <Choices {attrs} showInline="true">\n{opts}\n    </Choices>'

    return f"""<View>
  <!-- Ngữ cảnh: chỉ đọc (nguyên tắc 9) -->
  <Header value="Tiêu đề video: $video_title"/>
  <Text name="desc" value="$video_description"/>
  <Header value="Bình luận ($comment_id)"/>
  <!-- granularity="symbol": chọn span theo từng ký tự -->
  <Text name="text" value="$comment_text" granularity="symbol"/>

  <!-- Span: khía cạnh tường minh, khía cạnh ẩn (đặt lên chính opinion span), ý kiến, bằng chứng -->
  <Labels name="{SPAN_TAG}" toName="text">
    <Label value="{ASPECT}" background="#1f77b4"/>
    <Label value="{IMPLICIT}" background="#17becf"/>
    <Label value="{OPINION}" background="#d62728"/>
    <Label value="{EVIDENCE}" background="#bcbd22"/>
  </Labels>

  <!-- Thuộc tính của khía cạnh (hiện khi chọn một vùng ASPECT hoặc IMPLICIT_ASPECT) -->
  <View visibleWhen="region-selected" whenTagName="{SPAN_TAG}" whenLabelValue="{ASPECT},{IMPLICIT}">
    <Header value="aspect_category"/>
{choices("aspect_category", CATEGORY_ORDER, per_region=True)}
    <Header value="target"/>
{choices("target", ["DESTINATION", "SERVICE", "VIDEO"], per_region=True)}
    <Header value="sentiment (cấp khía cạnh)"/>
{choices("aspect_sentiment", ["positive", "negative", "neutral", "mixed", "undetermined"], per_region=True)}
  </View>

  <!-- Cảm xúc của ý kiến, dùng cho links.sentiment (hiện khi chọn vùng OPINION) -->
  <View visibleWhen="region-selected" whenTagName="{SPAN_TAG}" whenLabelValue="{OPINION}">
    <Header value="links.sentiment (cấp ý kiến)"/>
{choices("link_sentiment", ["positive", "negative", "undetermined"], per_region=True)}
  </View>

  <!-- Nhãn cấp bình luận (comments_meta.jsonl) -->
  <Header value="comment_type"/>
{choices("comment_type", ["OPINION", "VIDEO_OPINION", "QUESTION", "INFORMATION", "OTHER"], required=True)}
  <Header value="sarcasm"/>
{choices("sarcasm", ["NO", "YES"], required=True)}
  <Header value="dialect_markers"/>
{choices("dialect_markers", ["NONE", "NORTH", "CENTRAL", "SOUTH", "MIXED"], required=True)}
  <Header value="dialect_terms (viết thường, cách nhau bằng dấu phẩy)"/>
  <TextArea name="dialect_terms" toName="text" rows="1" maxSubmissions="1"/>
  <Header value="question_aspects (chỉ khi comment_type = QUESTION)"/>
{choices("question_aspects", CATEGORY_ORDER, multiple=True)}
  <Header value="context_used (chỉ khi ngữ cảnh làm thay đổi nhãn)"/>
{choices("context_used", ["TITLE", "DESCRIPTION", "TRANSCRIPT"], multiple=True)}
  <Header value="transcript_segment_ids (cách nhau bằng dấu phẩy)"/>
  <TextArea name="transcript_segment_ids" toName="text" rows="1" maxSubmissions="1"/>
  <Header value="Ghi chú / cần phân xử"/>
{choices("status", ["DONE", "NEEDS_ADJUDICATION"], required=True)}
  <TextArea name="note" toName="text" rows="2" maxSubmissions="1"/>
</View>
"""


# ============================================================ tasks
def read_jsonl(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def make_tasks(comments_path, videos_path, out_path):
    videos = {v["video_id"]: v for v in read_jsonl(videos_path)}
    tasks, n_norm = [], 0
    for c in read_jsonl(comments_path):
        v = videos.get(c["video_id"])
        if v is None:
            sys.exit(f"Bình luận {c['comment_id']}: video_id {c['video_id']} không có trong {videos_path}")
        text = c["comment_text"]
        nfc = unicodedata.normalize("NFC", text)
        n_norm += nfc != text
        tasks.append({"data": {
            "comment_id": c["comment_id"], "video_id": c["video_id"],
            "parent_comment_id": c.get("parent_comment_id", ""), "language": c.get("language", "vi"),
            "comment_text": nfc,
            "video_title": unicodedata.normalize("NFC", c.get("video_title", v.get("video_title", ""))),
            "video_description": unicodedata.normalize("NFC", c.get("video_description", v.get("video_description", ""))),
            "annotation_round": c.get("annotation_round", 0),
            "selection_strategy": c.get("selection_strategy", "RANDOM"),
        }})
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=1)
    print(f"Đã tạo {len(tasks)} task trong {out_path} ({n_norm} bình luận được chuẩn hóa NFC).")


# ============================================================ export
class ConvertError(Exception):
    pass


def utf16_to_py(text, start, end):
    """Đổi chỉ số UTF-16 (JavaScript) sang chỉ số ký tự Python."""
    units, mapping = 0, {}
    for i, ch in enumerate(text):
        mapping[units] = i
        units += len(ch.encode("utf-16-le")) // 2
    mapping[units] = len(text)
    if start in mapping and end in mapping:
        return mapping[start], mapping[end]
    return None


def resolve_span(text, value, where):
    """Trả về (start, end) theo chỉ số Python, đã kiểm tra khớp với value['text']."""
    s, e, t = value.get("start"), value.get("end"), value.get("text")
    if not isinstance(s, int) or not isinstance(e, int):
        raise ConvertError(f"{where}: vùng không có start/end dạng số (kiểm tra granularity của thẻ Text)")
    if t is None:
        return s, e
    # Label Studio gộp khoảng trắng liên tiếp và ghi xuống dòng thành "\n" trong value['text']; offset vẫn đúng
    ws = lambda x: " ".join(x.replace("\\n", " ").split())
    if e <= len(text) and ws(text[s:e]) == ws(t):  # e > len: chỉ số UTF-16 (emoji), cắt chuỗi không báo lỗi
        return s, e
    conv = utf16_to_py(text, s, e)  # văn bản có emoji: Label Studio dùng chỉ số UTF-16
    if conv and ws(text[conv[0]:conv[1]]) == ws(t):
        return conv
    hits = [m.start() for m in re.finditer(re.escape(t), text)]
    if hits:
        best = min(hits, key=lambda h: abs(h - s))
        return best, best + len(t)
    raise ConvertError(f"{where}: không tìm thấy đoạn {t!r} trong comment_text")


def pick_annotation(task, annotator=None, ground_truth=False):
    anns = [a for a in task.get("annotations", []) if not a.get("was_cancelled")]
    cid = task["data"].get("comment_id")
    if ground_truth:
        gt = [a for a in anns if a.get("ground_truth")]
        if len(gt) != 1:
            raise ConvertError(f"{cid}: cần đúng một annotation được đánh dấu ground truth (đang có {len(gt)})")
        return gt[0]
    if annotator is not None:
        sel = [a for a in anns if annotator_id(a) == annotator]
        if len(sel) != 1:
            raise ConvertError(f"{cid}: không có (hoặc có nhiều) annotation của {annotator}")
        return sel[0]
    if len(anns) != 1:
        raise ConvertError(f"{cid}: có {len(anns)} annotation; dùng --annotator, --ground-truth hoặc --all-annotators")
    return anns[0]


def annotator_id(ann):
    cb = ann.get("completed_by")
    if isinstance(cb, dict):
        return str(cb.get("email") or cb.get("id"))
    return str(cb)


def split_list(v):
    if not v:
        return []
    if isinstance(v, list):
        v = ",".join(v)
    return [x.strip().lower() if x.strip() else "" for x in re.split(r"[,\n]", v) if x.strip()]


def convert_task(task, ann):
    d = task["data"]
    cid, text = d["comment_id"], d["comment_text"]
    if unicodedata.normalize("NFC", text) != text:
        raise ConvertError(f"{cid}: comment_text trong task chưa ở dạng NFC; tạo lại task bằng lệnh 'tasks'")
    regions, per_region, task_level, relations = {}, defaultdict(dict), {}, []
    # Bản import qua API có thể ghi thuộc tính theo vùng không kèm start/end: nhận theo id vùng
    span_ids = {r.get("id") for r in ann.get("result", []) if r.get("type") == "labels"}
    for r in ann.get("result", []):
        typ, name = r.get("type"), r.get("from_name")
        val = r.get("value", {})
        if typ == "relation":
            relations.append((r["from_id"], r["to_id"]))
        elif typ == "labels" and name == SPAN_TAG:
            labels = val.get("labels", [])
            if len(labels) != 1:
                raise ConvertError(f"{cid}: mỗi vùng phải có đúng một nhãn span (vùng {r.get('id')})")
            s, e = resolve_span(text, val, f"{cid} vùng {r.get('id')}")
            regions[r["id"]] = {"label": labels[0], "start": s, "end": e}
        elif typ in ("choices", "textarea"):
            content = choice_values(name, val) if typ == "choices" else val.get("text")
            if "start" in val or r.get("id") in span_ids:  # thuộc tính theo vùng
                per_region[r["id"]][name] = content
            else:
                task_level[name] = content

    def one(rid, name, allowed):
        v = per_region.get(rid, {}).get(name)
        if not v or len(v) != 1 or v[0] not in allowed:
            raise ConvertError(f"{cid}: vùng {rid} ({regions[rid]['label']}) thiếu hoặc sai '{name}'")
        return v[0]

    # liên kết hai chiều giữa các vùng
    adj = defaultdict(set)
    for a, b in relations:
        if a in regions and b in regions:
            adj[a].add(b)
            adj[b].add(a)

    asp = [rid for rid, g in regions.items() if g["label"] in (ASPECT, IMPLICIT)]
    opi = [rid for rid, g in regions.items() if g["label"] == OPINION]
    evi = [rid for rid, g in regions.items() if g["label"] == EVIDENCE]

    def first_op_start(rid):
        ops = [regions[o]["start"] for o in adj[rid] if o in opi]
        return min(ops) if ops else regions[rid]["start"]

    asp.sort(key=lambda r: (regions[r]["start"], regions[r]["end"], first_op_start(r)))
    opi.sort(key=lambda r: (regions[r]["start"], regions[r]["end"]))
    evi.sort(key=lambda r: (regions[r]["start"], regions[r]["end"]))
    aid = {r: f"A{i + 1}" for i, r in enumerate(asp)}
    oid = {r: f"O{i + 1}" for i, r in enumerate(opi)}
    eid = {r: f"E{i + 1}" for i, r in enumerate(evi)}

    aspects = []
    for r in asp:
        g = regions[r]
        aspects.append({
            "aspect_id": aid[r],
            "aspect_text": "" if g["label"] == IMPLICIT else text[g["start"]:g["end"]],
            "aspect_category": one(r, "aspect_category", CATEGORIES),
            "target": one(r, "target", TARGETS),
            "sentiment": one(r, "aspect_sentiment", {"positive", "negative", "neutral", "mixed", "undetermined"}),
        })
    opinions = [{"opinion_id": oid[r], "text": text[regions[r]["start"]:regions[r]["end"]],
                 "start": regions[r]["start"], "end": regions[r]["end"]} for r in opi]
    evidences = [{"evidence_id": eid[r], "text": text[regions[r]["start"]:regions[r]["end"]],
                  "start": regions[r]["start"], "end": regions[r]["end"]} for r in evi]

    links = []
    for o in opi:
        o_asp = sorted((a for a in adj[o] if a in aid), key=lambda a: aid[a])
        o_evi = sorted((e for e in adj[o] if e in eid), key=lambda e: eid[e])
        if not o_asp or not o_evi:
            raise ConvertError(f"{cid}: ý kiến {text[regions[o]['start']:regions[o]['end']]!r} phải được nối với ít nhất "
                               f"một khía cạnh và một bằng chứng")
        sent = one(o, "link_sentiment", {"positive", "negative", "undetermined"})
        for a in o_asp:
            for e in o_evi:
                links.append({"aspect_id": aid[a], "opinion_id": oid[o], "evidence_id": eid[e], "sentiment": sent})
    links.sort(key=lambda l: (int(l["aspect_id"][1:]), int(l["opinion_id"][1:]), int(l["evidence_id"][1:])))

    record = {"video_id": d["video_id"], "video_title": d.get("video_title", ""),
              "video_description": d.get("video_description", ""), "comment_id": cid, "comment_text": text,
              "aspect_sentiment": aspects, "opinion_spans": opinions, "evidence_spans": evidences, "links": links}
    assert list(record) == TOP_FIELDS

    def tl_one(name, allowed, default=None):
        v = task_level.get(name)
        if not v:
            if default is not None:
                return default
            raise ConvertError(f"{cid}: thiếu nhãn cấp bình luận '{name}'")
        if v[0] not in allowed:
            raise ConvertError(f"{cid}: giá trị '{name}' không hợp lệ: {v[0]}")
        return v[0]

    meta = {"comment_id": cid, "video_id": d["video_id"], "parent_comment_id": d.get("parent_comment_id", ""),
            "language": d.get("language", "vi"),
            "comment_type": tl_one("comment_type", COMMENT_TYPES),
            "sarcasm": tl_one("sarcasm", SARCASM, "NO"),
            "dialect_markers": tl_one("dialect_markers", DIALECT_LABELS, "NONE"),
            "dialect_terms": split_list(task_level.get("dialect_terms")),
            "question_aspects": [q for q in CATEGORY_ORDER if q in (task_level.get("question_aspects") or [])],
            "context_used": [c for c in ["TITLE", "DESCRIPTION", "TRANSCRIPT"] if c in (task_level.get("context_used") or [])],
            "transcript_segment_ids": [s.upper() for s in split_list(task_level.get("transcript_segment_ids"))]}
    assert list(meta) == META_FIELDS
    status = (task_level.get("status") or ["DONE"])[0]
    note = " ".join(task_level.get("note") or [])
    admin = {"comment_id": cid, "annotator_id": annotator_id(ann), "guideline_version": GUIDELINE_VERSION,
             "status": status, "adjudication": "", "note": note,
             "label_source": d.get("label_source", "HUMAN"),
             "annotation_round": d.get("annotation_round", 0),
             "selection_strategy": d.get("selection_strategy", "RANDOM"),
             "annotation_seconds": round(float(ann.get("lead_time") or 0), 1)}
    return record, meta, admin


def write_outputs(out_dir, rows, version=GUIDELINE_VERSION):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "absa_labels.jsonl"), "w", encoding="utf-8") as f:
        for rec, _, _ in rows:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    with open(os.path.join(out_dir, "comments_meta.jsonl"), "w", encoding="utf-8") as f:
        for _, m, _ in rows:
            f.write(json.dumps(m, ensure_ascii=False) + "\n")
    with open(os.path.join(out_dir, "annotation_admin.csv"), "w", encoding="utf-8", newline="") as f:
        cols = ["comment_id", "annotator_id", "guideline_version", "status", "adjudication", "note",
                "label_source", "annotation_round", "selection_strategy", "annotation_seconds"]
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for _, _, a in rows:
            w.writerow({**a, "guideline_version": version})


def export(args):
    with open(args.ls_export, encoding="utf-8") as f:
        tasks = json.load(f)
    if args.all_annotators:
        by_ann = defaultdict(list)
        errors = []
        for t in tasks:
            for a in t.get("annotations", []):
                if a.get("was_cancelled"):
                    continue
                try:
                    by_ann[annotator_id(a)].append(convert_task(t, a))
                except ConvertError as e:
                    errors.append(f"[{annotator_id(a)}] {e}")
        for who, rows in by_ann.items():
            safe = re.sub(r"[^\w.@-]", "_", who)
            write_outputs(os.path.join(args.out_dir, safe), rows, args.guideline_version)
            print(f"Người gán nhãn {who}: {len(rows)} bình luận → {os.path.join(args.out_dir, safe)}")
    else:
        rows, errors = [], []
        for t in tasks:
            try:
                rows.append(convert_task(t, pick_annotation(t, args.annotator, args.ground_truth)))
            except ConvertError as e:
                errors.append(str(e))
        write_outputs(args.out_dir, rows, args.guideline_version)
        print(f"Đã chuyển {len(rows)}/{len(tasks)} bình luận → {args.out_dir}")
    for e in errors:
        print("[LỖI]", e)
    if errors:
        print(f"{len(errors)} bình luận chưa chuyển được; sửa trong Label Studio rồi xuất lại.")
        sys.exit(1)
    print("Bước tiếp theo: chạy validate_absa.py trên các tệp vừa tạo.")


def main():
    ap = argparse.ArgumentParser(description="Label Studio ↔ schema ABSA du lịch (Guidelines v1.4)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("config", help="Tạo label_config.xml")
    c.add_argument("--out", default="label_config.xml")
    t = sub.add_parser("tasks", help="Tạo tasks.json để import vào Label Studio")
    t.add_argument("--comments", required=True, help="raw_comments.jsonl: comment_id, video_id, comment_text, ...")
    t.add_argument("--videos", required=True)
    t.add_argument("--out", default="tasks.json")
    e = sub.add_parser("export", help="Chuyển JSON xuất từ Label Studio sang schema")
    e.add_argument("--ls-export", required=True, help="Tệp JSON xuất từ Label Studio (Export → JSON)")
    e.add_argument("--out-dir", required=True)
    e.add_argument("--guideline-version", default=GUIDELINE_VERSION,
                   help="Phiên bản hướng dẫn dùng khi gán lô này (đợt gán thử: 1.3)")
    g = e.add_mutually_exclusive_group()
    g.add_argument("--annotator", help="Chỉ lấy annotation của người này (email hoặc id)")
    g.add_argument("--ground-truth", action="store_true", help="Lấy annotation được đánh dấu ground truth (bản đã phân xử)")
    g.add_argument("--all-annotators", action="store_true", help="Xuất riêng từng người gán nhãn (để tính đồng thuận)")
    args = ap.parse_args()
    if args.cmd == "config":
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(make_config())
        print(f"Đã ghi {args.out}. Dán nội dung tệp này vào Settings → Labeling Interface → Code của dự án Label Studio.")
    elif args.cmd == "tasks":
        make_tasks(args.comments, args.videos, args.out)
    else:
        export(args)


if __name__ == "__main__":
    main()
