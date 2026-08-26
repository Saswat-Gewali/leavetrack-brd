"""Convert BRD.md into a formatted Word document, BRD.docx.

Reads the assembled Markdown BRD and writes a Word file with heading styles,
real Word tables, and bulleted and numbered lists.

Usage:
    python export_to_word.py [source.md] [output.docx]

Defaults to BRD.md and BRD.docx in the current directory.
"""

import re
import sys

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

BODY_FONT = "Calibri"
HEADING_COLOUR = RGBColor(0x1F, 0x3B, 0x57)
HEADER_FILL = "DCE6F1"
BODY_SIZE = Pt(10.5)
HEADING_SIZES = {1: Pt(24), 2: Pt(16), 3: Pt(13), 4: Pt(11.5)}
PAGE_BREAK_BEFORE_SECTIONS = True

# The document must contain no em dash or en dash. Any that reach this script are
# replaced and reported, so a stray character cannot slip into the Word output.
DASH_REPLACEMENTS = {"\u2014": ", ", "\u2013": " to "}

INLINE = re.compile(r"\*\*(.+?)\*\*|\*(.+?)\*|\[(.+?)\]\((.+?)\)")
TABLE_DIVIDER = re.compile(r"^\|[\s:|-]+\|$")
ORDERED = re.compile(r"^(\d+)\.\s+(.*)$")
BULLET = re.compile(r"^[-*]\s+(.*)$")
HEADING = re.compile(r"^(#{1,6})\s+(.*)$")


def sanitise(text):
    """Remove em and en dashes, reporting anything replaced."""
    for dash, replacement in DASH_REPLACEMENTS.items():
        if dash in text:
            sanitise.replaced += text.count(dash)
            text = text.replace(dash, replacement)
    return text


sanitise.replaced = 0


def add_runs(paragraph, text):
    """Add text to a paragraph, honouring bold, italic, and link labels."""
    text = sanitise(text)
    position = 0
    for match in INLINE.finditer(text):
        if match.start() > position:
            paragraph.add_run(text[position:match.start()])
        bold, italic, label, _url = match.groups()
        if bold is not None:
            paragraph.add_run(bold).bold = True
        elif italic is not None:
            paragraph.add_run(italic).italic = True
        else:
            paragraph.add_run(label)
        position = match.end()
    if position < len(text):
        paragraph.add_run(text[position:])
    return paragraph


def shade(cell, fill):
    """Apply a background fill to a table cell."""
    shading = OxmlElement("w:shd")
    shading.set(qn("w:val"), "clear")
    shading.set(qn("w:fill"), fill)
    cell._tc.get_or_add_tcPr().append(shading)


def repeat_header(row):
    """Mark a table row so Word repeats it at the top of every page."""
    header = OxmlElement("w:tblHeader")
    header.set(qn("w:val"), "true")
    row._tr.get_or_add_trPr().append(header)


def add_page_number_footer(section):
    """Put 'Page N' in the footer using a Word field."""
    paragraph = section.footer.paragraphs[0]
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.add_run("Page ")
    run = paragraph.add_run()
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = "PAGE"
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    for element in (begin, instr, end):
        run._r.append(element)
    for run in paragraph.runs:
        run.font.size = Pt(9)
        run.font.color.rgb = RGBColor(0x60, 0x60, 0x60)


def configure_styles(document):
    """Set the document wide look: body font, heading colours, margins."""
    normal = document.styles["Normal"]
    normal.font.name = BODY_FONT
    normal.font.size = BODY_SIZE
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), BODY_FONT)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.15

    for level, size in HEADING_SIZES.items():
        style = document.styles["Heading %d" % level]
        style.font.name = BODY_FONT
        style.font.size = size
        style.font.bold = True
        style.font.color.rgb = HEADING_COLOUR
        style.paragraph_format.space_before = Pt(16 if level <= 2 else 10)
        style.paragraph_format.space_after = Pt(6)
        style.paragraph_format.keep_with_next = True

    for section in document.sections:
        section.top_margin = Cm(2.2)
        section.bottom_margin = Cm(2.2)
        section.left_margin = Cm(2.4)
        section.right_margin = Cm(2.4)
        add_page_number_footer(section)


def usable_width(document):
    section = document.sections[0]
    return section.page_width - section.left_margin - section.right_margin


def add_table(document, rows):
    """Render a Markdown table as a Word table with a shaded header row."""
    # A table written with an empty header row, as on the title page, is a layout
    # block rather than a data table, so that blank row is dropped.
    has_header = any(cell.strip() for cell in rows[0])
    if not has_header and len(rows) > 1:
        rows = rows[1:]
    header, body = rows[0], rows[1:]
    table = document.add_table(rows=1, cols=len(header))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = True

    for index, text in enumerate(header):
        cell = table.rows[0].cells[index]
        cell.paragraphs[0].text = ""
        run_paragraph = add_runs(cell.paragraphs[0], text)
        if has_header:
            for run in run_paragraph.runs:
                run.bold = True
            shade(cell, HEADER_FILL)
    if has_header:
        repeat_header(table.rows[0])

    for line in body:
        cells = table.add_row().cells
        for index, text in enumerate(line[:len(header)]):
            cells[index].paragraphs[0].text = ""
            add_runs(cells[index].paragraphs[0], text)

    for row in table.rows:
        for cell in row.cells:
            for paragraph in cell.paragraphs:
                paragraph.paragraph_format.space_after = Pt(2)
                for run in paragraph.runs:
                    run.font.size = Pt(9.5)
    document.add_paragraph()
    return table


def split_row(line):
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def gather_block(lines, start, is_continuation):
    """Collect a wrapped block: its first line plus any continuation lines."""
    text = lines[start]
    index = start + 1
    while index < len(lines) and is_continuation(lines[index]):
        text += " " + lines[index].strip()
        index += 1
    return text, index


def convert(source_path, output_path):
    with open(source_path, encoding="utf-8") as handle:
        lines = handle.read().split("\n")

    document = Document()
    configure_styles(document)
    first_heading_done = False

    index = 0
    while index < len(lines):
        line = lines[index]
        stripped = line.strip()

        if not stripped:
            index += 1
            continue

        heading = HEADING.match(line)
        if heading:
            level = len(heading.group(1))
            text = heading.group(2).strip()
            if level == 1 and not first_heading_done:
                title = document.add_paragraph()
                title.alignment = WD_ALIGN_PARAGRAPH.LEFT
                run = add_runs(title, text).runs[0]
                run.font.size = Pt(26)
                run.font.bold = True
                run.font.color.rgb = HEADING_COLOUR
                first_heading_done = True
            else:
                if level == 2 and PAGE_BREAK_BEFORE_SECTIONS and first_heading_done:
                    document.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
                paragraph = document.add_heading("", level=min(level, 4))
                add_runs(paragraph, text)
            index += 1
            continue

        if stripped.startswith("|") and index + 1 < len(lines) \
                and TABLE_DIVIDER.match(lines[index + 1].strip()):
            rows = [split_row(stripped)]
            index += 2
            while index < len(lines) and lines[index].strip().startswith("|"):
                rows.append(split_row(lines[index].strip()))
                index += 1
            add_table(document, rows)
            continue

        bullet = BULLET.match(stripped)
        if bullet:
            text, index = gather_block(
                lines, index,
                lambda nxt: nxt.startswith("  ") and nxt.strip() != ""
                and not BULLET.match(nxt.strip()))
            body = BULLET.match(text.strip()).group(1)
            paragraph = document.add_paragraph(style="List Bullet")
            paragraph.paragraph_format.space_after = Pt(4)
            add_runs(paragraph, body)
            continue

        ordered = ORDERED.match(stripped)
        if ordered:
            text, index = gather_block(
                lines, index,
                lambda nxt: nxt.startswith("   ") and nxt.strip() != ""
                and not ORDERED.match(nxt.strip()) and not BULLET.match(nxt.strip()))
            # The number is kept as written so that step numbers referenced
            # elsewhere in the document stay correct. Word's own numbering would
            # renumber across separate lists.
            paragraph = document.add_paragraph()
            paragraph.paragraph_format.left_indent = Cm(0.75)
            paragraph.paragraph_format.space_after = Pt(4)
            add_runs(paragraph, text.strip())
            continue

        text, index = gather_block(
            lines, index,
            lambda nxt: nxt.strip() != "" and not HEADING.match(nxt)
            and not BULLET.match(nxt.strip()) and not ORDERED.match(nxt.strip())
            and not nxt.strip().startswith("|"))
        add_runs(document.add_paragraph(), text.strip())

    document.save(output_path)
    return document


def main():
    source = sys.argv[1] if len(sys.argv) > 1 else "BRD.md"
    output = sys.argv[2] if len(sys.argv) > 2 else "BRD.docx"
    try:
        convert(source, output)
    except FileNotFoundError:
        print("Could not find %s. Run this from the folder that holds it." % source)
        return 1
    if sanitise.replaced:
        print("Replaced %d em or en dash characters found in the source."
              % sanitise.replaced)
    print("Wrote %s" % output)
    return 0


if __name__ == "__main__":
    sys.exit(main())
