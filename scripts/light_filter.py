"""CPU fallback filter and ranking of reserve POOL videos (docs/BO_LOC_TRAIN.md, fallbacks A and B).

    python3 scripts/light_filter.py                  # evaluate on the 284 pilot comments, write clean/llm_screening/light_pilot.zip
    python3 scripts/light_filter.py --score-train    # also score the train pool, write light_train.jsonl
    python3 scripts/light_filter.py --rank-pool      # also estimate POOL videos with 30+ comments and find dev/test duplicates, write light_pool.csv

TF-IDF over words, word bigrams and accent-stripped character 3-4-grams, with L2 logistic regression. Trained on 900 train comments
judged by Claude on 19/12 (meta/qc_log.md), so it inherits Claude's errors. light_pilot.zip has the pilot_v2.zip format: see
thresholds and forecasts with python3 scripts/forecast_aspects.py clean/llm_screening/light_pilot.zip. Needs clean/; prints and
writes only IDs and aggregates.
"""
import collections
import csv
import gzip
import json
import math
import random
import re
import sys
import unicodedata

import numpy as np

from forecast_aspects import CLAUDE, VIDEO_CAP, read_manual_rates
from llm_screening import auc, to_jsonl, write_zip
from split_gold import groups

OUT = "clean/llm_screening/"
RATE_ERROR = .125                            # spread of true rates around the calibration line, re-measured in rank_pool


def read_jsonl(path):
    with open(path, encoding="utf-8") as f:
        yield from map(json.loads, f)


def extract_features(text):
    text = re.sub(r"\s+", " ", text.lower().strip())
    words = re.findall(r"\w+", text)
    plain = " " + "".join(c for c in unicodedata.normalize("NFD", text) if unicodedata.category(c) != "Mn").replace("đ", "d") + " "
    f = collections.Counter("w" + " ".join(words[i:i + k]) for k in (1, 2) for i in range(len(words) - k + 1))
    f.update("c" + plain[i:i + k] for k in (3, 4) for i in range(len(plain) - k + 1))
    return {**{k: 1 + math.log(c) for k, c in f.items()}, "#": min(6, math.log1p(len(words)))}


def train_model(texts, y, lam=1.):
    """L2 logistic regression on TF-IDF, solved by IRLS in kernel form so numpy is enough. Returns feature weights and the bias."""
    features, n = [extract_features(t) for t in texts], len(texts)
    df = collections.Counter(k for f in features for k in f)
    index = {k: i for i, k in enumerate(k for k, c in df.items() if c > 1)}
    idf = {k: math.log((1 + n) / (1 + df[k])) + 1 for k in index}
    A = np.zeros((n, len(index)), np.float32)
    for i, f in enumerate(features):
        for k, c in f.items():
            if k in index:
                A[i, index[k]] = c * idf[k]
    A /= np.maximum(np.linalg.norm(A, axis=1, keepdims=True), 1e-9)          # emoji-only comments have no features
    K, a, b = (A @ A.T).astype(float), np.zeros(n), 0.
    for _ in range(60):
        p = 1 / (1 + np.exp(-(K @ a + b)))
        W = np.maximum(p * (1 - p), 1e-5)
        s = np.linalg.solve(np.block([[K + lam * np.diag(1 / W), np.ones((n, 1))], [np.ones((1, n)), np.zeros((1, 1))]]),
                            np.r_[K @ a + b + (y - p) / W, 0])
        change, a, b = np.abs(s[:-1] - a).max(), s[:-1], s[-1]
        if change < 1e-6:
            break
    else:
        sys.exit("Logistic regression did not converge")
    w = A.T @ a
    return {k: (w[i], idf[k]) for k, i in index.items()}, b


def predict_logit(model, text):
    """Logit of the comment having an aspect."""
    weights, bias = model
    s = norm = 0.
    for k, c in extract_features(text).items():
        if k in weights:
            x = c * weights[k][1]
            s, norm = s + x * weights[k][0], norm + x * x
    return s / math.sqrt(norm) + bias if norm else bias


def rank_pool(model, mean_neg, mean_pos):
    """Estimate the aspect rate of POOL videos from the mean score of up to VIDEO_CAP comments, calibrated on hand-checked videos."""
    mean_p = lambda texts: float(np.mean([1 / (1 + math.exp(-predict_logit(model, t))) for t in texts]))
    videos = {v["video_id"]: v for v in read_jsonl("meta/videos.jsonl")}
    with open("meta/split/videos_split.csv", encoding="utf-8-sig") as f:
        split = {r["video_id"]: r["split"] for r in csv.DictReader(f)}
    comments, records = collections.defaultdict(list), []
    for c in read_jsonl("clean/comments_clean.jsonl"):
        comments[c["video_id"]].append(c["comment_text"])
        records.append({k: c[k] for k in ("video_id", "video_title", "comment_text")})
    manual = {v: x for v, x in read_manual_rates().items() if v in videos}
    # the "DP" seed is kept so earlier samples stay reproducible
    score = {v: (mean_p(random.Random("DP" + v).sample(comments[v], min(VIDEO_CAP, len(comments[v])))) - mean_neg) / (mean_pos - mean_neg)
             for v in videos if v in manual or videos[v]["data_tier"] == "POOL" and len(comments[v]) >= 30}
    tp, pos, tn, neg = CLAUDE                # hand checks follow Claude's judging, so they get the same Rogan-Gladen correction
    correct = lambda x: float(np.clip((x - (1 - tn / neg)) / (tp / pos + tn / neg - 1), 0, 1))
    x = np.array([score[v] for v in manual])
    y = np.array([correct(c / n) for c, n in manual.values()])
    slope, intercept = np.polyfit(x, y, 1)
    print(f"Calibrated on {len(manual)} hand-checked videos: rate = {intercept:.3f} + {slope:.2f} x score, r = {np.corrcoef(x, y)[0, 1]:.2f},"
          f" residual SD {(y - intercept - slope * x).std(ddof=2):.3f}")
    group = groups(videos, records)
    held = collections.defaultdict(list)
    for v, t in split.items():
        if t in ("dev", "test"):
            held[group[v]].append(v)
    channel_gold = collections.Counter()
    for v in split:
        channel_gold[videos[v]["destination"], videos[v]["channel_id"]] += min(VIDEO_CAP, len(comments[v]))
    rows = []
    for v, s in score.items():
        if videos[v]["data_tier"] == "POOL":
            rate = float(np.clip(intercept + slope * s, .02, .9))
            if v in manual:                  # 20-30 hand-checked comments plus a prior worth 4 comments
                rate = (4 * rate + manual[v][1] * correct(manual[v][0] / manual[v][1])) / (4 + manual[v][1])
            channel = videos[v]["channel_id"]
            rows.append(dict(video_id=v, destination=videos[v]["destination"], video_type=videos[v]["video_type"], published_year=videos[v]["published_year"],
                             comments=len(comments[v]), aspect_rate=round(rate, 3), source="manual" if v in manual else "light_filter", channel_id=channel,
                             channel_gold=channel_gold[videos[v]["destination"], channel], eval_duplicates=" ".join(held[group[v]])))
    rows.sort(key=lambda r: (r["destination"], -r["aspect_rate"] * min(VIDEO_CAP, r["comments"])))
    with open(OUT + "light_pool.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, rows[0])
        w.writeheader()
        w.writerows(rows)
    print(f"{OUT}light_pool.csv: {len(rows)} POOL videos with 30+ comments, {sum(bool(r['eval_duplicates']) for r in rows)} duplicate dev/test")


def main():
    sample, pilot = list(read_jsonl("clean/do_ty_le/mau_train.jsonl")), list(read_jsonl("clean/do_ty_le/pilot.jsonl"))
    positive = {int(x) for line in open("clean/do_ty_le/claude_train_pos.txt", encoding="utf-8") if line[0] != "#" for x in line.split()}
    overlap = {r["comment_id"] for r in sample} & {r["comment_id"] for r in pilot}
    if overlap:
        sys.exit(f"{len(overlap)} pilot comments are in the training sample")
    model = train_model([r["comment_text"] for r in sample], np.array([i in positive for i in range(len(sample))]))
    y, s = np.array([r["label"] == 1 for r in pilot]), np.array([predict_logit(model, r["comment_text"]) for r in pilot])
    p = 1 / (1 + np.exp(-s))
    print(f"Pilot: {len(y)} comments, {y.sum()} with an aspect, AUC {auc(s, y):.3f}")
    write_zip(OUT + "light_pilot.zip", {"predictions.jsonl": to_jsonl(
        dict(comment_id=r["comment_id"], destination=r["destination"], reference=int(k), scores=dict(light=dict(p_has=float(x), binary_mass=1.)))
        for r, k, x in zip(pilot, y, p))})
    if "--score-train" in sys.argv:
        with gzip.open(OUT + "vitravel_input.json.gz", "rt", encoding="utf-8") as f, open(OUT + "light_train.jsonl", "w", encoding="utf-8") as g:
            train = json.load(f)["train"]
            g.writelines(json.dumps(dict(id=r["id"], p_has=1 / (1 + math.exp(-predict_logit(model, r["text"]))))) + "\n" for r in train)
        print(f"{OUT}light_train.jsonl: {len(train)} comments")
    if "--rank-pool" in sys.argv:
        rank_pool(model, p[~y].mean(), p[y].mean())


if __name__ == "__main__":
    main()
