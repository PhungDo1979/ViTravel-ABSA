#!/usr/bin/env python3
"""Assign one weekly train batch to the six annotators and build one Label Studio task file per person.

    python3 scripts/assign_train.py 1     # meta/split/train_batch_1.csv and clean/train/tasks_train_L1_<code>.json

Every comment gets one annotator, balanced over destination and score tier. 10% per destination get a second annotator from
another region. The outputs never show the tier or score. No KEY comments: all 150 are already spread over the three test weeks.
"""
import collections
import csv
import json
import sys
from pathlib import Path

import numpy as np

from absa_labelstudio import make_tasks
from assign_test import PEOPLE

DOUBLE, SEED = .10, 20261231


def assign(rows, rng):
    """[(row, first annotator, second annotator or "")], with equal loads and pairs from different regions."""
    out, load, n = [], collections.Counter(), 0
    people = list(rng.permutation(PEOPLE))
    for d in sorted({r["destination"] for r in rows}):
        group = sorted((r for r in rows if r["destination"] == d), key=lambda r: r["comment_id"])
        group = [group[i] for i in rng.permutation(len(group))]
        double = {r["comment_id"] for r in group[:round(DOUBLE * len(group))]}     # taken before sorting by tier, so it is random
        for r in sorted(group, key=lambda r: r["tier"]):
            first, second = people[n % len(people)], ""
            n += 1
            load[first] += 1
            if r["comment_id"] in double:
                second = min((p for p in people if p[0] != first[0]), key=lambda p: (load[p], people.index(p)))
                load[second] += 1
            out.append((r, str(first), str(second)))
    return out


def main():
    batch = sys.argv[1]
    rows = [r for p in sorted(Path("clean/llm_screening").glob("train_draw*.csv")) for r in csv.DictReader(open(p, encoding="utf-8-sig")) if r["batch"] == batch]
    table, folder = Path(f"meta/split/train_batch_{batch}.csv"), Path("clean/train")
    if table.exists() or not rows:
        sys.exit(f"{table} đã có, không chia lại" if rows else f"Lô {batch} không có câu nào")
    rng = np.random.default_rng([SEED, int(batch)])
    out = assign(rows, rng)
    out = [out[i] for i in rng.permutation(len(out))]
    wanted, comments = {r["comment_id"] for r, _, _ in out}, {}
    for c in map(json.loads, open("clean/comments_clean.jsonl", encoding="utf-8")):
        if c["comment_id"] in wanted:
            comments[c["comment_id"]] = dict(c, selection_strategy="STRATIFIED")
    folder.mkdir(exist_ok=True)
    for p in PEOPLE:
        mine = [comments[r["comment_id"]] for r, a, b in out if p in (a, b)]
        source = folder / "comments.tmp"
        source.write_text("".join(json.dumps(c, ensure_ascii=False) + "\n" for c in (mine[i] for i in rng.permutation(len(mine)))), encoding="utf-8")
        make_tasks(source, "meta/videos.jsonl", folder / f"tasks_train_L{batch}_{p}.json")
        source.unlink()
    with open(table, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["batch", "comment_id", "destination", "video_id", "annotator", "second_annotator"])
        w.writerows([batch, r["comment_id"], r["destination"], r["video_id"], a, b] for r, a, b in out)
    print(f"Lô {batch}: {len(out)} câu, gán kép {sum(b != '' for _, _, b in out)}. Mỗi người:",
          dict(sorted(collections.Counter(p for _, a, b in out for p in (a, b) if p).items())))


if __name__ == "__main__":
    main()
