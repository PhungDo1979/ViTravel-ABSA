"""Rút mẫu đo tỷ lệ câu có khía cạnh trong kho train, và nhãn đa số của pilot để kiểm định bộ lọc LLM.

    python3 scripts/do_ty_le.py            # ghi clean/do_ty_le/{mau_train,pilot}.jsonl

mau_train: 150 câu/điểm đến, chỉ từ video train, bỏ 300 câu pilot. Mỗi video góp tối đa 150 câu
(rút cố định theo seed) như khi bộ lọc chọn, rồi rút 150 câu từ kho đó.
pilot: nhãn có/không khía cạnh theo đa số 6 người; câu hòa 3/3 bị bỏ.
Chỉ dùng để ước tính tỷ lệ, không đưa vào GOLD.
"""
import csv
import json
import os
import random
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(__file__))
from iaa import load, load_destinations  # noqa: E402

N, CAP, SEED, OUT = 150, 150, 20261219, "clean/do_ty_le"


def row(c, dest):
    return {"comment_id": c["comment_id"], "destination": dest, "video_title": c.get("video_title", ""),
            "comment_text": c["comment_text"]}


def main():
    os.makedirs(OUT, exist_ok=True)
    split = {r["video_id"]: r["split"] for r in csv.DictReader(open("meta/split/videos_split.csv", encoding="utf-8"))}
    dest = {v["video_id"]: v["destination"] for v in map(json.loads, open("meta/videos.jsonl", encoding="utf-8"))}
    pilot = {json.loads(l)["comment_id"] for l in open("clean/pilot_300.jsonl", encoding="utf-8")}
    by_video = defaultdict(list)
    for c in map(json.loads, open("clean/comments_clean.jsonl", encoding="utf-8")):
        if split.get(c["video_id"]) == "train" and c["comment_id"] not in pilot:
            by_video[c["video_id"]].append(c)
    pool = defaultdict(list)
    for v, cs in sorted(by_video.items()):
        pool[dest[v]] += random.Random(f"{SEED}{v}").sample(cs, min(CAP, len(cs)))
    with open(f"{OUT}/mau_train.jsonl", "w", encoding="utf-8") as f:
        for d, cs in sorted(pool.items()):
            for c in random.Random(f"{SEED}{d}").sample(cs, N):
                f.write(json.dumps(row(c, d), ensure_ascii=False) + "\n")

    exports = [f"pilot/exports/{p}.json" for p in ("B1", "B2", "N1", "N2", "T1", "T2")]
    R, info, _ = load(exports, {"C036362"})
    load_destinations(info, "meta/videos.jsonl")
    titles = {json.loads(l)["comment_id"]: json.loads(l).get("video_title", "")
              for l in open("clean/pilot_300.jsonl", encoding="utf-8")}
    kept = 0
    with open(f"{OUT}/pilot.jsonl", "w", encoding="utf-8") as f:
        for cid, c in sorted(info.items()):
            votes = [R[r][cid]["has_aspect"] for r in R if cid in R[r]]
            if sum(votes) * 2 == len(votes):
                continue
            kept += 1
            f.write(json.dumps({"comment_id": cid, "destination": c["destination"], "video_title": titles.get(cid, ""),
                                "comment_text": c["text"], "label": int(sum(votes) * 2 > len(votes))},
                               ensure_ascii=False) + "\n")
    print(f"mau_train: {N * len(pool)} câu ({len(pool)} điểm đến) · pilot: {kept} câu không hòa")


if __name__ == "__main__":
    main()
