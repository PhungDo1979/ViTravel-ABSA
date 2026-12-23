"""Hồ sơ mô tả và danh sách kiểm tra nội bộ. Chạy python3 audit.py, không sửa split."""
import csv
import hashlib
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from absa_labelstudio import convert_task, pick_annotation
from split_gold import groups, norm
from validate_absa import CATEGORIES, find_dialect_terms, DIALECT_LEXICON

# Dò ứng viên theo từ, không dự đoán cực tính, không loại câu khi không trúng.
TERMS = {
    "OVERALL": "đáng đi|đáng đến|quay lại|nên đi|chuyến đi|đáng ghé|đáng du lịch",
    "SCENERY": "phong cảnh|cảnh|view|hoàng hôn|hùng vĩ|thơ mộng|phong canh|bình minh",
    "WEATHER": "thời tiết|khí hậu|lạnh|nóng|nắng|mưa|sương mù|bão|tuyết|rét|thoi tiet",
    "ENVIRONMENT": "rác|ô nhiễm|nước đục|không khí|trong lành|nước thải|ồn ào|khói bụi",
    "ATTRACTION": "tham quan|chợ nổi|khu vui chơi|chợ đêm|nhà thờ|di tích|vinwonders|chùa|dinh|đền",
    "TRANSPORT": "xe|tàu|đường|đi lại|phà|cano|ca nô|cáp treo|grab|đậu xe|gửi xe|máy bay",
    "LOCATION": "vị trí|gần|xa|trung tâm|tọa lạc|cách|địa chỉ|[0-9]+ ?km",
    "ACCOMMODATION": "phòng|homestay|khách sạn|resort|hotel|lưu trú|nghỉ dưỡng|khach san",
    "CLEANLINESS": "(?:phòng|khách sạn|hotel|ks|homestay|resort|nhà tắm).{0,48}\\b(?:sạch|bẩn|dơ|hôi|mốc|dơ dáy)|ga giường|chăn ga|dọn phòng|vệ sinh phòng|rệp giường",
    "FACILITIES": "wifi|wi-fi|hồ bơi|bể bơi|điều hòa|điều hoà|máy lạnh|thang máy|nước nóng|tiện nghi|bồn tắm",
    "FOOD": "ngon|món|bún|hải sản|ẩm thực|đồ ăn|quán ăn|bánh|tươi|nhậu|quán cà phê",
    "SERVICE_QUALITY": "phục vụ|nhân viên|thái độ|hướng dẫn viên|người bán|lễ tân|chủ quán|tài xế|phuc vu",
    "PRICE": "giá|đắt|rẻ|mắc|chặt chém|chi phí|đáng tiền|bao nhiêu tiền|[0-9]+ ?(?:k|ngàn|nghìn|triệu|đ)",
    "ACTIVITY": "trải nghiệm|lặn|tắm biển|chèo|trekking|leo núi|săn mây|chụp hình|chụp ảnh|câu cá",
    "SAFETY": "nguy hiểm|an toàn|trộm|cướp|móc túi|lừa đảo|tai nạn|sạt lở|nước xiết|lừa khách|chạy ẩu|an ninh|đuối nước",
    "CROWDING": "đông đúc|đông quá|đông người|chen|xếp hàng|vắng|quá tải|đông khách|đông nghẹt",
    "LOCAL_CULTURE": "người dân|dân địa phương|văn hóa|văn hoá|phong tục|lễ hội|hiếu khách|bản sắc|đờn ca",
    "VIDEO_QUALITY": "clip|video|quay|dựng|nhạc nền|âm thanh|thuyết minh|review|giọng đọc|hình ảnh",
}
assert set(TERMS) == CATEGORIES
PAT = {k: re.compile(r"\b(?:" + v + r")\b") for k, v in TERMS.items()}


def read_csv(name):
    with (ROOT / name).open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def rows(name):
    with (ROOT / name).open(encoding="utf-8") as f:
        for line in f:
            yield json.loads(line)


def save(path, header, data):
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header.split())
        w.writerows(data)


def rank(cid):
    return hashlib.sha256(("RC-20261221/" + cid).encode()).digest()


def main():
    private = ROOT / "clean/kiem_tra_rc"
    private.mkdir(exist_ok=True)
    split = {v["video_id"]: v for v in read_csv("meta/split/videos_split.csv")}
    train = {k: v["destination"] for k, v in split.items() if v["split"] == "train"}
    held = {v["group"] for v in split.values() if v["split"] != "train"}
    assert not any(split[k]["group"] in held for k in train)
    fixed = [x for f in ["dev", "test", "diag_context", "diag_dialect", "human_perf"]
             for x in read_csv("meta/split/" + f + ".csv")]
    assert not set(train).intersection(x["video_id"] for x in fixed)
    pilot = {r["comment_id"] for r in rows("clean/pilot_300.jsonl")}
    old = {r["comment_id"] for r in rows("clean/do_ty_le/mau_train.jsonl")}
    ban = pilot | old | {x["comment_id"] for x in fixed}
    counts, excluded, raw = defaultdict(Counter), Counter(), Counter()
    dialect, hits, pool = defaultdict(Counter), defaultdict(list), defaultdict(list)
    meta = {x["video_id"]: x for x in rows("meta/videos.jsonl")}
    assert set(split) == {v for v in meta if meta[v]["data_tier"] == "GOLD"}
    other = {v for v in meta if v not in split and meta[v]["video_type"] == "ACCOMMODATION_REVIEW"}
    other_hits, other_n = Counter(), Counter()
    check = []
    test_ids = {x["comment_id"] for x in read_csv("meta/split/test.csv")}
    for c in rows("clean/comments_clean.jsonl"):
        v = c["video_id"]
        if v in split:
            check.append({k: c[k] for k in ("video_id", "video_title", "comment_text", "comment_id")})
    g = groups(split, check)
    conflicts = {g[v] for v in train} & {g[v] for v in split if v not in train}
    blocked = {v for v in train if g[v] in conflicts}
    titles = {c["video_id"]: norm(c["video_title"]) for c in check}
    texts = defaultdict(set)
    for c in check:
        txt = norm(c["comment_text"])
        if len(txt) >= 30:
            texts[c["video_id"]].add(txt)
    for c in check:
        if c["comment_id"] in test_ids:
            for v in sorted(blocked):
                if norm(c["comment_text"]) in texts[v]:
                    print("Trùng test", v, c["video_id"], c["comment_id"])
    for v in sorted(blocked):
        for w in split:
            if w not in train and g[v] == g[w]:
                print(v, w, "trùng tiêu đề", titles[v] == titles[w],
                      "số câu dài trùng", len(texts[v] & texts[w]))
    quarantine = Counter()
    for c in rows("clean/comments_clean.jsonl"):
        v, cid = c["video_id"], c["comment_id"]
        hotel = meta[v]["video_type"] == "ACCOMMODATION_REVIEW"
        if v in other or v in train:
            s = unicodedata.normalize("NFC", c["comment_text"]).lower()
            found = {k for k, p in PAT.items() if p.search(s)}
            if hotel and re.search(r"\b(?:sạch|bẩn|dơ|mốc|hôi|bụi|vệ sinh)\b", s):
                found.add("CLEANLINESS")
            if v in other:
                other_n[v] += 1
                other_hits[v] += bool(found & {"CLEANLINESS", "FACILITIES"})
        if v not in train or cid in pilot:
            continue
        d = train[v]
        raw[d] += 1
        if cid in ban:
            excluded[d] += 1
            continue
        if v in blocked:
            quarantine[d] += 1
            continue
        counts[d][v] += 1
        pool[d].append((cid, v))
        for k in found:
            hits[d, k].append((cid, v))
        dialect[d].update(set(DIALECT_LEXICON[t] for t in find_dialect_terms(s)))
    save(private/"pool_luu_tru.csv", "destination video_id channel_id hits available",
         [[meta[v]["destination"], v, meta[v]["channel_id"], other_hits[v], other_n[v]]
          for v in sorted(other, key=lambda v: (meta[v]["destination"], -other_hits[v], v)) if other_hits[v]])
    key = Counter()
    summary = Counter()
    spaces = Counter()
    for task in json.loads((ROOT / "pilot/exports/KEY.json").read_text(encoding="utf-8")):
        r = convert_task(task, pick_annotation(task))[0]
        aspects = r["aspect_sentiment"]
        key.update(a["aspect_category"] for a in aspects)
        summary.update(a["sentiment"] for a in aspects)
        if aspects:
            summary["has"] += 1
            summary["multi"] += len(aspects) > 1
            summary["only_video"] += all(a["target"] == "VIDEO" for a in aspects)
        for field in ["aspect_sentiment", "opinion_spans", "evidence_spans"]:
            for x in r[field]:
                s = x.get("text", x.get("aspect_text"))
                spaces[field] += int(s.strip() != s)
    print("KEY", sum(key.values()), "tràn khoảng trắng", spaces)
    print("Theo mã", key, summary)
    profile, matrix, audit, sources = [], [], [], []
    for d in sorted(pool):
        cap = sum(min(n, 150) for n in counts[d].values())
        profile.append([d, len(counts[d]), raw[d], excluded[d], quarantine[d], len(pool[d]), cap,
                        *[dialect[d][k] for k in ("NORTH", "CENTRAL", "SOUTH")]])
        n = 200 if d == "CANTHO" else 100
        chosen = set()
        for cid, v in sorted(pool[d], key=lambda x: rank(x[0]))[:n]:
            chosen.add(cid)
            audit.append([cid, v, d, "RANDOM", n, len(pool[d])])
        for k in sorted(PAT, key=lambda k: (key[k], k)):
            bucket = hits[d, k]
            videos = Counter(v for cid, v in bucket)
            channels = {split[v]["channel_id"] for v in videos}
            matrix.append([d, k, key[k], len(bucket), len(videos), len(channels),
                           sum(min(150, x) for x in videos.values())])
            sources += [[d, k, v, split[v]["channel_id"], count, counts[d][v]]
                        for v, count in videos.most_common(3)]
            if key[k] > 3:
                continue
            # Mỗi mã tối đa một ca trên mỗi video trong nhóm chẩn đoán.
            used = set()
            for cid, v in sorted(bucket, key=lambda x: rank(x[0])):
                if v in used or cid in chosen:
                    continue
                used.add(v)
                chosen.add(cid)
                audit.append([cid, v, d, k, "", ""])
                if len(used) == 6:
                    break
    assert len({r[0] for r in audit}) == len(audit)
    assert all(r[0] not in ban and r[1] in train and r[1] not in blocked for r in audit)
    save(HERE/"kho_train.csv", "destination videos after_pilot reserved quarantine available cap150 NORTH CENTRAL SOUTH", profile)
    save(HERE/"tin_hieu.csv", "destination category key_global hits videos channels cap150", matrix)
    save(private/"nguon.csv", "destination category video_id channel_id hits available", sources)
    # Chia lô theo thứ tự rút RANDOM và xáo độc lập tập có chủ đích.
    batches = {}
    for d in sorted(pool):
        random_ids = [x[0] for x in audit if x[2] == d and x[3] == "RANDOM"]
        focus_ids = sorted((x[0] for x in audit if x[2] == d and x[3] != "RANDOM"),
                           key=lambda x: rank("focus" + x))
        for i, cid in enumerate(random_ids):
            batches[cid] = "IAA" if i < 20 else "FILTER"
        for i, cid in enumerate(focus_ids):
            batches[cid] = "CALIBRATE" if i < 10 else "DIAGNOSTIC"
    print("Lô", Counter(batches.values()))
    print("Sức chứa sau tách riêng lô kiểm tra")
    for d in sorted(pool):
        remaining = Counter(v for cid, v in pool[d] if cid not in batches)
        print(d, sum(min(150, n) for n in remaining.values()))
    save(private/"thiet_ke.csv", "comment_id video_id destination arm n N batch",
         [r + [batches[r[0]]] for r in audit])
    save(private/"mu.csv", "comment_id video_id", [r[:2] for r in sorted(audit, key=lambda x: rank("blind" + x[0]))])
    print("Kiểm tra", Counter(r[3] for r in audit))


if __name__ == "__main__":
    main()
