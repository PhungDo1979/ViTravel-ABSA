"""Build the private Colab input from the current locked split. No network access.

    python3 scripts/prepare_llm_screening.py            # clean/llm_screening/vitravel_input.json.gz
    python3 scripts/prepare_llm_screening.py --sheet    # Doc_lai_pilot_v1.4.xlsx, pilot sheet for re-reading under v1.4
"""
import csv
import gzip
import hashlib
import json
import os
import re
import sys
from collections import Counter
from pathlib import Path

from absa_labelstudio import convert_task, pick_annotation
from split_gold import groups, norm
from validate_absa import DIALECT_LEXICON, find_dialect_terms
from vitravel_collect import URL_RE, mask_pii

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "clean/llm_screening/vitravel_input.json.gz"


def rows(name):
    with (ROOT / name).open(encoding="utf-8") as f:
        yield from map(json.loads, f)


def table(name):
    with (ROOT / name).open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def safe(text):
    # Filter only the screening copy. Keep the original NFC text for future annotation.
    return URL_RE.sub("[URL]", mask_pii(text)).replace("<|", "＜|")


def context(c):
    desc = " ".join(line.strip() for line in c.get("video_description", "").splitlines()
                    if not re.search(r"https?://|www\.|@|hotline|zalo|subscribe|liên hệ", line, re.I))
    return {"title": safe(c.get("video_title", ""))[:180], "description": safe(desc)[:220]}


def prepare():
    split = {r["video_id"]: r for r in table("meta/split/videos_split.csv")}
    if set(split) != {r["video_id"] for r in rows("meta/videos.jsonl") if r["data_tier"] == "GOLD"}:
        raise ValueError("GOLD does not match the split")
    held = {r["comment_id"] for name in ("test", "dev", "diag_context", "diag_dialect", "human_perf")
            for r in table("meta/split/" + name + ".csv")}
    pilot = {r["comment_id"] for r in rows("clean/pilot_300.jsonl")}
    old = {r["comment_id"] for r in rows("clean/do_ty_le/mau_train.jsonl")}
    audit = {r["comment_id"]: r["batch"] for r in table("clean/kiem_tra_rc/thiet_ke.csv")}
    ref = {r["comment_id"]: r["label"] for r in rows("clean/do_ty_le/pilot.jsonl")}
    if not set(ref) <= pilot or pilot & held or len(ref) != 284:
        raise ValueError("Check the majority pilot set against the locked split")
    key = {}
    for t in json.loads((ROOT / "pilot/exports/KEY.json").read_text(encoding="utf-8")):
        r = convert_task(t, pick_annotation(t))[0]
        if r["comment_id"] in ref:
            key[r["comment_id"]] = [a["aspect_category"] for a in r["aspect_sentiment"]]

    # Recompute groups because --add-new assigns new videos to their own groups.
    records, videos = [], {}
    for c in rows("clean/comments_clean.jsonl"):
        v = c["video_id"]
        if v in split:
            if v not in videos:
                videos[v] = context(c)
            records.append({k: c[k] for k in ("video_id", "video_title", "comment_id", "comment_text")})
    group = groups(split, records)
    eval_groups = {group[v] for v in split if split[v]["split"] != "train"}
    blocked = {v for v in split if split[v]["split"] == "train" and group[v] in eval_groups}
    eval_long = {norm(c["comment_text"]) for c in records if c["comment_id"] in held
                 and len(norm(c["comment_text"])) >= 30}
    train, check, duplicate_ids = [], [], []
    for r in records:
        cid, v = r["comment_id"], r["video_id"]
        if cid in held:
            continue
        if cid not in ref and (v in blocked or split[v]["split"] != "train"
                               or cid in pilot or cid in old):
            continue
        text = safe(r["comment_text"])
        item = dict(id=cid, video=v, destination=split[v]["destination"], text=text,
                    dialect=sorted({DIALECT_LEXICON[x] for x in find_dialect_terms(text)}))
        if cid in ref:
            check.append(item)
        elif norm(r["comment_text"]) not in eval_long:
            train.append(dict(item, reserved=audit.get(cid, "")))
        else:
            duplicate_ids.append(cid)
    ids = {r["id"] for r in train}
    if (len(ids) != len(train) or ids & (held | old | pilot) or not set(audit) <= ids
            or len(check) != len(ref) or {r["id"] for r in check} != set(ref)):
        raise ValueError("Duplicate IDs or the check sample no longer matches. Check the snapshot.")
    used = sorted({r["video"] for r in check + train})
    meta = {"schema": 1, "extra_duplicate_ids": duplicate_ids, "blocked_train_videos": sorted(blocked),
            "split_sha256": hashlib.sha256((ROOT / "meta/split/videos_split.csv").read_bytes()).hexdigest(),
            "eligible": dict(Counter(r["destination"] for r in train)),
            "reserved": len(audit), "pilot_n": len(check)}
    return dict(meta=meta, videos={v: videos[v] for v in used},
                pilot=check, labels=ref, key=key, train=train)


def write_review_sheet():
    """Contains no old labels or model scores. Never overwrites an existing sheet, which may be partly filled in."""
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font
    from openpyxl.worksheet.datavalidation import DataValidation
    from kiem_tra_xlsx import NAME, YELLOW, banner, header, put
    from llm_screening import read_bundle
    path = OUT.with_name("Doc_lai_pilot_v1.4.xlsx")
    if path.exists():
        raise SystemExit(f"{path} already exists, not overwritten.")
    data, _ = read_bundle(OUT)
    wb = Workbook()
    ws = wb.active
    ws.title = "Đọc lại"
    for c, w in zip("ABCDEFG", (6, 11, 34, 40, 70, 9, 12)):
        ws.column_dimensions[c].width = w
    banner(ws, 1, 7, "Mỗi câu ghi 1 nếu có ít nhất một khía cạnh theo mục 5.4 của hướng dẫn v1.4, ghi 0 nếu không. Tính cả nhận xét về video. "
                     "Tiêu đề và mô tả chỉ để hiểu bình luận nói về gì. Đã trả lời bốn câu hỏi mà vẫn còn hai cách hiểu thì ghi 0. "
                     "Không mở kết quả pilot hay điểm mô hình khi đang đọc.", bold=True)
    put(ws, 2, 5, "Đã điền")
    put(ws, 2, 6, f"=COUNT(F4:F{3 + len(data['pilot'])})", formula=True, font=Font(bold=True))
    header(ws, 3, ["STT", "Nơi", "Tiêu đề video", "Mô tả (trích)", "Bình luận", "label", "comment_id"])
    for i, r in enumerate(sorted(data["pilot"], key=lambda r: (r["destination"], r["video"], hashlib.sha256(r["id"].encode()).hexdigest())), 1):
        v = data["videos"][r["video"]]
        for j, x in enumerate((i, NAME[r["destination"]], v["title"], v["description"], r["text"], None, r["id"]), 1):
            put(ws, i + 3, j, x, alignment=Alignment(wrap_text=True, vertical="top"))
        ws.cell(i + 3, 6).fill = YELLOW
    dv = DataValidation(type="list", formula1='"1,0"', allow_blank=True, showErrorMessage=True)
    dv.add(f"F4:F{3 + len(data['pilot'])}")
    ws.add_data_validation(dv)
    ws.freeze_panes = "A4"
    wb.save(path)
    print(path, len(data["pilot"]), "comments")


def main():
    if "--sheet" in sys.argv:
        return write_review_sheet()
    data = prepare()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    tmp = OUT.with_suffix(".tmp")
    with tmp.open("wb") as f, gzip.GzipFile(filename="", fileobj=f, mode="wb", mtime=0) as z:
        z.write(json.dumps(data, ensure_ascii=False, separators=(",", ":")).encode())
    os.replace(tmp, OUT)
    print(data["meta"], "KEY", len(data["key"]), "train", len(data["train"]))
    print(OUT, OUT.stat().st_size, "bytes", hashlib.sha256(OUT.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
