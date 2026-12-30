"""Kiểm thử offline (giả lập YouTube API): python scripts/test_vitravel_collect.py"""
import argparse
import csv
import os
import tempfile
from unittest.mock import patch

import vitravel_collect as vc


def test_rules():
    keep = ["Đẹp quá", "😍😍😍", "Hello mọi người!", "dep qua di", "Video quay bằng máy gì vậy?",
            "kkkkkk", "Khách sạn này phục vụ quá tệ.", "Tour Phú Quốc bao nhiêu tiền vậy ạ",
            "Taxi điện đi rất êm, bạn gọi hãng ở số 0912 345 678 nhé.",
            # QC 07/12: các kiểu spam_ads loại nhầm (viết lại, không chép bình luận thật)
            "Ráng kiếm tiền sau này về hưu lên Đà Lạt mua nhà", "Nghe nói kênh anh bị tắt kiếm tiền, buồn ghê",
            "anh review casino Phú Quốc đi anh", "Scam tiền ảo thôi", "Cho vay tiền lừa đảo à",
            "Anh ở Cần Thơ, luôn ủng hộ kênh của em nha", "Mình đã đăng ký kênh của em rồi, quay đẹp lắm",
            "Dễ làm mất người đăng ký kênh mình đó"]
    drop = {"Kiếm tiền online tại nhà, inbox ngay!": "spam_ads",
            "Tour Phú Quốc bên mình giá tốt, liên hệ 0912 345 678 đặt tour!": "travel_ad_contact",
            "So beautiful, I want to go there!": "other_language",
            "https://example.com/abc": "link_only", "abcxyz123": "gibberish", "asdfghjkl": "gibberish",
            "Nhớ ghé kênh mình nha mọi người": "spam_ads", "とても綺麗ですね": "other_language",
            "Liên hệ 0912 345 678 để hỗ trợ đặt phòng ạ": "travel_ad_contact",
            "Nhắn Zalo sđt: 0912 345 678 để được hỗ trợ chi tiết nhé!": "travel_ad_contact",
            "Hotline: 0912 345 678. Email: hotel@example.com": "travel_ad_contact",
            "Khách có nhu cầu vay liên hệ 0912 345 678": "spam_ads",
            "Mọi người rảnh ghé kênh mình giao lưu nha": "spam_ads", "Ae ủng hộ kênh mình với": "spam_ads",
            "Hãy theo dõi kênh mình để xem video mới nha": "spam_ads", "Sub chéo đi mọi người": "spam_ads"}
    for t in keep:
        assert vc.removal_reason(t) is None, t
    for t, r in drop.items():
        assert vc.removal_reason(t) == r, (t, vc.removal_reason(t))
    assert vc.mask_pii("gọi 0912.345.678 hoặc a.b@gmail.com") == "gọi [PHONE] hoặc [EMAIL]"
    assert vc.mask_pii("Gọi (+84) 91 234 5678") == "Gọi [PHONE]"
    assert vc.mask_pii("Giá 1.500.000.000 đồng") == "Giá 1.500.000.000 đồng"
    assert vc.mask_pii("@lan-nguyen99 đúng rồi") == "[USER] đúng rồi"
    assert vc.mask_pii("nhé 09.12/ 345 /678") == "nhé [PHONE]"
    assert vc.mask_pii("Dạ 0 chín một hai 345 sáu bảy tám ạ") == "Dạ [PHONE] ạ"
    assert vc.mask_pii("stk 12.34.5678 ACB") == "stk [ACCOUNT] ACB"
    assert vc.mask_pii("facebook: Ten Vi Du / xem https://fb.com/a") == "facebook: [USER] / xem [LINK]"
    for keep in ("ngày 03/05/2024 - 15 người", "giá 700.000 đến 900.000", "từ 08 giờ 30 đến 10 giờ", "đặt qua agoda.com"):
        assert vc.mask_pii(keep) == keep
    assert vc.mask_description("Đi chơi\nTài khoản : A 0123\nHết") == "Đi chơi\n[ACCOUNT]\nHết"
    assert vc.parse_duration("PT1H2M3S") == 3723 and vc.parse_duration("PT45S") == 45


def fake_call(self, endpoint, cost, **p):
    used = self.used()
    vc.save_json(vc.QUOTA, {"day": vc.quota_day(), "used": used + cost})
    if endpoint == "search":
        return {"items": [{"id": {"videoId": f"yt{i}"}} for i in range(3)]}
    if endpoint == "videos":
        return {"items": [{"id": v, "snippet": {"publishedAt": f"202{i}-0{i + 1}-15T00:00:00Z", "channelId": f"UC{i}",
                                                "channelTitle": f"Kênh {i}", "title": f"Du lịch Hạ Long {i}",
                                                "description": "mô tả"},
                           "contentDetails": {"duration": "PT30S" if i == 2 else "PT10M"},
                           "statistics": {"commentCount": "5"}} for i, v in enumerate(p["id"].split(","))]}
    if endpoint == "commentThreads":
        if p["videoId"] == "yt1":
            raise vc.ApiError(403, "commentsDisabled")
        c = lambda cid, t: {"id": cid, "snippet": {"textDisplay": t, "publishedAt": "2025-01-01T00:00:00Z"}}
        spam = "Copy dán dài dài dài dài dài dài dài dài dài dài"
        return {"items": [
            {"snippet": {"totalReplyCount": 2, "topLevelComment": c("a1", "Biển đẹp quá, mình tên là Lan")},
             "replies": {"comments": [c("a2", "Đúng rồi")]}},
            {"snippet": {"totalReplyCount": 0, "topLevelComment": c("a3", "Liên hệ 0912345678 nha")}},
            {"snippet": {"totalReplyCount": 0, "topLevelComment": c("a4", spam)}},
            {"snippet": {"totalReplyCount": 0, "topLevelComment": c("a5", spam)}},
            {"snippet": {"totalReplyCount": 0, "topLevelComment": c("a6", "Kiếm tiền online inbox ngay")}}]}
    if endpoint == "comments":  # toàn bộ trả lời của a1
        return {"items": [{"id": "a2", "snippet": {"textDisplay": "Đúng rồi"}},
                          {"id": "a7", "snippet": {"textDisplay": "Đi mùa hè nhé"}}]}
    raise AssertionError(endpoint)


def test_flow():
    cwd = os.getcwd()
    with tempfile.TemporaryDirectory(prefix="vitravel-test-") as workspace, \
            patch.dict(os.environ, {"YT_API_KEY": "x"}), patch.object(vc.Api, "call", fake_call):
        os.chdir(workspace)
        try:
            run_flow()
        finally:
            os.chdir(cwd)


def run_flow():
    ns = argparse.Namespace
    vc.cmd_init(ns())
    vc.cmd_search(ns(dest=["HALONG"], pages=2, keywords=["du lịch"], by_year=None))
    vc.cmd_search(ns(dest=["HALONG"], pages=2, keywords=["du lịch"], by_year=None))  # không tạo dòng trùng
    rows = vc.read_csv(vc.CANDIDATES)
    assert [r["youtube_id"] for r in rows] == ["yt0", "yt1", "yt2"]
    assert "ngắn" in rows[2]["note"]
    assert vc.load_json(vc.QUOTA, {})["used"] == 100 + 1  # 1 trang search (hết nextPageToken), 1 lô videos.list

    for r in rows[:2]:
        r.update(keep="Y", video_type="vlog", data_tier="GOLD")
    vc.write_csv(vc.CANDIDATES, vc.CAND_COLS, rows)
    vc.cmd_finalize(ns())
    videos = vc.read_jsonl(vc.VIDEOS)
    assert [v["video_id"] for v in videos] == ["V001", "V002"]
    assert list(videos[0]) == vc.VIDEO_FIELDS and videos[0]["channel_id"] == "CH001"

    vc.cmd_collect(ns(max_per_video=None, tier="POOL"))  # không có video POOL: không thu gì
    assert not vc.load_json(vc.COLLECTED, {})
    vc.cmd_collect(ns(max_per_video=None, tier=None))
    raw = vc.read_jsonl("raw/yt0.jsonl")
    assert [c["id"] for c in raw] == ["a1", "a2", "a7", "a3", "a4", "a5", "a6"]
    assert vc.load_json(vc.COLLECTED, {})["yt1"]["status"] == "comments_disabled"
    assert vc.read_jsonl(vc.VIDEOS)[0]["collected_date"]

    vc.cmd_clean(ns())
    kept = {c["comment_id"]: c for c in vc.read_jsonl(vc.CLEAN)}
    removed = {r["comment_id"]: r["reason"] for r in vc.read_csv(vc.REMOVED)}
    assert removed == {"C000006": "repeat_in_video", "C000007": "spam_ads"}, removed
    assert kept["C000004"]["comment_text"] == "Liên hệ [PHONE] nha"
    assert kept["C000002"]["parent_comment_id"] == "C000001"
    assert kept["C000001"]["video_title"] == "Du lịch Hạ Long 0"
    review = vc.read_csv(vc.REVIEW)
    assert [r["comment_id"] for r in review] == ["C000001"]
    review[0]["masked_text"] = "Biển đẹp quá, mình tên là [PERSON]"
    vc.write_csv(vc.REVIEW, vc.REVIEW_COLS, review)
    vc.cmd_clean(ns())  # apply-review
    assert vc.read_jsonl(vc.CLEAN)[0]["comment_text"].endswith("[PERSON]")
    assert vc.read_csv(vc.REVIEW) == []
    # dòng đã xem, không cần che (done = x, masked_text trống): không quay lại review, giữ bản che tự động
    vc.write_csv(vc.REVIEW, vc.REVIEW_COLS, [{"comment_id": "C000004", "masked_text": "", "done": "x"}])
    masks = vc.absorb_review(vc.load_ids())
    assert masks["a3"] == "" and len(masks) == 2
    with open(vc.STATS, encoding="utf-8-sig") as f:
        all_row = list(csv.DictReader(f))[-1]
    assert all_row["raw"] == "7" and all_row["kept"] == "5" and all_row["pii_masked"] == "2"
    assert vc.removal_reason("   ") == "empty"

    vc.cmd_qc(ns(score=False, force=False, n=100, seed=1))
    qc = vc.read_csv(vc.QC)
    assert sorted(r["set"] for r in qc) == ["kept"] * 5 + ["removed"]  # repeat_in_video không vào mẫu (DEDUP)
    for r in qc[:-1]:  # dòng cuối chưa chấm: không được tính là đúng
        r["done"] = "x"
    qc[0]["wrong"] = "x"
    qc[2]["aspect"] = "x"
    qc[3]["pii"] = "x"
    vc.write_csv(vc.QC, vc.QC_COLS, qc)
    vc.cmd_qc(ns(score=True))
    score = {(x["destination"], x["set"]): x for x in vc.load_json(vc.QC_SCORE, {})["rows"]}
    assert qc[0]["set"] == "removed" and qc[-1]["set"] == "kept" and qc[2]["set"] == "kept"
    assert score[("HALONG", "kept")]["n"] == 4 and score[("HALONG", "kept")]["unchecked"] == 1
    assert score[("HALONG", "kept")]["aspect"] == 1 and score[("HALONG", "removed")]["wrong"] == 1
    assert score[("ALL", "kept")]["pii"] == 1 and score[("ALL", "removed")]["n"] == 1
    assert score[("ALL", "kept")]["unchecked"] == 1
    assert round(vc.wilson(0, 100)[1], 3) == 0.037  # 0/100 sai: cận trên 3,7%
    assert vc.kappa([(1, 1), (0, 0)]) == 1 and vc.kappa([]) is None

    vc.cmd_recheck(ns(score=False, force=False, share=1.0, seed=1))
    rc = vc.read_csv(vc.RECHECK)
    assert [r["youtube_id"] for r in rc] == ["yt0", "yt1"]  # yt2 chưa được xem: không rút
    rc[0].update(b_keep="Y", b_video_type="VLOG", b_data_tier="POOL")
    rc[1].update(b_keep="N")
    vc.write_csv(vc.RECHECK, vc.RECHECK_COLS, rc)
    vc.cmd_recheck(ns(score=True))
    assert {k: vc.load_json(vc.RECHECK_SCORE, {})[k] for k in ("checked", "keep", "data_tier")} == \
        {"checked": 2, "keep": 1, "data_tier": 1}
    assert vc.load_json(vc.RECHECK_SCORE, {})["kappa_keep"] == 0  # đồng ý 50% đúng bằng mức ngẫu nhiên

    vc.cmd_report(ns())
    vc.cmd_log(ns())
    with open(vc.QC_LOG, "a", encoding="utf-8") as f:
        f.write("- ghi tay\n")
    vc.cmd_log(ns())  # chạy lại: phần tự điền được giữ
    log = open(vc.QC_LOG, encoding="utf-8").read()
    assert "Bất đồng giữ/loại: 1 (50.0%)" in log and "| HALONG | removed | 1 | 1 | 100.0% | 20.7%–100.0% | — | — | 0 |" in log
    assert "Số bình luận che tay: 1" in log  # bản "đã xem, không che" không tính
    assert log.count("- ghi tay") == 1 and log.count("## Ghi chú thủ công") == 1
    vc.cmd_pilot(ns(n=4, max_per_video=3, max_per_channel=None, seed=1))
    pilot = vc.read_jsonl("clean/pilot_4.jsonl")
    assert len(pilot) == 3 and pilot[0]["selection_strategy"] == "STRATIFIED"
    vc.cmd_pilot(ns(n=4, max_per_video=3, max_per_channel=2, seed=1))
    assert len(vc.read_jsonl("clean/pilot_4.jsonl")) == 2
    print("OK")


def test_labelstudio_span():
    import absa_labelstudio as ls
    text = "Rat thich.😘 Đẹp 😍 quá"
    # Label Studio trả chỉ số UTF-16: emoji chiếm 2 đơn vị
    assert ls.resolve_span(text, {"start": 0, "end": 11, "text": "Rat thich.😘"}, "t") == (0, 11)
    assert ls.resolve_span(text, {"start": 13, "end": 16, "text": "Đẹp"}, "t") == (12, 15)
    end = "Rat thich.😘"  # span chạm cuối câu: text[0:12] vẫn khớp nhờ cắt chuỗi tự dừng
    assert ls.resolve_span(end, {"start": 0, "end": 12, "text": end}, "t") == (0, 11)
    # Label Studio gộp hai dấu cách và ghi xuống dòng thành "\n" trong value['text']
    assert ls.resolve_span("đỏ rực  đẹp", {"start": 0, "end": 11, "text": "đỏ rực đẹp"}, "t") == (0, 11)
    assert ls.resolve_span("ak\nLâu 😋", {"start": 0, "end": 6, "text": "ak\\nLâu"}, "t") == (0, 6)
    # bản import qua API: thuộc tính theo vùng không có start/end, chỉ trùng id vùng
    task = {"data": {"comment_id": "C1", "video_id": "V1", "comment_text": "video hay"}}
    res = [{"id": "a", "type": "labels", "from_name": "label", "value": {"start": 0, "end": 5, "text": "video", "labels": ["ASPECT"]}},
           {"id": "a", "type": "choices", "from_name": "aspect_category", "value": {"choices": ["VIDEO_QUALITY"]}},
           {"id": "a", "type": "choices", "from_name": "target", "value": {"choices": ["VIDEO"]}},
           {"id": "a", "type": "choices", "from_name": "aspect_sentiment", "value": {"choices": ["positive"]}},
           {"id": "t", "type": "choices", "from_name": "comment_type", "value": {"choices": ["VIDEO_OPINION"]}}]
    rec, meta, _ = ls.convert_task(task, {"result": res})
    assert rec["aspect_sentiment"][0]["aspect_category"] == "VIDEO_QUALITY" and meta["comment_type"] == "VIDEO_OPINION"


if __name__ == "__main__":
    test_rules()
    test_labelstudio_span()
    test_flow()
