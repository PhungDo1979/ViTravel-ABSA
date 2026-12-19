#!/usr/bin/env python3
"""Bản nháp đáp án (KEY) từ nhãn pilot của 6 người, cho sát hạch và đào tạo (hướng dẫn 13.3, 13.5).

    python3 scripts/key_draft.py pilot/exports/{B1,B2,N1,N2,T1,T2}.json --videos meta/videos.jsonl --exclude C036362

Mỗi bình luận: chọn lượt gán "trung tâm" (khớp với những người còn lại nhiều nhất: has_aspect, comment_type,
sarcasm, F1 bộ đầy đủ khớp chồng lấn) làm gợi ý. Đánh dấu cần CN quyết khi: has_aspect hòa 3/3, độ khớp của
lượt trung tâm < 0,75, hoặc lượt đó còn lỗi schema. Chọn 150 câu: 100 sát hạch (~17/điểm đến, ~60% có khía cạnh
theo đa số) và 50 đào tạo (ưu tiên trường hợp đặc biệt Phần X: khía cạnh ẩn, câu hỏi, mỉa mai, phương ngữ, ngữ cảnh).

Ghi:
  pilot/key/key_plan.csv           mã, vai trò, phiếu, người trung tâm, độ khớp, lý do cần quyết (không có văn bản)
  pilot/key/sat_hach_ids.txt, dao_tao_ids.txt
  tasks_key_review.json            150 task kèm predictions = lượt trung tâm, để CN duyệt trên Label Studio
                                   (có văn bản: gitignore). Duyệt xong Export JSON → pilot/exports/KEY.json
Làm mới gợi ý sau khi người gán sửa lỗi, giữ nguyên 150 câu: thêm --keep pilot/key/key_plan.csv
Sát hạch: python3 scripts/iaa.py pilot/exports/*.json --only pilot/key/sat_hach_ids.txt --out pilot/sat_hach
          rồi đọc các cặp KEY~người.
"""
import argparse
import csv
import json
import os
import random
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from iaa import IMPLICIT, load, load_destinations, max_matching, tuple_ok_overlap, tuples  # noqa: E402

OUT = "pilot/key"
N_TEST, N_TRAIN, CONSENSUS = 100, 50, 0.75


def f1(a, b):
    A, B = tuples(a), tuples(b)
    if not A and not B:
        return 1.0
    return 2 * max_matching(A, B, tuple_ok_overlap) / (len(A) + len(B))


def pair_score(a, b):
    return (int(a["has_aspect"] == b["has_aspect"]) + int(a["comment_type"] == b["comment_type"])
            + int(a["sarcasm"] == b["sarcasm"]) + f1(a, b)) / 4


def special(rec):
    tags = []
    if any(g["kind"] == IMPLICIT for g in rec["regions"].values()):
        tags.append("implicit")
    if rec["comment_type"] == "QUESTION":
        tags.append("question")
    if rec["sarcasm"] == "YES":
        tags.append("sarcasm")
    if rec["dialect_markers"] not in ("NONE", None):
        tags.append("dialect")
    if rec["context_used"]:
        tags.append("context")
    return tags


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("exports", nargs="+")
    ap.add_argument("--videos", default="meta/videos.jsonl")
    ap.add_argument("--exclude", default="C036362")
    ap.add_argument("--seed", type=int, default=20261217)
    ap.add_argument("--keep", help="key_plan.csv cũ: giữ nguyên 150 câu và vai trò, chỉ tính lại gợi ý theo export mới")
    a = ap.parse_args()
    R, info, issues = load(a.exports, {x for x in a.exclude.split(",") if x})
    load_destinations(info, a.videos)
    raters = sorted(R)
    errors = {(p, c) for p, c, lv, *_ in issues if lv == "ERROR"}
    raw = {}  # (người, cid) -> (task, annotation) để làm prediction
    for path in a.exports:
        who = os.path.splitext(os.path.basename(path))[0]
        for t in json.load(open(path, encoding="utf-8")):
            anns = [x for x in t.get("annotations", []) if not x.get("was_cancelled")]
            if anns:
                raw[(who, t["data"]["comment_id"])] = (t, max(anns, key=lambda x: x.get("updated_at") or ""))

    rows = []
    for cid, c in sorted(info.items()):
        recs = {r: R[r][cid] for r in raters if cid in R[r]}
        score = {r: sum(pair_score(x, recs[o]) for o in recs if o != r) / (len(recs) - 1) for r, x in recs.items()}
        # hòa điểm thì bốc ngẫu nhiên cố định theo câu, để không người nào được làm đáp án nhiều hơn (lợi khi sát hạch)
        tie = random.Random(f"{a.seed}{cid}")
        med = max(sorted(recs), key=lambda r: (round(score[r], 6), (r, cid) not in errors, tie.random()))
        yes = sum(x["has_aspect"] for x in recs.values())
        why = []
        if yes * 2 == len(recs):
            why.append(f"has_aspect hòa {yes}/{len(recs)}")
        if score[med] < CONSENSUS:
            why.append(f"độ khớp {score[med]:.2f}")
        if (med, cid) in errors:
            why.append(f"lượt của {med} còn lỗi schema")
        rows.append({"comment_id": cid, "destination": c["destination"], "has_aspect_votes": f"{yes}/{len(recs)}",
                     "majority_aspect": yes * 2 > len(recs), "medoid": med, "consensus": round(score[med], 3),
                     "contested": "Y" if why else "", "why": "; ".join(why),
                     "special": " ".join(special(recs[med]))})

    kept = {}
    if a.keep:
        kept = {r["comment_id"]: r["role"] for r in csv.DictReader(open(a.keep, encoding="utf-8-sig")) if r["role"]}
        for r in rows:
            if kept.get(r["comment_id"]):
                r["role"] = kept[r["comment_id"]]
    # chọn 150 câu: đào tạo trước (đủ trường hợp đặc biệt), sát hạch sau (gần tự nhiên, ~60% có khía cạnh)
    rnd = random.Random(a.seed)
    rnd.shuffle(rows)
    dests = sorted({r["destination"] for r in rows})
    for role, n, pick in () if kept else (("DAO_TAO", N_TRAIN, lambda r: (-len(r["special"].split()), r["contested"] == "Y")),
                          ("SAT_HACH", N_TEST, None)):
        for i, d in enumerate(dests):
            q = n // len(dests) + (i < n % len(dests))
            pool = [r for r in rows if r["destination"] == d and not r.get("role")]
            if pick:
                chosen = sorted(pool, key=pick)[:q]
            else:
                asp = [r for r in pool if r["majority_aspect"]]
                k = min(len(asp), round(q * 0.6))
                chosen = asp[:k] + [r for r in pool if not r["majority_aspect"]][:q - k]
            for r in chosen:
                r["role"] = role
    rows.sort(key=lambda r: r["comment_id"])

    os.makedirs(OUT, exist_ok=True)
    cols = ["comment_id", "destination", "role", "has_aspect_votes", "medoid", "consensus", "contested", "why", "special"]
    with open(f"{OUT}/key_plan.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    for role, name in (("SAT_HACH", "sat_hach_ids.txt"), ("DAO_TAO", "dao_tao_ids.txt")):
        open(f"{OUT}/{name}", "w").write("".join(r["comment_id"] + "\n" for r in rows if r.get("role") == role))

    tasks = []
    for r in rows:
        if not r.get("role"):
            continue
        t, ann = raw[(r["medoid"], r["comment_id"])]
        data = dict(t["data"], key_role=r["role"], key_contested=r["contested"] or "N", key_why=r["why"],
                    key_votes=r["has_aspect_votes"], key_medoid=r["medoid"])
        # một model_version chung: Label Studio chỉ điền sẵn predictions của phiên bản đang chọn
        tasks.append({"data": data, "predictions": [{"model_version": "key_draft",
                                                      "score": r["consensus"], "result": ann.get("result", [])}]})
    json.dump(tasks, open("tasks_key_review.json", "w", encoding="utf-8"), ensure_ascii=False)

    sel = [r for r in rows if r.get("role")]
    c = Counter((r["role"], r["contested"] == "Y") for r in sel)
    print(f"{len(rows)} câu pilot; chọn {len(sel)}: sát hạch {c[('SAT_HACH', False)] + c[('SAT_HACH', True)]}"
          f" (cần CN quyết {c[('SAT_HACH', True)]}), đào tạo {c[('DAO_TAO', False)] + c[('DAO_TAO', True)]}"
          f" (cần CN quyết {c[('DAO_TAO', True)]}).")
    print("Người trung tâm:", dict(Counter(r["medoid"] for r in sel)))
    print("Trường hợp đặc biệt trong tập đào tạo:",
          dict(Counter(t for r in sel if r["role"] == "DAO_TAO" for t in r["special"].split())))
    print(f"Đã ghi {OUT}/key_plan.csv, sat_hach_ids.txt, dao_tao_ids.txt, tasks_key_review.json ({len(tasks)} task).")


if __name__ == "__main__":
    main()
