"""Gom việc kiểm tra S2, S3, S4, S6 (KE_HOACH_DEN_10-12.md) vào MỘT file Excel dễ đọc để đưa lên Google Sheets, rồi nhập kết quả về.

  python scripts/kiem_tra_xlsx.py export            # tạo screening/ViTravel_Kiem_tra.xlsx
  python scripts/kiem_tra_xlsx.py import FILE.xlsx  # ghi kết quả về clean/qc_sample.csv, clean/review_pii.csv, meta/recheck.csv
Tên cột trong file là tiếng Việt; import đổi lại về tên cột của script và chỉ ghi các cột cần điền, khớp theo mã.
Trang S4 không có cột a_* (quyết định người A), nên người xem lại không thể thấy.
Sau import chạy: vitravel_collect.py qc --score, apply-review, recheck --score.
"""
import argparse
import json
import math
import sys
from collections import Counter

from openpyxl import Workbook, load_workbook
from openpyxl.cell.cell import ILLEGAL_CHARACTERS_RE
from openpyxl.utils import get_column_letter as letter
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation

import vitravel_collect as vc

OUT = "screening/ViTravel_Kiem_tra.xlsx"
DEADLINE = "12:00 thứ Bảy 06/12/2026"
NAME = {"HALONG": "Hạ Long", "SAPA": "Sa Pa", "NHATRANG": "Nha Trang", "DALAT": "Đà Lạt",
        "PHUQUOC": "Phú Quốc", "CANTHO": "Cần Thơ"}
# (mã, miền, điểm đến chính: S2 + S3, điểm đến xem lại: S4) — mục 1 của plan
PEOPLE = [("B1", "Bắc", "HALONG", "NHATRANG"), ("B2", "Bắc", "SAPA", "DALAT"),
          ("T1", "Trung", "NHATRANG", "PHUQUOC"), ("T2", "Trung", "DALAT", "CANTHO"),
          ("N1", "Nam", "PHUQUOC", "HALONG"), ("N2", "Nam", "CANTHO", "SAPA")]
CODES = [p[0] for p in PEOPLE]
NAMES = {"B1": "Nguyễn Thành Đức", "B2": "Định", "T1": "Thái Dương", "T2": "Ngọc Bích", "N1": "Hùng Võ", "N2": "Nghiệp"}
MAIN = {p[2]: p[0] for p in PEOPLE}
REVIEW = {p[3]: p[0] for p in PEOPLE}
REASON = {"other_language": "Tiếng nước ngoài", "repeat_in_video": "Lặp lại trong cùng video",
          "repeat_across_videos": "Lặp lại ở nhiều video", "spam_ads": "Quảng cáo / rủ đăng ký kênh",
          "travel_ad_contact": "Quảng cáo tour, để số liên hệ", "link_only": "Chỉ có đường link",
          "gibberish": "Chuỗi vô nghĩa", "empty": "Rỗng"}
# Ô chọn: chữ hiển thị; import lấy từ đầu tiên (mã) trước dấu cách
LISTS = {
    "x": ["x"],
    "yn": ["Y", "N"],
    "type": ["VLOG – nhật ký hành trình", "DESTINATION_REVIEW – review / giới thiệu điểm đến",
             "FOOD_REVIEW – ẩm thực, quán ăn", "ACCOMMODATION_REVIEW – khách sạn, homestay",
             "TRAVEL_GUIDE – lịch trình, chi phí, đi lại", "CULTURE – lễ hội, phong tục, người dân"],
    "tier": ["GOLD", "POOL"],
    "why": ["NOT_VI – không nói tiếng Việt", "OFF_TOPIC – không phải du lịch", "WRONG_DEST – nói về điểm đến khác",
            "MULTI_DEST – gộp nhiều tỉnh, không có điểm chính", "NO_SPEECH – không lời nói, chỉ nhạc",
            "NO_COMMENTS – (gần như) không có bình luận tiếng Việt", "DUPLICATE – video đăng lại (reup)",
            "UNAVAILABLE – video không mở được"],
}
LIST_SHEET = "Danh sách chọn"

YELLOW = PatternFill("solid", fgColor="FFF2CC")
GREY = PatternFill("solid", fgColor="EDEDED")
HEAD = PatternFill("solid", fgColor="1F4E78")
SUB = PatternFill("solid", fgColor="D9E1F2")
BAND = dict(zip(CODES, [PatternFill("solid", fgColor=c) for c in
                        ["E2EFDA", "C6E0B4", "DDEBF7", "BDD7EE", "FCE4D6", "F8CBAD"]]))
THIN = Border(bottom=Side(style="thin", color="BFBFBF"))

# Mỗi trang: (khóa trong CSV, tiêu đề tiếng Việt, độ rộng, "edit"/"show"/"wrap", danh sách chọn)
SHEETS = {
    "S4 Xem lại video": dict(src=vc.RECHECK, cols=vc.RECHECK_COLS, key="youtube_id", who=REVIEW, done="b_keep", spec=[
        ("who", "Người làm", 9, "show", None),
        ("dest", "Điểm đến", 11, "show", None),
        ("url", "Link video (bấm để mở)", 30, "show", None),
        ("title", "Tiêu đề video", 45, "wrap", None),
        ("channel", "Kênh", 20, "show", None),
        ("b_keep", "① Giữ video? (Y/N)", 12, "edit", "yn"),
        ("why", "② Nếu N: lý do loại", 30, "edit", "why"),
        ("b_video_type", "③ Nếu Y: loại video", 30, "edit", "type"),
        ("b_data_tier", "④ Nếu Y: GOLD hay POOL", 13, "edit", "tier"),
        ("note", "⑤ Ghi chú (phân vân thì ghi UNSURE + lý do)", 35, "edit", None),
        ("youtube_id", "Mã video (không sửa)", 14, "show", None)]),
    "S2 Chấm QC": dict(src=vc.QC, cols=vc.QC_COLS, key="comment_id", who=MAIN, done="done", spec=[
        ("who", "Người làm", 9, "show", None),
        ("dest", "Điểm đến", 11, "show", None),
        ("set_vi", "Máy đã", 8, "show", None),
        ("reason_vi", "Lý do máy loại", 22, "show", None),
        ("text", "Bình luận", 70, "wrap", None),
        ("wrong", "① Máy làm SAI? (x)", 12, "edit", "x"),
        ("aspect", "② Nói về điểm đến? (x) — chỉ dòng GIỮ", 16, "edit", "x"),
        ("pii", "③ Lộ tên / địa chỉ người thường? (x) — chỉ dòng GIỮ", 16, "edit", "x"),
        ("done", "④ Đã đọc (x)", 10, "edit", "x"),
        ("comment_id", "Mã (không sửa)", 11, "show", None)]),
    "S3 Che thông tin": dict(src=vc.REVIEW, cols=vc.REVIEW_COLS, key="comment_id", who=MAIN, done="done", spec=[
        ("who", "Người làm", 9, "show", None),
        ("dest", "Điểm đến", 11, "show", None),
        ("comment_text", "Bình luận gốc", 60, "wrap", None),
        ("masked_text", "① Bình luận đã che — CHỈ điền khi cần che", 60, "edit", None),
        ("done", "② Đã xem (x)", 10, "edit", "x"),
        ("comment_id", "Mã (không sửa)", 11, "show", None)]),
}
S6_TAB = "S6 Phú Quốc (N1)"

INTRO = ("Nhóm ViTravel-ABSA đã thu khoảng 200.000 bình luận YouTube về 6 điểm đến du lịch Việt Nam. Máy đã tự chọn video, "
         "lọc bình luận rác và che số điện thoại, email. Trước khi gán nhãn, cần NGƯỜI kiểm tra xem máy làm đúng chưa. "
         "Kết quả kiểm tra được ghi vào bài báo để chứng minh dữ liệu đáng tin.")
HOW = ["1. Tìm mã của bạn (B1…N2) trong bảng Phân công bên dưới.",
       "2. Mở từng trang tính ở thanh dưới cùng. Chỉ làm các dòng có cột \"Người làm\" là mã của bạn "
       "(Dữ liệu → Tạo chế độ xem bộ lọc → lọc cột \"Người làm\"), hoặc kéo tới đúng số dòng ghi trong bảng.",
       "3. Chỉ điền vào ô NỀN VÀNG, theo thứ tự ① ② ③. Ô có mũi tên thì bấm để chọn.",
       "4. Cột \"Còn lại\" trong bảng tự đếm. Về 0 là bạn xong phần đó.",
       "5. Làm S4 trước (lâu nhất, cần mở YouTube), rồi S2, rồi S3. Chia làm vài buổi, mỗi buổi tối đa 45 phút."]
RULES = ["• Không xóa dòng, không thêm dòng, không sắp xếp cả trang, không sửa ô không có nền vàng.",
         "• Phân vân: bấm chuột phải vào ô → Nhận xét, gắn tên chủ nhiệm, rồi làm tiếp dòng khác.",
         "• S4: tự quyết định theo ý mình, KHÔNG hỏi người đã chọn video trước đó (trước 12:00 06/12).",
         "• Mỗi tối có làm, nhắn một dòng tiến độ vào nhóm Zalo trước 21:00. Vướng quá 2 tiếng: nhắn chủ nhiệm ngay."]
TASKS = [
    ("S4 · XEM LẠI VIDEO (~1 phút/video)",
     "Mục đích: một người thứ hai xem lại video đã được chọn, để đo hai người có quyết định giống nhau không và bắt video chọn nhầm.",
     ["Mở link → đọc tiêu đề, mô tả → tua lướt 3–4 đoạn (~40 giây) → đọc ~10 bình luận đầu.",
      "① Y nếu đủ CẢ 4: nói tiếng Việt; chủ yếu về điểm đến ở cột \"Điểm đến\"; có bình luận tiếng Việt; dài hơn 3 phút. Không đủ → N.",
      "② Nếu N: chọn lý do.",
      "③ Nếu Y: chọn loại nội dung chiếm hơn nửa video (không loại nào quá nửa → VLOG).",
      "④ Nếu Y: GOLD khi ít nhất một nửa số bình luận đã đọc nói về điểm đến (cảnh, ăn uống, giá, dịch vụ, chỗ ở, đi lại, con người); "
      "POOL khi bình luận chủ yếu nói về người làm video. Chỉ xét riêng video này."],
     ["Video", "① Giữ?", "② Lý do loại", "③ Loại video", "④ GOLD/POOL", "⑤ Ghi chú"],
     [["Lịch trình Sa Pa 3N2Đ chi tiết, chi phí 2 triệu", "Y", "", "TRAVEL_GUIDE", "GOLD", ""],
      ["Vlog 24h ăn sập chợ đêm Nha Trang; bình luận chủ yếu khen vlogger", "Y", "", "FOOD_REVIEW", "POOL", "bình luận về vlogger"],
      ["Top 10 bãi biển đẹp nhất Việt Nam", "N", "MULTI_DEST", "", "", "10 tỉnh"],
      ["Hạ Long – Cát Bà 2N1Đ, mô tả ghi \"khám phá vịnh Hạ Long\"", "Y", "", "VLOG", "GOLD", "UNSURE có một phần Cát Bà"]],
     [2, 3, 4, 5, 6, 7]),
    ("S2 · CHẤM QC (~40 phút cho 200 dòng)",
     "Mục đích: kiểm tra máy lọc rác sai bao nhiêu (cần dưới 5%) và ước lượng bao nhiêu bình luận thật sự nói về điểm đến. "
     "Bình luận bị loại vì trùng lặp không có trong mẫu (máy so khớp chính xác, đã kiểm bằng phần mềm).",
     ["Cột \"Máy đã\": LOẠI = máy cho là rác; GIỮ = máy cho là bình luận thật.",
      "① x khi máy SAI: LOẠI mà thật ra là bình luận tiếng Việt thật; GIỮ mà thật ra là rác "
      "(quảng cáo, rủ đăng ký kênh, chỉ có link, phần lớn tiếng nước ngoài, vô nghĩa). Máy đúng thì để trống.",
      "   Bình luận ngắn, chỉ emoji, khen vlogger (\"Đẹp quá\", \"😍\", \"Chúc kênh 1 triệu sub\") vẫn là bình luận thật: GIỮ là đúng.",
      "② Chỉ ở dòng GIỮ: x khi bình luận nhắc tới điểm đến (cảnh, đồ ăn, giá, dịch vụ, chỗ ở, đi lại, thời tiết, con người, an ninh, vệ sinh).",
      "③ Chỉ ở dòng GIỮ: x khi bình luận còn lộ tên người thường hoặc địa chỉ nhà riêng (như S3). Gần như luôn để trống; "
      "cột này đo xem bước S3 có bỏ sót không.",
      "④ x cho MỌI dòng đã đọc, kể cả dòng máy làm đúng."],
     ["Bình luận", "Máy đã", "① Máy làm SAI?", "② Nói về điểm đến?", "④ Đã đọc", "Vì sao"],
     [["Tour Phú Quốc bao nhiêu tiền vậy ạ", "LOẠI", "x", "", "x", "Câu hỏi thật, máy loại nhầm"],
      ["Bên mình nhận đặt tour giá tốt, lh 09xx", "LOẠI", "", "", "x", "Quảng cáo, loại đúng"],
      ["Nice video bro", "LOẠI", "", "", "x", "Tiếng nước ngoài, loại đúng"],
      ["Ghé kênh em xem vlog Đà Lạt nha", "GIỮ", "x", "", "x", "Rủ xem kênh là rác, máy giữ nhầm"],
      ["Đẹp quá 😍", "GIỮ", "", "", "x", "Bình luận thật, nhưng không nói cụ thể về điểm đến"],
      ["Đồ ăn chợ đêm rẻ mà ngon", "GIỮ", "", "x", "x", "Bình luận thật, nói về đồ ăn và giá"]], [2, 3, 4, 5, 6, 7]),
    ("S3 · CHE THÔNG TIN CÁ NHÂN",
     "Mục đích: không công bố tên, địa chỉ của người thường (yêu cầu đạo đức, pháp lý). Máy đã che số điện thoại, email.",
     ["① Cần che: chép NGUYÊN bình luận sang, chỉ thay tên người thường bằng [PERSON], địa chỉ nhà riêng bằng [ADDRESS]. "
      "Giữ nguyên phần còn lại, kể cả lỗi chính tả, emoji.",
      "   Không che (để trống ①): tên quán, khách sạn, địa danh, thương hiệu, tên vlogger / kênh, người nổi tiếng, địa chỉ cửa hàng.",
      "② x cho MỌI dòng đã xem, dù có che hay không."],
     ["Bình luận gốc", "① Bình luận đã che", "② Đã xem"],
     [["Mình tên là Lan, nhà ở hẻm 12 Trần Phú, ai qua ghé chơi", "Mình tên là [PERSON], nhà ở [ADDRESS], ai qua ghé chơi", "x"],
      ["Quán bà Tư ở chợ đêm ngon lắm", "(để trống: tên quán)", "x"],
      ["Chị Hằng quay đẹp quá", "(để trống: tên vlogger)", "x"]], [2, 4, 5]),
    ("S6 · CHỌN VIDEO PHÚ QUỐC (chỉ N1, hạn 18:00 thứ Năm 04/12)",
     "Mục đích: Phú Quốc có ít bình luận nhất. Chọn thêm video tốt để đủ dữ liệu.",
     ["Đọc 20 bình luận của mỗi video (bên dưới bảng trong trang S6).",
      "① Đếm số bình luận nói về Phú Quốc (cảnh, đồ ăn, giá, dịch vụ, chỗ ở, đi lại).",
      "② Y cho tối đa 4 video có từ 10/20 trở lên; ưu tiên video nhiều bình luận. Bình luận chủ yếu nói về vlogger → N."],
     None, None, None),
]


def clean(v):
    return ILLEGAL_CHARACTERS_RE.sub("", v) if isinstance(v, str) else v


def put(ws, r, c, v, formula=False, **style):
    cell = ws.cell(r, c, clean(v))
    if isinstance(v, str) and v.startswith("=") and not formula:
        cell.data_type = "s"  # bình luận mở đầu bằng "=" không được thành công thức
    for k, x in style.items():
        setattr(cell, k, x)
    return cell


def lists_sheet(wb):
    ws = wb.create_sheet(LIST_SHEET)
    ref = {}
    for j, (name, opts) in enumerate(LISTS.items(), 1):
        put(ws, 1, j, name, font=Font(bold=True))
        for i, o in enumerate(opts, 2):
            put(ws, i, j, o)
        col = letter(j)
        ref[name] = f"'{LIST_SHEET}'!${col}$2:${col}${len(opts) + 1}"
    ws.sheet_state = "hidden"
    return ref


def dropdown(ws, ref, col, first, last):
    dv = DataValidation(type="list", formula1=ref, allow_blank=True)
    dv.add(f"{col}{first}:{col}{last}")
    ws.add_data_validation(dv)


def display(tab, r, conf):
    v = dict(r, who=conf["who"][r["destination"]], dest=NAME[r["destination"]])
    if tab == "S2 Chấm QC":
        v["set_vi"] = "LOẠI" if r["set"] == "removed" else "GIỮ"
        v["reason_vi"] = REASON.get(r["reason"], r["reason"])
    return v


def work_sheet(wb, tab, conf, ref):
    rows = sorted(vc.read_csv(conf["src"]), key=lambda r: CODES.index(conf["who"][r["destination"]]))
    ws = wb.create_sheet(tab)
    spec = conf["spec"]
    for j, (_, label, width, kind, _) in enumerate(spec, 1):
        put(ws, 1, j, label, font=Font(bold=True, color="FFFFFF"), fill=HEAD,
            alignment=Alignment(wrap_text=True, vertical="center", horizontal="center"))
        ws.column_dimensions[letter(j)].width = width
    ws.row_dimensions[1].height = 45
    for i, r in enumerate(rows, 2):
        v = display(tab, r, conf)
        for j, (key, _, width, kind, _) in enumerate(spec, 1):
            c = put(ws, i, j, v.get(key) or None, border=THIN, alignment=Alignment(
                wrap_text=kind == "wrap", vertical="top"))
            if kind == "edit":
                c.fill = GREY if key in ("aspect", "pii") and r.get("set") == "removed" else YELLOW
        ws.cell(i, 1).fill = BAND[v["who"]]
        ws.cell(i, 1).font = Font(bold=True)
    for j, (_, _, _, _, lst) in enumerate(spec, 1):
        if lst:
            dropdown(ws, ref[lst], letter(j), 2, len(rows) + 1)
    ws.freeze_panes = "B2"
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


def s6_sheet(wb, ref):
    ws = wb.create_sheet(S6_TAB)
    s6 = s6_rows()
    head = ["Video", "Link", "Loại", "Năm", "Số bình luận", "① Bao nhiêu / 20 bình luận nói về Phú Quốc?",
            "② Chọn lên GOLD? (Y/N)"]
    for j, (h, w) in enumerate(zip(head, [8, 45, 14, 7, 11, 20, 14]), 1):
        put(ws, 1, j, h, font=Font(bold=True, color="FFFFFF"), fill=HEAD,
            alignment=Alignment(wrap_text=True, vertical="center", horizontal="center"))
        ws.column_dimensions[letter(j)].width = w
    ws.row_dimensions[1].height = 45
    for i, (r, n, _) in enumerate(s6, 2):
        for j, v in enumerate([f"Video {i - 1}", r["url"], r["video_type"], r["published"][:4], n, None, None], 1):
            put(ws, i, j, v, border=THIN, fill=YELLOW if j >= 6 else PatternFill())
        put(ws, i, 8, r["youtube_id"], font=Font(color="808080"))
    put(ws, 1, 8, "Mã video (không sửa)", font=Font(bold=True, color="FFFFFF"), fill=HEAD)
    ws.column_dimensions["H"].width = 14
    dropdown(ws, ref["yn"], "G", 2, len(s6) + 1)
    row = len(s6) + 3
    for k, (r, _, first) in enumerate(s6, 1):
        put(ws, row, 1, f"Video {k}", font=Font(bold=True, color="FFFFFF"), fill=HEAD)
        put(ws, row, 2, r["title"], font=Font(bold=True), fill=SUB)
        for t, txt in enumerate(first, 1):
            put(ws, row + t, 1, t, alignment=Alignment(horizontal="center", vertical="top"))
            put(ws, row + t, 2, txt, alignment=Alignment(wrap_text=True, vertical="top"), border=THIN)
            ws.merge_cells(start_row=row + t, start_column=2, end_row=row + t, end_column=7)
            ws.row_dimensions[row + t].height = 15 * max(1, math.ceil(len(txt) / 120))
        ws.merge_cells(start_row=row, start_column=2, end_row=row, end_column=7)
        row += len(first) + 2
    ws.freeze_panes = "A2"
    return s6


def guide_sheet(g, data):
    width = 8
    widths = [7, 26, 10, 22, 22, 22, 12, 11, 11, 11]
    for j, w in enumerate(widths, 1):
        g.column_dimensions[letter(j)].width = w
    row = [1]

    def line(text, size=11, bold=False, fill=None, color=None, height=None):
        r = row[0]
        c = put(g, r, 1, text, font=Font(size=size, bold=bold, color=color),
                alignment=Alignment(wrap_text=True, vertical="center"))
        if fill:
            for j in range(1, width + 3):
                g.cell(r, j).fill = fill
        g.merge_cells(start_row=r, start_column=1, end_row=r, end_column=width + 2)
        g.row_dimensions[r].height = height or 16 * max(1, math.ceil(len(text) / 150))
        row[0] += 1
        return c

    def heading(text):
        row[0] += 1
        line(text, size=13, bold=True, fill=SUB, height=24)

    def grid(head, rows, cols=None):
        cols = cols or list(range(1, len(head) + 1))
        r = row[0]
        for j, h in zip(cols, head):
            put(g, r, j, h, font=Font(bold=True, color="FFFFFF"), fill=HEAD,
                alignment=Alignment(wrap_text=True, horizontal="center", vertical="center"))
        g.row_dimensions[r].height = 32
        for i, vals in enumerate(rows, r + 1):
            for j, v in zip(cols, vals):
                put(g, i, j, v, border=THIN, alignment=Alignment(wrap_text=True, vertical="top"))
            g.row_dimensions[i].height = 16 * max(math.ceil(len(str(v)) / widths[j - 1]) for j, v in zip(cols, vals))
        row[0] = r + len(rows) + 1
        return r

    line("KIỂM TRA DỮ LIỆU ViTravel-ABSA", size=18, bold=True, fill=HEAD, color="FFFFFF", height=34)
    line(f"Hạn chót: {DEADLINE}   ·   Riêng S6 (N1): 18:00 thứ Năm 04/12", size=12, bold=True, color="C00000", height=22)
    heading("Đây là gì?")
    line(INTRO)
    heading("Bắt đầu thế nào?")
    for h in HOW:
        line(h)

    heading("Phân công và tiến độ (cột \"Còn lại\" tự đếm, về 0 là xong)")
    head = ["Mã", "Tên", "Miền", "S2 Chấm QC", "S3 Che thông tin", "S4 Xem lại video",
            "S6", "Còn lại S2", "Còn lại S3", "Còn lại S4"]
    r0 = grid(head, [])
    for i, (code, region, main, other) in enumerate(PEOPLE, r0 + 1):
        def span(tab):
            idx = [k + 2 for k, r in enumerate(data[tab]) if SHEETS[tab]["who"][r["destination"]] == code]
            return f"{NAME[main if tab != 'S4 Xem lại video' else other]}\ndòng {idx[0]}–{idx[-1]} ({len(idx)})"

        def left(tab):
            spec = [s[0] for s in SHEETS[tab]["spec"]]
            col = lambda k: letter(spec.index(k) + 1)  # noqa: E731
            return (f"=COUNTIFS('{tab}'!{col('who')}:{col('who')},\"{code}\","
                    f"'{tab}'!{col(SHEETS[tab]['done'])}:{col(SHEETS[tab]['done'])},\"\")")
        vals = [code, NAMES.get(code), region, span("S2 Chấm QC"), span("S3 Che thông tin"), span("S4 Xem lại video"),
                "7 video" if code == "N1" else "—", left("S2 Chấm QC"), left("S3 Che thông tin"), left("S4 Xem lại video")]
        for j, v in enumerate(vals, 1):
            put(g, i, j, v, formula=j >= 8, border=THIN, alignment=Alignment(wrap_text=True, vertical="center",
                                                             horizontal="center" if j != 2 else "left"))
        g.cell(i, 1).fill, g.cell(i, 1).font = BAND[code], Font(bold=True)
        g.cell(i, 2).fill = YELLOW
        g.row_dimensions[i].height = 32
    row[0] = r0 + len(PEOPLE) + 1
    line("Ai cũng làm S2 và S3 cho điểm đến của miền mình, S4 cho điểm đến của miền khác (không ai tự xem lại phần của miền mình).",
         color="595959")

    for title, why, steps, head, examples, cols in TASKS:
        heading(title)
        line(why, bold=True)
        for s in steps:
            line(s)
        if examples:
            line("Ví dụ:", bold=True)
            grid(head, examples, cols)
    heading("Quy tắc chung")
    for s in RULES:
        line(s)
    g.sheet_view.showGridLines = False


def cmd_export(args):
    wb = Workbook()
    g = wb.active
    g.title = "Hướng dẫn"
    ref = lists_sheet(wb)
    data = {tab: work_sheet(wb, tab, conf, ref) for tab, conf in SHEETS.items()}
    s6 = s6_sheet(wb, ref)
    guide_sheet(g, data)
    wb.move_sheet(LIST_SHEET, offset=len(wb.sheetnames))
    wb.active = 0
    wb.save(OUT)
    print(f"Đã tạo {OUT}: " + ", ".join(f"{t} {len(r)} dòng" for t, r in data.items()) + f", S6 {len(s6)} video.")


def first_word(v):
    return v.split(" ")[0].upper() if v else ""


def cmd_import(args):
    wb = load_workbook(args.file, read_only=True, data_only=True)
    for tab, conf in SHEETS.items():
        label = {s[1]: s[0] for s in conf["spec"]}
        it = wb[tab].iter_rows(values_only=True)
        head = [label.get(h) for h in next(it)]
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
            if tab == "S4 Xem lại video":
                r.update(b_keep=first_word(v["b_keep"])[:1], b_video_type=first_word(v["b_video_type"]),
                         b_data_tier=first_word(v["b_data_tier"]),
                         b_note=" ".join(x for x in (first_word(v["why"]), v["note"]) if x))
            else:
                r.update({k: v[k] for k in need if k != conf["key"]})
        vc.write_csv(conf["src"], conf["cols"], rows)
        print(f"[{tab}] đã ghi {len(rows)} dòng vào {conf['src']}")
    print(f"[{S6_TAB}] video | link | loại | năm | số bình luận | nói về PQ /20 | lên GOLD | mã")
    for vals in wb[S6_TAB].iter_rows(min_row=2, max_row=8, values_only=True):
        print("  " + " | ".join("" if x is None else str(x) for x in vals[:8]))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("export")
    sub.add_parser("import").add_argument("file")
    args = p.parse_args()
    {"export": cmd_export, "import": cmd_import}[args.cmd](args)


if __name__ == "__main__":
    main()
