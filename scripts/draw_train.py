"""Check the locked train filter on the 580 blind FILTER comments, then draw the train sample (docs/BO_LOC_TRAIN.md, sections 7-9).

    python3 scripts/draw_train.py check cap1.json cap2.json cap3.json      # 1. kappa, writes filter_lech.csv for CN to adjudicate
    python3 scripts/draw_train.py check cap1.json cap2.json cap3.json --adjudicated clean/llm_screening/filter_lech.csv   # 2. recall and decision
    python3 scripts/draw_train.py draw                                     # 3. 1,750 comments per destination in five weekly batches
    python3 scripts/draw_train.py draw --extra 300 --destinations PHUQUOC --batches 3,4,5 --scores new.zip   # later top-up, train_draw_2.csv
    python3 scripts/draw_train.py forecast cap1.json cap2.json cap3.json --adjudicated ...   # 4. aspects per destination, from FILTER

The exports are Label Studio JSON files with the co_khia_canh choice, one per annotator or one per project,
or the .xlsx sheets of clean/llm_screening/sheets_filter filled in by the annotators, one tab per person.
Scores are opened only after every disagreement is adjudicated, and draw refuses to run before check has passed.
Everything is read from and written to clean/llm_screening (not on Git). Prints aggregates only.
"""
import argparse
import collections
import csv
import io
import json
import re
import sys
import unicodedata
import zipfile
from pathlib import Path

import numpy as np

from forecast_aspects import CHANNEL_SHARE, HIGH, LOW, MIDDLE, VIDEO_CAP, draw_sample
from llm_screening import ALPHA, ASPECT_RATE, atomic_write, confusion, digest, find_threshold, read_bundle, read_labels, read_pilot

YES, NO = "Có ít nhất một khía cạnh", "Không"
SEED, BATCHES, EVAL_SIZE, FROM_SCRATCH = 20261231, 5, 750, .10
TIER_NAMES = {HIGH: "high", MIDDLE: "middle", LOW: "low"}


# %% Check
def read_sheet(path):
    """(annotator tab, comment_id, answer) of every row in a filled-in FILTER workbook."""
    from openpyxl import load_workbook
    for ws in load_workbook(path, data_only=True):
        rows = list(ws.iter_rows(values_only=True))
        head = next((i for i, r in enumerate(rows) if "Mã câu" in r and "Có khía cạnh?" in r), None)
        if head is None:        # the instruction tab
            continue
        cid, answer = rows[head].index("Mã câu"), rows[head].index("Có khía cạnh?")
        yield from ((ws.title, r[cid], r[answer]) for r in rows[head + 1:] if r[cid])


def read_annotators(paths, ids):
    """Two label arrays in the order of ids and the pair of annotators of each comment. Every comment needs exactly two annotators."""
    marks = collections.defaultdict(dict)
    for path in paths:
        if str(path).endswith(".xlsx"):
            for who, cid, value in read_sheet(path):
                if value not in ("Có", "Không") or who in marks[cid]:
                    sys.exit(f"{path}: {cid} ({who}) thiếu nhãn, nhãn sai hoặc được một người gán hai lần")
                marks[cid][who] = value == "Có"
            continue
        for task in json.loads(Path(path).read_text(encoding="utf-8")):
            cid = task["data"]["comment_id"]
            for a in task["annotations"]:
                if a.get("was_cancelled"):
                    continue
                by = a.get("completed_by")
                who = f"{Path(path).name}#{by.get('id') if isinstance(by, dict) else by}"
                choice = [r["value"]["choices"] for r in a["result"] if r.get("from_name") == "co_khia_canh"]
                if len(choice) != 1 or choice[0] not in ([YES], [NO]) or who in marks[cid]:
                    sys.exit(f"{path}: {cid} thiếu nhãn, nhãn sai hoặc được một người gán hai lần")
                marks[cid][who] = choice[0] == [YES]
    bad = [i for i in ids if len(marks.get(i, ())) != 2]
    if bad or set(marks) != set(ids):
        sys.exit(f"Mỗi câu cần đúng hai người gán. {len(bad)} câu thiếu hoặc thừa, {len(set(marks) - set(ids))} câu lạ. Ví dụ {', '.join(bad[:5])}")
    pairs = [tuple(sorted(marks[i])) for i in ids]
    return np.array([marks[i][p[0]] for i, p in zip(ids, pairs)]), np.array([marks[i][p[1]] for i, p in zip(ids, pairs)]), pairs


def kappa(a, b):
    chance = a.mean() * b.mean() + (1 - a.mean()) * (1 - b.mean())
    return 1. if chance == 1 else float(((a == b).mean() - chance) / (1 - chance))


def wilson(k, n, z=1.96):
    if not n:
        return 0., 1.
    p, d = k / n, 1 + z * z / n
    half = z * np.sqrt(p * (1 - p) / n + z * z / 4 / n / n) / d
    return p + (z * z / 2 / n - z * z * p / n) / d - half, p + (z * z / 2 / n - z * z * p / n) / d + half


def pooled_recall(counts, pool):
    """Recall weighted by pool size, because Can Tho is sampled more densely. counts: {destination: [TP, FP, FN, TN]}."""
    w = {d: pool[d] / sum(c) for d, c in counts.items()}
    positives = sum(w[d] * (c[0] + c[2]) for d, c in counts.items())
    if not positives:
        sys.exit("FILTER không có câu nào có khía cạnh")
    return sum(w[d] * c[0] for d, c in counts.items()) / positives


def decide(recall):
    return "pass" if recall >= .85 else "lower" if recall >= .75 else "fail"


def read_scores(path):
    z = zipfile.ZipFile(path)
    raw = z.read("train_scores.jsonl")
    if json.loads(z.read("checks.json"))["train_scores_sha256"] != digest(raw):
        sys.exit("train_scores.jsonl không khớp sha256 trong checks.json")
    return json.loads(z.read("lock.json")), [json.loads(x) for x in raw.splitlines()], digest(raw)


def threshold(thresholds, d):
    return thresholds.get(d, thresholds["OTHER"])


def check(a):
    tasks = {t["data"]["comment_id"]: t["data"] for t in json.loads((a.dir / "tasks_filter_580.json").read_text(encoding="utf-8"))}
    ids = sorted(tasks)
    first, second, pairs = read_annotators(a.exports, ids)
    differ, kappas, k = [i for i, x, y in zip(ids, first, second) if x != y], {}, 0.
    for pair in sorted(set(pairs)):
        m = np.array([p == pair for p in pairs])
        kappas[" + ".join(pair)] = round(kappa(first[m], second[m]), 4)
        k += kappa(first[m], second[m]) * m.mean()
        print(f"{' + '.join(pair)}: {m.sum()} câu, kappa {kappa(first[m], second[m]):.3f}, tỷ lệ có khía cạnh {first[m].mean():.0%} và {second[m].mean():.0%}")
    print(f"Cả {len(ids)} câu, kappa trung bình theo số câu {k:.3f}, lệch {len(differ)} câu"
          + ("  <- CÓ CẶP DƯỚI 0,60, họp làm rõ quy tắc trước khi phân xử" if min(kappas.values()) < .6 else ""))
    if differ and not a.adjudicated:
        path = a.dir / "filter_lech.csv"
        if path.exists():
            sys.exit(f"{path} đã có, không ghi đè. Điền cột label rồi chạy lại với --adjudicated {path}")
        out = io.StringIO()
        w = csv.writer(out)
        w.writerow(["comment_id", "label", "video_title", "video_description", "comment_text"])
        w.writerows([i, "", *("'" + x if x[:1] in "=+-@" else x for x in (tasks[i][c] or "" for c in ("video_title", "video_description", "comment_text")))]
                    for i in differ)
        atomic_write(path, out.getvalue().encode("utf-8-sig"))
        return print(f"CN điền 1 hoặc 0 vào cột label của {path}, rồi chạy lại với --adjudicated. Điểm mô hình chưa được mở.")
    y = first.copy()
    if differ:
        y[[ids.index(i) for i in differ]] = read_labels(a.adjudicated, differ)

    lock, rows, sha = read_scores(a.scores)          # scores are opened only here
    data, bundle_sha = read_bundle(a.dir / "vitravel_input.json.gz")
    by_id = {r["comment_id"]: r for r in rows}
    if lock["bundle_sha256"] != bundle_sha or not set(ids) <= set(by_id) or not all(by_id[i]["reserved"] for i in ids):
        sys.exit("Gói điểm không khớp gói đầu vào hoặc thiếu câu FILTER")
    s, dest = np.array([by_id[i]["score"] for i in ids]), np.array([by_id[i]["destination"] for i in ids])
    pool = collections.Counter(r["destination"] for r in data["train"])
    counts = {d: confusion(s[dest == d], y[dest == d], threshold(lock["thresholds"], d)) for d in ASPECT_RATE}
    print("\nNơi        TP/FP/FN/TN      Recall [Wilson 95%]    Precision [Wilson 95%]    J")
    for d, (tp, fp, fn, tn) in list(counts.items()) + [("CẢ SÁU NƠI", np.sum(list(counts.values()), 0).tolist())]:
        r, p = tp / max(1, tp + fn), tp / max(1, tp + fp)
        print(f"{d:10s} {f'{tp}/{fp}/{fn}/{tn}':15s}  {r:.2f} [{wilson(tp, tp + fn)[0]:.2f}–{wilson(tp, tp + fn)[1]:.2f}]"
              f"       {p:.2f} [{wilson(tp, tp + fp)[0]:.2f}–{wilson(tp, tp + fp)[1]:.2f}]        {r + tn / max(1, tn + fp) - 1:.2f}")
    recall = pooled_recall(counts, pool)
    result = dict(decision=decide(recall), pooled_recall=round(recall, 4), kappa=round(k, 4), kappa_by_pair=kappas, disagreements=len(differ), counts=counts,
                  model=lock["model"], prompt=lock["prompt"], thresholds=lock["thresholds"], train_scores_sha256=sha)
    print(f"\nRecall gộp có trọng số {recall:.3f}. " + dict(
        **{"pass": "ĐẠT, rút câu bằng lệnh draw.", "fail": "KHÔNG ĐẠT, chuyển sang phương án dự phòng A."},
        lower="Vùng giữa, lệnh draw sẽ hạ alpha xuống 0,10 và Cần Thơ 0,05.")[result["decision"]])
    path = a.dir / "filter_check.json"
    text = json.dumps(result, ensure_ascii=False, indent=1).encode()
    if path.exists() and path.read_bytes() != text:
        sys.exit(f"{path} đã có kết quả khác, không ghi đè. Tìm nguyên nhân trước.")
    atomic_write(path, text)


# %% Draw
def lowered_thresholds(lock, folder):
    """Thresholds with every alpha 0.05 lower, from the same pilot scores and labels as the lock."""
    y, _, scores, ids = read_pilot(folder / "pilot" / f"{lock['model']}.zip")
    if lock["labels"] != "v1.3":
        sheet = folder / lock["labels"]["file"]
        if digest(sheet.read_bytes()) != lock["labels"]["sha256"]:
            sys.exit(f"{sheet} khác phiếu đã dùng khi khóa")
        y = read_labels(sheet, ids)
    s = scores[lock["prompt"] + "_mean"]
    if any(abs(find_threshold(s, y, ALPHA[d]) - t) > 1e-6 for d, t in lock["thresholds"].items()):
        sys.exit("Không tính lại được ngưỡng đã khóa từ gói pilot")
    return {d: find_threshold(s, y, ALPHA[d] - .05) for d in lock["thresholds"]}


def spread(groups, rng, n):
    """Random part 0..n-1 for each row, as even as possible inside each group and overall."""
    part, k = np.zeros(len(groups), int), 0
    for g in sorted(set(groups)):
        i = rng.permutation(np.flatnonzero(groups == g))
        part[i] = (np.arange(len(i)) + k) % n
        k += len(i)
    return part


def plain(text):
    return re.sub(r"\W+", " ", unicodedata.normalize("NFC", text).lower()).strip()


def repeated(ids, texts, blocked, taken=()):
    """Of ids, those whose text has 30+ characters and equals a blocked text (test, dev, diagnostic) or an earlier train comment."""
    seen, drop = set(blocked) | {plain(texts[i]) for i in taken}, set()
    for i in sorted(ids):
        t = plain(texts[i])
        if len(t) >= 30:
            if t in seen:
                drop.add(i)
            seen.add(t)
    return drop


def draw(a):
    earlier = sorted(a.dir.glob("train_draw*.csv"))
    if bool(earlier) != bool(a.extra):
        sys.exit(f"{earlier[0]} đã có, không rút lại. Muốn rút bổ sung thì thêm --extra" if earlier else "Chưa có train_draw.csv, chưa thể rút bổ sung")
    out = a.dir / (f"train_draw_{len(earlier) + 1}.csv" if earlier else "train_draw.csv")
    before = [r for p in earlier for r in csv.DictReader(open(p, encoding="utf-8-sig"))]
    batches = [int(x) for x in a.batches.split(",")]
    if not (a.dir / "filter_check.json").exists():
        sys.exit("Chưa có filter_check.json, chạy lệnh check trước")
    result, (lock, rows, sha) = json.loads((a.dir / "filter_check.json").read_bytes()), read_scores(a.scores)
    if result["train_scores_sha256"] != sha and not (a.extra and all(result[k] == lock[k] for k in ("model", "prompt", "thresholds"))):
        sys.exit("Gói điểm khác gói đã kiểm tra")       # a top-up may score new videos, but only with the same locked filter
    if result["decision"] == "fail":
        sys.exit("Bộ lọc không đạt kiểm tra FILTER, xem mục 11A của docs/BO_LOC_TRAIN.md")
    thresholds = lock["thresholds"] if result["decision"] == "pass" else lowered_thresholds(lock, a.dir)
    channel = {v["video_id"]: v["channel_id"] for v in map(json.loads, open("meta/videos.jsonl", encoding="utf-8"))}
    used, evaluation = collections.Counter(), set()
    for f in ("test", "dev", "diag_context", "diag_dialect"):
        for r in csv.DictReader(open(f"meta/split/{f}.csv", encoding="utf-8-sig")):
            if f in ("test", "dev"):
                used[r["destination"], channel[r["video_id"]]] += 1
            evaluation.add(r["comment_id"])
    in_train = {r["video_id"] for r in csv.DictReader(open("meta/split/videos_split.csv", encoding="utf-8")) if r["split"] == "train"}
    rows = [r for r in rows if r["video_id"] in in_train]       # videos moved to dev or excluded after scoring (S16)
    if evaluation & {r["comment_id"] for r in rows}:
        sys.exit("Gói điểm có câu test, dev hoặc chẩn đoán")
    taken, per_video = {r["comment_id"] for r in before}, collections.Counter(r["video_id"] for r in before)
    for r in before:
        used[r["destination"], r["channel_id"]] += 1
    candidates, texts = {r["comment_id"] for r in rows if not r["reserved"]} - taken, {}
    for c in map(json.loads, open("clean/comments_clean.jsonl", encoding="utf-8")):
        if c["comment_id"] in candidates or c["comment_id"] in evaluation or c["comment_id"] in taken:
            texts[c["comment_id"]] = c["comment_text"]
    drop = repeated(candidates, texts, {plain(texts[i]) for i in evaluation}, taken)
    print(f"Bỏ {len(drop)} ứng viên từ 30 ký tự trùng văn bản với tập đánh giá hoặc với câu train khác")
    candidates -= drop

    table = []
    print(f"Ngưỡng {'đã khóa' if result['decision'] == 'pass' else 'hạ alpha 0,05'}, seed {a.seed}\nNơi        rút    cao/giữa/thấp    ứng viên cao/giữa/thấp")
    for n_dest, d in enumerate(ASPECT_RATE):
        if a.destinations and d not in a.destinations.split(","):
            continue
        n_before, size = sum(r["destination"] == d for r in before), a.extra or a.train_size
        pool = sorted((r for r in rows if r["destination"] == d and r["comment_id"] in candidates), key=lambda r: r["comment_id"])
        s, rng = np.array([r["score"] for r in pool]), np.random.default_rng([a.seed, n_dest] + [len(earlier)] * bool(earlier))
        tier = np.where(s < threshold(thresholds, d), LOW, np.where(s >= 0, HIGH, MIDDLE))
        videos = sorted({r["video_id"] for r in pool})
        channels = sorted({channel[v] for v in videos})
        video = np.array([videos.index(r["video_id"]) for r in pool])
        limit = int(CHANNEL_SHARE * (n_before + size + EVAL_SIZE))
        chosen = np.flatnonzero(draw_sample(tier, video, np.array([channels.index(channel[v]) for v in videos]), np.array([max(0, VIDEO_CAP - per_video[v]) for v in videos]),
                                            np.array([max(0, limit - used[d, c]) for c in channels]), size, rng))
        t = tier[chosen]
        batch = np.array(batches)[spread(t, rng, len(batches))]
        scratch = (t == LOW) | (spread(t * (BATCHES + 1) + batch, rng, round(1 / FROM_SCRATCH)) == 0)
        n_pool, n_drawn = np.bincount(tier, minlength=3), np.bincount(t, minlength=3)
        for i, k, b, f in zip(chosen, t, batch, scratch):
            r = pool[i]
            table.append(dict(comment_id=r["comment_id"], video_id=r["video_id"], destination=d, channel_id=channel[r["video_id"]], score=round(r["score"], 6),
                              tier=TIER_NAMES[int(k)], n_tier_pool=n_pool[k], n_tier_drawn=n_drawn[k], p_select=round(n_drawn[k] / n_pool[k], 6),
                              seed=a.seed, batch=b, from_scratch=int(f), selection_strategy="STRATIFIED"))
        print(f"{d:9s} {len(chosen):5d}    {'/'.join(map(str, n_drawn)):15s}  {'/'.join(map(str, n_pool))}" + (f"   <- THIẾU {size - len(chosen)} câu" if len(chosen) < size else ""))
    text = io.StringIO()
    w = csv.DictWriter(text, list(table[0]))
    w.writeheader()
    w.writerows(sorted(table, key=lambda r: (r["batch"], digest(r["comment_id"].encode()))))    # order inside a batch says nothing about the tier
    b = text.getvalue().encode("utf-8-sig")
    atomic_write(out, b)
    print(f"Mỗi lô: {dict(sorted(collections.Counter(int(r['batch']) for r in table).items()))}\n{out}  sha256 {digest(b)}")


# %% Forecast
def forecast(a):
    """GOLD aspects from the comments actually drawn and the aspect rates measured on FILTER.

    High-tier rates are reweighted by how much of each video was drawn, because FILTER is not capped per video, then shrunk
    towards the pooled rate with the weight of 8 comments (4 for the other rates). Aspects per comment come from the pilot KEY.
    """
    ids = sorted(t["data"]["comment_id"] for t in json.loads((a.dir / "tasks_filter_580.json").read_text(encoding="utf-8")))
    first, second, _ = read_annotators(a.exports, ids)
    y, differ = first.copy(), np.flatnonzero(first != second)
    y[differ] = read_labels(a.adjudicated, [ids[i] for i in differ])
    lock, rows, _ = read_scores(a.scores)
    by_id, (data, _) = {r["comment_id"]: r for r in rows}, read_bundle(a.dir / "vitravel_input.json.gz")
    table = [r for p in sorted(a.dir.glob("train_draw*.csv")) for r in csv.DictReader(open(p, encoding="utf-8-sig"))]
    s, dest, video = (np.array([by_id[i][k] for i in ids]) for k in ("score", "destination", "video_id"))
    low = s < np.array([threshold(lock["thresholds"], d) for d in dest])
    high, middle = s >= 0, (s < 0) & ~low
    pooled, key = [y[k].mean() for k in (high, middle, low)] + [y.mean()], np.array([len(v) for v in data["key"].values() if v])
    rng, total = np.random.default_rng(a.seed), 0
    print("Nơi       câu train  có khía cạnh ở tầng cao/giữa/thấp  chung   khía cạnh GOLD, trung vị [5–95%]   P>=2000")
    for d in ASPECT_RATE:
        n = collections.Counter(r["tier"] for r in table if r["destination"] == d)
        in_pool = collections.Counter(r["video_id"] for r in rows if r["destination"] == d and not r["reserved"] and r["score"] >= 0)
        drawn = collections.Counter(r["video_id"] for r in table if r["destination"] == d and r["tier"] == "high")
        m = (dest == d) & high
        w = np.array([drawn[v] / max(1, in_pool[v]) for v in video[m]])
        effective, rate = w.sum() ** 2 / (w ** 2).sum(), (w * y[m]).sum() / w.sum()

        def beta(p, size, prior, k):
            return rng.beta(p * size + prior * k, (1 - p) * size + (1 - prior) * k, a.runs)

        def tier(k, prior):
            g = (dest == d) & k
            return beta(y[g].mean() if g.any() else 0, g.sum(), prior, 4)
        hi, mid, lo, base = beta(rate, effective, pooled[0], 8), tier(middle, pooled[1]), tier(low, pooled[2]), tier(dest == d, pooled[3])
        positive = n["high"] * hi + n["middle"] * mid + n["low"] * lo
        aspects = rng.choice(key, (a.runs, len(key))).mean(1) * (positive + EVAL_SIZE * base)
        total = total + aspects
        q = np.percentile(aspects, [50, 5, 95])
        print(f"{d:9s} {sum(n.values()):6d}     {np.median(hi):.0%} / {np.median(mid):.0%} / {np.median(lo):.0%}                     {np.median(positive) / sum(n.values()):.0%}"
              f"    {q[0]:.0f} [{q[1]:.0f}–{q[2]:.0f}]                     {np.mean(aspects >= 2000):.2f}")
    print("Tổng sáu nơi {:.0f} [{:.0f}–{:.0f}]".format(*np.percentile(total, [50, 5, 95])))


def main():
    q = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    q.add_argument("--dir", type=Path, default=Path("clean/llm_screening"))
    sub = q.add_subparsers(dest="command", required=True)
    c, d, f = sub.add_parser("check"), sub.add_parser("draw"), sub.add_parser("forecast")
    for p in (c, f):
        p.add_argument("exports", nargs="+")
        p.add_argument("--adjudicated", required=p is f, help="filter_lech.csv with the label column filled in")
    f.add_argument("--seed", type=int, default=SEED)
    f.add_argument("--runs", type=int, default=4000)
    d.add_argument("--seed", type=int, default=SEED)
    d.add_argument("--train-size", type=int, default=1750)
    d.add_argument("--extra", type=int, default=0, help="top-up size per destination, after train_draw.csv exists")
    d.add_argument("--destinations", help="comma-separated destination codes, default all")
    d.add_argument("--batches", default="1,2,3,4,5", help="weekly batches that receive the comments")
    for p in (c, d, f):
        p.add_argument("--scores", type=Path, help="default: train_filter.zip in --dir")
    a = q.parse_args()
    a.scores = a.scores or a.dir / "train_filter.zip"
    dict(check=check, draw=draw, forecast=forecast)[a.command](a)


if __name__ == "__main__":
    main()
