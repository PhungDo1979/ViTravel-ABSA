#!/usr/bin/env python3
"""Thay video lạc đề trong test, dev, train TRƯỚC khi gán nhãn (S16, 30/12/2026). Chạy đúng một lần.

    python3 scripts/swap_videos.py

- Quy tắc loại: phần lớn bình luận không nói về chuyến đi, địa điểm, dịch vụ, hoặc lộ thông tin trẻ em. Không dùng điểm mô hình.
- Video bị loại giữ GOLD vì có câu pilot, nhưng split = "excluded" nên không rút vào tập nào.
- Câu thay rút ngẫu nhiên bằng hàm draw/spread của split_gold.py, trần 150 câu mỗi video. Các câu khác giữ nguyên.
- Che lại thông tin riêng trong clean/comments_clean.jsonl bằng mask_pii mới, trừ câu pilot vì đã có nhãn theo vị trí ký tự.
"""
import csv
import random
import sys
from collections import Counter, defaultdict

from split_gold import CAP, CLEAN, OUT, PILOT, VIDEOS, draw, groups, spread, write
from vitravel_collect import CANDIDATES, load_ids, mask_description, mask_pii, read_jsonl, write_jsonl, youtube_ids

SEED = 20261230
# (tập, nơi, video bị thay, video lấy câu bù)
SWAPS = [("test", "CANTHO", ["V205", "V214"], ["V164", "V183", "V156", "V160", "V232", "V158", "V178"]),
         ("test", "NHATRANG", ["V844"], ["V845", "V797"]),
         ("test", "HALONG", ["V094"], ["V006", "V027"]),
         ("dev", "CANTHO", ["V163"], ["V234", "V230"])]
DROP_TRAIN = ["V208", "V666"]
COLS = ["comment_id", "video_id", "destination", "video_type", "dialect_region"]


def table(name):
    return list(csv.DictReader(open(f"{OUT}/{name}.csv", encoding="utf-8")))


def main():
    vrows = table("videos_split")
    split = {r["video_id"]: r["split"] for r in vrows}
    if "excluded" in split.values():
        sys.exit("Đã thay video rồi, không chạy lại.")
    rnd = random.Random(SEED)
    videos = {v["video_id"]: v for v in read_jsonl(VIDEOS)}
    pilot = {c["comment_id"] for c in read_jsonl(PILOT)}
    filter_ids = {r["comment_id"] for r in csv.DictReader(open("clean/kiem_tra_rc/thiet_ke.csv", encoding="utf-8-sig"))}
    comments = read_jsonl(CLEAN)
    by_video = defaultdict(list)
    for c in comments:
        by_video[c["video_id"]].append(c)
    sets = {k: table(k) for k in ("test", "dev", "diag_context", "diag_dialect", "human_perf")}
    size = {k: len(v) for k, v in sets.items()}
    gone = {v for s in SWAPS for v in s[2]}
    assert not any(r["video_id"] in gone for k in ("diag_context", "diag_dialect") for r in sets[k])

    used = pilot | filter_ids | {r["comment_id"] for k in sets for r in sets[k]}
    vtype = lambda c: videos[c["video_id"]]["video_type"]  # noqa: E731
    for name, dest, old, new in SWAPS:
        n = sum(r["video_id"] in old for r in sets[name])
        got = draw([c for v in new for c in by_video[v]], n, used, Counter(), rnd, vtype)
        assert len(got) == n and all(videos[v]["destination"] == dest for v in old + new)
        rows = [{"comment_id": c["comment_id"], "video_id": c["video_id"], "destination": dest,
                 "video_type": vtype(c), "dialect_region": ""} for c in got]
        sets[name] = [r for r in sets[name] if r["video_id"] not in old] + rows
        if name == "test":
            n_hp = sum(r["video_id"] in old for r in sets["human_perf"])
            sets["human_perf"] = [r for r in sets["human_perf"] if r["video_id"] not in old] + spread(rows, n_hp, rnd)
        for v in old:
            split[v] = "excluded"
        for v in new:
            split[v] = name
            videos[v]["data_tier"] = "GOLD"
        print(name, dest, f"thay {n} câu:", dict(Counter(c["video_id"] for c in got)))
    split.update(dict.fromkeys(DROP_TRAIN, "excluded"))

    # bất biến
    drawn = [r for k in ("test", "dev", "diag_context", "diag_dialect") for r in sets[k]]
    assert {k: len(v) for k, v in sets.items()} == size
    assert len({r["comment_id"] for r in drawn}) == len(drawn) and not {r["comment_id"] for r in drawn} & (pilot | filter_ids)
    assert max(Counter(r["video_id"] for r in drawn).values()) <= CAP
    assert all(split[r["video_id"]] == ("dev" if k == "dev" else "test") for k in sets for r in sets[k])
    assert {r["comment_id"] for r in sets["human_perf"]} <= {r["comment_id"] for r in sets["test"]}
    live = {v: videos[v] for v, s in split.items() if s != "excluded"}
    g = groups(live, [c for c in comments if c["video_id"] in live])
    new_videos = {v for s in SWAPS for v in s[3]}
    for v in new_videos:
        clash = [u for u in live if g[u] == g[v] and split[u] != split[v]]
        assert not clash, f"{v} trùng nhóm với {clash} ở tập khác"

    # ghi
    for k, rows in sets.items():
        write(f"{OUT}/{k}.csv", sorted(rows, key=lambda r: r["comment_id"]), COLS)
    old_rows = {r["video_id"]: r for r in vrows}
    write(f"{OUT}/videos_split.csv", [dict(old_rows.get(v) or dict(videos[v], group=v), split=s) for v, s in sorted(split.items())],
          list(vrows[0]))
    yt = youtube_ids(load_ids())
    promoted = {yt[v] for v in new_videos}
    lines = open(CANDIDATES, encoding="utf-8", newline="").read().split("\n")  # sửa theo dòng: vài ghi chú có dấu phẩy không nằm trong ngoặc
    for i, line in enumerate(lines):
        if line.split(",")[0] in promoted and ",GOLD," not in line:
            assert line.count(",POOL,") == 1
            lines[i] = line.replace(",POOL,", ",GOLD,")
    open(CANDIDATES, "w", encoding="utf-8", newline="").write("\n".join(lines))
    changed = 0
    for c in comments:
        c["video_description"] = mask_description(c["video_description"])
        if c["comment_id"] not in pilot:
            masked = mask_pii(c["comment_text"])
            changed += masked != c["comment_text"]
            c["comment_text"] = masked
    write_jsonl(CLEAN, comments)
    print(f"Che thêm {changed} bình luận. Tiếp theo: vitravel_collect.py finalize, draw_train.py draw, assign_*.py")


if __name__ == "__main__":
    main()
