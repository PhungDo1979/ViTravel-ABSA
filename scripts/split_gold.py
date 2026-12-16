#!/usr/bin/env python3
"""Chia GOLD theo video và rút test, dev, 2 tập chẩn đoán, mẫu đo hiệu năng người (hướng dẫn 2.4.1, 2.4.5, 13.4, 14.5, 16.2).

    python3 scripts/split_gold.py                 # chia và rút lần đầu, ghi meta/split/
    python3 scripts/split_gold.py --add-new       # video GOLD mới (vd. Phú Quốc) vào train, không rút lại

- Chia theo video_id 70/10/20 số video, phân tầng destination × video_type; video cùng kênh trùng tiêu đề
  hoặc có chung bình luận dài được xếp cùng tập.
- Test 500 và dev 250 mỗi điểm đến, ngẫu nhiên tự nhiên (test phân tầng theo video_type), không lấy câu pilot.
- Tập chẩn đoán ngữ cảnh 100–150/điểm đến và phương ngữ 150–200/miền: lấy thêm từ video test, gán kép.
- Mỗi video tối đa 150 câu trên mọi tập đã rút. Mẫu hiệu năng người: 100 câu test/điểm đến, trải theo video.
Đầu ra chỉ có mã (không có văn bản), được phép đưa lên git. Kết quả đã khóa: chạy lại sẽ dừng.
"""
import argparse
import csv
import hashlib
import json
import os
import random
import re
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from validate_absa import dialect_label, find_dialect_terms  # noqa: E402
from vitravel_collect import norm, read_jsonl  # noqa: E402

VIDEOS, CLEAN, PILOT, OUT = "meta/videos.jsonl", "clean/comments_clean.jsonl", "clean/pilot_300.jsonl", "meta/split"
SHARE = {"test": 0.20, "dev": 0.10, "train": 0.70}
N_TEST, N_DEV, N_TRAIN, N_HUMAN, CAP = 500, 250, 1750, 100, 150
CTX_MIN, CTX_MAX, DIA_MIN, DIA_MAX = 100, 150, 150, 200
# sức chứa tối thiểu: test 500 + ngữ cảnh 150 + phần phương ngữ + dư; dev 250 + dư; train ≥ 1.750
NEED = {"test": 760, "dev": 300, "train": N_TRAIN}
VT = {}
# bình luận có khả năng cần ngữ cảnh (16.2): từ chỉ định, mốc thời gian, mốc thời gian trong video, hoặc rất ngắn
CTX_RE = re.compile(r"(ở đây|chỗ này|nơi này|quán này|chỗ đó|ở đó|bên này|bên đó|cái này|cái đó|chỗ kia|đây|đó|kia|"
                    r"hôm qua|hôm nay|năm ngoái|năm nay|tháng trước|tuần trước|dạo này|bây giờ|lúc nãy|"
                    r"\b\d{1,2}:\d{2}\b)", re.I)


def needs_context(text):
    t = norm(text)
    return bool(CTX_RE.search(t)) or (len(re.findall(r"\w+", t)) >= 2 and len(t) <= 30)


def groups(videos, comments):
    """Union-find: cùng kênh + cùng tiêu đề, hoặc chung một bình luận ≥ 30 ký tự."""
    parent = {v: v for v in videos}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        parent[find(a)] = find(b)

    first = {}
    for c in comments:
        title = (videos[c["video_id"]]["channel_id"], norm(c.get("video_title", "")))
        for key in (("t",) + title, ("c", videos[c["video_id"]]["destination"], norm(c["comment_text"])) if len(norm(c["comment_text"])) >= 30 else None):
            if key:
                if key in first:
                    union(first[key], c["video_id"])
                else:
                    first[key] = c["video_id"]
    return {v: find(v) for v in videos}


def assign(dest_videos, grp, slots, rnd):
    """Xếp nhóm video vào test/dev/train theo sức chứa (số câu rút được, mỗi video ≤ CAP), lần lượt theo video_type."""
    members = defaultdict(list)
    for v in dest_videos:
        members[grp[v["video_id"]]].append(v["video_id"])
    by_type = defaultdict(list)
    for g, vs in members.items():
        by_type[Counter(VT[v] for v in vs).most_common(1)[0][0]].append(g)
    for t in by_type:
        rnd.shuffle(by_type[t])
    order = []
    while any(by_type.values()):  # xen kẽ các loại video
        for t in sorted(by_type):
            if by_type[t]:
                order.append(by_type[t].pop())
    total = sum(slots[v] for v in sum(members.values(), []))
    target = {"test": NEED["test"], "dev": NEED["dev"], "train": max(1, total - NEED["test"] - NEED["dev"])}
    have, split = Counter(), {}
    for g in order:
        s = max(target, key=lambda k: (target[k] - have[k]) / target[k])
        for v in members[g]:
            split[v] = s
        have[s] += sum(slots[v] for v in members[g])
    return split, have


def draw(pool, quota, used, per_video, rnd, strata=None):
    """Lấy ngẫu nhiên tự nhiên, mỗi video ≤ CAP; strata: hàm phân tầng, chia quota theo tỷ lệ số câu còn lấy được."""
    pool = [c for c in pool if c["comment_id"] not in used]
    rnd.shuffle(pool)
    buckets = defaultdict(list)
    for c in pool:
        buckets[strata(c) if strata else ""].append(c)
    avail = {k: sum(1 for _ in b) for k, b in buckets.items()}
    tot = sum(avail.values()) or 1
    want = {k: quota * n / tot for k, n in avail.items()}
    alloc = {k: int(w) for k, w in want.items()}
    for k in sorted(want, key=lambda k: alloc[k] - want[k])[:quota - sum(alloc.values())]:
        alloc[k] += 1
    out = []
    for rest in (False, True):  # lượt 2: bù chỗ thiếu của tầng nhỏ từ tầng khác
        for k, b in buckets.items():
            for c in b:
                if len(out) >= quota or (not rest and sum(1 for x in out if (strata(x) if strata else "") == k) >= alloc[k]):
                    break
                if c["comment_id"] not in used and per_video[c["video_id"]] < CAP:
                    out.append(c)
                    used.add(c["comment_id"])
                    per_video[c["video_id"]] += 1
    return out


def spread(rows, n, rnd):
    """n câu trải đều theo video (14.5)."""
    by = defaultdict(list)
    for r in rows:
        by[r["video_id"]].append(r)
    for b in by.values():
        rnd.shuffle(b)
    vids, out = sorted(by), []
    rnd.shuffle(vids)
    while len(out) < n and any(by.values()):
        for v in vids:
            if by[v] and len(out) < n:
                out.append(by[v].pop())
    return out


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def write(path, rows, cols):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--seed", type=int, default=20261219)
    ap.add_argument("--add-new", action="store_true", help="video GOLD chưa có trong split -> train")
    a = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    vpath = f"{OUT}/videos_split.csv"
    videos = {v["video_id"]: v for v in read_jsonl(VIDEOS) if v["data_tier"] == "GOLD"}

    if a.add_new:
        old = list(csv.DictReader(open(vpath, encoding="utf-8")))
        have = {r["video_id"] for r in old}
        new = [dict(v, group=v["video_id"], split="train") for k, v in sorted(videos.items()) if k not in have]
        write(vpath, old + new, list(old[0]))
        print(f"Thêm {len(new)} video vào train: {', '.join(v['video_id'] for v in new) or '-'}")
        return
    if os.path.exists(vpath):
        sys.exit(f"{vpath} đã có: split đã khóa. Video mới dùng --add-new; không rút lại.")

    pilot = {c["comment_id"] for c in read_jsonl(PILOT)}
    comments = [c for c in read_jsonl(CLEAN) if c["video_id"] in videos]
    grp = groups(videos, comments)
    VT.update({k: v["video_type"] for k, v in videos.items()})
    n_by_video = Counter(c["video_id"] for c in comments)
    free = Counter(c["video_id"] for c in comments if c["comment_id"] not in pilot)
    slots = {k: min(CAP, free[k]) for k in videos}
    dests = sorted({v["destination"] for v in videos.values()})
    by_video = defaultdict(list)
    for c in comments:
        by_video[c["video_id"]].append(c)
    ctx = {c["comment_id"] for c in comments if needs_context(c["comment_text"])}
    dia = {c["comment_id"]: dialect_label(find_dialect_terms(c["comment_text"])) for c in comments}
    all_types = {v["video_type"] for v in videos.values()}
    vtype = lambda c: videos[c["video_id"]]["video_type"]  # noqa: E731

    def attempt(seed):
        split, problems = {}, []
        for d in dests:
            sp, have = assign([v for v in videos.values() if v["destination"] == d], grp, slots, random.Random(f"{seed}{d}"))
            split.update(sp)
            problems += [f"{d} sức chứa {k} {have[k]}/{NEED[k]}" for k in NEED
                         if have[k] < NEED[k] and not (k == "train" and d == "PHUQUOC")]  # Phú Quốc: thêm video vào train
        rnd, used, per_video, sets = random.Random(seed), set(pilot), Counter(), defaultdict(list)
        for d in dests:
            pool = lambda s: [c for v in sorted(split) if split[v] == s and videos[v]["destination"] == d  # noqa: E731
                              for c in by_video[v]]
            test = draw(pool("test"), N_TEST, used, per_video, rnd, vtype)
            sets["test"] += test
            sets["dev"] += draw(pool("dev"), N_DEV, used, per_video, rnd)
            sets["diag_context"] += draw([c for c in pool("test") if c["comment_id"] in ctx], CTX_MAX, used, per_video, rnd)
            sets["human_perf"] += spread(test, N_HUMAN, rnd)
            n = Counter(k for k in sets for c in sets[k] if videos[c["video_id"]]["destination"] == d)
            problems += [f"{d} {k} {n[k]}/{lo}" for k, lo in (("test", N_TEST), ("dev", N_DEV), ("diag_context", CTX_MIN))
                         if n[k] < lo]
        for region in ("NORTH", "CENTRAL", "SOUTH"):
            pool = [c for v in sorted(split) if split[v] == "test" for c in by_video[v] if dia[c["comment_id"]] == region]
            sets["diag_dialect"] += [dict(c, dialect_region=region) for c in draw(pool, DIA_MAX, used, per_video, rnd)]
        missing = all_types - {vtype(c) for c in sets["test"]}
        problems += [f"test thiếu loại video {t}" for t in sorted(missing)]
        return len(problems), -len(sets["diag_dialect"]), split, sets, problems

    # thử 200 seed liên tiếp, giữ seed ít vấn đề nhất (rồi nhiều câu phương ngữ nhất); ghi seed thực dùng
    best = min(((attempt(s), s) for s in range(a.seed, a.seed + 200)), key=lambda x: x[0][:2])
    (_, _, split, sets, problems), a.seed = best

    # bất biến: không video nào ở hai tập, không câu nào ở hai tập rút, không vượt trần, không có câu pilot
    drawn = [c["comment_id"] for k in ("test", "dev", "diag_context", "diag_dialect") for c in sets[k]]
    assert len(drawn) == len(set(drawn)) and not set(drawn) & pilot
    assert all(n <= CAP for n in Counter(c["video_id"] for k in ("test", "dev", "diag_context", "diag_dialect")
                                         for c in sets[k]).values())
    assert {c["comment_id"] for c in sets["human_perf"]} <= {c["comment_id"] for c in sets["test"]}
    assert all(split[c["video_id"]] == "test" for k in ("test", "diag_context", "diag_dialect") for c in sets[k])
    assert all(split[c["video_id"]] == "dev" for c in sets["dev"])

    vrows = [dict(v, group=grp[k], split=split[k]) for k, v in sorted(videos.items())]
    write(vpath, vrows, ["video_id", "destination", "video_type", "channel_id", "published_year", "group", "split"])
    cols = ["comment_id", "video_id", "destination", "video_type", "dialect_region"]
    for k, rows in sets.items():
        write(f"{OUT}/{k}.csv", [dict(c, destination=videos[c["video_id"]]["destination"], video_type=vtype(c))
                                 for c in sorted(rows, key=lambda c: c["comment_id"])], cols)

    # báo cáo
    L = ["# Chia tập GOLD và mẫu rút", "", f"seed `{a.seed}`; script `scripts/split_gold.py`. Không rút lại sau khi khóa.",
         "", "## Video theo tập", "", "| Điểm đến | train | dev | test | Câu có trong video test | Câu trong video dev |",
         "|---|---:|---:|---:|---:|---:|"]
    for d in dests:
        c = Counter(split[k] for k, v in videos.items() if v["destination"] == d)
        nt = sum(n_by_video[k] for k, v in videos.items() if v["destination"] == d and split[k] == "test")
        nd = sum(n_by_video[k] for k, v in videos.items() if v["destination"] == d and split[k] == "dev")
        L.append(f"| {d} | {c['train']} | {c['dev']} | {c['test']} | {nt} | {nd} |")
    L += ["", "## Số câu đã rút", "", "| Điểm đến | test | dev | chẩn đoán ngữ cảnh | hiệu năng người |", "|---|---:|---:|---:|---:|"]
    for d in dests:
        n = {k: sum(1 for c in sets[k] if videos[c["video_id"]]["destination"] == d) for k in sets}
        flag = lambda x, lo: f"{x}" + ("" if x >= lo else " ⚠")  # noqa: E731
        L.append(f"| {d} | {flag(n['test'], N_TEST)} | {flag(n['dev'], N_DEV)} | {flag(n['diag_context'], CTX_MIN)} "
                 f"| {n['human_perf']} |")
    dia = Counter(c["dialect_region"] for c in sets["diag_dialect"])
    L += ["", "Tập chẩn đoán phương ngữ (gợi ý tự động từ từ điển 10.11, người gán xác nhận): " +
          ", ".join(f"{r} {dia[r]}" + ("" if dia[r] >= DIA_MIN else " ⚠ dưới 150, ghi số thật (2.4.5)")
                    for r in ("NORTH", "CENTRAL", "SOUTH")), "",
          "Test theo video_type: " + ", ".join(f"{t} {n}" for t, n in sorted(Counter(map(vtype, sets["test"])).items())),
          "", "Chưa đạt: " + ("; ".join(problems) or "không"),
          "", "## Hash", "", "| Tệp | sha256 |", "|---|---|"]
    for p in (VIDEOS, CLEAN, PILOT, vpath) + tuple(f"{OUT}/{k}.csv" for k in sorted(sets)):
        L.append(f"| `{p}` | `{sha(p)}` |")
    open(f"{OUT}/README.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
