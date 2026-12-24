"""Dựng hướng dẫn v1.4 từ docx v1.3: chèn/sửa đúng chỗ, giữ định dạng gốc; rồi xuất Markdown từ chính docx kết quả.
Cần python-docx. Chạy từ thư mục gốc repo:
  python scripts/build_guideline_v14.py docs/huong_dan_gan_nhan/ABSA_Du_Lich_Annotation_Guidelines_version1.3_DoThiMinhPhung.docx \
      docs/huong_dan_gan_nhan/ABSA_Du_Lich_Annotation_Guidelines_version1.4_DoThiMinhPhung.docx docs/huong_dan_gan_nhan/ABSA_Du_Lich_Annotation_Guidelines_version1.4_DoThiMinhPhung.md
Sửa nội dung v1.4 ở script này rồi chạy lại; không sửa tay bản .md."""
import copy, re, sys
import docx
from docx.oxml.ns import qn
from lxml import etree

SRC, OUT_DOCX, OUT_MD = sys.argv[1:4]
d = docx.Document(SRC)
body = d.element.body
W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


def txt(el):
    return "".join(t.text or "" for t in el.iter(qn("w:t")))


def paras():
    return [p for p in body.iter(qn("w:p")) if p.getparent() is body]


def find_p(start, exact=False):
    hits = [p for p in paras() if (txt(p) == start if exact else txt(p).startswith(start))]
    assert len(hits) == 1, f"anchor {start!r}: {len(hits)} kết quả"
    return hits[0]


def style_of(p):
    s = p.find(f"{{{W}}}pPr/{{{W}}}pStyle")
    return s.get(qn("w:val")) if s is not None else ""


def heading_level(el):
    if el.tag != qn("w:p"):
        return None
    m = re.match(r"Heading(\d)", style_of(el))
    return int(m.group(1)) if m else None


def end_of_section(heading_text):
    """Phần tử cuối cùng của mục (trước tiêu đề kế tiếp cùng cấp hoặc cao hơn)."""
    h = find_p(heading_text, exact=True)
    lvl = heading_level(h)
    el = h
    while True:
        nxt = el.getnext()
        if nxt is None or nxt.tag == qn("w:sectPr"):
            return el
        hl = heading_level(nxt)
        if hl is not None and hl <= lvl:
            return el
        el = nxt


def tables_in_section(heading_text):
    h = find_p(heading_text, exact=True)
    last, out, el = end_of_section(heading_text), [], h
    while el is not last:
        el = el.getnext()
        if el.tag == qn("w:tbl"):
            out.append(el)
    return out


# ---------- tạo phần tử theo định dạng của v1.3 ----------
def runs(text, base_rpr=None):
    """'**đậm**' -> run đậm."""
    out = []
    for i, seg in enumerate(re.split(r"\*\*", text)):
        if not seg:
            continue
        r = etree.SubElement(etree.Element(qn("w:p")), qn("w:r"))
        rpr = copy.deepcopy(base_rpr) if base_rpr is not None else etree.Element(qn("w:rPr"))
        if i % 2:
            etree.SubElement(rpr, qn("w:b")); etree.SubElement(rpr, qn("w:bCs"))
        if len(rpr):
            r.insert(0, rpr)
        t = etree.SubElement(r, qn("w:t")); t.text = seg
        t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
        out.append(r)
    return out


def mk_p(text, kind="body"):
    p = etree.Element(qn("w:p"))
    ppr = etree.SubElement(p, qn("w:pPr"))
    if kind in ("h2", "h3"):
        etree.SubElement(ppr, qn("w:pStyle")).set(qn("w:val"), "Heading" + kind[1])
    elif kind == "bullet":
        etree.SubElement(ppr, qn("w:pStyle")).set(qn("w:val"), "ListParagraph")
        num = etree.SubElement(ppr, qn("w:numPr"))
        etree.SubElement(num, qn("w:ilvl")).set(qn("w:val"), "0")
        etree.SubElement(num, qn("w:numId")).set(qn("w:val"), "2")
        sp = etree.SubElement(ppr, qn("w:spacing")); sp.set(qn("w:after"), "60")
        etree.SubElement(ppr, qn("w:jc")).set(qn("w:val"), "both")
    else:
        sp = etree.SubElement(ppr, qn("w:spacing")); sp.set(qn("w:after"), "100")
        etree.SubElement(ppr, qn("w:jc")).set(qn("w:val"), "both")
    for r in runs(text):
        p.append(r)
    return p


def mk_cell_p(text, bold=False):
    p = etree.Element(qn("w:p"))
    ppr = etree.SubElement(p, qn("w:pPr"))
    sp = etree.SubElement(ppr, qn("w:spacing")); sp.set(qn("w:after"), "0"); sp.set(qn("w:line"), "260")
    rpr = etree.Element(qn("w:rPr"))
    for tag in (("w:b", "w:bCs") if bold else ()):
        etree.SubElement(rpr, qn(tag))
    for t, v in (("w:sz", "23"), ("w:szCs", "23")):
        etree.SubElement(rpr, qn(t)).set(qn("w:val"), v)
    for r in runs(text, rpr):
        p.append(r)
    return p


def mk_tc(text, width, header):
    tc = etree.Element(qn("w:tc"))
    tcpr = etree.SubElement(tc, qn("w:tcPr"))
    w = etree.SubElement(tcpr, qn("w:tcW")); w.set(qn("w:type"), "dxa"); w.set(qn("w:w"), str(width))
    b = etree.SubElement(tcpr, qn("w:tcBorders"))
    for side in ("top", "left", "bottom", "right"):
        e = etree.SubElement(b, qn("w:" + side))
        e.set(qn("w:val"), "single"); e.set(qn("w:color"), "8C8C8C"); e.set(qn("w:sz"), "4")
    if header:
        s = etree.SubElement(tcpr, qn("w:shd")); s.set(qn("w:fill"), "E7E6E6"); s.set(qn("w:color"), "auto"); s.set(qn("w:val"), "clear")
    m = etree.SubElement(tcpr, qn("w:tcMar"))
    for side, v in (("top", 60), ("left", 100), ("bottom", 60), ("right", 100)):
        e = etree.SubElement(m, qn("w:" + side)); e.set(qn("w:type"), "dxa"); e.set(qn("w:w"), str(v))
    for line in text.split("\n"):
        tc.append(mk_cell_p(line, bold=header))
    return tc


def mk_table(rows, widths):
    assert abs(sum(widths) - 9071) < 5 and all(len(r) == len(widths) for r in rows)
    tbl = etree.Element(qn("w:tbl"))
    pr = etree.SubElement(tbl, qn("w:tblPr"))
    w = etree.SubElement(pr, qn("w:tblW")); w.set(qn("w:type"), "dxa"); w.set(qn("w:w"), "9071")
    b = etree.SubElement(pr, qn("w:tblBorders"))
    for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = etree.SubElement(b, qn("w:" + side)); e.set(qn("w:val"), "single"); e.set(qn("w:color"), "auto"); e.set(qn("w:sz"), "4")
    g = etree.SubElement(tbl, qn("w:tblGrid"))
    for x in widths:
        etree.SubElement(g, qn("w:gridCol")).set(qn("w:w"), str(x))
    for i, row in enumerate(rows):
        tr = etree.SubElement(tbl, qn("w:tr"))
        if i == 0:
            etree.SubElement(etree.SubElement(tr, qn("w:trPr")), qn("w:tblHeader"))
        for cell, x in zip(row, widths):
            tr.append(mk_tc(cell, x, header=(i == 0)))
    return tbl


def add_rows(tbl, rows):
    """Thêm dòng vào bảng có sẵn, dùng lại tcPr của dòng cuối."""
    last = tbl.findall(qn("w:tr"))[-1]
    for row in rows:
        tr = copy.deepcopy(last)
        tcs = tr.findall(qn("w:tc"))
        assert len(tcs) == len(row), (len(tcs), row)
        for tc, text in zip(tcs, row):
            for p in tc.findall(qn("w:p")):
                tc.remove(p)
            for line in text.split("\n"):
                tc.append(mk_cell_p(line))
        tbl.append(tr)


def blocks(spec):
    """spec: list of ('body'|'bullet'|'h2'|'h3', text) hoặc ('table', rows, widths)."""
    out = []
    for item in spec:
        if item[0] == "table":
            out.append(mk_table(item[1], item[2]))
        else:
            out.append(mk_p(item[1], item[0]))
    return out


def insert_after(el, spec):
    for new in blocks(spec):
        el.addnext(new)
        el = new
    return el


def set_text(p, old, new):
    for t in p.iter(qn("w:t")):
        if old in (t.text or ""):
            t.text = t.text.replace(old, new)
            return
    raise AssertionError(f"không thấy {old!r} trong {txt(p)[:60]!r}")


def replace_in_table(tbl, old, new, count):
    n = 0
    for t in tbl.iter(qn("w:t")):
        if t.text and old in t.text:
            t.text = t.text.replace(old, new); n += 1
    assert n == count, (old, n)


W2, W3, W4 = [4536, 4535], [2600, 3271, 3200], [2400, 2700, 1400, 2571]

# =====================================================================
# 0. Trang bìa và mục lục
# =====================================================================
set_text(find_p("Phiên bản: "), "1.3", "1.4 (chốt nội dung 22/12/2026, khóa 24/12/2026)")
set_text(find_p("TP. HỒ CHÍ MINH, THÁNG 11"), "THÁNG 11", "THÁNG 12")

# Mục lục tĩnh (số trang cũ) -> trường TOC, Word cập nhật khi mở
toc_h = find_p("MỤC LỤC", exact=True)
el = toc_h.getnext()
while heading_level(el) is None:
    nxt = el.getnext(); body.remove(el); el = nxt
fld = etree.fromstring(
    f'<w:p xmlns:w="{W}"><w:r><w:fldChar w:fldCharType="begin" w:dirty="true"/></w:r>'
    '<w:r><w:instrText xml:space="preserve"> TOC \\o "1-3" \\h \\z \\u </w:instrText></w:r>'
    '<w:r><w:fldChar w:fldCharType="separate"/></w:r>'
    '<w:r><w:t>Mục lục: nhấn chuột phải, chọn Update Field để cập nhật số trang.</w:t></w:r>'
    '<w:r><w:fldChar w:fldCharType="end"/></w:r></w:p>')
toc_h.addnext(fld)
brk = etree.fromstring(f'<w:p xmlns:w="{W}"><w:r><w:br w:type="page"/></w:r></w:p>')
fld.addnext(brk)
st = d.settings.element
if st.find(qn("w:updateFields")) is None:
    u = etree.SubElement(st, qn("w:updateFields")); u.set(qn("w:val"), "true")

# =====================================================================
# 1. Tóm tắt thay đổi: Phiên bản 1.4
# =====================================================================
h13 = find_p("Phiên bản 1.3 (so với 1.2)", exact=True)
anchor = h13.getprevious()
insert_after(anchor, [
    ("h2", "Phiên bản 1.4 (so với 1.3)"),
    ("body", "Phiên bản 1.4 bổ sung quy tắc và ví dụ cho các trường hợp mà người gán nhãn hiểu khác nhau trong đợt gán nhãn thử 300 bình luận với 6 người (κ của quyết định có khía cạnh hay không là 0,605; F1 span khía cạnh khớp chính xác 0,471; tỷ lệ bình luận có khía cạnh giữa các người gán nhãn dao động từ 28,4% đến 56,9%). **Các bổ sung suy ra từ nguyên tắc và quy tắc sẵn có của phiên bản 1.3**, trừ bốn trường hợp C1–C4 và các quyết định của nhóm được ghi rõ bên dưới. Phiên bản này đổi tên một mã và ba nhóm cho khỏi trùng với target (mục 5.5.1). Số lượng mã danh mục (18), nhóm (13), target (3), nhãn cảm xúc (5), nghĩa của từng mã và schema các tệp không thay đổi. Đợt gán nhãn thử dùng phiên bản 1.3; tập test, dev và train được gán nhãn theo phiên bản 1.4."),
    ("table", [
        ["STT", "Nội dung thay đổi", "Vị trí", "Căn cứ trong v1.3"],
        ["1", "Bốn câu hỏi kiểm tra trước khi tạo khía cạnh; bảng phạm vi đối tượng; bảng phân biệt đánh giá và không đánh giá; cách xử lý khi còn phân vân", "Mục 5.4; 13.1", "Nguyên tắc 1, 2, 10; mục 4.4, 5.3, 5.4, 6.4, 10.2, 10.6, 10.10, Ví dụ 10"],
        ["2", "Làm rõ điều kiện khía cạnh ẩn: lời khen chung, từ đánh giá chỉ ra danh mục, từ chỉ việc đi hoặc trải nghiệm", "Mục 5.3; 10.2; 15.3", "Mục 5.3, 10.2, 4.4, Ví dụ 8"],
        ["3", "Ranh giới span: aspect_text, opinion span, evidence span; khoảng trắng, dấu câu, placeholder", "Mục 5.2; 7.1; 7.2; 7.3; 8.1", "Mục 5.2, 7.1 (đoạn ngắn nhất), 7.2"],
        ["4", "Ví dụ target cho các danh mục có hai target", "Mục 4.3; 4.4", "Mục 4.1, 4.2, 4.3"],
        ["5", "Cặp danh mục dễ nhầm: SCENERY và ACCOMMODATION, tiện nghi ngoài cơ sở lưu trú, SAFETY và ENVIRONMENT, PRICE và SERVICE_QUALITY khi bị nói thách; thứ tự chọn danh mục", "Mục 5.6.1, 5.6.2, 5.6.5, 5.6.9–5.6.13; 10.9", "Mục 4.3, 5.5.2, 5.7, 8.5, 10.9"],
        ["6", "Ví dụ cho các cụm đánh giá mức trung bình; từ mô tả không tự mang cực tính; so sánh trước và nay", "Mục 6.9; 6.10; 6.11", "Mục 6.3, 6.4, 6.6, 6.7, 6.9, 7.2, 11.3"],
        ["7", "comment_type: hệ quả của thứ tự ưu tiên, câu cảm thán dạng hỏi, câu hỏi kèm lời khen; sarcasm cần đủ hai vế", "Mục 9.2; 9.3", "Mục 6.8, 9.2, 9.3, 10.4.2, 15.3"],
        ["8", "Trường hợp đặc biệt mới: người xuất hiện trong video, video sai thông tin, bình luận dài nhiều chủ đề, chơi chữ; thêm dòng cho các bảng 10.2, 10.5, 10.9; phản ứng cảm xúc bằng chữ; danh tiếng; vùng và cả nước", "Mục 10.2, 10.3, 10.5, 10.6, 10.9, 10.10, 10.12–10.15", "Mục 4.1, 5.5.2, 10.3, 10.4, 10.6, 10.10"],
        ["9", "Cách đánh dấu bình luận cần loại khi gán nhãn", "Mục 10.7", "Mục 10.7; 13.1 bước 2 và 12"],
        ["10", "context_used chỉ dùng TITLE, DESCRIPTION trong mục tiêu 1; placeholder [USER], [PHONE]; dialect_terms chép đúng văn bản", "Mục 10.8; 10.11; 15.3", "Mục 10.8, 10.11, 15.3, Phần XVIII"],
        ["11", "Thao tác trên công cụ gán nhãn: vùng, thuộc tính, relation", "Mục 11.4", "Mục 11.1–11.3, 13.6"],
        ["12", "Gán nhãn kép train và dev 10%; cặp gán nhãn test khác miền, đổi cặp hằng tuần; F1 span sát hạch tính theo khớp chồng lấn; cách chấm sát hạch đợt đầu; ghi đúng số người gán nhãn là 6, mỗi miền hai người", "Mục 2.4.1; 2.4.4; 13.2; 13.5", "Quyết định của nhóm ngày 09/12 và 16/12/2026; mục 13.2 (10–15%)"],
        ["13", "Bổ sung checklist", "Mục 17.1", "—"],
        ["14", "Đổi tên mã SERVICE thành SERVICE_QUALITY; đổi tên nhóm DESTINATION thành NATURE_ENVIRONMENT, SERVICE thành SERVICE_QUALITY, VIDEO thành VIDEO_QUALITY. Tên target giữ nguyên", "Mục 5.5.1; 5.5.2; 5.7", "Mục 4.1, 5.5.1"],
        ["15", "Bình luận có ý kiến về video kèm thông tin du lịch neutral là VIDEO_OPINION, thống nhất với thứ tự ưu tiên ở mục 9.2", "Mục 9.1; 15.3", "Mục 9.2"],
        ["16", "selection_strategy: STRATIFIED gồm cả cách chọn theo điểm của bộ lọc", "Mục 3.6", "Quyết định của nhóm ngày 21/12/2026"],
    ], [700, 4371, 2000, 2000]),
    ("body", "Ba đề xuất trong bản nháp họp ngày 16/12 không được đưa vào vì trái với phiên bản 1.3: khu vui chơi có vé là SERVICE (mục 4.3 quy định DESTINATION khi được đánh giá như điểm tham quan); cảnh nhìn từ nơi lưu trú là ACCOMMODATION (mục 4.3 và 8.5 quy định SCENERY, target SERVICE); “tạm” mặc định là positive (mục 6.9 quy định theo ngữ cảnh)."),
    ("body", "**Bốn trường hợp phiên bản 1.3 chưa quy định.** Chủ nhiệm dự án duyệt cách gán dưới đây ngày 22/12/2026; áp dụng cho toàn bộ dữ liệu gán theo phiên bản 1.4."),
    ("table", [
        ["Mã", "Trường hợp", "Cách gán", "Lý do"],
        ["C1", "Địa điểm lân cận thuộc tỉnh khác mà video giới thiệu trong chuyến đi (ví dụ một điểm thuộc Lai Châu trong video về Sa Pa)", "Gán như thuộc điểm đến khi tiêu đề hoặc mô tả đặt địa điểm đó trong chuyến đi tới điểm đến", "Video tập gold đã được duyệt là thuộc điểm đến; mục 10.10 chưa nói đến trường hợp này"],
        ["C2", "Bình luận chỉ dùng từ trỏ nơi chốn, không kèm danh từ (“Ở đây đẹp quá”)", "Khía cạnh ẩn, đối tượng lấy từ tiêu đề; context_used TITLE", "Mục 5.3: đối tượng không được nêu bằng chữ; mục 10.8 chỉ có ví dụ kèm danh từ (“Ở đây biển đẹp thật”)"],
        ["C3", "Lời khen chung kèm lời cảm ơn chia sẻ (“Hay quá, cảm ơn bạn chia sẻ”)", "Không gán: các mảng rỗng, OTHER. Chỉ gán VIDEO_QUALITY khi bình luận nêu video, clip, kênh hoặc cách làm video", "Nguyên tắc 2 và mục 10.2."],
        ["C4", "Thêm vào bảng 10.9: hoang sơ, yên bình, mộc mạc, trong lành → thường positive", "Áp dụng như các dòng “Thường positive” khác của bảng", "Bảng 10.9 là danh sách mở; đã duyệt theo nguyên tắc 8"],
    ], [700, 2900, 2900, 2571]),
    ("body", "**Những điểm người gán nhãn cần làm khác so với phiên bản 1.3.** Bảng này tóm tắt để tra nhanh; quy tắc đầy đủ nằm ở mục được dẫn."),
    ("table", [
        ["Tình huống", "Phiên bản 1.3", "Phiên bản 1.4", "Mục"],
        ["Quyết định bình luận có khía cạnh hay không", "Một nguyên tắc chung: có căn cứ cho thấy đối tượng đang được đánh giá", "Trả lời lần lượt bốn câu hỏi; tra bảng phạm vi và bảng đánh giá. Vẫn còn hai cách hiểu thì không tạo khía cạnh, chọn NEEDS_ADJUDICATION", "5.4"],
        ["“Ở đây đẹp quá”, “Chỗ này thích ghê”", "Chưa quy định", "Khía cạnh ẩn, đối tượng lấy từ tiêu đề, context_used TITLE", "5.3"],
        ["“Hay quá, cảm ơn bạn chia sẻ”", "Chưa quy định", "Không gán, OTHER", "10.2"],
        ["“Mê Đà Lạt luôn” và “Nhớ Sa Pa ghê”", "Chưa có ví dụ", "Câu đầu là OVERALL, positive; câu sau không gán", "5.4"],
        ["“Món nổi tiếng”, “Nghe nói đắt”", "Không gán khi chỉ thuật lại lời người khác; chưa nói đến danh tiếng", "Danh tiếng cũng xử lý như thuật lại: không gán, trừ khi người viết xác nhận", "10.6"],
        ["“Chị xinh quá”, “Anh dẫn duyên”", "Cách dẫn thuộc VIDEO; chưa nói đến ngoại hình", "Ngoại hình, tính cách, đời tư: không gán. Cách dẫn, nội dung: VIDEO_QUALITY", "10.12"],
        ["Địa điểm lân cận thuộc tỉnh khác", "Chưa quy định", "Gán khi tiêu đề hoặc mô tả đặt địa điểm đó trong chuyến đi tới điểm đến", "10.10"],
        ["Khoanh aspect_text và opinion span", "Lấy đoạn ngắn nhất đủ nghĩa", "Vẫn ngắn nhất, có bảng Lấy và Không lấy. Bỏ “này”, “đó”, tiểu từ cuối câu, dấu câu, emoji; giữ từ phủ định và từ chỉ mức độ", "5.2; 7.1"],
        ["“Rộng”, “xa”, “đông”, “lạnh”", "Chưa có quy tắc riêng", "Nêu sự việc là neutral; có dấu hiệu khen chê thì theo dấu hiệu", "6.10"],
        ["“Hồi trước nước trong, giờ toàn rác”", "Chưa quy định", "Cảm xúc theo ý kiến về hiện nay, không gán mixed", "6.11"],
        ["Người bán “chặt chém”", "PRICE, có thể thêm mã về phục vụ", "Chê giá: PRICE. Chê người bán: SERVICE_QUALITY. Gán cả hai khi bình luận chê cả hai", "5.6.12; 10.9"],
        ["Khen video kèm thông tin du lịch neutral", "Định nghĩa ở mục 9.1 đòi mọi khía cạnh có target VIDEO, chưa khớp mục 9.2", "VIDEO_OPINION", "9.1; 9.2"],
        ["Bình luận spam, lạc đề còn sót", "Có danh sách loại, chưa có cách đánh dấu khi gán", "Để mảng rỗng, OTHER, NEEDS_ADJUDICATION, ghi chú “LOAI: <mã>”", "10.7"],
        ["Mã về chất lượng phục vụ", "SERVICE", "SERVICE_QUALITY. SERVICE chỉ còn là target", "5.5.1"],
    ], [2300, 2200, 3571, 1000]),
])

# =====================================================================
# 2. Quy mô: gán kép 10%
# =====================================================================
t241 = tables_in_section("2.4.1. Hai tầng dữ liệu")[1]
replace_in_table(t241, "10–15%", "10%", 2)
insert_after(t241, [("body", "Tỷ lệ gán nhãn kép 10% cho train và dev được nhóm chốt ngày 09/12/2026 (mức thấp của khoảng 10–15% trong phiên bản 1.3).")])
t244 = tables_in_section("2.4.4. Ước lượng công sức gán nhãn")[0]
replace_in_table(t244, "Gán nhãn kép 10–15% tập train và dev", "Gán nhãn kép 10% tập train và dev", 1)
replace_in_table(t244, "khoảng 1.800", "khoảng 1.200", 1)
replace_in_table(t244, "30–60 giờ", "20–40 giờ", 1)
set_text(find_p("Tổng khoảng 370–750 giờ"), "370–750", "350–740")

# =====================================================================
# 3. Phần IV — target
# =====================================================================
t43 = tables_in_section("4.3. Ràng buộc giữa target và aspect_category")[0]
insert_after(t43, [
    ("body", "**Ví dụ bổ sung (v1.4).** Với các danh mục có thể đi với hai target, áp dụng quy tắc 4.2: cơ sở, sản phẩm hoặc một lần dùng dịch vụ cụ thể là SERVICE; đặc điểm chung của điểm đến là DESTINATION."),
    ("bullet", "FOOD: “Hải sản ở đây tươi” → DESTINATION (ẩm thực của vùng); “Quán này nướng ngon”, “Bữa tối hôm đó dở” → SERVICE (một quán, một lần dùng dịch vụ)."),
    ("bullet", "PRICE: “Ở đây cái gì cũng đắt” → DESTINATION; “Vé cáp treo hơi mắc” → DESTINATION (giá vé điểm tham quan); “Homestay này giá mềm” → SERVICE."),
    ("bullet", "TRANSPORT: “Đường đèo nhiều ổ gà” → DESTINATION; “Nhà xe chạy ẩu”, “Tàu của hãng này sạch sẽ”, “Thuê xe qua ứng dụng rất tiện” → SERVICE."),
    ("bullet", "ACTIVITY: “Tắm biển ở đây thích lắm” → DESTINATION (hoạt động tự do); “Tour lặn ngắm san hô vui lắm” → SERVICE (dịch vụ đã mua)."),
    ("bullet", "ATTRACTION: khu vui chơi có vé vẫn là DESTINATION khi được đánh giá như một điểm tham quan (bảng trên)."),
])
t44 = tables_in_section("4.4. Phân biệt ý kiến về điểm đến và ý kiến về video")[0]
add_rows(t44, [
    ["“Anh dẫn duyên, nói dễ hiểu.”", "VIDEO_QUALITY, VIDEO, positive", "Khen cách dẫn của người làm video (mục 4.1)."],
    ["“Chị xinh quá.”, “Anh này ăn khỏe ghê.”", "Các mảng rỗng; OTHER", "Nhận xét ngoại hình hoặc thói quen của người trong video, không phải video và không phải điểm đến (mục 10.12)."],
    ["“Đẹp quá chị Mai ơi!”", "Các mảng rỗng; OTHER", "Có thể khen người được gọi tên, có thể khen cảnh (mục 10.2)."],
    ["“Cảnh trong clip đẹp thật, mà nhạc nền to quá.”", "A1: SCENERY, DESTINATION, positive\nA2: VIDEO_QUALITY, VIDEO, negative", "Hai đối tượng, hai khía cạnh."],
])

# =====================================================================
# 4. Phần V — khía cạnh
# =====================================================================
insert_after(find_p("aspect_text không nhất thiết tự nó nêu rõ thuộc tính"), [
    ("body", "**Ranh giới của aspect_text (v1.4).** Lấy danh từ trung tâm cùng các định ngữ làm nên tên đối tượng; bỏ các thành phần không gọi tên đối tượng. Quy tắc này cụ thể hóa yêu cầu “ngắn nhất chỉ đối tượng” ở trên."),
    ("table", [
        ["Lấy", "Không lấy"],
        ["Danh từ trung tâm và định ngữ: “quán ăn”, “cáp treo”, “chợ đêm”, “giá phòng”, “phòng tắm”", "Từ chỉ định: “này”, “đó”, “kia”, “ấy” (“quán này” → “quán”)"],
        ["Tên riêng đi liền sau danh từ: “biển Nha Trang”, “chợ nổi Cái Răng”", "Cụm giới từ chỉ nơi chốn: “ở Bãi Cháy”, “bên trong” (“Khách sạn ở Bãi Cháy đắt quá” → “Khách sạn”, như ví dụ trên)"],
        ["Tên hoạt động khi chính hoạt động là khía cạnh ACTIVITY: “tắm biển”, “đi cáp treo”", "Sở hữu: “của mình”, “của anh”; lượng từ và số từ: “những”, “các”, “nhiều”, “mấy”, “khoảng”"],
        ["Với VIDEO_QUALITY: từ chỉ video hoặc người làm video: “video”, “clip”, “kênh”, “cách quay”, “bạn”, “anh”", "Con số và giá: “vé 170k” → “vé”; động từ đứng trước khi khía cạnh không phải hoạt động: “đi Đà Lạt” → “Đà Lạt”"],
    ], W2),
])

insert_after(find_p("Không dùng khía cạnh ẩn khi bình luận chỉ có từ cảm thán chung"), [
    ("body", "**Làm rõ điều kiện khía cạnh ẩn (v1.4):**"),
    ("bullet", "Lời khen chung gồm “đẹp”, “tuyệt”, “tuyệt vời”, “hay”, “đỉnh”, “chất”, “xịn”, “ấn tượng”, “đã mắt”, “thích”, “ok”. Video du lịch hầu như luôn có cả cảnh lẫn cách quay, nên lời khen chung đứng một mình không đủ điều kiện khía cạnh ẩn (“Đẹp quá!” ở mục 4.4 và 10.2)."),
    ("bullet", "Lời khen chung đủ điều kiện khi bình luận có từ chỉ việc đi hoặc trải nghiệm (“đi”, “ghé”, “ở”, “ăn”, “quay lại”, “nhất định phải đến”): khi đó người viết nói về nơi chốn hoặc dịch vụ, không nói về video. Ví dụ 8: “Đi một lần là mê luôn…” dưới video về chợ nổi → ATTRACTION."),
    ("bullet", "Điều kiện “danh mục có thể xác định mà không cần suy đoán” được thỏa khi từ đánh giá tự nó chỉ ra danh mục, hoặc chỉ ra danh mục khi đọc cùng tiêu đề: “mắc”, “rẻ” → PRICE (“Mắc quá!” ở mục 10.2); “trong lành” → ENVIRONMENT; “đông”, “chen chúc” → CROWDING; “lạnh”, “nóng”, “mưa” → WEATHER; “ngon”, “dở” dưới video về món ăn → FOOD."),
    ("bullet", "Khía cạnh ẩn luôn có opinion span (điều kiện thứ nhất) nên không bao giờ mang nhãn neutral. Khía cạnh ẩn luôn ghi TITLE hoặc DESCRIPTION trong context_used (mục 15.3); không chỉ ra được tiêu đề hay mô tả nào xác định đối tượng thì không phải khía cạnh ẩn."),
    ("bullet", "VIDEO_QUALITY không dùng khía cạnh ẩn: chỉ gán khi bình luận nêu video, clip, kênh, cách quay, cách dẫn hoặc người làm video (mục 4.4)."),
    ("bullet", "Bình luận chỉ dùng từ trỏ nơi chốn, không kèm danh từ (“Ở đây đẹp quá”, “Chỗ này thích ghê”): từ trỏ nơi chốn cho biết người viết nói về nơi chốn, không nói về video. Gán khía cạnh ẩn với đối tượng lấy từ tiêu đề (trường hợp C2)."),
])

insert_after(find_p("Ví dụ: “Mình đi Fansipan, bản Cát Cát và chợ Sa Pa.”"), [
    ("body", "**Bốn câu hỏi trước khi tạo khía cạnh (v1.4).** Trong đợt gán nhãn thử, tỷ lệ bình luận có khía cạnh giữa các người gán nhãn dao động từ 28,4% đến 56,9%, chủ yếu vì mỗi người hiểu khác nhau thế nào là “đối tượng được đánh giá”. Trước khi tạo khía cạnh, trả lời lần lượt bốn câu hỏi dưới đây; dừng ở câu đầu tiên có câu trả lời “không” và để các mảng rỗng."),
    ("bullet", "**(1) Đọc hiểu được không?** Chỉ gán khi bình luận có một cách hiểu hợp lý duy nhất, kể cả khi viết không dấu hoặc sai chính tả (mục 10.9). Nếu một phần bình luận có hai cách đọc cho ra nhãn khác nhau và phần còn lại không giúp phân định, không gán phần đó."),
    ("bullet", "**(2) Đối tượng có thuộc phạm vi không?** Xem bảng phạm vi dưới đây."),
    ("bullet", "**(3) Người viết có đánh giá, hoặc cung cấp thông tin thuộc phạm vi taxonomy không?** Xem bảng đánh giá dưới đây."),
    ("bullet", "**(4) Có xác định được một đối tượng duy nhất không?** Đối tượng được nêu bằng chữ → khía cạnh tường minh. Không được nêu bằng chữ → chỉ tạo khía cạnh ẩn khi đủ điều kiện ở mục 5.3."),
    ("body", "Phạm vi đối tượng:"),
    ("table", [
        ["Thuộc phạm vi: được tạo khía cạnh", "Ngoài phạm vi: không tạo khía cạnh"],
        ["Sáu điểm đến của đề tài, kể cả khi bình luận nói về điểm đến khác với điểm đến của video (mục 10.10)", "Địa điểm ngoài sáu điểm đến: “Đà Nẵng thì đẹp hơn” (mục 10.10)"],
        ["Vùng chứa điểm đến, khi nói đặc điểm chung của vùng: “Người dân miền Tây hiếu khách” (ví dụ LOCAL_CULTURE, mục 5.5.2)", "Cả nước: “Việt Nam đẹp quá”, “non sông gấm vóc”, vì không phải một trong sáu điểm đến (mục 10.10)"],
        ["Cơ sở, dịch vụ, món ăn, hoạt động, người dân và người bán ở điểm đến", "Người xuất hiện trong video khi bình luận nói về ngoại hình, tính cách, đời tư, cách ăn uống của họ (mục 10.12)"],
        ["Video và người làm video trong vai trò làm video: cách quay, dựng, dẫn, nội dung, độ chính xác (VIDEO_QUALITY)", "Chính người bình luận, các bình luận khác, các kênh YouTube khác, chính trị"],
        ["Địa điểm lân cận mà tiêu đề hoặc mô tả giới thiệu là một phần của chuyến đi tới điểm đến (trường hợp C1)", "“Du lịch” nói chung, không gắn với điểm đến nào: “Đi du lịch thích thật”"],
    ], W2),
    ("body", "Đánh giá và không đánh giá:"),
    ("table", [
        ["Tạo khía cạnh", "Không tạo khía cạnh"],
        ["Khen, chê, so sánh hơn kém: “Biển sạch”, “Giá chát”, “Sạch hơn biển Vũng Tàu”", "Mong muốn, kế hoạch, chờ đợi: “Muốn đi Sa Pa quá”, “Năm sau phải đi mới được”, “Hóng tập sau”"],
        ["Khuyên đi hoặc thử một đối tượng cụ thể → positive: “Chợ nổi nên đi một lần” (ví dụ ATTRACTION, mục 5.5.2), “Ra đó nhớ thử bún quậy”", "Nhớ, hoài niệm, kể lại: “Nhớ Sa Pa ghê” (mục 10.10 chỉ gán khi có ý kiến rõ), “Mình đi rồi” (mục 10.2), “Hồi đó đi với gia đình” (Ví dụ 10)"],
        ["Yêu thích gắn với một đối tượng được nêu tên: “Mê Đà Lạt luôn”, “Ghiền Phú Quốc rồi” → OVERALL, positive (cùng loại với “Đi một lần là mê luôn” ở mục 5.3)", "Chào hỏi, cảm ơn, lời chúc, cổ vũ kênh: “Cảm ơn bạn”, “Ủng hộ anh”, “Fan của chị nè” (mục 10.2)"],
        ["Thông tin về một thuộc tính thuộc taxonomy → neutral: giá, khoảng cách, giờ mở cửa, dịch vụ gồm những gì, cách đi lại, thời tiết, đông hay vắng (mục 6.4)", "Chỉ gọi tên hoặc định danh, không nêu thuộc tính: “Là khách sạn X đó ạ”, “Cá vược thì phải”, liệt kê địa điểm (mục 5.4)"],
        ["Ấn tượng của người xem về điểm đến qua video: “Cảnh trong clip đẹp ghê”, “Nhìn món này ngon quá” (mục 4.4)", "Danh tiếng hoặc lời người khác: “Món nổi tiếng”, “Đặc sản ai cũng biết”, “Nghe nói đắt” (mục 10.6)"],
        ["Câu hỏi có ý kiến rõ: “Sao vé đắt vậy?” (mục 6.8)", "Góp ý, đề xuất không kèm đánh giá hiện trạng: “Nên quy hoạch thêm”, “Lần sau review quán X nha” (mục 10.5)"],
        ["Bình luận nói rõ video sai thông tin → VIDEO_QUALITY, negative (mục 10.13)", "Chưa trải nghiệm nên không đánh giá: “Món ăn thì không biết vì chưa ăn”; không gán undetermined (mục 6.6)"],
        ["", "Phản ứng cảm xúc không nêu đối tượng: “Cười xỉu”, “Rùng mình luôn”, “Wow”; bình luận chỉ có emoji (mục 10.3)"],
        ["", "Giả định, điều kiện: “Nếu có thêm cây xanh thì đẹp hơn”"],
    ], W2),
    ("body", "Đã trả lời hết bốn câu mà vẫn còn hai cách hiểu về việc có khía cạnh hay không: không tạo khía cạnh (nguyên tắc 2), chọn NEEDS_ADJUDICATION và ghi lý do (mục 13.1). Chắc chắn có khía cạnh nhưng còn phân vân danh mục, target hoặc cảm xúc: vẫn gán theo mục 5.6.13 và 6.10, rồi chọn NEEDS_ADJUDICATION."),
])

insert_after(find_p("Với câu “Hạ Long đẹp”, nếu không có ngữ cảnh bổ sung"), [
    ("body", "Làm rõ (v1.4): “X đẹp” đứng một mình dùng SCENERY. Bình luận có từ chỉ cảnh cụ thể (“cảnh”, “view”, “về đêm”, “hoàng hôn”) luôn là SCENERY. Lời khen chung đứng ngay sau một lời khen cụ thể (“Phố về đêm đẹp quá, thật tuyệt vời”) là ý kiến thứ hai của cùng khía cạnh (mục 8.3), không tạo thêm khía cạnh OVERALL."),
])
insert_after(find_p("“Cảnh hồ Xuân Hương về đêm rất đẹp.” → SCENERY."), [
    ("body", "Quy mô hoặc đặc điểm của chính điểm tham quan (“Chợ gì mà rộng thế!”) → ATTRACTION."),
])
insert_after(find_p("Vệ sinh nơi công cộng (bãi biển, đường phố, sông, khu tham quan)"), [
    ("body", "Ví dụ bổ sung (v1.4): “Nước biển đục, nhiều rác”, “Bên trong tháp ám khói đen” (khu tham quan) → ENVIRONMENT, DESTINATION; “Phòng tắm khách sạn có mùi” → CLEANLINESS, SERVICE; “Quán bẩn quá” → FOOD, SERVICE."),
])

insert_after(end_of_section("5.6.8. VIDEO_QUALITY và các khía cạnh điểm đến"), [
    ("h3", "5.6.9. SCENERY và ACCOMMODATION"),
    ("body", "Khen hoặc chê chính nơi lưu trú (“Resort đẹp quá”, “Homestay xinh xắn”) → ACCOMMODATION, SERVICE. Khen cảnh nhìn từ nơi lưu trú (“Resort view biển đẹp”, “Phòng nhìn ra ruộng bậc thang”) → SCENERY, SERVICE, theo bảng mục 4.3 và mục 8.5. Bình luận có cả hai (“Resort đẹp, view hồ cũng đẹp”) → hai khía cạnh."),
    ("h3", "5.6.10. Tiện nghi ngoài cơ sở lưu trú"),
    ("body", "FACILITIES chỉ dùng cho cơ sở lưu trú (mục 5.5.2). Theo mục 5.7: tiện nghi của khu tham quan → ATTRACTION; bãi đỗ xe, tiện nghi trên xe, tàu, bến → TRANSPORT. Với du thuyền: đánh giá con tàu hoặc chuyến đi tàu → TRANSPORT; đánh giá cabin hay phòng ngủ trên tàu → ACCOMMODATION. Tiện nghi của quán ăn hoặc cơ sở khác chưa có mã phù hợp: tạm thời không tạo khía cạnh, chọn NEEDS_ADJUDICATION với ghi chú “TAXONOMY: …” để người phụ trách taxonomy xem xét (mục 5.5.2), không tự gán FACILITIES."),
    ("h3", "5.6.11. SAFETY và ENVIRONMENT"),
    ("body", "Rác, ô nhiễm, nước đục, tiếng ồn → ENVIRONMENT. Nguy hiểm cho người: lừa đảo, trộm cắp, tai nạn, nước xiết, sạt lở, sinh vật gây hại (đỉa, sứa) → SAFETY (mục 5.5.2). Bình luận có cả hai (“Sông nhiều rác, lại có đỉa”) → hai khía cạnh."),
    ("h3", "5.6.12. PRICE và SERVICE_QUALITY khi bị nói thách"),
    ("body", "Danh mục theo chủ thể bị chê (mục 10.9). Chủ thể là giá, hàng hóa hoặc nơi chốn (“Đồ ăn chặt chém”, “Bãi biển chặt chém”) → PRICE, negative. Chủ thể là người bán hoặc nhân viên (“Người bán hàng chặt chém”, ví dụ SERVICE_QUALITY ở mục 5.5.2) → SERVICE_QUALITY, negative. Bình luận chê cả hai (“Bán mắc mà còn quát khách”) → hai khía cạnh."),
    ("h3", "5.6.13. Thứ tự chọn danh mục khi phân vân"),
    ("body", "Cụ thể hóa năm bước cuối mục 8.5:"),
    ("bullet", "Từ đánh giá chỉ ra thuộc tính → chọn theo thuộc tính: “đẹp” với cảnh → SCENERY; “sạch”, “bẩn” → theo nơi chốn (mục 5.6.5); “ngon” → FOOD; “đắt”, “rẻ” → PRICE; “đông” → CROWDING; “thân thiện” → SERVICE_QUALITY hoặc LOCAL_CULTURE theo vai trò (mục 5.6.4)."),
    ("bullet", "Từ đánh giá chung (“tuyệt”, “thích”, “đáng đi”, “ổn”) → chọn theo loại đối tượng: cả điểm đến → OVERALL; điểm tham quan có tên → ATTRACTION; nơi lưu trú → ACCOMMODATION; món ăn → FOOD; hoạt động → ACTIVITY; xe, tàu, đường → TRANSPORT."),
    ("bullet", "“Đẹp” với đối tượng không phải cảnh: nơi lưu trú → ACCOMMODATION; tàu, xe → TRANSPORT; món ăn → FOOD; video → VIDEO_QUALITY; người trong video → không gán (mục 10.12)."),
    ("bullet", "Vẫn còn hai mã: chọn mã cụ thể hơn (khác OVERALL) và chọn NEEDS_ADJUDICATION (mục 8.5, bước 5)."),
])

# =====================================================================
# 5. Phần VI — cảm xúc
# =====================================================================
insert_after(end_of_section("6.9. Các từ đánh giá mức trung bình"), [
    ("body", "Ví dụ bổ sung (v1.4), xử lý theo ba trường hợp trên: “Giá vậy là được rồi” → positive (chấp nhận); “Quán này cũng được” → undetermined (không có căn cứ phân định); “Đồn ngon lắm, ăn thấy cũng tạm” → negative (thất vọng so với kỳ vọng). “Tạm”, “tạm được”, “ổn”, “bt” được xử lý như các cụm trên."),
    ("h2", "6.10. Từ mô tả không tự mang cực tính"),
    ("body", "Nhiều từ mô tả (“rộng”, “cao”, “xa”, “gần”, “mới”, “cũ”, “nhiều”, “ít”, “đông”, “vắng”, “lạnh”, “nóng”) không tự cho biết khen hay chê. Áp dụng mục 6.4, 6.6 và 6.7:"),
    ("bullet", "Câu trần thuật nêu sự việc → neutral: “Cách trung tâm 3 km”, “Cuối tuần khách đông hơn ngày thường”."),
    ("bullet", "Câu có dấu hiệu khen hoặc chê → theo dấu hiệu: “Xa quá, đi mệt” → negative; “Lạnh mà thích” → positive; “Đông nghẹt, chen không nổi” → negative; “Đông vui, nhộn nhịp” → positive; “Vắng, yên tĩnh dễ chịu” → positive; “Vắng tanh, buồn” → negative."),
    ("bullet", "“Quá đông”, “đông quá” là than phiền → negative, như ví dụ “Bãi biển quá đông” ở mục 6.3."),
    ("bullet", "Câu cảm thán có thái độ nhưng không rõ khen hay chê → undetermined: “Chợ gì mà rộng thế!”."),
    ("bullet", "Từ chỉ tình trạng xấu tự nó là chê: “ám khói đen”, “rêu mốc”, “xuống cấp” → negative."),
    ("h2", "6.11. So sánh trước và nay; so sánh với địa điểm ngoài phạm vi"),
    ("body", "Khi bình luận so sánh tình trạng trước đây với hiện nay của cùng một khía cạnh (“Hồi trước nước trong, giờ toàn rác”), chỉ ý kiến về hiện nay là opinion span và quyết định cảm xúc của khía cạnh; phần mô tả trước đây đưa vào evidence span (mục 7.2). Làm như vậy để không gán mixed cho một thay đổi theo thời gian và giữ đúng bảng 11.3. Đánh giá chỉ nói về quá khứ, không có vế so sánh, vẫn gán bình thường."),
    ("body", "So sánh với địa điểm ngoài phạm vi: chỉ gán khi điểm đến trong phạm vi được nêu bằng chữ (mục 10.10). Câu dạng “[một nơi khác] không sánh được” không nêu điểm đến của video nên không gán (nguyên tắc 2)."),
])

# =====================================================================
# 6. Phần VII — span
# =====================================================================
insert_after(find_p("Không lấy toàn bộ câu làm opinion span nếu chỉ một cụm từ biểu đạt đánh giá"), [
    ("body", "**Ranh giới của opinion span (v1.4):**"),
    ("table", [
        ["Lấy", "Không lấy"],
        ["Từ phủ định: “không đẹp”, “hông ngon”", "Dấu câu, emoji"],
        ["Phó từ chỉ mức độ đi liền: “rất”, “khá”, “hơi”, “quá”, “lắm”, “cực”, “siêu”, “ghê”", "Tiểu từ cuối câu: “ạ”, “nhé”, “nha”, “luôn”, “thế”, “đấy”, “vậy”, “á”, “nè”, “hà”"],
        ["Từ nhấn mạnh phương ngữ: “dữ thần”, “quá trời”, “mê”", "“cũng” và chính danh từ khía cạnh (“cảnh”, “view”, “giá”)"],
        ["Từ so sánh: “sạch hơn” (đối tượng được so sánh đưa vào evidence span)", "Vế lý do “vì…”, “do…”, “nên…” (đưa vào evidence span)"],
    ], W2),
    ("bullet", "Hai từ đánh giá nối bằng “và”, “nhưng”, “mà” hoặc dấu phẩy là hai opinion span riêng (mục 8.3)."),
    ("bullet", "Lời khuyên: opinion span là cụm khuyên (“nên đi một lần”, “nhớ thử”)."),
    ("bullet", "Một từ vừa gọi đối tượng vừa thể hiện đánh giá (chơi chữ, mục 10.15): opinion span là cả từ đó."),
])
insert_after(find_p("Khi đánh giá mô hình, báo cáo riêng nhóm bình luận có evidence span khác opinion span"), [
    ("body", "Làm rõ (v1.4): mặc định evidence span là một mệnh đề chứa cả khía cạnh và ý kiến; không lấy cả câu nhiều mệnh đề. Evidence span của khía cạnh neutral là mệnh đề nêu thông tin. Evidence span của khía cạnh ẩn là mệnh đề chứa opinion span. Nhiều khía cạnh trong cùng một mệnh đề dùng chung một evidence span. Vế lý do và phần mô tả trước đây trong so sánh trước và nay (mục 6.11) nằm trong evidence span."),
])
insert_after(find_p("Sử dụng chỉ số chuỗi Unicode của Python nhất quán"), [
    ("body", "Không để khoảng trắng ở đầu hoặc cuối span; không đưa dấu câu và emoji ở đầu hoặc cuối vào span. Các placeholder [USER], [PHONE] không nằm trong span nào (mục 10.8)."),
])

# =====================================================================
# 7. Phần VIII, IX
# =====================================================================
insert_after(find_p("Ví dụ: “Sa Pa đẹp nhưng giá homestay mắc quá.” → Khía cạnh 1"), [
    ("body", "Hai khía cạnh khác danh mục có thể dùng chung aspect_text (như mục 8.2): “Bãi tắm đẹp và sạch” → SCENERY (“đẹp”) và ENVIRONMENT (“sạch”), cả hai có aspect_text “Bãi tắm”."),
])
insert_after(find_p("Ví dụ: “Video hay quá, cho mình hỏi homestay này giá bao nhiêu?”"), [
    ("body", "**Làm rõ (v1.4):**"),
    ("bullet", "Hệ quả của thứ tự trên, khớp với kiểm tra ở mục 15.3: QUESTION và OTHER luôn không có khía cạnh; chưa có khía cạnh nào thì không thể là OPINION hay INFORMATION; đã có khía cạnh target DESTINATION hoặc SERVICE mang cảm xúc khác neutral thì luôn là OPINION, kể cả khi bình luận có câu hỏi."),
    ("bullet", "Dạng “X gì mà Y thế!” (“Chợ gì mà rộng thế!”) là câu cảm thán, không phải câu hỏi."),
    ("bullet", "Câu hỏi chứa đánh giá (“Sao vé đắt vậy?”, “Khách sạn tên gì mà đẹp thế?”) được gán như ý kiến (mục 6.8). Câu hỏi chỉ chứa một quan sát không mang đánh giá (“Sao hôm nay vắng thế nhỉ?”) là QUESTION, không tạo khía cạnh."),
])
insert_after(find_p("Nhãn sarcasm không thay đổi cách gán cảm xúc"), [
    ("body", "Làm rõ (v1.4): chỉ chọn YES khi bình luận có đủ hai vế, gồm lời khen bề mặt và sự việc trái ngược nằm ngay trong bình luận (trường hợp A, mục 10.4.2). Chỉ có từ cường điệu, emoji 🙂 hoặc “đỉnh cao luôn” mà không có vế trái ngược thì chọn NO (trường hợp B và C)."),
])

# =====================================================================
# 8. Phần X — trường hợp đặc biệt
# =====================================================================
add_rows(tables_in_section("10.2. Bình luận ngắn")[0], [
    ["“Tuyệt vời!”, “Đỉnh!”, “Quá chất!”, “Hay!”", "Các mảng rỗng; OTHER", "Lời khen chung, chưa biết khen cảnh, dịch vụ hay video (mục 5.3)"],
    ["“Đẹp quá chị Mai ơi!”", "Các mảng rỗng; OTHER", "Có thể khen người được gọi tên"],
    ["“Nhìn ngon quá!” (video review một món duy nhất)", "FOOD, positive, aspect_text \"\", target theo tiêu đề", "“ngon” chỉ ra danh mục; tiêu đề xác định một đối tượng"],
    ["“Nhìn thích quá!” (video có nhiều đối tượng)", "Các mảng rỗng; OTHER", "Không xác định được đối tượng"],
    ["“Trong lành ghê!” (video về một điểm đến)", "ENVIRONMENT, DESTINATION, positive, aspect_text \"\"", "“trong lành” chỉ ra danh mục"],
    ["“Dạ không ạ”, “Chuẩn rồi” (trả lời bình luận khác)", "Các mảng rỗng; OTHER", "Không hiểu được khi tách khỏi bình luận cha (mục 10.8)"],
    ["“Hay quá, cảm ơn bạn chia sẻ”", "Các mảng rỗng; OTHER (trường hợp C3)", "Không nêu video hay cách làm video"],
])
insert_after(find_p("Khi emoji đi kèm văn bản (“Biển đẹp quá 😍”)"), [
    ("body", "Phản ứng cảm xúc viết bằng chữ (“Cười xỉu”, “Rùng mình luôn”, “Wow”, “Huhu”) được xử lý như emoji: các mảng rỗng, OTHER, trừ khi bình luận nêu rõ đối tượng và đánh giá (“Video hài quá” → VIDEO_QUALITY)."),
])
t105 = tables_in_section("10.5. Bình luận có hàm ý")[0]
add_rows(t105, [
    ["“Nên quy hoạch cảnh quan thêm.”", "Không tạo khía cạnh", "—", "Chỉ đề xuất, không đánh giá hiện trạng"],
    ["“Cảnh bên dưới lộn xộn, nên quy hoạch lại.”", "SCENERY", "negative", "Có đánh giá hiện trạng (“lộn xộn”)"],
    ["“Nên tránh ngày lễ.”", "Không tạo khía cạnh", "—", "Không nêu thuộc tính"],
    ["“Tránh ngày lễ ra, đông kinh khủng.”", "CROWDING", "negative", "Lý do nêu rõ thuộc tính"],
    ["“Món ăn thì không biết vì chưa ăn.”", "Không tạo khía cạnh", "—", "Chưa trải nghiệm, không có thái độ; không phải undetermined (mục 6.6)"],
    ["“Âm thanh rè quá, mua mic đi.”", "VIDEO_QUALITY", "negative", "Có đánh giá hiện trạng của video; opinion “rè quá”"],
])
insert_after(find_p("Trường hợp không rõ người phát ngôn được đưa vào quy trình phân xử."), [
    ("body", "Mô tả danh tiếng (“món nổi tiếng”, “đặc sản ai cũng biết”, “nghe nói đắt”) là ý kiến của người khác hoặc của số đông, không phải ý kiến của người viết: xử lý như thuật lại, không tạo khía cạnh, trừ khi người viết xác nhận (“nổi tiếng thật, ăn rồi mới thấy ngon”)."),
])
insert_after(end_of_section("10.7. Bình luận spam hoặc không liên quan"), [
    ("body", "**Đánh dấu bình luận cần loại khi gán nhãn (v1.4).** Bình luận thuộc các loại trên đôi khi còn sót sau bước làm sạch. Người gán nhãn không tự xóa và không gán nhãn ABSA cho các bình luận này: để các mảng rỗng, comment_type OTHER, sarcasm NO, dialect_markers NONE, chọn NEEDS_ADJUDICATION và ghi chú theo mẫu “LOAI: <mã>”. Người phụ trách dữ liệu quyết định loại và ghi vào nhật ký làm sạch."),
    ("table", [
        ["Mã", "Khi nào"],
        ["NGON_NGU", "Phần đánh giá không viết bằng tiếng Việt. Câu tiếng Việt có chen từ tiếng Anh (“view”, “chill”, “resort”) vẫn được gán nhãn"],
        ["QUANG_CAO", "Rao bán, để lại số điện thoại hoặc Zalo, chủ cơ sở tự giới thiệu hoặc mời khách"],
        ["LAC_DE", "Không liên quan đến du lịch, điểm đến hay video"],
        ["CONG_KICH", "Xúc phạm cá nhân, kỳ thị vùng miền hoặc dân tộc, phát ngôn chính trị không đánh giá điểm đến"],
        ["VO_NGHIA", "Chuỗi ký tự vô nghĩa"],
    ], [2000, 7071]),
    ("body", "Lời lẽ gay gắt hoặc thô tục nhưng vẫn đánh giá một khía cạnh du lịch không bị loại (dòng “Phàn nàn gay gắt nhưng liên quan” ở bảng trên)."),
])
insert_after(end_of_section("10.8. Sử dụng ngữ cảnh tiêu đề và mô tả video"), [
    ("body", "**Bổ sung (v1.4):**"),
    ("bullet", "Placeholder [USER], [PHONE] thay cho tên người dùng và số điện thoại đã che. Không đưa vào span nào và không đoán người hay vật bị che: “[USER] cái này còn hơn tivi” → các mảng rỗng."),
    ("bullet", "context_used trong mục tiêu 1 chỉ dùng TITLE và DESCRIPTION; không chọn TRANSCRIPT và không điền transcript_segment_ids (bản chép lời thuộc phần mở rộng, Phần XVIII). Khía cạnh ẩn luôn có TITLE hoặc DESCRIPTION. Khía cạnh tường minh chỉ ghi context_used khi bỏ ngữ cảnh thì nhãn sẽ khác."),
])
add_rows(tables_in_section("10.9. Phương ngữ, teencode và cách viết không chuẩn")[0], [
    ["hoang sơ, yên bình, mộc mạc, trong lành", "còn nguyên vẻ tự nhiên, yên tĩnh, giản dị, không khí sạch", "Thường positive (trường hợp C4)"],
    ["Bãi chém (chơi chữ từ Bãi Cháy)", "nơi hay chặt chém", "PRICE negative (mục 10.15)"],
])
insert_after(find_p("Bình luận không dấu (“bien dep qua”) vẫn được gán nhãn nếu hiểu được"), [
    ("body", "Chữ không dấu có hai cách đọc cho ra nhãn khác nhau (“canh” là “cảnh” hay “canh”) và phần còn lại của câu không giúp phân định: không gán phần đó. Bình luận không giải mã được: các mảng rỗng, OTHER."),
])
insert_after(end_of_section("10.10. Bình luận nhắc nhiều điểm đến hoặc so sánh"), [
    ("body", "**Bổ sung (v1.4):**"),
    ("bullet", "Vùng chứa điểm đến (“miền Tây” với Cần Thơ, “Tây Bắc” với Sa Pa) được gán khi nói về đặc điểm chung của vùng, như ví dụ “Người dân miền Tây hiếu khách” (mục 5.5.2). Cả nước (“Việt Nam đẹp quá”, “non sông gấm vóc”) không phải một trong sáu điểm đến nên không gán."),
    ("bullet", "Địa điểm lân cận thuộc tỉnh khác mà tiêu đề hoặc mô tả giới thiệu như một phần chuyến đi tới điểm đến: gán như thuộc điểm đến (trường hợp C1)."),
    ("bullet", "So sánh mà chỉ nêu địa điểm ngoài phạm vi (“[nơi khác] không sánh được”): không gán (mục 6.11)."),
])
insert_after(end_of_section("10.11. Nhãn dấu hiệu phương ngữ"), [
    ("body", "Làm rõ (v1.4): dialect_terms chép đúng như trong bình luận (viết thường), và mỗi từ phải xuất hiện trong comment_text. dialect_markers phải khớp với miền của các từ đã ghi; không có từ nào thì dialect_markers là NONE và dialect_terms rỗng. Khi tạo nhiệm vụ, công cụ điền sẵn gợi ý từ từ điển; người gán nhãn xác nhận hoặc sửa."),
    ("h2", "10.12. Bình luận về người xuất hiện trong video"),
    ("body", "Mục 4.1 xếp vào VIDEO “cách dẫn của người làm video”; ngoại hình hay đời tư của người trong video không phải video và không phải điểm đến (nguyên tắc 10)."),
    ("table", [
        ["Bình luận", "Xử lý", "Lý do"],
        ["“Anh dẫn duyên, nói dễ hiểu.”", "VIDEO_QUALITY, VIDEO, positive", "Cách dẫn"],
        ["“Bạn review kỹ, thông tin chi tiết.”", "VIDEO_QUALITY, VIDEO, positive", "Nội dung, tính hữu ích"],
        ["“Chị xinh quá.”, “Cả nhà dễ thương ghê.”, “Anh này ăn khỏe thật.”", "Các mảng rỗng; OTHER", "Ngoại hình, tính cách, thói quen"],
        ["Trêu chọc hoặc xúc phạm người làm video", "Các mảng rỗng; OTHER; nếu nặng thì ghi chú “LOAI: CONG_KICH” (mục 10.7)", "—"],
        ["“Cô bán hàng trong clip dễ thương ghê.”", "SERVICE_QUALITY, SERVICE, positive", "Người bán là người cung cấp dịch vụ ở điểm đến (mục 5.6.4)"],
    ], W3),
    ("h2", "10.13. Bình luận chỉ ra video sai thông tin"),
    ("body", "VIDEO_QUALITY gồm nội dung và tính hữu ích của video (mục 5.5.2), nên bình luận nói rõ video sai là đánh giá tiêu cực về video. Bình luận chỉ cập nhật thông tin thì không phải đánh giá video, vì video có thể đúng ở thời điểm quay."),
    ("table", [
        ["Bình luận", "Xử lý", "Lý do"],
        ["“MC nói sai rồi, phố này chưa từng có tuyết.”", "A1: VIDEO_QUALITY, VIDEO, negative, aspect_text “MC”, opinion “nói sai”\nA2: WEATHER, DESTINATION, neutral, aspect_text “tuyết”\ncomment_type VIDEO_OPINION (mục 9.2)", "Nói rõ video sai; thông tin người viết đưa ra là khía cạnh neutral riêng"],
        ["“Clip nói vé 30k mà giờ 170k rồi.”", "PRICE, DESTINATION, neutral, aspect_text “vé”; INFORMATION", "Chỉ cập nhật thông tin"],
    ], W3),
    ("h2", "10.14. Bình luận dài nhiều chủ đề"),
    ("body", "Gán từng mệnh đề có đánh giá hoặc thông tin thuộc taxonomy, mỗi mệnh đề một evidence span (mục 7.2). Bỏ qua các mệnh đề lạc đề như chính trị, chuyện riêng, lời chào, lời chúc. Không suy ra đánh giá cho một mệnh đề từ giọng điệu chung của cả bình luận."),
    ("h2", "10.15. Chơi chữ và biệt danh"),
    ("body", "Chơi chữ hoặc biệt danh mang đánh giá rõ được gán theo nghĩa người viết muốn nói, như với mỉa mai (mục 10.4). “Bãi chém” (chơi chữ từ Bãi Cháy) → PRICE, DESTINATION, negative. Vì cùng một từ vừa chỉ đối tượng vừa thể hiện đánh giá, opinion span là cả từ đó, khía cạnh là khía cạnh ẩn với đối tượng lấy từ tiêu đề, context_used TITLE. Chơi chữ không rõ nghĩa thì không gán (câu hỏi (1) ở mục 5.4)."),
])

# =====================================================================
# 9. Phần XI — thao tác
# =====================================================================
insert_after(end_of_section("11.3. Quan hệ giữa cảm xúc tổng hợp và cảm xúc liên kết"), [
    ("h2", "11.4. Thao tác trên công cụ gán nhãn"),
    ("body", "Trên Label Studio (mục 13.6), người gán nhãn đánh dấu các vùng và nối chúng bằng relation; công cụ chuyển đổi tạo aspect_sentiment, opinion_spans, evidence_spans và links từ các vùng và relation này."),
    ("table", [
        ["Vùng", "Thuộc tính cần chọn"],
        ["ASPECT", "aspect_category, target, sentiment cấp khía cạnh"],
        ["IMPLICIT_ASPECT", "Như ASPECT; đặt trùng đúng vùng OPINION của khía cạnh đó"],
        ["OPINION", "link_sentiment: positive, negative hoặc undetermined (không có neutral và mixed, mục 11.2)"],
        ["EVIDENCE", "Không có thuộc tính"],
    ], [2600, 6471]),
    ("bullet", "Mỗi OPINION nối với ít nhất một ASPECT hoặc IMPLICIT_ASPECT và ít nhất một EVIDENCE."),
    ("bullet", "Khía cạnh neutral không có OPINION: nối trực tiếp ASPECT với EVIDENCE."),
    ("bullet", "Khía cạnh ẩn luôn nối với ít nhất một OPINION (mục 15.3)."),
    ("bullet", "Mỗi EVIDENCE phải được nối với ít nhất một vùng."),
    ("bullet", "Cảm xúc của khía cạnh phải khớp với link_sentiment của các OPINION nối với nó theo bảng 11.3."),
])

# =====================================================================
# 10. Phần XIII — quy trình
# =====================================================================
insert_after(end_of_section("13.1. Quy trình cho mỗi bình luận"), [
    ("body", "**Khi phân vân (v1.4).** Tra theo thứ tự: Phần X (trường hợp đặc biệt) → Phần IV–IX → nguyên tắc ở mục 1.6; quy tắc cụ thể hơn được ưu tiên. Bước 3 thực hiện bằng bốn câu hỏi ở mục 5.4. Khi chọn NEEDS_ADJUDICATION phải ghi chú theo một trong các mẫu: “Mục <số>: <cách hiểu 1> / <cách hiểu 2>”; “LOAI: <mã>” (mục 10.7); “TAXONOMY: <mô tả>” (mục 5.5.2). Bình luận không giải mã được thì để các mảng rỗng; không bắt buộc đánh dấu phân xử."),
])
p132 = find_p("Không dùng nhãn của một người làm đáp án chuẩn mặc định")
set_text(p132, "tối thiểu 10–15% bình luận", "10% bình luận")
insert_after(p132, [
    ("body", "Tập test được gán nhãn kép bởi cặp người gán nhãn thuộc hai miền khác nhau, đổi cặp mỗi tuần trong 3 tuần; mỗi lô chèn 5% bình luận có đáp án (mục 13.5). Bất đồng mà cặp không thống nhất được do một người thứ ba thuộc miền không có trong cặp phân xử; người phụ trách dữ liệu quyết định cuối cùng (quyết định của nhóm ngày 16/12/2026)."),
])
p135 = find_p("Sát hạch: gán nhãn độc lập một tập sát hạch 100 bình luận có đáp án")
insert_after(p135, [
    ("body", "F1 span trong sát hạch tính theo khớp chồng lấn; bài báo báo cáo cả khớp chính xác và khớp chồng lấn (quyết định ngày 16/12/2026). Sát hạch đợt đầu chấm trên bản gán nhãn thử, vốn làm theo phiên bản 1.3: câu nào chỉ đúng hoặc sai vì một quy tắc mới của phiên bản 1.4 thì chấm theo phiên bản 1.3 hoặc bỏ khỏi bảng sát hạch, và ghi lại trong biên bản."),
])

# =====================================================================
# 11. Phần XV, XVII
# =====================================================================
add_rows(tables_in_section("15.3. Kiểm tra nhất quán nhãn")[0], [
    ["context_used trong mục tiêu 1", "Chỉ chứa TITLE, DESCRIPTION; transcript_segment_ids là []"],
    ["Khía cạnh ẩn và cảm xúc", "aspect_text = \"\" thì sentiment khác neutral và aspect_category khác VIDEO_QUALITY (mục 5.3)"],
])
last171 = end_of_section("17.1. Checklist cho từng bản ghi")
insert_after(last171, [
    ("bullet", "Đã trả lời bốn câu hỏi ở mục 5.4 trước khi tạo khía cạnh."),
    ("bullet", "Khía cạnh ẩn: opinion span trùng vùng khía cạnh, context_used có TITLE hoặc DESCRIPTION, không phải neutral, không phải VIDEO_QUALITY."),
    ("bullet", "Span không có khoảng trắng, dấu câu hay emoji ở hai đầu; không chứa placeholder."),
    ("bullet", "Bình luận cần loại đã được đánh dấu theo mục 10.7; NEEDS_ADJUDICATION có ghi chú theo mẫu ở mục 13.1."),
    ("bullet", "Không chọn TRANSCRIPT trong mục tiêu 1."),
])

# =====================================================================
# 12. Đổi tên mã và nhóm trùng với target; các chỗ v1.3 còn lại. Mỗi thay thế phải khớp đúng một chỗ.
# =====================================================================
def swap(old, new, inside=None):
    """Thay trong đúng một đoạn văn (kể cả trong bảng), giữ định dạng của run."""
    hits = [p for p in body.iter(qn("w:p")) if old in txt(p) and (inside is None or inside in txt(p))]
    assert len(hits) == 1, (old, inside, len(hits))
    set_text(hits[0], old, new)


def set_cell(tbl, row_start, col, old, new):
    rows = [tr for tr in tbl.findall(qn("w:tr")) if txt(tr).startswith(row_start)]
    assert len(rows) == 1, (row_start, len(rows))
    set_text(rows[0].findall(qn("w:tc"))[col], old, new)


SQ = "SERVICE_QUALITY"
set_cell(tables_in_section("4.3. Ràng buộc giữa target và aspect_category")[0], "SERVICE, ACTIVITY", 0, "SERVICE", SQ)
t551 = tables_in_section("5.5.1. Ánh xạ nhóm cấp cao – mã chi tiết")[0]
set_cell(t551, "DESTINATION –", 0, "DESTINATION – Điểm đến", "NATURE_ENVIRONMENT – Thiên nhiên, môi trường")
set_cell(t551, "SERVICE –", 1, "SERVICE", SQ)
set_cell(t551, "SERVICE –", 0, "SERVICE", SQ)
set_cell(t551, "VIDEO –", 0, "VIDEO", "VIDEO_QUALITY")
swap("Nhóm VIDEO được", "Nhóm VIDEO_QUALITY được")
insert_after(find_p("Nhóm VIDEO_QUALITY được"), [
    ("body", "**Tên mã và tên target (v1.4).** Trong phiên bản 1.3, ba tên DESTINATION, SERVICE và VIDEO vừa là target vừa là tên nhóm, riêng SERVICE còn là một mã. Từ phiên bản 1.4, ba tên này chỉ dùng cho target; nhóm và mã dùng tên trong bảng trên."),
])
set_cell(tables_in_section("5.5.2. Định nghĩa mã chi tiết")[0], "SERVICEChất", 0, "SERVICE", SQ)
swap("5.6.4. SERVICE và", "5.6.4. SERVICE_QUALITY và")
swap("người bán hàng) → SERVICE.", "người bán hàng) → SERVICE_QUALITY.")
swap("nói thách” → SERVICE;", "nói thách” → SERVICE_QUALITY;")
insert_after(end_of_section("5.7. Ánh xạ từ phiên bản 1.0"), [
    ("body", "**Từ phiên bản 1.3 sang 1.4.** Nhãn của đợt gán nhãn thử không phải gán lại. Khi chuyển đổi dữ liệu, giá trị SERVICE trong aspect_category và question_aspects được đổi tự động thành SERVICE_QUALITY; giá trị SERVICE trong target giữ nguyên. Nhóm cấp cao được suy ra lại theo bảng ở mục 5.5.1."),
])
t1041 = [p for p in body.iter(qn("w:tr")) if txt(p).startswith("“Dịch vụ nhanh thật")]
assert len(t1041) == 1
set_text(t1041[0].findall(qn("w:tc"))[1], "SERVICE", SQ)
swap("→ SERVICE, negative; sarcasm", "→ SERVICE_QUALITY, negative; sarcasm")
swap("SERVICE hoặc LOCAL_CULTURE", "SERVICE_QUALITY hoặc LOCAL_CULTURE")
swap("PRICE negative; nếu nhắm vào người bán thì có thể thêm SERVICE negative", "PRICE negative khi chê giá hoặc nơi chốn; SERVICE_QUALITY negative khi chê người bán; gán cả hai khi bình luận chê cả hai (mục 5.6.12)")
set_text(find_p("Số người gán nhãn: "), "2–3 người", "6 người, mỗi miền hai người")
swap("chia cho 2–3 người gán nhãn", "chia cho 6 người gán nhãn")
swap("13.2. Tổ chức 2–3 người gán nhãn", "13.2. Tổ chức gán nhãn")
swap("2–3 người gán nhãn chính", "6 người gán nhãn chính, mỗi miền hai người")
swap("không dùng SERVICE.", "không dùng SERVICE_QUALITY.")
swap("SERVICE so với LOCAL_CULTURE", "SERVICE_QUALITY so với LOCAL_CULTURE")
swap("Chỉ có ý kiến về video (mọi khía cạnh đều có target VIDEO)", "Có khía cạnh target VIDEO; khía cạnh về điểm đến hoặc dịch vụ, nếu có, đều neutral")
swap("Mọi khía cạnh có target VIDEO", "Có ít nhất một khía cạnh target VIDEO; mọi khía cạnh target khác đều neutral")
swap("(RANDOM, STRATIFIED, UNCERTAINTY, DIVERSITY, HYBRID).", "(RANDOM, STRATIFIED, UNCERTAINTY, DIVERSITY, HYBRID). STRATIFIED gồm cả chọn theo điểm của bộ lọc (LLM hoặc từ khóa).")
swap("tập train và dev gán nhãn kép 10–15%", "tập train và dev gán nhãn kép 10%")
swap("Danh sách là cố định cho phiên bản 1.3.", "Danh sách là cố định từ phiên bản 1.3.")
t155 = tables_in_section("15.5. Quản lý phiên bản")[0]
add_rows(t155, [[
    "1.4", "22/12/2026 (khóa 24/12/2026)",
    "Bổ sung quy tắc và ví dụ sau đợt gán nhãn thử; duyệt bốn trường hợp C1–C4; đổi tên mã và nhóm trùng với target. Chủ nhiệm dự án duyệt.",
    "Không. Mã SERVICE của đợt gán nhãn thử được đổi tên tự động (mục 5.7)"]])

for sec in d.sections:
    for part in (sec.header, sec.footer, sec.first_page_header, sec.even_page_header):
        for t in part._element.iter(qn("w:t")):
            if t.text and "v1.3" in t.text:
                t.text = t.text.replace("v1.3", "v1.4")
if d.core_properties.title:
    d.core_properties.title = d.core_properties.title.replace("1.3", "1.4")
d.save(OUT_DOCX)

# =====================================================================
# Xuất Markdown từ docx kết quả
# =====================================================================
d2 = docx.Document(OUT_DOCX)
num = d2.part.numbering_part.element


def num_fmt(p):
    n = p.find(f"{{{W}}}pPr/{{{W}}}numPr/{{{W}}}numId")
    if n is None:
        return None
    a = num.xpath(f'.//w:num[@w:numId="{n.get(qn("w:val"))}"]/w:abstractNumId/@w:val')
    f = num.xpath(f'.//w:abstractNum[@w:abstractNumId="{a[0]}"]/w:lvl[@w:ilvl="0"]/w:numFmt/@w:val') if a else []
    return f[0] if f else "bullet"


def md_runs(p):
    out = []
    for r in p.iter(qn("w:r")):
        t = "".join(x.text or "" for x in r.iter(qn("w:t")))
        if not t:
            continue
        b = r.find(f"{{{W}}}rPr/{{{W}}}b") is not None
        out.append((t, b))
    s, buf, cur = "", "", None
    for t, b in out + [("", None)]:
        if b != cur:
            if buf:
                s += (f"**{buf.strip()}**" + (" " if buf.endswith(" ") else "")) if cur and buf.strip() else buf
            buf, cur = "", b
        buf += t
    return s


def is_code(p):
    f = p.find(f".//{{{W}}}rFonts")
    return f is not None and "Courier" in (f.get(qn("w:ascii")) or "")


def cell_md(tc):
    return "<br>".join(md_runs(p).replace("|", "\\|") for p in tc.findall(qn("w:p")) if txt(p).strip()) or " "


lines, code, num_i, in_toc = [], False, 0, False
for el in d2.element.body:
    if el.tag == qn("w:tbl"):
        rows = [[cell_md(tc) for tc in tr.findall(qn("w:tc"))] for tr in el.findall(qn("w:tr"))]
        if code:
            lines += ["```", ""]; code = False
        lines += ["", "| " + " | ".join(rows[0]) + " |", "|" + "---|" * len(rows[0])]
        lines += ["| " + " | ".join(r) + " |" for r in rows[1:]] + [""]
        continue
    if el.tag != qn("w:p"):
        continue
    t = txt(el)
    if "TOC \\o" in "".join(x.text or "" for x in el.iter(qn("w:instrText"))):
        continue
    if is_code(el):
        if not code:
            lines.append("```json"); code = True
        lines.append(t)
        continue
    if code:
        lines += ["```", ""]; code = False
    if not t.strip():
        continue
    lvl = heading_level(el)
    if lvl:
        if t == "MỤC LỤC":
            continue
        lines += ["", "#" * lvl + " " + t, ""]
        num_i = 0
        continue
    f = num_fmt(el)
    if f == "bullet":
        lines.append("- " + md_runs(el)); num_i = 0
    elif f:
        num_i += 1; lines.append(f"{num_i}. " + md_runs(el))
    else:
        num_i = 0
        if lines and re.match(r"(- |\d+\. )", lines[-1]):
            lines.append("")
        lines += [md_runs(el), ""]
if code:
    lines.append("```")
md = "\n".join(lines)
md = re.sub(r"\n{3,}", "\n\n", md).strip() + "\n"
head = ("<!-- Tệp này được xuất tự động từ ABSA_Du_Lich_Annotation_Guidelines_version1.4_DoThiMinhPhung.docx. "
        "Sửa nội dung ở bản .docx (hoặc trong script dựng) rồi xuất lại, không sửa tay tệp này. -->\n\n")
open(OUT_MD, "w", encoding="utf-8").write(head + md)
print("ok", OUT_DOCX, OUT_MD, len(md))
