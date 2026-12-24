"""Dựng tệp Word từ bản Markdown của hướng dẫn gán nhãn hoặc tài liệu kỹ thuật.

    python scripts/build_guideline_docx.py <nguồn.md> <đích.docx>

Cần python-docx; có LibreOffice và pdftotext thì mục lục được điền sẵn số trang.
Nguồn dùng: tiêu đề #, ##, ###; danh sách; bảng (chú thích *Bảng N. …* đứng trước); > ví dụ; khối ```.
Chú thích ẩn: <!-- cover: tiêu đề | tên tài liệu --> · <!-- w 4 6 5 --> (độ rộng cột, cm) · <!-- pagebreak -->
"""
import os, re, shutil, subprocess, sys, tempfile

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH as AL, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml import OxmlElement as E
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

FONT, WIDTH = "Times New Roman", 15.6  # cm, phần chữ của khổ A4


def set_font(st, size, bold=None, italic=None, name=FONT):
    st.font.name, st.font.size, st.font.color.rgb = name, Pt(size), RGBColor(0, 0, 0)
    rf = st.element.get_or_add_rPr().get_or_add_rFonts()
    for a in [a for a in rf.attrib if "heme" in a]:
        del rf.attrib[a]
    for a in ("ascii", "hAnsi", "eastAsia", "cs"):
        rf.set(qn("w:" + a), name)
    if bold is not None:
        st.font.bold = bold
    if italic is not None:
        st.font.italic = italic


def field(p, instr, begin=True, end=True):
    def char(kind):
        e = E("w:fldChar"); e.set(qn("w:fldCharType"), kind); p.add_run()._r.append(e)
    if begin:
        char("begin")
        e = E("w:instrText"); e.set(qn("xml:space"), "preserve"); e.text = instr; p.add_run()._r.append(e)
        char("separate")
    if end:
        char("end")


def rich(p, text, size=None, bold=None):
    for x in re.split(r"(\*\*.+?\*\*|<br>)", text):
        if not x:
            continue
        if x == "<br>":
            p.add_run().add_break(); continue
        b = x.startswith("**") and x.endswith("**") and len(x) > 4
        r = p.add_run(x[2:-2] if b else x)
        r.bold = True if (b or bold) else None
        if size:
            r.font.size = Pt(size)
    return p


def styles(d):
    s = d.sections[0]
    s.page_width, s.page_height = Cm(21), Cm(29.7)
    s.left_margin, s.right_margin, s.top_margin, s.bottom_margin = Cm(3), Cm(2.4), Cm(2.5), Cm(2.5)
    S = d.styles
    set_font(S["Normal"], 12)
    pf = S["Normal"].paragraph_format; pf.line_spacing, pf.space_after = 1.2, Pt(6)
    for n, size, before in (("Heading 1", 15, 0), ("Heading 2", 13, 12), ("Heading 3", 12, 8)):
        set_font(S[n], size, True, False)
        f = S[n].paragraph_format; f.space_before, f.space_after, f.keep_with_next = Pt(before), Pt(6), True
    set_font(S["Caption"], 11, False, True)
    f = S["Caption"].paragraph_format; f.space_before, f.space_after, f.keep_with_next = Pt(8), Pt(3), True
    for n in ("List Number", "List Bullet"):
        S[n].paragraph_format.space_after = Pt(3)
    from docx.enum.style import WD_STYLE_TYPE
    for n, ind in (("TOC 1", 0), ("TOC 2", 0.6)):
        t = S.add_style(n, WD_STYLE_TYPE.PARAGRAPH); t.base_style = S["Normal"]
        t.paragraph_format.left_indent, t.paragraph_format.space_after = Cm(ind), Pt(2)
        t.paragraph_format.line_spacing = 1.05
        t.paragraph_format.tab_stops.add_tab_stop(Cm(WIDTH), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
        t.font.bold = ind == 0


def restart_numbering(d, p):
    """Mỗi danh sách đánh số bắt đầu lại từ 1."""
    num = d.part.numbering_part.element
    base = d.styles["List Number"].element.pPr.numPr.numId.val
    absid = next(n for n in num.findall(qn("w:num")) if n.numId == base).abstractNumId.val
    new = num.add_num(absid); new.add_lvlOverride(ilvl=0).add_startOverride(1)
    return new.numId


def table(d, rows, widths):
    n = len(rows[0])
    if not widths:  # chia theo độ dài nội dung, có chặn dưới và chặn trên
        need = [max(max((len(w) for r in rows for w in re.split(r"[\s<>]+", r[j])), default=1) * 0.21 + 0.5, 1.4) for j in range(n)]
        bulk = [min(max(len(r[j]) for r in rows), 90) ** 0.7 for j in range(n)]
        free = max(WIDTH - sum(need), 0)
        widths = [a + free * b / sum(bulk) for a, b in zip(need, bulk)]
    k = WIDTH / sum(widths); widths = [w * k for w in widths]
    t = d.add_table(len(rows), n, style="Table Grid"); t.alignment, t.autofit = WD_TABLE_ALIGNMENT.CENTER, False
    short = len(rows) <= 9 and sum(len(c) for r in rows for c in r) < 1000  # bảng ngắn thì giữ trọn trên một trang
    for i, r in enumerate(rows):
        pr = t.rows[i]._tr.get_or_add_trPr(); pr.append(E("w:cantSplit"))
        if i == 0:
            pr.append(E("w:tblHeader"))
        for j, c in enumerate(r):
            ce = t.cell(i, j); ce.width = Cm(widths[j]); p = ce.paragraphs[0]
            f = p.paragraph_format; f.space_before = f.space_after = Pt(2); f.line_spacing = 1.05
            if i == 0 or (short and i < len(rows) - 1):
                f.keep_with_next = True
            rich(p, c.strip("*") if i == 0 else c, 11 if n < 5 else 10, bold=i == 0)
            if i == 0:
                sh = E("w:shd"); sh.set(qn("w:val"), "clear"); sh.set(qn("w:fill"), "E7E6E6"); ce._tc.get_or_add_tcPr().append(sh)
    for j, x in enumerate(widths):
        t.columns[j].width = Cm(x)
    q = d.add_paragraph().paragraph_format; q.space_after, q.line_spacing = Pt(2), 0.5


def cover(d, title, name):
    for text, size, before in (("ĐẠI HỌC QUỐC GIA TP. HỒ CHÍ MINH", 13, 0), ("TRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN", 13, 0),
                               ("KHOA KHOA HỌC VÀ KỸ THUẬT THÔNG TIN", 13, 0), (title, 20, 170),
                               (name, 14, 6), ("Phiên bản 1.4", 13, 18), ("ĐỖ THỊ MINH PHỤNG", 13, 60),
                               ("TP. Hồ Chí Minh, tháng 12 năm 2026", 12, 170)):
        p = d.add_paragraph(); p.alignment = AL.CENTER; p.paragraph_format.space_before = Pt(before)
        r = p.add_run(text); r.font.size = Pt(size); r.bold = text != name and not text.startswith("TP.")
    d.add_page_break()


def toc(d, heads, pages):
    p = d.add_paragraph(); r = p.add_run("MỤC LỤC"); r.bold = True; r.font.size = Pt(15); p.alignment = AL.CENTER
    for i, (lv, text) in enumerate(heads):
        p = d.add_paragraph(style=f"TOC {lv}")
        if i == 0:
            field(p, 'TOC \\o "1-2" \\h \\z \\u', end=False)
        p.add_run(f"{text}\t{pages.get(i, '')}")
        if i == len(heads) - 1:
            field(p, "", begin=False)


def build(src, out, pages):
    lines = [l.rstrip("\n") for l in open(src, encoding="utf-8")]
    heads = [(len(m[1]), m[2]) for l in outside_code(lines) if (m := re.match(r"(#{1,2}) (.+)", l))]
    d = Document(); styles(d)
    i, widths, numid, first = 0, None, None, True
    while i < len(lines):
        l = lines[i]; i += 1
        if m := re.match(r"<!-- cover: (.+?) \| (.+?) -->", l):
            cover(d, m[1], m[2]); toc(d, heads, pages)
            h = d.sections[0]; h.different_first_page_header_footer = True
            p = h.header.paragraphs[0]; p.alignment = AL.RIGHT; r = p.add_run(m[1].capitalize() + ", phiên bản 1.4"); r.font.size = Pt(10); r.italic = True
            p = h.footer.paragraphs[0]; p.alignment = AL.CENTER; field(p, "PAGE", end=False); p.add_run("1"); field(p, "", begin=False)
        elif m := re.match(r"<!-- w ([\d. ]+) -->", l):
            widths = [float(x) for x in m[1].split()]
        elif l.startswith("<!-- pagebreak"):
            d.add_page_break()
        elif l.startswith("<!--") or not l.strip():
            pass
        elif l.startswith("```"):
            while not lines[i].startswith("```"):
                p = d.add_paragraph(); f = p.paragraph_format; f.space_after, f.line_spacing, f.left_indent = Pt(0), 1.0, Cm(0.5)
                r = p.add_run(lines[i]); r.font.name, r.font.size = "Courier New", Pt(9); i += 1
            i += 1; d.add_paragraph().paragraph_format.space_after = Pt(0)
        elif m := re.match(r"(#{1,3}) (.+)", l):
            p = d.add_heading(m[2], len(m[1])); p.paragraph_format.page_break_before = len(m[1]) == 1
        elif l.startswith("*Bảng "):
            d.add_paragraph(l.strip("*"), style="Caption")
        elif l.startswith("|"):
            rows = [l]
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(lines[i]); i += 1
            table(d, [[c.strip() for c in r.strip()[1:-1].split("|")] for r in rows if not re.fullmatch(r"[|\-: ]+", r) or "---" not in r], widths); widths = None
        elif l.startswith("> "):
            p = rich(d.add_paragraph(), l[2:]); p.paragraph_format.left_indent = Cm(1); p.paragraph_format.keep_with_next = True
        elif l.startswith("- "):
            rich(d.add_paragraph(style="List Bullet"), l[2:])
        elif m := re.match(r"(\d+)\. (.+)", l):
            p = rich(d.add_paragraph(style="List Number"), m[2])
            if m[1] == "1":
                numid = restart_numbering(d, p)
            p._p.get_or_add_pPr().get_or_add_numPr().get_or_add_numId().val = numid
            p._p.pPr.numPr.get_or_add_ilvl().val = 0
        else:
            rich(d.add_paragraph(), l).alignment = AL.JUSTIFY
    d.core_properties.title, d.core_properties.author = os.path.basename(out)[:-5], "Đỗ Thị Minh Phụng"
    d.save(out)
    return heads


def outside_code(lines):
    code = False
    for l in lines:
        if l.startswith("```"):
            code = not code
        elif not code:
            yield l


def find_pages(docx, heads):
    """Số trang của từng tiêu đề, đọc từ bản PDF do LibreOffice xuất."""
    if not (shutil.which("soffice") and shutil.which("pdftotext")):
        return {}
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", t, docx], check=True, capture_output=True)
        pdf = os.path.join(t, os.path.basename(docx)[:-5] + ".pdf")
        text = subprocess.run(["pdftotext", "-layout", pdf, "-"], check=True, capture_output=True, text=True).stdout.split("\f")
    flat = [re.sub(r"\s+", "", re.sub(r"\n\s*\d+\s*$", "", re.sub(r"(?m)^.*\.{5,}.*$", "", p))) for p in text]
    pages, start = {}, 2
    for i, (_, h) in enumerate(heads):
        k = re.sub(r"\s+", "", h)
        for n in range(start, len(flat)):
            if k in flat[n]:
                pages[i] = start = n + 1; start = n; break
    return pages


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src, out = sys.argv[1:]
    heads = build(src, out, {})
    pages = find_pages(out, heads)
    build(src, out, pages)
    missing = [h for i, (_, h) in enumerate(heads) if i not in pages]
    print(f"{out}: {len(heads)} mục trong mục lục, chưa có số trang: {missing if missing else 'không'}")
