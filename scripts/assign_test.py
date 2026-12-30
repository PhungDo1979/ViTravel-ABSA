#!/usr/bin/env python3
"""Chia test + 2 tập chẩn đoán cho cặp gán khác miền, xoay vòng 3 tuần (quyết định 16/12; hướng dẫn 13.2, 13.5).

    python3 scripts/assign_test.py          # ghi meta/split/test_assignment.csv
    python3 scripts/assign_test.py tasks 1  # tuần 1: clean/test/tasks_test_W1_<mã>.json, mỗi người một tệp

- Mỗi tuần 3 cặp, mỗi cặp gồm hai miền khác nhau; qua 3 tuần có 9 cặp khác nhau, mỗi người gặp 3 người.
- Người thứ ba phân xử thuộc miền không có trong cặp.
- Mỗi lô chèn 5% câu có đáp án (KEY). Mỗi tuần dùng một phần riêng của 150 câu KEY nên không ai gặp lại câu cũ.
Bảng phân công chỉ ghi mã, không có văn bản. Dời lịch 30/12: ba tuần test là 01–21/01, cách chia câu và cặp giữ nguyên.
"""
import csv
import json
import random
import sys
from collections import Counter
from pathlib import Path

from absa_labelstudio import make_tasks

WEEKS = [("01/01–07/01", [("B1", "T2"), ("B2", "N2"), ("N1", "T1")]),
         ("08/01–14/01", [("B1", "N2"), ("B2", "T1"), ("N1", "T2")]),
         ("15/01–21/01", [("B1", "T1"), ("B2", "N1"), ("N2", "T2")])]
REGION = {"B": "NORTH", "T": "CENTRAL", "N": "SOUTH"}
PEOPLE = ["B1", "B2", "T1", "T2", "N1", "N2"]
KEY_SHARE, SEED, BLOCK = 0.05, 20261216, 100


def main():
    rows = []
    for name in ("test", "diag_context", "diag_dialect"):
        rows += [dict(r, set=name) for r in csv.DictReader(open(f"meta/split/{name}.csv", encoding="utf-8"))]
    key = [r["comment_id"] for r in csv.DictReader(open("pilot/key/key_plan.csv", encoding="utf-8-sig")) if r["role"]]
    rnd = random.Random(SEED)
    rnd.shuffle(rows)
    rows.sort(key=lambda r: (r["destination"], r["set"]))  # rồi chia xen kẽ để lô nào cũng đủ điểm đến và tập
    batches = [(w, wk, p) for w, (wk, pairs) in enumerate(WEEKS) for p in pairs]
    for i, r in enumerate(rows):
        r["batch"] = i % len(batches)
    rnd.shuffle(key)
    groups = [key[w::len(WEEKS)] for w in range(len(WEEKS))]  # câu KEY riêng cho từng tuần

    out, third_load = [], Counter()
    for b, (w, wk, pair) in enumerate(batches):
        items = [r for r in rows if r["batch"] == b]
        n_key = round(len(items) * KEY_SHARE / (1 - KEY_SHARE))
        assert n_key <= len(groups[w]), "không đủ câu KEY cho một tuần"
        items += [{"comment_id": c, "set": "key_check", "destination": "", "video_id": ""}
                  for c in rnd.sample(groups[w], n_key)]
        rnd.shuffle(items)
        missing = ({"B", "T", "N"} - {p[0] for p in pair}).pop()
        cands = [p for p in PEOPLE if p[0] == missing]
        third = min(cands, key=lambda p: (third_load[p], p))
        third_load[third] += len(items)
        for r in items:
            out.append({"week": w + 1, "dates": wk, "annotator_a": pair[0], "annotator_b": pair[1],
                        "adjudicator": third, "comment_id": r["comment_id"], "set": r["set"],
                        "destination": r["destination"], "video_id": r["video_id"]})

    # kiểm: mỗi câu test/chẩn đoán đúng một lần; không ai gặp lại câu KEY; người thứ ba khác miền với cặp
    real = Counter(r["comment_id"] for r in out if r["set"] != "key_check")
    assert len(real) == len(rows) and set(real.values()) == {1}
    seen = Counter((p, r["comment_id"]) for r in out if r["set"] == "key_check" for p in (r["annotator_a"], r["annotator_b"]))
    assert set(seen.values()) == {1}
    assert all(r["adjudicator"][0] not in (r["annotator_a"][0], r["annotator_b"][0]) for r in out)

    cols = list(out[0])
    with open("meta/split/test_assignment.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, cols)
        w.writeheader()
        w.writerows(out)
    load = Counter(p for r in out for p in (r["annotator_a"], r["annotator_b"]))
    print(f"{len(out)} dòng ({len(rows)} câu + {len(out) - len(rows)} câu KEY) vào meta/split/test_assignment.csv")
    for w, (wk, pairs) in enumerate(WEEKS, 1):
        print(f"  Tuần {w} ({wk}): " + "; ".join(
            f"{a}+{b} {sum(1 for r in out if r['week'] == w and r['annotator_a'] == a)} câu, phân xử "
            f"{next(r['adjudicator'] for r in out if r['week'] == w and r['annotator_a'] == a)}" for a, b in pairs))
    print("  Tổng mỗi người:", dict(sorted(load.items())))


def in_blocks(ids, rnd):
    """Trộn trong từng khối 100 câu: hai người khác thứ tự nhưng 100 câu đầu là cùng một tập, đo đồng thuận sớm được."""
    return [c for i in range(0, len(ids), BLOCK) for c in rnd.sample(ids[i:i + BLOCK], len(ids[i:i + BLOCK]))]


def tasks(week):
    rows = [r for r in csv.DictReader(open("meta/split/test_assignment.csv", encoding="utf-8")) if r["week"] == week]
    wanted, folder = {r["comment_id"] for r in rows}, Path("clean/test")
    assert rows, f"không có tuần {week}"
    # cùng một selection_strategy cho mọi câu để không lộ câu KEY và câu chẩn đoán; loại câu xem cột set của bảng phân công
    text = {c["comment_id"]: dict(c, selection_strategy="RANDOM", annotation_round=0)
            for c in map(json.loads, open("clean/comments_clean.jsonl", encoding="utf-8")) if c["comment_id"] in wanted}
    folder.mkdir(exist_ok=True)
    for p in PEOPLE:
        ids = in_blocks([r["comment_id"] for r in rows if p in (r["annotator_a"], r["annotator_b"])], random.Random(f"{SEED}-{week}-{p}"))
        source, out = folder / "comments.tmp", folder / f"tasks_test_W{week}_{p}.json"
        if out.exists():
            sys.exit(f"{out} đã có, không ghi đè")
        source.write_text("".join(json.dumps(text[c], ensure_ascii=False) + "\n" for c in ids), encoding="utf-8")
        make_tasks(source, "meta/videos.jsonl", out)
        source.unlink()


if __name__ == "__main__":
    tasks(sys.argv[2]) if sys.argv[1:2] == ["tasks"] else main()
