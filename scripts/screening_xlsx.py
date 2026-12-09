"""Xuất meta/candidates.csv ra một file Excel (mỗi điểm đến một trang) để 3 nhóm sàng lọc video, rồi gộp kết quả về.

  python scripts/screening_xlsx.py export    # tạo screening/sang_loc_video.xlsx (bỏ Shorts, video không bình luận)
  python scripts/screening_xlsx.py import    # ghi keep/destination/video_type/data_tier/note từ screening/*.xlsx về candidates.csv
Nhiều bản sao (mỗi nhóm gửi một bản) gộp được: dòng có keep trống (chưa xem) không ghi đè.
Sau import chạy: python scripts/vitravel_collect.py finalize. Cần openpyxl (chỉ chủ nhiệm chạy).
"""
import argparse
import glob
import os
import sys

from openpyxl import Workbook, load_workbook
from openpyxl.cell.cell import ILLEGAL_CHARACTERS_RE
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

import vitravel_collect as vc
from validate_absa import VIDEO_TYPES

OUT_DIR = "screening"
OUT = os.path.join(OUT_DIR, "sang_loc_video.xlsx")
GROUPS = [("Miền Bắc", ["HALONG", "SAPA"]), ("Miền Trung", ["NHATRANG", "DALAT"]),
          ("Miền Nam", ["PHUQUOC", "CANTHO"])]
DESTS = [d for _, ds in GROUPS for d in ds]
EDIT = ["keep", "destination", "video_type", "data_tier", "note"]
COLS = ["youtube_id", "url", "title", "channel", "published", "year", "season", "minutes", "comment_count",
        "query"] + EDIT
TYPES = ["VLOG", "DESTINATION_REVIEW", "FOOD_REVIEW", "ACCOMMODATION_REVIEW", "TRAVEL_GUIDE", "CULTURE"]
assert set(TYPES) == VIDEO_TYPES
SEASONS = ["Xuân", "Hạ", "Thu", "Đông"]
YELLOW = PatternFill("solid", fgColor="FFF2CC")
HEAD = PatternFill("solid", fgColor="D9E1F2")
MAX_ROW = 1000  # vùng công thức và danh sách chọn

GUIDE = """HƯỚNG DẪN SÀNG LỌC VIDEO — ViTravel-ABSA
Hạn gửi lại file: 20h ngày 02/12/2026. Lưu đúng định dạng .xlsx, không thêm/xóa/đổi tên cột hay trang tính.

0. Phân công: {groups}.
   Mỗi nhóm CHỈ điền 2 trang của nhóm mình; không sửa trang của nhóm khác.
1. Mỗi điểm đến là một trang tính. Mỗi bạn nhận một trang, xem xong thì xem chéo lại các video GOLD của bạn kia.
   Đã bỏ sẵn video Shorts (≤ 3 phút) và video không có bình luận. Video sắp theo số bình luận giảm dần.
2. Bấm vào cột url để mở video. Chỉ điền các cột NỀN VÀNG (chọn trong danh sách thả xuống):
   • keep: Y = giữ; N = loại. Dòng chưa xem để trống (trang Tiến độ đếm số dòng đã điền).
       Giữ: video tiếng Việt, tập trung vào MỘT điểm đến, có bình luận.
       Loại: video gộp nhiều tỉnh/nhiều điểm đến, không phải tiếng Việt, lạc đề (không về du lịch), reup/trùng nội dung.
   • destination: chỉ sửa khi video thực ra nói về điểm đến khác.
   • video_type (bắt buộc khi keep = Y):
       VLOG = nhật ký chuyến đi; DESTINATION_REVIEW = đánh giá điểm đến/điểm tham quan;
       FOOD_REVIEW = ẩm thực, quán ăn; ACCOMMODATION_REVIEW = khách sạn, homestay, resort;
       TRAVEL_GUIDE = lịch trình, chi phí, kinh nghiệm; CULTURE = văn hóa, lễ hội, con người địa phương.
   • data_tier (bắt buộc khi keep = Y): GOLD hoặc POOL (xem mục 3).
   • note: bắt đầu bằng mã lý do (OFF_TOPIC, NOT_VI, WRONG_DEST, MULTI_DEST, NO_SPEECH, NO_COMMENTS,
       DUPLICATE, UNSURE), sau đó ghi tự do.
3. Tiêu chí GOLD cho MỖI điểm đến (theo dõi ở trang Tiến độ, ô đỏ là chưa đạt):
   • khoảng 30–40 video GOLD;  • từ ≥ 10 kênh khác nhau, mỗi kênh tối đa 3–4 video GOLD;
   • trải ≥ 3 năm đăng;  • đủ 4 mùa (Xuân 3–5, Hạ 6–8, Thu 9–11, Đông 12–2);  • có đủ 6 loại video.
   • tổng comment_count của video GOLD ≥ 4.000 (làm sạch sẽ loại bớt).
   Giữa hai video tương đương, chọn video lấp được năm/mùa/loại còn thiếu. Video kênh lớn, rất nhiều
   bình luận xếp POOL. Các video giữ lại còn lại ghi POOL.
4. Cột year, season, minutes chỉ để tham khảo; không sửa.
5. Nếu đến 01/12 điểm đến của nhóm không đủ video tốt cho GOLD, báo chủ nhiệm ngay để tìm thêm.
"""


def cmd_export(args):
    rows = vc.read_csv(vc.CANDIDATES)
    if not rows:
        sys.exit(f"Không có {vc.CANDIDATES}.")
    os.makedirs(OUT_DIR, exist_ok=True)
    codes = list(vc.DEFAULT_CONFIG["destinations"])
    path, dests = OUT, DESTS
    if os.path.exists(path) and not args.force:
        sys.exit(f"{path} đã có (có thể đã được điền). Dùng --force để ghi đè.")
    wb = Workbook()
    guide = wb.active
    guide.title = "Hướng dẫn"
    groups = "; ".join(f"{n}: {', '.join(ds)}" for n, ds in GROUPS)
    for i, line in enumerate(GUIDE.format(groups=groups).splitlines(), 1):
        guide.cell(i, 1, line).font = Font(bold=i == 1, size=13 if i == 1 else 11)
    guide.column_dimensions["A"].width = 130
    prog = wb.create_sheet("Tiến độ")
    for d in dests:
        ws = wb.create_sheet(d)
        sel = [r for r in rows if r["destination"] == d and "ngắn" not in r["note"]
               and r["comment_count"].isdigit() and int(r["comment_count"]) > 0]
        sel.sort(key=lambda r: -int(r["comment_count"]))
        ws.append(COLS)
        for c in ws[1]:
            c.font, c.fill = Font(bold=True), (YELLOW if c.value in EDIT else HEAD)
        for r in sel:
            pub = r["published"]
            vals = [r["youtube_id"], r["url"], r["title"], r["channel"], pub, int(pub[:4]),
                    vc.SEASON[int(pub[5:7])], round(int(r["duration_s"] or 0) / 60),
                    int(r["comment_count"]), r["query"]] + [r.get(k) or None for k in EDIT]
            ws.append([ILLEGAL_CHARACTERS_RE.sub("", x) if isinstance(x, str) else x for x in vals])
            ws.cell(ws.max_row, 2).hyperlink = r["url"]
            ws.cell(ws.max_row, 2).style = "Hyperlink"
        for i, w in enumerate([13, 18, 60, 25, 11, 6, 7, 8, 10, 18, 6, 12, 24, 10, 35], 1):
            ws.column_dimensions[ws.cell(1, i).column_letter].width = w
        ws.freeze_panes = "C2"
        ws.auto_filter.ref = ws.dimensions
        col = {c: ws.cell(1, COLS.index(c) + 1).column_letter for c in COLS}
        for c, opts in [("keep", ["Y", "N"]), ("destination", codes), ("video_type", TYPES),
                        ("data_tier", ["GOLD", "POOL"])]:
            dv = DataValidation(type="list", formula1='"' + ",".join(opts) + '"', allow_blank=True)
            dv.add(f"{col[c]}2:{col[c]}{MAX_ROW}")
            ws.add_data_validation(dv)
        for r in ws.iter_rows(min_row=2, min_col=COLS.index("keep") + 1):
            for c in r:
                c.fill = YELLOW
    progress_sheet(prog, dests)
    wb.save(path)
    print(f"{path}: " + ", ".join(f"{d} {wb[d].max_row - 1} video" for d in dests))


def progress_sheet(ws, dests):
    col = {c: chr(ord("A") + COLS.index(c)) for c in COLS}
    rng = lambda d, c: f"'{d}'!${col[c]}$2:${col[c]}${MAX_ROW}"  # noqa: E731
    # (nhãn, công thức theo điểm đến d, điều kiện đạt hoặc None)
    gold = lambda d: f'{rng(d, "data_tier")},"GOLD",{rng(d, "keep")},"Y"'  # noqa: E731
    distinct = lambda d, c: (f'SUMPRODUCT(({rng(d, "data_tier")}="GOLD")*({rng(d, "keep")}="Y")/'  # noqa: E731
                             f'COUNTIFS({rng(d, c)},{rng(d, c)}&"",{rng(d, "data_tier")},'
                             f'{rng(d, "data_tier")}&"",{rng(d, "keep")},{rng(d, "keep")}&""))')
    items = [("Tổng video", lambda d: f'COUNTA({rng(d, "youtube_id")})', None),
             ("Đã xem (keep đã điền)", lambda d: f'COUNTA({rng(d, "keep")})', None),
             ("Giữ (Y)", lambda d: f'COUNTIF({rng(d, "keep")},"Y")', None),
             ("Loại (N)", lambda d: f'COUNTIF({rng(d, "keep")},"N")', None),
             ("Số ô còn thiếu video_type/data_tier khi Y",
              lambda d: f'COUNTIFS({rng(d, "keep")},"Y",{rng(d, "video_type")},"")'
                        f'+COUNTIFS({rng(d, "keep")},"Y",{rng(d, "data_tier")},"")', "=0"),
             ("POOL", lambda d: f'COUNTIFS({rng(d, "data_tier")},"POOL",{rng(d, "keep")},"Y")', None),
             ("GOLD (cần 30–40)", lambda d: f"COUNTIFS({gold(d)})", "30-40"),
             ("Số kênh GOLD (cần ≥ 10)", lambda d: distinct(d, "channel"), ">=10"),
             ("Kênh nhiều video GOLD nhất (số video)",
              lambda d: f'MAX(0,SUMPRODUCT(MAX(({rng(d, "data_tier")}="GOLD")*({rng(d, "keep")}="Y")*'
                        f'COUNTIFS({rng(d, "channel")},{rng(d, "channel")}&"",{rng(d, "data_tier")},"GOLD",'
                        f'{rng(d, "keep")},"Y"))))', None),
             ("Số năm GOLD (cần ≥ 3)", lambda d: distinct(d, "year"), ">=3")]
    items += [(f"GOLD mùa {s}", lambda d, s=s: f'COUNTIFS({gold(d)},{rng(d, "season")},"{s}")', ">=1")
              for s in SEASONS]
    items += [(f"GOLD {t}", lambda d, t=t: f'COUNTIFS({gold(d)},{rng(d, "video_type")},"{t}")', ">=1")
              for t in TYPES]
    ws.append(["Chỉ tiêu"] + dests)
    for c in ws[1]:
        c.font, c.fill = Font(bold=True), HEAD
    red, green = PatternFill("solid", fgColor="F8CBAD"), PatternFill("solid", fgColor="C6EFCE")
    from openpyxl.formatting.rule import FormulaRule
    for label, f, ok in items:
        ws.append([label] + [f"={f(d)}" for d in dests])
        if ok:
            r = ws.max_row
            ref = f"B{r}:{chr(ord('A') + len(dests))}{r}"
            cond = {"=0": "B{r}=0", ">=10": "B{r}>=10", ">=3": "B{r}>=3", ">=1": "B{r}>=1",
                    "30-40": "AND(B{r}>=30,B{r}<=40)"}[ok].format(r=r)
            ws.conditional_formatting.add(ref, FormulaRule(formula=[cond], fill=green))
            ws.conditional_formatting.add(ref, FormulaRule(formula=[f"NOT({cond})"], fill=red))
    ws.column_dimensions["A"].width = 40
    for i in range(len(dests)):
        ws.column_dimensions[chr(ord("B") + i)].width = 14
        for row in ws.iter_rows(min_row=2, min_col=2 + i, max_col=2 + i):
            row[0].alignment = Alignment(horizontal="center")


def cmd_import(args):
    rows = vc.read_csv(vc.CANDIDATES)
    by_id = {r["youtube_id"]: r for r in rows}
    files = sorted(glob.glob(os.path.join(OUT_DIR, "*.xlsx")))
    if not files:
        sys.exit(f"Không có file nào trong {OUT_DIR}/.")
    changed, unknown = 0, []
    for path in files:
        wb = load_workbook(path, read_only=True, data_only=True)
        for d in [s for s in wb.sheetnames if s in DESTS]:  # bỏ trang khác, cả file ViTravel_Kiem_tra.xlsx
            it = wb[d].iter_rows(values_only=True)
            head = list(next(it))
            missing = [c for c in ["youtube_id"] + EDIT if c not in head]
            if missing:
                sys.exit(f"{path} [{d}]: thiếu cột {missing}; không ghi gì.")
            for vals in it:
                v = dict(zip(head, vals))
                yt = v["youtube_id"]
                if not yt or v["keep"] in (None, ""):  # chưa xem: không ghi đè bản sao khác
                    continue
                if yt not in by_id:
                    unknown.append(f"{path} [{d}] {yt}")
                    continue
                new = {k: str(v[k] if v[k] is not None else "").strip() for k in EDIT}
                for k in ("keep", "destination", "video_type", "data_tier"):
                    new[k] = new[k].upper()
                if any(by_id[yt].get(k, "") != new[k] for k in EDIT):
                    by_id[yt].update(new)
                    changed += 1
    if unknown:
        print("Bỏ qua mã không có trong candidates.csv:\n  " + "\n  ".join(unknown))
    vc.write_csv(vc.CANDIDATES, vc.CAND_COLS, rows)
    print(f"Đã cập nhật {changed} dòng trong {vc.CANDIDATES} từ {len(files)} file. "
          f"Giữ: {sum(r['keep'] == 'Y' for r in rows)}. Tiếp theo: python scripts/vitravel_collect.py finalize")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("export").add_argument("--force", action="store_true", help="ghi đè file đã có")
    sub.add_parser("import")
    args = p.parse_args()
    {"export": cmd_export, "import": cmd_import}[args.cmd](args)


if __name__ == "__main__":
    main()
