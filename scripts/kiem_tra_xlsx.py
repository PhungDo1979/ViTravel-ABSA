"""Gom việc kiểm tra S2, S3, S4, S6 (KE_HOACH_DEN_10-12.md) vào MỘT file Excel để đưa lên Google Sheets, rồi nhập kết quả về.

  python scripts/kiem_tra_xlsx.py export            # tạo screening/ViTravel_Kiem_tra.xlsx
  python scripts/kiem_tra_xlsx.py import FILE.xlsx  # ghi kết quả về clean/qc_sample.csv, clean/review_pii.csv, meta/recheck.csv
Trang S4 không có cột a_* (quyết định người A): người B không thể nhìn thấy. Nhập về chỉ ghi các cột cần điền, khớp theo mã.
Sau import chạy: vitravel_collect.py qc --score, apply-review, recheck --score.
"""
import argparse
import json
import sys
from collections import Counter

from openpyxl import Workbook, load_workbook
from openpyxl.cell.cell import ILLEGAL_CHARACTERS_RE
from openpyxl.styles import Alignment, Font
from openpyxl.worksheet.datavalidation import DataValidation

import vitravel_collect as vc
from screening_xlsx import HEAD, TYPES, YELLOW

OUT = "screening/ViTravel_Kiem_tra.xlsx"
NAME = {"HALONG": "Hạ Long", "SAPA": "Sa Pa", "NHATRANG": "Nha Trang", "DALAT": "Đà Lạt",
        "PHUQUOC": "Phú Quốc", "CANTHO": "Cần Thơ"}
# (mã, điểm đến chính: S2 + S3, điểm đến xem lại: S4) — mục 1 của plan
PEOPLE = [("B1", "HALONG", "NHATRANG"), ("B2", "SAPA", "DALAT"), ("T1", "NHATRANG", "PHUQUOC"),
          ("T2", "DALAT", "CANTHO"), ("N1", "PHUQUOC", "HALONG"), ("N2", "CANTHO", "SAPA")]
S4_COLS = ["youtube_id", "destination", "url", "title", "channel", "b_keep", "b_video_type", "b_data_tier", "b_note"]
# trang: (file, cột, cột điền, khóa, danh sách chọn)
TABS = {"S2 Chấm QC": (vc.QC, vc.QC_COLS, ["wrong", "aspect", "done"], "comment_id",
                       {"wrong": ["x"], "aspect": ["x"], "done": ["x"]}),
        "S3 Che thông tin": (vc.REVIEW, vc.REVIEW_COLS, ["masked_text", "done"], "comment_id", {"done": ["x"]}),
        "S4 Xem lại video": (vc.RECHECK, S4_COLS, ["b_keep", "b_video_type", "b_data_tier", "b_note"], "youtube_id",
                             {"b_keep": ["Y", "N"], "b_video_type": TYPES, "b_data_tier": ["GOLD", "POOL"]})}
S6_TAB, S6_EDIT = "S6 Phú Quốc (N1)", ["so_noi_ve_PQ_tren_20", "chon_len_GOLD"]

GUIDE = """KIỂM TRA DỮ LIỆU ViTravel-ABSA — HẠN: 12:00 THỨ BẢY 06/12
Chỉ điền ô NỀN VÀNG. Không xóa dòng, không sắp xếp, không đổi tên cột. Phân vân: Chèn → Nhận xét, gắn tên chủ nhiệm.
Mỗi bạn chỉ làm đúng các dòng ghi trong bảng dưới. Cột "Còn trống" tự đếm; về 0 là xong.

S2 CHẤM QC (~40 phút) — máy đã loại (set = removed) hoặc giữ (set = kept) bình luận. Kiểm tra máy làm đúng không.
  • wrong = x khi máy SAI: removed mà thật ra là bình luận tiếng Việt thật; kept mà là rác (quảng cáo, rủ sub kênh, chỉ có link, tiếng nước ngoài, vô nghĩa).
    Bình luận ngắn, chỉ emoji, khen vlogger ("Đẹp quá", "😍") vẫn là bình luận thật → giữ là ĐÚNG, không đánh x.
  • aspect = x (chỉ dòng kept) khi bình luận nói về điểm đến: cảnh, đồ ăn, giá, dịch vụ, chỗ ở, đi lại, thời tiết, con người, an ninh, vệ sinh.
  • done = x cho MỌI dòng đã đọc, kể cả dòng đúng.
S3 CHE THÔNG TIN CÁ NHÂN — máy đã che số điện thoại, email. Còn lại có thể có tên người thường hoặc địa chỉ nhà.
  • Cần che: chép NGUYÊN bình luận vào masked_text, thay tên người thường bằng [PERSON], địa chỉ nhà riêng bằng [ADDRESS].
  • Không che (để trống masked_text): tên quán, khách sạn, địa danh, thương hiệu, tên vlogger/kênh, người nổi tiếng.
  • done = x cho MỌI dòng đã xem, dù có che hay không.
S4 XEM LẠI VIDEO (~1 phút/video) — mở url, lướt 3–4 đoạn, đọc ~10 bình luận đầu. Tự quyết định, không hỏi người chọn ban đầu.
  • b_keep = Y nếu đủ cả 4: nói tiếng Việt; tập trung vào điểm đến ở cột destination; có bình luận tiếng Việt; dài hơn 3 phút.
    b_keep = N nếu không, ghi mã lý do vào b_note: NOT_VI, OFF_TOPIC, WRONG_DEST, MULTI_DEST, NO_SPEECH, NO_COMMENTS, DUPLICATE, UNAVAILABLE.
  • Khi Y: b_video_type = loại chiếm hơn nửa video (VLOG, DESTINATION_REVIEW, FOOD_REVIEW, ACCOMMODATION_REVIEW, TRAVEL_GUIDE, CULTURE);
    b_data_tier = GOLD nếu ≥ nửa số bình luận đã đọc nói về điểm đến, POOL nếu chủ yếu nói về người làm video.
  • Phân vân: vẫn chọn, ghi UNSURE + lý do vào b_note.
S6 (chỉ N1, hạn 18:00 thứ Năm 04/12) — đọc 20 bình luận mỗi video, đếm số bình luận nói về Phú Quốc,
  ghi chon_len_GOLD = Y cho tối đa 4 video có ≥ 10/20 (ưu tiên video nhiều bình luận; bỏ video bình luận chủ yếu nói về vlogger).
"""


def text(v):
    return ILLEGAL_CHARACTERS_RE.sub("", v) if isinstance(v, str) else v


def put(ws, row, col, v):
    c = ws.cell(row, col, text(v))
    if isinstance(v, str) and v.startswith("="):
        c.data_type = "s"  # bình luận mở đầu bằng "=" không được thành công thức
    return c


def table(ws, cols, rows, edit, lists, start=1):
    for j, h in enumerate(cols, 1):
        c = ws.cell(start, j, h)
        c.font, c.fill = Font(bold=True), YELLOW if h in edit else HEAD
    for i, r in enumerate(rows, start + 1):
        for j, h in enumerate(cols, 1):
            c = put(ws, i, j, r.get(h) or None)
            if h in edit:
                c.fill = YELLOW
    last = start + len(rows)
    for h, opts in lists.items():
        dv = DataValidation(type="list", formula1='"' + ",".join(opts) + '"', allow_blank=True)
        col = ws.cell(1, cols.index(h) + 1).column_letter
        dv.add(f"{col}{start + 1}:{col}{last}")
        ws.add_data_validation(dv)


def s6_rows():
    cands = [r for r in vc.read_csv(vc.CANDIDATES) if r["destination"] == "PHUQUOC" and r["keep"] == "Y"
             and r["data_tier"] == "POOL"]
    cands = sorted(cands, key=lambda r: -int(r["comment_count"] or 0))[:7]  # 7 ứng viên ở R1
    vid = {y: v for y, v in json.load(open(vc.ID_MAP))["videos"].items()}
    want = {vid[r["youtube_id"]]: r for r in cands}
    first, n = {v: [] for v in want}, Counter()
    for c in vc.read_jsonl(vc.CLEAN):  # bản đã làm sạch, đã che PII (không gửi raw/)
        if c["video_id"] in want:
            n[c["video_id"]] += 1
            if not c["parent_comment_id"] and len(first[c["video_id"]]) < 20:
                first[c["video_id"]].append(c["comment_text"].replace("\n", " "))
    return [(want[v], n[v], first[v]) for v in want]


def cmd_export(args):
    wb = Workbook()
    g = wb.active
    g.title = "Hướng dẫn"
    lines = GUIDE.splitlines()
    for i, line in enumerate(lines, 1):
        g.cell(i, 1, line).font = Font(bold=i == 1, size=14 if i == 1 else 11)
    data = {}
    for tab, (path, cols, edit, _, lists) in TABS.items():
        rows = sorted(vc.read_csv(path), key=lambda r: list(NAME).index(r["destination"]))  # sort ổn định
        data[tab] = rows
        ws = wb.create_sheet(tab)
        table(ws, cols, rows, edit, lists)
        ws.freeze_panes = "A2"
        for j, h in enumerate(cols, 1):
            ws.column_dimensions[ws.cell(1, j).column_letter].width = 70 if h in (
                "text", "comment_text", "masked_text", "title") else 14
            if h in ("text", "comment_text", "masked_text"):
                for row in ws.iter_rows(min_row=2, min_col=j, max_col=j):
                    row[0].alignment = Alignment(wrap_text=True, vertical="top")
        url = cols.index("url") + 1 if "url" in cols else 0
        for i in range(2, len(rows) + 2) if url else ():
            ws.cell(i, url).hyperlink = ws.cell(i, url).value

    def span(tab, d):
        idx = [i + 2 for i, r in enumerate(data[tab]) if r["destination"] == d]
        return f"dòng {idx[0]}–{idx[-1]} ({len(idx)})"

    def left(tab, d):  # số dòng chưa xong của điểm đến d
        _, cols, edit, _, _ = TABS[tab]
        col = lambda h: g.cell(1, cols.index(h) + 1).column_letter  # noqa: E731
        done = "done" if "done" in cols else "b_keep"
        return f"=COUNTIFS('{tab}'!{col('destination')}:{col('destination')},\"{d}\",'{tab}'!{col(done)}:{col(done)},\"\")"

    r0 = len(lines) + 2
    head = ["Mã", "Tên (CN điền)", "S2 Chấm QC", "S3 Che thông tin", "Điểm đến chính", "S4 Xem lại video",
            "Điểm đến xem lại", "Còn trống S2", "Còn trống S3", "Còn trống S4"]
    for j, h in enumerate(head, 1):
        c = g.cell(r0, j, h)
        c.font, c.fill = Font(bold=True), HEAD
    for i, (code, main, other) in enumerate(PEOPLE, r0 + 1):
        vals = [code, None, span("S2 Chấm QC", main), span("S3 Che thông tin", main), NAME[main],
                span("S4 Xem lại video", other), NAME[other],
                left("S2 Chấm QC", main), left("S3 Che thông tin", main), left("S4 Xem lại video", other)]
        for j, v in enumerate(vals, 1):
            g.cell(i, j, v)
        g.cell(i, 2).fill = YELLOW
    for j, w in enumerate([6, 18, 20, 20, 15, 20, 15, 13, 13, 13], 1):
        g.column_dimensions[g.cell(1, j).column_letter].width = w

    ws = wb.create_sheet(S6_TAB)
    s6 = s6_rows()
    cols = ["youtube_id", "title", "video_type", "year", "binh_luan_sach"] + S6_EDIT
    table(ws, cols, [{"youtube_id": r["youtube_id"], "title": r["title"], "video_type": r["video_type"],
                      "year": r["published"][:4], "binh_luan_sach": n} for r, n, _ in s6],
          S6_EDIT, {"chon_len_GOLD": ["Y", "N"]})
    row = len(s6) + 3
    for r, _, first in s6:
        ws.cell(row, 1, f"{r['youtube_id']} — {r['title']}").font = Font(bold=True)
        for k, t in enumerate(first, 1):
            put(ws, row + k, 1, k)
            put(ws, row + k, 2, t)
        row += len(first) + 2
    ws.column_dimensions["A"].width, ws.column_dimensions["B"].width = 14, 90
    wb.save(OUT)
    print(f"Đã tạo {OUT}: " + ", ".join(f"{t} {len(r)} dòng" for t, r in data.items()) + f", S6 {len(s6)} video.")


def cmd_import(args):
    wb = load_workbook(args.file, read_only=True, data_only=True)
    for tab, (path, cols, edit, key, _) in TABS.items():
        it = wb[tab].iter_rows(values_only=True)
        head = list(next(it))
        got = {}
        for vals in it:
            v = dict(zip(head, vals))
            if v.get(key):
                got[str(v[key])] = {h: str(v[h] if v[h] is not None else "").strip() for h in edit}
        rows = vc.read_csv(path)
        full = cols if tab != "S4 Xem lại video" else vc.RECHECK_COLS
        missing = [r[key] for r in rows if r[key] not in got]
        if missing:
            sys.exit(f"[{tab}] thiếu {len(missing)} dòng so với {path} (ví dụ {missing[:3]}); không ghi gì.")
        for r in rows:
            r.update(got[r[key]])
        vc.write_csv(path, full, rows)
        print(f"[{tab}] đã ghi {len(rows)} dòng vào {path}")
    print(f"[{S6_TAB}]")
    for vals in wb[S6_TAB].iter_rows(min_row=2, max_row=8, values_only=True):
        print("  " + " | ".join("" if x is None else str(x) for x in vals))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("export")
    sub.add_parser("import").add_argument("file")
    args = p.parse_args()
    {"export": cmd_export, "import": cmd_import}[args.cmd](args)


if __name__ == "__main__":
    main()
