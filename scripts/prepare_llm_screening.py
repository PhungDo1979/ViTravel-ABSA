"""Build the private Colab input from the current locked split. No network access."""
import csv
import gzip
import hashlib
import json
import os
import re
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
        raise ValueError("GOLD và split không khớp")
    held = {r["comment_id"] for name in ("test", "dev", "diag_context", "diag_dialect", "human_perf")
            for r in table("meta/split/" + name + ".csv")}
    pilot = {r["comment_id"] for r in rows("clean/pilot_300.jsonl")}
    old = {r["comment_id"] for r in rows("clean/do_ty_le/mau_train.jsonl")}
    audit = {r["comment_id"]: r["batch"] for r in table("clean/kiem_tra_rc/thiet_ke.csv")}
    ref = {r["comment_id"]: r["label"] for r in rows("clean/do_ty_le/pilot.jsonl")}
    if not set(ref) <= pilot or pilot & held or len(ref) != 284:
        raise ValueError("Kiểm tra lại tập pilot đa số và split đã khóa")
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
        raise ValueError("Trùng ID hoặc mẫu kiểm tra không còn khớp. Kiểm tra snapshot.")
    used = sorted({r["video"] for r in check + train})
    meta = {"schema": 1, "extra_duplicate_ids": duplicate_ids, "blocked_train_videos": sorted(blocked),
            "split_sha256": hashlib.sha256((ROOT / "meta/split/videos_split.csv").read_bytes()).hexdigest(),
            "eligible": dict(Counter(r["destination"] for r in train)),
            "reserved": len(audit), "pilot_n": len(check)}
    return dict(meta=meta, videos={v: videos[v] for v in used},
                pilot=check, labels=ref, key=key, train=train)


def main():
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
