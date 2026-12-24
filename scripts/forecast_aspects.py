"""Set the train-filter thresholds on the pilot and forecast GOLD aspects per destination (docs/BO_LOC_TRAIN.md).

    python3 scripts/forecast_aspects.py [pilot.zip] [--thresholds-only] [--labels sheet.xlsx] [--column v3_mean] [--alpha 0.10]
                                        [--destinations CANTHO,PHUQUOC] [--train-size 1750] [--max-per-video 400]
                                        [--add-videos V164,V311] [--runs 200]
    python3 scripts/forecast_aspects.py --filter-power

pilot.zip holds one model's pilot scores. Default: pilot_v2.zip (Qwen3-32B); clean/llm_screening/light_pilot.zip is the light filter.

Threshold: conformal risk control (arXiv 2208.02814). The expected miss rate is <= alpha if pilot and pool comments are exchangeable.
Forecast: simulates drawing train comments from three tiers (high >= 0.5, middle, low below the threshold), at most 150 comments
per video and 20% of a destination's GOLD per channel. These are estimates: per-video rates come from 5-60 comments judged by
Claude with a Rogan-Gladen correction, and aspects per comment from the v1.3 pilot KEY. The last column recounts with the
individual pilot annotators. Needs clean/ (not on Git). Prints aggregates only.
"""
import argparse
import collections
import csv
import gzip
import json
import math
import multiprocessing
import re
import sys

import numpy as np

from llm_screening import ALPHA, ASPECT_RATE, auc, confusion, find_threshold, read_labels, read_pilot

CLAUDE = (89, 105, 169, 179)                 # Claude on the pilot: TP/positives, TN/negatives (meta/qc_log.md, 19/12)
LARGE_VIDEOS = dict(V169=(10, 40), V184=(8, 40), V188=(1, 40), V208=(.5, 40), V1150=(5, 30), V1203=(11, 30), V1132=(5.5, 20))  # S8, S9
VIDEO_CAP, CHANNEL_SHARE, TIER_SHARES = 150, .20, (.80, .10, .10)                          # tiers: high, middle, low
HIGH, MIDDLE, LOW = range(3)


def read_manual_rates():
    """[comments with an aspect, comments read] per video, from S7, S8 and S9 (meta/qc_log.md)."""
    rates, name = collections.defaultdict(lambda: np.zeros(2)), None
    for line in open("clean/s7_cantho.md", encoding="utf-8"):
        if m := re.match(r"### (V\d+)", line):
            name = m[1]
        if m := re.search(r"Câu có khía cạnh: *([\d.]+)(?:–([\d.]+))?/(\d+)", line):       # some entries are ranges, e.g. 3–4/20
            rates[name] += ((float(m[1]) + float(m[2] or m[1])) / 2, int(m[3]))
    for video, counts in LARGE_VIDEOS.items():
        rates[video] += counts
    return rates


def draw_sample(tier, video, video_channel, video_quota, channel_quota, size, rng):
    """Draw at random within tiers in the order low, high, middle; high and middle fill each other's shortfall.
    video_quota and channel_quota hold how many comments each video and channel can still give."""
    video_quota, channel_quota, chosen = video_quota.copy(), channel_quota.copy(), np.zeros(len(video), bool)

    def within_quota(group, quota):          # rank of each comment inside its group, compared with the group's quota
        order = np.argsort(group, kind="stable")
        g = group[order]
        starts = np.flatnonzero(np.r_[True, g[1:] != g[:-1]]) if len(g) else np.zeros(0, int)
        ok = np.zeros(len(g), bool)
        ok[order] = np.arange(len(g)) - np.repeat(starts, np.diff(np.r_[starts, len(g)])) < quota[g]
        return ok

    def take(k, n):
        i = rng.permutation(np.flatnonzero((tier == k) & ~chosen))
        i = i[within_quota(video[i], video_quota)]
        i = i[within_quota(video_channel[video[i]], channel_quota)][:max(n, 0)]
        chosen[i] = True
        video_quota[:] -= np.bincount(video[i], minlength=len(video_quota))
        channel_quota[:] -= np.bincount(video_channel[video[i]], minlength=len(channel_quota))
        return n - len(i)

    low, middle = round(TIER_SHARES[LOW] * size), round(TIER_SHARES[MIDDLE] * size)
    shortfall = sum([take(LOW, low), take(HIGH, size - low - middle), take(MIDDLE, middle)])
    take(MIDDLE, take(HIGH, shortfall))
    assert video_quota.min() >= 0 and channel_quota.min() >= 0 and chosen.sum() <= size
    return chosen


def simulate(job):
    """One destination with one filter. The job holds aggregates only, so it can run in another process."""
    rng, (tp, pos, tn, neg), s, y = np.random.default_rng(20261224), CLAUDE, job["scores"], job["y"]
    n = np.minimum(job["pool"], job["max_per_video"]) if job["max_per_video"] else job["pool"]
    video, results = np.repeat(np.arange(len(n)), n), []
    for _ in range(job["runs"]):
        sens, spec = rng.beta(tp + 1, pos - tp + 1), rng.beta(tn + 1, neg - tn + 1)
        base = rng.beta(job["raw"] + 1, 151 - job["raw"])
        correct = lambda q: np.clip((q - (1 - spec)) / (sens + spec - 1), 0, 1)
        rate = correct(rng.beta(job["manual"][:, 0] + 4 * base, job["manual"][:, 1] - job["manual"][:, 0] + 4 * (1 - base)))
        rate = np.where(np.isnan(job["added_rate"]), rate, np.clip(rng.normal(np.nan_to_num(job["added_rate"]), job["rate_error"]), .02, .9))
        has = rng.random(len(video)) < rate[video]
        if job["filter"] == "pilot":
            p, q = rng.choice(s[y], y.sum()), rng.choice(s[~y], (~y).sum())
            x = np.where(has, p[rng.integers(len(p), size=len(video))], q[rng.integers(len(q), size=len(video))])
            tier = np.where(x < job["threshold"], LOW, np.where(x >= 0, HIGH, MIDDLE))
        else:
            keep = {"none": np.ones(len(video), bool), "perfect": has}.get(job["filter"], rng.random(len(video)) < np.where(has, sens, 1 - spec))
            tier = np.where(keep, HIGH, LOW)
        c = draw_sample(tier, video, job["channel"], np.full(len(n), VIDEO_CAP), job["channel_quota"], job["train_size"], rng)
        drawn, eval_has = [c & (tier == k) for k in range(3)], 750 * correct(base)
        human = sum((drawn[k] & has).sum() * job["human"][k][0] + (drawn[k] & ~has).sum() * job["human"][k][1] for k in range(3))
        results.append((rng.choice(job["key"], len(job["key"])).mean() * ((c & has).sum() + eval_has),
                        human + eval_has * job["human"][3][0] + (750 - eval_has) * job["human"][3][1],
                        c.sum(), (c & has).sum(), *(x.sum() for x in drawn), *((x & has).sum() / max(1, x.sum()) for x in drawn)))
    results = np.array(results)
    lo, median, hi = np.percentile(results[:, 0], [5, 50, 95])
    m = results.mean(0)
    return (f"{job['destination']:9s} {job['name']:14s} {median:6.0f} [{lo:.0f}–{hi:.0f}]  {np.mean(results[:, 0] >= 2000):4.2f}  {m[2]:5.0f} {m[3] / m[2]:4.0%}"
            f"  {m[4]:4.0f}/{m[5]:.0f}/{m[6]:.0f}  {m[7]:.2f}/{m[8]:.2f}/{m[9]:.2f}"
            + (f"  {np.median(results[:, 1]):6.0f}" if job["filter"] == "pilot" else ""))


def human_aspects(ids, s, y, dest):
    """Mean aspects one pilot annotator marks per comment, by tier (high, middle, low, all) and by majority label."""
    from iaa import load
    records, _, _ = load([f"pilot/exports/{p}.json" for p in ("B1", "B2", "N1", "N2", "T1", "T2")], {"C036362"})
    m = np.array([[sum(g["kind"] in ("ASPECT", "IMPLICIT_ASPECT") for g in records[a][i]["regions"].values()) for a in records] for i in ids]).mean(1)
    t = np.array([find_threshold(s, y, ALPHA[d]) for d in dest])
    mean = lambda k: m[k].mean() if k.any() else 0.
    return [(mean(k & y), mean(k & ~y)) for k in (s >= 0, (s >= t) & (s < 0), s < t, np.ones(len(s), bool))]


def forecast(a, y, dest, s, ids):
    bundle = json.load(gzip.open("clean/llm_screening/vitravel_input.json.gz", "rt", encoding="utf-8"))
    videos = {v["video_id"]: v for v in map(json.loads, open("meta/videos.jsonl", encoding="utf-8"))}
    pool = collections.defaultdict(collections.Counter)
    for r in bundle["train"]:
        if not r["reserved"]:
            pool[r["destination"]][r["video"]] += 1
    sample = [json.loads(x) for x in open("clean/do_ty_le/mau_train.jsonl", encoding="utf-8")]
    wanted, video_of, size = {r["comment_id"] for r in sample}, {}, collections.Counter()
    for c in map(json.loads, open("clean/comments_clean.jsonl", encoding="utf-8")):
        size[c["video_id"]] += 1
        if c["comment_id"] in wanted:
            video_of[c["comment_id"]] = c["video_id"]
    positive = {int(x) for line in open("clean/do_ty_le/claude_train_pos.txt", encoding="utf-8") if line[0] != "#" for x in line.split()}
    manual, raw = read_manual_rates(), collections.Counter()
    for i, r in enumerate(sample):
        manual[video_of[r["comment_id"]]] += (i in positive, 1)
        raw[r["destination"]] += i in positive
    tp, pos, tn, neg = CLAUDE
    for d, x in ASPECT_RATE.items():
        if abs((raw[d] / 150 - (1 - tn / neg)) / (tp / pos + tn / neg - 1) - x) > .015:
            sys.exit(f"Aspect rate of {d} does not match meta/qc_log.md")
    added_rate, rate_error = {}, 0.
    if a.add_videos:
        from light_filter import RATE_ERROR as rate_error
        ranked = {r["video_id"]: r for r in csv.DictReader(open("clean/llm_screening/light_pool.csv", encoding="utf-8-sig"))}
        for v in a.add_videos:
            if ranked[v]["eval_duplicates"]:
                sys.exit(f"{v} duplicates {ranked[v]['eval_duplicates']} in dev/test")
            pool[ranked[v]["destination"]][v], added_rate[v] = size[v], float(ranked[v]["aspect_rate"])
    eval_count = collections.Counter()
    for f in ("test", "dev"):
        for r in csv.DictReader(open(f"meta/split/{f}.csv", encoding="utf-8-sig")):
            eval_count[r["destination"], videos[r["video_id"]]["channel_id"]] += 1

    human, key = human_aspects(ids, s, y, dest), np.array([len(v) for v in bundle["key"].values() if v])
    jobs = []
    for d in [x for x in ASPECT_RATE if not a.destinations or x in a.destinations]:
        names = list(pool[d])
        channels = [videos[x]["channel_id"] for x in names]
        index = {x: i for i, x in enumerate(dict.fromkeys(channels))}
        common = dict(destination=d, pool=np.array([pool[d][x] for x in names]), channel=np.array([index[x] for x in channels]),
                      manual=np.array([manual[x] for x in names]), raw=raw[d], key=key,
                      channel_quota=np.array([max(0, int(CHANNEL_SHARE * (a.train_size + 750)) - eval_count[d, x]) for x in index]),
                      added_rate=np.array([added_rate.get(x, np.nan) for x in names]), rate_error=rate_error, human=human, scores=s, y=y,
                      threshold=find_threshold(s, y, ALPHA[d]), train_size=a.train_size, max_per_video=a.max_per_video, runs=a.runs)
        jobs += [dict(common, filter=k, name=t) for k, t in (("none", "no filter"), ("pilot", a.column), ("claude", "Claude 19/12"), ("perfect", "perfect filter"))]
    print(f"\nGOLD aspect forecast, {a.train_size} train + 750 test/dev comments per destination, tiers {TIER_SHARES}, alpha {a.alpha:.2f}"
          f" (Can Tho {a.alpha - .05:.2f}), {a.runs} runs, {key.mean():.2f} aspects per positive comment"
          + (f", {len(a.add_videos)} videos added with {sum(size[v] for v in a.add_videos)} comments" if a.add_videos else "")
          + (f", at most {a.max_per_video} comments scored per video" if a.max_per_video else ""))
    print("dest      filter         median [5–95%]     P>=2000 comments  pos  high/middle/low  positive by tier   by annotators")
    with multiprocessing.Pool(min(3, multiprocessing.cpu_count())) as workers:
        for line in workers.imap(simulate, jobs):
            print(line, flush=True)


def filter_power(runs=20000):
    """Chance that pooled recall on the 580 FILTER comments lands in each decision zone, by true recall."""
    pool = collections.Counter(r["destination"] for r in json.load(gzip.open("clean/llm_screening/vitravel_input.json.gz", "rt", encoding="utf-8"))["train"])
    rng, n = np.random.default_rng(20261224), {d: 180 if d == "CANTHO" else 80 for d in ASPECT_RATE}
    for factor in (1, .75):                  # aspect rates of 19/12, then a quarter lower
        has = {d: rng.binomial(n[d], factor * x, runs) for d, x in ASPECT_RATE.items()}
        print(f"\n580 comments, aspect rate x {factor}: {sum(c.mean() for c in has.values()):.0f} positives on average, Can Tho {has['CANTHO'].mean():.0f}")
        for true in (.75, .80, .85, .87, .90, .93):
            q = sum(pool[d] / n[d] * rng.binomial(has[d], true) for d in has) / sum(pool[d] / n[d] * has[d] for d in has)
            print(f"  true recall {true:.2f}: P(measured >= 0.85) {np.mean(q >= .85):.2f}, P(0.75–0.85) {np.mean((q >= .75) & (q < .85)):.2f}, P(< 0.75) {np.mean(q < .75):.3f}")


def main():
    split = lambda x: x.split(",")
    q = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    q.add_argument("pilot_zip", nargs="?", default="pilot_v2.zip")
    q.add_argument("--thresholds-only", action="store_true", help="skip the forecast")
    q.add_argument("--labels", help="xlsx or csv with comment_id and label columns, replaces the reference labels in the zip")
    q.add_argument("--column", help="score column for the forecast, e.g. v3_mean (default: the _mean column with the best AUC)")
    q.add_argument("--alpha", type=float, default=.15, help="allowed miss rate; Can Tho uses 0.05 less")
    q.add_argument("--destinations", type=split, help="comma-separated destination codes")
    q.add_argument("--train-size", type=int, default=1750, help="train comments per destination")
    q.add_argument("--max-per-video", type=int, help="maximum comments scored per video")
    q.add_argument("--add-videos", type=split, default=[], help="extra POOL videos, with rates from light_pool.csv")
    q.add_argument("--runs", type=int, default=100, help="simulation runs")
    q.add_argument("--filter-power", action="store_true", help="only compute the reliability of the 580-comment FILTER check")
    a = q.parse_args()
    if a.filter_power:
        return filter_power()
    ALPHA.default_factory, ALPHA["CANTHO"] = lambda: a.alpha, a.alpha - .05
    y, dest, scores, ids = read_pilot(a.pilot_zip)
    if a.labels:
        new = read_labels(a.labels, ids)
        print(f"{a.labels}: {int((new != y).sum())}/{len(y)} labels changed")
        y = new
    a.column = a.column or max((k for k in scores if k.endswith("_mean")), key=lambda k: auc(scores[k], y), default=next(iter(scores)))
    print(f"{a.pilot_zip}: {len(y)} comments, {y.sum()} with an aspect. J = recall + specificity - 1. Forecast column: {a.column}")
    for k, s in scores.items():
        print(f"{k}: AUC {auc(s, y):.3f}")
        for alpha in (.15, .10, .05):
            t = find_threshold(s, y, alpha)
            tp, fp, fn, tn = confusion(s, y, t)
            print(f"  alpha {alpha:.2f} threshold {1 / (1 + math.exp(-t)):.4f}: P {tp / (tp + fp):.3f} R {tp / (tp + fn):.3f} J {tp / (tp + fn) + tn / (tn + fp) - 1:.3f}"
                  f" | TP/FP/FN/TN " + " ".join(f"{d} {'/'.join(map(str, confusion(s[dest == d], y[dest == d], t)))}" for d in ASPECT_RATE))
    if not a.thresholds_only:
        forecast(a, y, dest, scores[a.column], ids)


if __name__ == "__main__":
    main()
