"""Kiểm thử offline cho iaa.py: python3 scripts/test_iaa.py"""
import csv
import json
import os
import tempfile

import iaa

TEXT = "Phòng sạch, giá hơi mắc 😅 nhưng view đẹp"


def span(rid, label, s, e, text=TEXT, **attrs):
    out = [{"id": rid, "from_name": "label", "to_name": "text", "type": "labels",
            "value": {"start": s, "end": e, "text": text[s:e], "labels": [label]}}]
    for k, v in attrs.items():
        out.append({"id": rid, "from_name": k, "to_name": "text", "type": "choices",
                    "value": {"start": s, "end": e, "choices": [v]}})
    return out


def rel(a, b):
    return {"from_id": a, "to_id": b, "type": "relation", "direction": "right"}


def tl(**kv):
    out = []
    for k, v in kv.items():
        typ = "textarea" if k in ("note", "dialect_terms") else "choices"
        val = {"text": [v]} if typ == "textarea" else {"choices": v if isinstance(v, list) else [v]}
        out.append({"id": k, "from_name": k, "to_name": "text", "type": typ, "value": val})
    return out


BASE = dict(comment_type="OPINION", sarcasm="NO", dialect_markers="NONE", status="DONE")


def ann(result, user=1, **kw):
    return {"completed_by": user, "result": result, "was_cancelled": False, "lead_time": 30.0,
            "updated_at": kw.get("updated_at", "2026-12-12"), **kw}


def task(cid, anns, text=TEXT, video="V001"):
    return {"id": hash(cid) % 1000, "data": {"comment_id": cid, "video_id": video, "comment_text": text},
            "annotations": anns, "drafts": []}


def full_result():
    """Phòng (ACCOMMODATION, pos) – sạch; giá (PRICE, neg) – hơi mắc; view (SCENERY, pos) – đẹp."""
    r = []
    r += span("a1", "ASPECT", 0, 5, aspect_category="CLEANLINESS", target="SERVICE", aspect_sentiment="positive")
    r += span("o1", "OPINION", 6, 10, link_sentiment="positive")
    r += span("e1", "EVIDENCE", 0, 10)
    r += span("a2", "ASPECT", 12, 15, aspect_category="PRICE", target="SERVICE", aspect_sentiment="negative")
    r += span("o2", "OPINION", 16, 23, link_sentiment="negative")
    r += span("e2", "EVIDENCE", 12, 23)
    s = TEXT.index("view")
    r += span("a3", "ASPECT", s, s + 4, aspect_category="SCENERY", target="DESTINATION", aspect_sentiment="positive")
    r += span("o3", "OPINION", s + 5, s + 8, link_sentiment="positive")
    r += span("e3", "EVIDENCE", s, s + 8)
    r += [rel("o1", "a1"), rel("o1", "e1"), rel("o2", "a2"), rel("o2", "e2"), rel("o3", "a3"), rel("o3", "e3")]
    return r + tl(**BASE)


def close(a, b, eps=1e-3):
    return a is not None and abs(a - b) < eps


def test_kappa_reference_values():
    # Fleiss (1971), ví dụ trên Wikipedia: 10 item, 14 người, 5 nhãn → κ = 0,210
    table = [[0, 0, 0, 0, 14], [0, 2, 6, 4, 2], [0, 0, 3, 5, 6], [0, 3, 9, 2, 0], [2, 2, 8, 1, 1],
             [7, 7, 0, 0, 0], [3, 2, 6, 3, 0], [2, 5, 3, 2, 2], [6, 5, 2, 1, 0], [0, 2, 2, 3, 7]]
    items = [[k for k, n in enumerate(row) for _ in range(n)] for row in table]
    assert close(iaa.fleiss(items), 0.210), iaa.fleiss(items)
    # Cohen: 20 yes-yes, 5 yes-no, 10 no-yes, 15 no-no → κ = 0,4
    pairs = [("y", "y")] * 20 + [("y", "n")] * 5 + [("n", "y")] * 10 + [("n", "n")] * 15
    assert close(iaa.cohen(pairs), 0.4)
    # κ không xác định khi mọi phiếu cùng một nhãn; không có cặp; giá trị thiếu bị bỏ
    assert iaa.cohen([("a", "a")] * 5) is None and iaa.fleiss([["a", "a"]] * 3) is None
    assert iaa.cohen([]) is None and iaa.cohen([(None, "a")]) is None
    assert iaa.fleiss([[None, "a"]]) is None
    assert close(iaa.cohen([("a", "a"), ("b", "b"), (None, "a")]), 1.0)
    # bất đồng hoàn toàn
    assert iaa.cohen([("a", "b"), ("b", "a")]) < 0


def test_matching():
    A = [{"start": 0, "end": 5}, {"start": 6, "end": 10}]
    B = [{"start": 0, "end": 7}]
    # một-một: một vùng B chồng cả hai vùng A chỉ được tính một lần
    assert iaa.max_matching(A, B, lambda x, y: iaa.overlap(iaa.sp(x), iaa.sp(y)) > 0) == 1
    # cực đại: tham lam theo thứ tự sẽ ghép a0-b0 rồi kẹt; Kuhn tìm được 2
    A2, B2 = ["x", "y"], ["p", "q"]
    ok = {("x", "p"), ("x", "q"), ("y", "p")}
    assert iaa.max_matching(A2, B2, lambda a, b: (a, b) in ok) == 2
    # align chọn cặp chồng lấn nhiều nhất
    pairs = iaa.align([{"start": 0, "end": 10}], [{"start": 0, "end": 2}, {"start": 1, "end": 9}])
    assert pairs[0][1]["end"] == 9
    assert iaa.exact_tp([(0, 1), (0, 1), (2, 3)], [(0, 1), (2, 3), (2, 3)]) == 2  # đa tập
    assert iaa.prf(0, 0, 0) == (None, None, None)


def test_parse_full_and_emoji_offsets():
    # Label Studio dùng chỉ số UTF-16: emoji 😅 chiếm 2 đơn vị → vùng sau emoji lệch 1 so với Python
    s = TEXT.index("view")
    res = full_result()
    for r in res:
        v = r.get("value", {})
        if v.get("start", -1) >= s:
            v["start"] += 1
            v["end"] += 1
    rec, issues = iaa.parse_annotation(task("C1", []), ann(res))
    assert issues == [], issues
    view = [g for g in rec["regions"].values() if g["kind"] == "ASPECT" and g["aspect_category"] == "SCENERY"][0]
    assert TEXT[view["start"]:view["end"]] == "view"
    assert rec["has_aspect"] and rec["comment_type"] == "OPINION"
    assert len(iaa.tuples(rec)) == 3 and len(iaa.links(rec)) == 3


def test_parse_lenient_errors():
    r = span("a1", "ASPECT", 0, 5, target="SERVICE")  # thiếu category và sentiment
    r += span("o1", "OPINION", 6, 10)  # thiếu link_sentiment, không nối gì
    r += span("x", "ASPECT", 0, 3, text="ZZZ")  # văn bản không có trong comment
    r += span("w", "EVIDENCE", 11, 12)  # chỉ có dấu cách → rỗng sau khi bỏ khoảng trắng
    r += [rel("o1", "ghost"), rel("a1", "a1")]
    r += tl(sarcasm="MAYBE", status="NEEDS_ADJUDICATION", comment_type="QUESTION")  # thiếu dialect
    rec, issues = iaa.parse_annotation(task("C1", []), ann(r))
    codes = {c for c, _ in issues}
    for c in ("thieu_aspect_category", "thieu_aspect_sentiment", "thieu_link_sentiment", "span_khong_khop",
              "span_rong", "lien_ket_hong", "lien_ket_tu_than", "opinion_thieu_khia_canh", "opinion_thieu_evidence",
              "sai_sarcasm", "thieu_dialect_markers", "phan_xu_thieu_ghi_chu", "question_thieu_question_aspects"):
        assert c in codes, (c, codes)
    a1 = rec["regions"]["a1"]
    assert a1["aspect_category"] is None and a1["target"] == "SERVICE"  # vẫn giữ phần hợp lệ
    assert rec["sarcasm"] is None and rec["dialect_markers"] is None
    # khía cạnh neutral nối thẳng bằng chứng, không có ý kiến: hợp lệ (mục 11.3, 13.6)
    r = span("a1", "ASPECT", 0, 5, aspect_category="ACCOMMODATION", target="SERVICE", aspect_sentiment="neutral")
    r += span("e1", "EVIDENCE", 0, 10) + [rel("a1", "e1")] + tl(**{**BASE, "comment_type": "INFORMATION"})
    _, issues = iaa.parse_annotation(task("C1", []), ann(r))
    assert issues == [], issues
    # thuộc tính gắn nhầm loại vùng (link_sentiment trên ASPECT) chỉ là cảnh báo, không làm mất nhãn
    r = full_result()
    r.append({"id": "a1", "from_name": "link_sentiment", "type": "choices",
              "value": {"start": 0, "end": 5, "choices": ["positive"]}})
    _, issues = iaa.parse_annotation(task("C1", []), ann(r))
    assert [c for c, _ in issues] == ["thuoc_tinh_sai_vung"]


def test_schema_issues_use_project_validator():
    assert iaa.schema_issues(task("C1", []), ann(full_result()), {"V001"}) == []
    bad = [x for x in full_result() if not (x.get("id") == "o1" and x.get("from_name") == "link_sentiment")]
    out = iaa.schema_issues(task("C1", []), ann(bad), {"V001"})
    assert out and out[0][1] == "export_that_bai"
    r = full_result()
    for x in r:  # aspect positive nhưng link negative → 11.3
        if x.get("id") == "o1" and x.get("from_name") == "link_sentiment":
            x["value"]["choices"] = ["negative"]
    assert any(code == "validator_11.3" for _, code, _ in iaa.schema_issues(task("C1", []), ann(r), {"V001"}))


def write(d, name, tasks):
    p = os.path.join(d, name)
    with open(p, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False)
    return p


def test_load_edge_cases():
    with tempfile.TemporaryDirectory() as d:
        empty = tl(**{**BASE, "comment_type": "OTHER"})
        a = write(d, "A.json", [task("C1", [ann(full_result())]), task("C2", [ann(empty)]),
                                task("C3", [ann(empty)]), task("C9", [ann(empty)])])
        b = write(d, "B.json", [
            task("C1", [ann(empty, user=2, updated_at="2026-12-10"), ann(full_result(), user=2, updated_at="2026-12-14")]),
            task("C2", []),  # chưa nộp
            task("C3", [ann(empty, user=2, was_cancelled=True)]),  # lượt bị hủy = chưa nộp
            task("C9", [ann(empty, user=2)], text="văn bản khác"),  # lệch văn bản giữa hai tệp
        ])
        multi = write(d, "M.json", [task("C1", [ann(full_result(), user=7), ann(empty, user=8)])])
        R, info, issues = iaa.load([a, b, multi], exclude={"C3"})
        assert set(R) == {"A", "B", "M:7", "M:8"}, set(R)
        assert R["B"]["C1"]["has_aspect"]  # lượt cập nhật sau cùng
        assert "C3" not in info and "C2" not in R["B"] and "C9" not in R["B"]
        codes = {(w, c, code) for w, c, _, code, _ in issues}
        assert ("B", "C1", "nhieu_luot_mot_nguoi") in codes
        assert ("B", "C2", "chua_nop") in codes
        assert ("B", "C9", "van_ban_khac_giua_cac_tep") in codes
        assert ("M:8", "C1", "validator_9.2") not in codes  # OTHER không có khía cạnh: hợp lệ


def test_renamed_category():
    """Mã SERVICE của v1.3 đổi thành SERVICE_QUALITY; target SERVICE và nhóm cấp cao đúng tên v1.4."""
    assert iaa.choice_values("aspect_category", {"choices": ["SERVICE"]}) == ["SERVICE_QUALITY"]
    assert iaa.choice_values("question_aspects", {"choices": ["PRICE", "SERVICE"]}) == ["PRICE", "SERVICE_QUALITY"]
    assert iaa.choice_values("target", {"choices": ["SERVICE"]}) == ["SERVICE"]
    assert not set(iaa.CATEGORY_GROUP.values()) & iaa.TARGETS and set(iaa.CATEGORY_GROUP) == iaa.CATEGORIES


def test_end_to_end():
    with tempfile.TemporaryDirectory() as d:
        same = [task("C1", [ann(full_result())]), task("C2", [ann(tl(**{**BASE, "comment_type": "OTHER"}))])]
        # người C bỏ khía cạnh "view" và đổi category của "Phòng"
        r = [x for x in full_result() if x.get("id") not in ("a3", "o3", "e3")
             and not (x.get("type") == "relation" and "o3" in (x["from_id"], x["to_id"]))]
        for x in r:
            if x.get("id") == "a1" and x.get("from_name") == "aspect_category":
                x["value"]["choices"] = ["ACCOMMODATION"]
        diff = [task("C1", [ann(r)]), task("C2", [ann(tl(**{**BASE, "comment_type": "OTHER"}))])]
        paths = [write(d, "A.json", same), write(d, "B.json", same), write(d, "C.json", diff)]
        vid = os.path.join(d, "videos.jsonl")
        with open(vid, "w") as f:
            f.write(json.dumps({"video_id": "V001", "destination": "DALAT"}) + "\n")
        out = os.path.join(d, "out")
        iaa.main(paths + ["--videos", vid, "--out", out])
        res = json.load(open(os.path.join(out, "iaa.json"), encoding="utf-8"))
        ab = res["overall"]["pairs"]["A~B"]
        assert ab["spans"]["Bộ đầy đủ|exact"]["F1"] == 1.0 and ab["spans"]["Liên kết|exact"]["F1"] == 1.0
        ac = res["overall"]["pairs"]["A~C"]
        assert close(ac["spans"]["Khía cạnh (cả hai loại)|exact"]["F1"], 2 * 2 / (3 + 2))
        assert ac["spans"]["Bộ đầy đủ|exact"]["tp"] == 1  # chỉ "giá" còn khớp cả bộ
        assert ac["n_aligned"]["aspect_category"] == 2 and ac["agree"]["aspect_category"] == 0.5  # không ép cùng category
        assert ac["n_aligned"]["target"] == 1  # target/sentiment chỉ so trên khía cạnh cùng category
        assert res["overall"]["fields"]["has_aspect"]["unanimous"] == [2, 2]
        assert "DALAT" in res["by_destination"]
        rows = list(csv.DictReader(open(os.path.join(out, "disagreements.csv"), encoding="utf-8-sig")))
        assert rows[0]["comment_id"] == "C1" and rows[0]["rank"] == "1"
        report = open(os.path.join(out, "report.md"), encoding="utf-8").read()
        assert "Nghiệm thu gán thử" in report and "n/a" in report  # κ không xác định khi mọi người cùng nhãn



def test_qualification_against_key():
    sp = lambda e, o: {"Khía cạnh (cả hai loại)|exact": {"F1": e}, "Khía cạnh (cả hai loại)|overlap": {"F1": o}}
    k = lambda t, c, p: {"target": t, "aspect_category": c, "aspect_sentiment": p}
    overall = {"raters": ["A", "B", "KEY"], "pairs": {
        "A~KEY": {"n_comments": 100, "kappa": k(0.9, 0.8, 0.75), "spans": sp(0.65, 0.8)},
        "B~KEY": {"n_comments": 100, "kappa": k(0.9, 0.69, 0.9), "spans": sp(0.9, 0.9)},
        "A~B": {"n_comments": 100, "kappa": k(0, 0, 0), "spans": sp(0, 0)}}}
    rows = {r[0]: r for r in iaa.qualification(overall)}
    assert set(rows) == {"A", "B"}
    assert rows["A"][-2:] == [False, True]  # F1 chính xác 0,65 chưa đạt, chồng lấn 0,80 đạt
    assert rows["B"][-2:] == [False, False]  # κ category 0,69 < 0,70
    assert iaa.qualification({"raters": ["A", "B"], "pairs": {}}) == []

if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("OK", name)
