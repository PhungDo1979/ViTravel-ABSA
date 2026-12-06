"""Gom việc kiểm tra S2, S3, S4, S6 (KE_HOACH_DEN_10-12.md) vào MỘT file Excel để đưa lên Google Sheets, rồi nhập kết quả về.

  python scripts/kiem_tra_xlsx.py export            # tạo screening/ViTravel_Kiem_tra.xlsx
  python scripts/kiem_tra_xlsx.py import FILE.xlsx  # ghi kết quả về clean/qc_sample.csv, clean/review_pii.csv, meta/recheck.csv
Trang tính: "1 Xem lại video" = S4, "2 Chấm lọc rác" = S2, "3 Che thông tin" = S3, "Phú Quốc" = S6.
Mỗi trang: dòng 1 hướng dẫn, dòng 2 tiêu đề cột, dữ liệu từ dòng 3. Import tìm dòng tiêu đề, khớp theo mã (cột ẩn),
chỉ ghi các cột cần điền. Trang S4 không có cột a_* nên người xem lại không thấy quyết định của người A.
Sau import chạy: vitravel_collect.py qc --score, apply-review, recheck --score.
"""
import argparse
import json
import math
import sys
from collections import Counter

from openpyxl import Workbook, load_workbook
from openpyxl.cell.cell import ILLEGAL_CHARACTERS_RE
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as letter
from openpyxl.worksheet.datavalidation import DataValidation

import vitravel_collect as vc

OUT = "screening/ViTravel_Kiem_tra.xlsx"
NAME = {"HALONG": "Hạ Long", "SAPA": "Sa Pa", "NHATRANG": "Nha Trang", "DALAT": "Đà Lạt",
        "PHUQUOC": "Phú Quốc", "CANTHO": "Cần Thơ"}
# (mã trong plan, tên, điểm đến chính: S2 + S3, điểm đến xem lại: S4) — mục 1 của plan
PEOPLE = [("B1", "Đức", "HALONG", "NHATRANG"), ("B2", "Định", "SAPA", "DALAT"),
          ("T1", "Thái Dương", "NHATRANG", "PHUQUOC"), ("T2", "Ngọc Bích", "DALAT", "CANTHO"),
          ("N1", "Hùng Võ", "PHUQUOC", "SAPA"), ("N2", "Nghiệp", "CANTHO", "HALONG")]
# 03/12: đổi N1/N2 ở S4 vì Hùng Võ đã phụ sàng lọc Hạ Long (không độc lập)
NAMES = [p[1] for p in PEOPLE]
MAIN = {p[2]: p[1] for p in PEOPLE}
REVIEW = {p[3]: p[1] for p in PEOPLE}
REASON = {"other_language": "tiếng nước ngoài", "spam_ads": "quảng cáo, rủ sub kênh",
          "travel_ad_contact": "quảng cáo tour, để số liên hệ", "link_only": "chỉ có link",
          "gibberish": "vô nghĩa", "empty": "rỗng"}
LISTS = {
    "x": ["x"],
    "yn": ["Y", "N"],
    "type": ["VLOG – nhật ký chuyến đi", "DESTINATION_REVIEW – review, giới thiệu điểm đến",
             "FOOD_REVIEW – ăn uống", "ACCOMMODATION_REVIEW – khách sạn, homestay",
             "TRAVEL_GUIDE – lịch trình, chi phí, đi lại", "CULTURE – lễ hội, phong tục, người dân"],
    "tier": ["GOLD", "POOL"],
    "why": ["NOT_VI – không nói tiếng Việt", "OFF_TOPIC – không phải du lịch", "WRONG_DEST – nói về nơi khác",
            "MULTI_DEST – gộp nhiều nơi", "NO_SPEECH – chỉ có nhạc, không lời", "NO_COMMENTS – không có bình luận Việt",
            "DUPLICATE – video đăng lại", "UNAVAILABLE – không mở được"],
}
LIST_SHEET = "_ds"

YELLOW = PatternFill("solid", fgColor="FFF2CC")
GREY = PatternFill("solid", fgColor="F2F2F2")
NOTE = PatternFill("solid", fgColor="EAF1FB")
HEAD = PatternFill("solid", fgColor="2F5597")
BAND = dict(zip(NAMES, [PatternFill("solid", fgColor=c) for c in
                        ["E2EFDA", "C6E0B4", "DDEBF7", "BDD7EE", "FCE4D6", "F8CBAD"]]))
LINE = Border(bottom=Side(style="thin", color="D9D9D9"))
WHO = "Người làm"

T4, T2, T3, T6 = "1 Xem lại video", "2 Chấm lọc rác", "3 Che thông tin", "Phú Quốc (Hùng Võ)"

GUIDE_TOP = [
    ("Kiểm tra dữ liệu ViTravel", dict(size=18, bold=True)),
    ("Hạn: 12h trưa thứ Bảy 06/12.  Riêng Hùng Võ làm thêm trang Phú Quốc trước 18h thứ Năm 04/12.",
     dict(size=12, bold=True, color="C00000")),
    ("Nhóm đã thu khoảng 200.000 bình luận YouTube và lọc tự động. Trước khi gán nhãn, cần mọi người kiểm lại "
     "một phần nhỏ để chắc dữ liệu dùng được. Mỗi bạn mất khoảng 2,5–3,5 tiếng, chia làm vài buổi là vừa.", {}),
]
GUIDE_HOW = [
    "Cách làm",
    "•  Làm lần lượt 3 trang: 1 → 2 → 3. Đầu mỗi trang có mấy dòng hướng dẫn, đọc xong là làm được.",
    "•  Chỉ làm những dòng có tên bạn ở cột A, và chỉ điền vào ô vàng. Muốn chỉ thấy dòng của mình: "
    "Dữ liệu → Tạo chế độ xem bộ lọc → lọc cột A theo tên.",
    "•  Cột \"Còn lại\" ở bảng trên tự đếm, về 0 là xong.",
    "•  Phân vân dòng nào thì chuột phải → Nhận xét, ghi câu hỏi rồi làm tiếp. Đừng xóa hay sắp xếp dòng.",
]

HELP = {
    T4: ("Xem lại video do bạn khác đã chọn. Cứ quyết định theo ý bạn, đừng hỏi người đã chọn trước.\n"
         "Mở link, lướt vài đoạn trong video, đọc chừng 10 bình luận đầu, rồi điền:\n"
         "•  Giữ?  Y nếu video nói tiếng Việt, chủ yếu về điểm đến ở cột B, có bình luận tiếng Việt và dài hơn 3 phút. "
         "Thiếu một trong các điều đó thì N, và chọn lý do.\n"
         "•  Nếu Y: chọn loại nội dung chiếm hơn nửa video (lưỡng lự thì chọn VLOG). "
         "GOLD nếu ít nhất nửa số bình luận nói về điểm đến (cảnh, ăn uống, giá, chỗ ở, đi lại…); "
         "POOL nếu bình luận chủ yếu khen hay hỏi thăm người làm video.\n"
         "Ví dụ: \"Top 10 bãi biển đẹp nhất Việt Nam\" → N, gộp nhiều nơi.   "
         "\"Vlog ăn chợ đêm Nha Trang\" mà bình luận toàn khen vlogger → Y, FOOD_REVIEW, POOL."),
    T2: ("Máy đã tự loại bình luận rác và giữ bình luận thật. Bạn xem máy làm đúng không.\n"
         "•  Máy sai?  x nếu máy LOẠI một bình luận thật (vd \"Tour Phú Quốc bao nhiêu tiền vậy ạ\"), "
         "hoặc GIỮ một bình luận rác (quảng cáo, rủ sub kênh, chỉ có link, tiếng nước ngoài). "
         "Câu ngắn kiểu \"Đẹp quá 😍\" hay khen vlogger vẫn là bình luận thật, máy giữ là đúng.\n"
         "•  Chỉ với dòng GIỮ:  \"Nói về điểm đến?\" x nếu có nhắc cảnh, đồ ăn, giá, dịch vụ, chỗ ở, đi lại, thời tiết, "
         "con người.  \"Lộ tên/địa chỉ?\" x nếu còn tên người thường hoặc địa chỉ nhà (hiếm gặp).\n"
         "•  Đã đọc: x cho mọi dòng bạn đọc xong, kể cả dòng máy làm đúng."),
    T3: ("Máy đã che phần lớn số điện thoại và email (thấy số hoặc email còn sót thì thay bằng [PHONE], [EMAIL]). Các bình luận dưới đây có thể còn tên người hoặc địa chỉ nhà, "
         "nhưng phần lớn là báo nhầm.\n"
         "•  Cần che: chép nguyên bình luận sang cột \"Bản đã che\", thay tên người thường bằng [PERSON], "
         "địa chỉ nhà bằng [ADDRESS].  Vd: \"Mình tên Lan, nhà ở hẻm 12 Trần Phú\" → \"Mình tên [PERSON], nhà ở [ADDRESS]\".\n"
         "•  Không che: tên quán, khách sạn, địa danh, tên vlogger, người nổi tiếng. Khi đó để trống.\n"
         "•  Đã xem: x cho mọi dòng, dù có che hay không."),
    T6: ("Phú Quốc đang ít bình luận nhất nên cần chọn thêm video. Đọc 20 bình luận của từng video bên dưới, "
         "đếm xem bao nhiêu câu nói về Phú Quốc (cảnh, đồ ăn, giá, chỗ ở, đi lại…).\n"
         "Chọn Y cho tối đa 4 video có từ 10/20 trở lên, ưu tiên video nhiều bình luận. "
         "Video mà bình luận chủ yếu nói về người làm video thì N."),
}

# Mỗi trang: (khóa, tiêu đề cột, độ rộng, "edit" / "show" / "wrap" / "hide", danh sách chọn)
SHEETS = {
    T4: dict(src=vc.RECHECK, cols=vc.RECHECK_COLS, key="youtube_id", who=REVIEW, done="b_keep", spec=[
        ("who", WHO, 12, "show", None),
        ("dest", "Điểm đến", 11, "show", None),
        ("url", "Link video", 30, "show", None),
        ("title", "Tiêu đề", 48, "wrap", None),
        ("channel", "Kênh", 18, "show", None),
        ("b_keep", "Giữ? (Y/N)", 10, "edit", "yn"),
        ("why", "Nếu N: vì sao", 28, "edit", "why"),
        ("b_video_type", "Nếu Y: loại video", 28, "edit", "type"),
        ("b_data_tier", "Nếu Y: GOLD / POOL", 12, "edit", "tier"),
        ("note", "Ghi chú (nếu phân vân)", 26, "edit", None),
        ("youtube_id", "Mã", 12, "hide", None)]),
    T2: dict(src=vc.QC, cols=vc.QC_COLS, key="comment_id", who=MAIN, done="done", spec=[
        ("who", WHO, 12, "show", None),
        ("set_vi", "Máy đã", 8, "show", None),
        ("reason_vi", "Vì sao máy loại", 18, "show", None),
        ("text", "Bình luận", 70, "wrap", None),
        ("wrong", "Máy sai?", 9, "edit", "x"),
        ("aspect", "Nói về điểm đến?", 11, "edit", "x"),
        ("pii", "Lộ tên / địa chỉ?", 10, "edit", "x"),
        ("done", "Đã đọc", 8, "edit", "x"),
        ("comment_id", "Mã", 11, "hide", None)]),
    T3: dict(src=vc.REVIEW, cols=vc.REVIEW_COLS, key="comment_id", who=MAIN, done="done", spec=[
        ("who", WHO, 12, "show", None),
        ("comment_text", "Bình luận", 62, "wrap", None),
        ("masked_text", "Bản đã che (chỉ điền khi cần che)", 62, "edit", None),
        ("done", "Đã xem", 8, "edit", "x"),
        ("comment_id", "Mã", 11, "hide", None)]),
}
FIRST = 3  # dòng dữ liệu đầu tiên


def clean(v):
    return ILLEGAL_CHARACTERS_RE.sub("", v) if isinstance(v, str) else v


def put(ws, r, c, v, formula=False, **style):
    cell = ws.cell(r, c, clean(v))
    if isinstance(v, str) and v.startswith("=") and not formula:
        cell.data_type = "s"  # bình luận mở đầu bằng "=" không được thành công thức
    for k, x in style.items():
        setattr(cell, k, x)
    return cell


def lines(text, width):
    return sum(max(1, math.ceil(len(p) / width)) for p in text.split("\n"))


def banner(ws, row, ncol, text, fill=NOTE, **font):
    """Một ô gộp ngang ncol cột, tự xuống dòng, đặt chiều cao vừa chữ."""
    put(ws, row, 1, text, font=Font(**font), fill=fill, alignment=Alignment(wrap_text=True, vertical="top"))
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=ncol)
    chars = sum(ws.column_dimensions[letter(j)].width or 10 for j in range(1, ncol + 1)) * 1.05
    ws.row_dimensions[row].height = 16 * lines(text, chars) + 8 * (font.get("size", 11) > 12)


def header(ws, row, labels):
    for j, h in enumerate(labels, 1):
        put(ws, row, j, h, font=Font(bold=True, color="FFFFFF"), fill=HEAD,
            alignment=Alignment(wrap_text=True, vertical="center", horizontal="center"))
    ws.row_dimensions[row].height = 44


def lists_sheet(wb):
    ws = wb.create_sheet(LIST_SHEET)
    ref = {}
    for j, (name, opts) in enumerate(LISTS.items(), 1):
        for i, o in enumerate(opts, 1):
            put(ws, i, j, o)
        ref[name] = f"'{LIST_SHEET}'!${letter(j)}$1:${letter(j)}${len(opts)}"
    ws.sheet_state = "hidden"
    return ref


def dropdown(ws, ref, col, first, last):
    dv = DataValidation(type="list", formula1=ref, allow_blank=True)
    dv.add(f"{col}{first}:{col}{last}")
    ws.add_data_validation(dv)


def work_sheet(wb, tab, conf, ref):
    rows = sorted(vc.read_csv(conf["src"]), key=lambda r: NAMES.index(conf["who"][r["destination"]]))
    ws = wb.create_sheet(tab)
    spec = conf["spec"]
    for j, s in enumerate(spec, 1):
        ws.column_dimensions[letter(j)].width = s[2]
        ws.column_dimensions[letter(j)].hidden = s[3] == "hide"
    shown = sum(1 for s in spec if s[3] != "hide")
    banner(ws, 1, shown, HELP[tab])
    header(ws, 2, [s[1] for s in spec])
    for i, r in enumerate(rows, FIRST):
        v = dict(r, who=conf["who"][r["destination"]], dest=NAME[r["destination"]],
                 set_vi="LOẠI" if r.get("set") == "removed" else "GIỮ", reason_vi=REASON.get(r.get("reason"), ""))
        for j, (key, _, _, kind, _) in enumerate(spec, 1):
            c = put(ws, i, j, v.get(key) or None, border=LINE,
                    alignment=Alignment(wrap_text=kind == "wrap", vertical="top"))
            if kind == "edit":
                c.fill = GREY if key in ("aspect", "pii") and r.get("set") == "removed" else YELLOW
        put(ws, i, 1, v["who"], fill=BAND[v["who"]], font=Font(bold=True), border=LINE,
            alignment=Alignment(vertical="top"))
    for j, s in enumerate(spec, 1):
        if s[4]:
            dropdown(ws, ref[s[4]], letter(j), FIRST, FIRST + len(rows) - 1)
    ws.freeze_panes = f"B{FIRST}"
    return rows


def s6_rows():
    cands = [r for r in vc.read_csv(vc.CANDIDATES) if r["destination"] == "PHUQUOC" and r["keep"] == "Y"
             and r["data_tier"] == "POOL"]
    cands = sorted(cands, key=lambda r: -int(r["comment_count"] or 0))[:7]  # 7 ứng viên ở R1
    vid = json.load(open(vc.ID_MAP))["videos"]
    want = {vid[r["youtube_id"]]: r for r in cands}
    first, n = {v: [] for v in want}, Counter()
    for c in vc.read_jsonl(vc.CLEAN):  # bản đã làm sạch, đã che PII (không gửi raw/)
        if c["video_id"] in want:
            n[c["video_id"]] += 1
            if not c["parent_comment_id"] and len(first[c["video_id"]]) < 20:
                first[c["video_id"]].append(c["comment_text"].replace("\n", " "))
    return [(want[v], n[v], first[v]) for v in want]


S6_HEAD = ["Video", "Link", "Loại", "Năm", "Số bình luận", "Mấy câu / 20 nói về Phú Quốc?", "Chọn? (Y/N)", "Mã"]


def s6_sheet(wb, ref):
    ws = wb.create_sheet(T6)
    s6 = s6_rows()
    for j, w in enumerate([9, 44, 22, 7, 11, 18, 10, 12], 1):
        ws.column_dimensions[letter(j)].width = w
    ws.column_dimensions["H"].hidden = True
    banner(ws, 1, 7, HELP[T6])
    header(ws, 2, S6_HEAD)
    for i, (r, n, _) in enumerate(s6, FIRST):
        for j, v in enumerate([f"Video {i - FIRST + 1}", r["url"], r["video_type"], r["published"][:4], n,
                               None, None, r["youtube_id"]], 1):
            put(ws, i, j, v, border=LINE, fill=YELLOW if j in (6, 7) else PatternFill())
    dropdown(ws, ref["yn"], "G", FIRST, FIRST + len(s6) - 1)
    row = FIRST + len(s6) + 1
    for k, (r, _, first) in enumerate(s6, 1):
        put(ws, row, 1, f"Video {k}", font=Font(bold=True, color="FFFFFF"), fill=HEAD)
        put(ws, row, 2, r["title"], font=Font(bold=True), fill=NOTE)
        ws.merge_cells(start_row=row, start_column=2, end_row=row, end_column=7)
        for t, txt in enumerate(first, 1):
            put(ws, row + t, 1, t, alignment=Alignment(horizontal="center", vertical="top"))
            put(ws, row + t, 2, txt, alignment=Alignment(wrap_text=True, vertical="top"), border=LINE)
            ws.merge_cells(start_row=row + t, start_column=2, end_row=row + t, end_column=7)
            ws.row_dimensions[row + t].height = 16 * lines(txt, 105)
        row += len(first) + 2
    ws.freeze_panes = f"A{FIRST}"
    return s6


def guide_sheet(g, data):
    widths = [14, 24, 24, 24, 10, 10, 10]
    for j, w in enumerate(widths, 1):
        g.column_dimensions[letter(j)].width = w
    r = 1
    for text, font in GUIDE_TOP:
        banner(g, r, 7, text, fill=PatternFill(), **font)
        r += 1
    r += 1
    header(g, r, ["Bạn", "Trang 1: xem lại video", "Trang 2: chấm lọc rác", "Trang 3: che thông tin",
                  "Còn lại\ntrang 1", "Còn lại\ntrang 2", "Còn lại\ntrang 3"])
    g.row_dimensions[r].height = 36
    for i, (_, name, main, other) in enumerate(PEOPLE, r + 1):
        def task(tab, dest, unit):
            n = sum(1 for x in data[tab] if SHEETS[tab]["who"][x["destination"]] == name)
            return f"{NAME[dest]}: {n} {unit}"

        def left(tab):
            spec = [s[0] for s in SHEETS[tab]["spec"]]
            who, done = letter(spec.index("who") + 1), letter(spec.index(SHEETS[tab]["done"]) + 1)
            return f"=COUNTIFS('{tab}'!{who}:{who},\"{name}\",'{tab}'!{done}:{done},\"\")"

        vals = [name, task(T4, other, "video"), task(T2, main, "dòng"), task(T3, main, "dòng"),
                left(T4), left(T2), left(T3)]
        for j, v in enumerate(vals, 1):
            put(g, i, j, v, formula=j >= 5, border=LINE,
                alignment=Alignment(vertical="center", horizontal="left" if j < 5 else "center"))
        g.cell(i, 1).fill, g.cell(i, 1).font = BAND[name], Font(bold=True)
        g.row_dimensions[i].height = 22
    r += len(PEOPLE) + 2
    for k, text in enumerate(GUIDE_HOW):
        banner(g, r, 7, text, fill=PatternFill(), bold=k == 0, size=13 if k == 0 else 11)
        r += 1
    g.sheet_view.showGridLines = False


def cmd_export(args):
    wb = Workbook()
    g = wb.active
    g.title = "Bắt đầu ở đây"
    ref = lists_sheet(wb)
    data = {tab: work_sheet(wb, tab, conf, ref) for tab, conf in SHEETS.items()}
    s6 = s6_sheet(wb, ref)
    guide_sheet(g, data)
    wb.move_sheet(LIST_SHEET, offset=len(wb.sheetnames))
    wb.active = 0
    wb.save(OUT)
    print(f"Đã tạo {OUT}: " + ", ".join(f"{t} {len(r)} dòng" for t, r in data.items()) + f", {T6} {len(s6)} video.")


def first_word(v):
    return v.split(" ")[0].upper() if v else ""


def table_rows(ws):
    """Trả về (tiêu đề, các dòng) bắt đầu từ dòng tiêu đề (ô A = 'Người làm' hoặc 'Video')."""
    it = ws.iter_rows(values_only=True)
    for vals in it:
        if vals and vals[0] in (WHO, "Video"):
            return list(vals), it
    sys.exit(f"[{ws.title}] không tìm thấy dòng tiêu đề; không ghi gì.")


def cmd_import(args):
    wb = load_workbook(args.file, read_only=True, data_only=True)
    for tab, conf in SHEETS.items():
        label = {s[1]: s[0] for s in conf["spec"]}
        head, it = table_rows(wb[tab])
        head = [label.get(h) for h in head]
        need = [s[0] for s in conf["spec"] if s[3] == "edit"] + [conf["key"]]
        if any(k not in head for k in need):
            sys.exit(f"[{tab}] thiếu cột {[k for k in need if k not in head]}; không ghi gì.")
        got = {}
        for vals in it:
            v = {k: str(x if x is not None else "").strip() for k, x in zip(head, vals) if k}
            if v.get(conf["key"]):
                got[v[conf["key"]]] = v
        rows = vc.read_csv(conf["src"])
        missing = [r[conf["key"]] for r in rows if r[conf["key"]] not in got]
        if missing:
            sys.exit(f"[{tab}] thiếu {len(missing)} dòng so với {conf['src']} (ví dụ {missing[:3]}); không ghi gì.")
        for r in rows:
            v = got[r[conf["key"]]]
            if tab == T4:
                r.update(b_keep=first_word(v["b_keep"])[:1], b_video_type=first_word(v["b_video_type"]),
                         b_data_tier=first_word(v["b_data_tier"]),
                         b_note=" ".join(x for x in (first_word(v["why"]), v["note"]) if x))
            else:
                r.update({k: v[k] for k in need if k != conf["key"]})
        vc.write_csv(conf["src"], conf["cols"], rows)
        print(f"[{tab}] đã ghi {len(rows)} dòng vào {conf['src']}")
    head, it = table_rows(wb[T6])
    print(f"[{T6}] " + " | ".join(str(h) for h in head))
    for vals in it:
        if not vals or not str(vals[0] or "").startswith("Video") or vals[1] is None or vals[7] is None:
            break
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
