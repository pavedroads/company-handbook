"""Puts back what draw.io leaves out when it exports the slides: the title of the PDF, its outline, and a way from each slide to the others that it names.
finish-slides.py SLIDES.pdf   beside it lie the drawing, with the same name, and words.md. It can run again: it first takes out what it put in before."""

import re
import sys
import xml.etree.ElementTree as xml
from pathlib import Path

import pypdfium2
from pypdf import PdfReader, PdfWriter
from pypdf.annotations import Link
from pypdf.generic import ArrayObject, Fit, NameObject

SAME_LINE, NEAR = 3, 9  # points: two words stand in one line, and right beside each other


def parts(says: str) -> list:
    """The parts of the talk, each with the numbers and the titles of its slides."""
    found = []
    for line in says.splitlines():
        if part := re.match(r"## (.+)", line):
            found.append((part[1], []))
        elif slide := re.match(r"(\d+)\. \*\*(.+?)\.?\*\* ", line):
            found[-1][1].append((int(slide[1]), slide[2]))
    return found


def words(page: pypdfium2.PdfPage) -> list:
    """Every word of a page, with its box: left, bottom, right and top in points."""
    text, found = page.get_textpage(), []
    for word in re.finditer(r"\S+", text.get_text_range()):
        boxes = [text.get_charbox(letter, loose=True) for letter in range(*word.span())]
        found.append((word[0], tuple(pick(side) for pick, side in zip((min, min, max, max), zip(*boxes)))))
    return found


def named(on_page: list, last: int) -> list:
    """The numbers of slides on a page, each with its box: after the word "slide", below it as the head of a column, and in a list of numbers alone."""
    lines = []
    for word, box in on_page:
        before = lines[-1][-1][1] if lines else None
        if before and abs(box[1] - before[1]) < SAME_LINE and -1 < box[0] - before[2] < NEAR:
            lines[-1].append((word, box))
        else:
            lines.append([(word, box)])
    found, heads = [], [line[0][1] for line in lines if len(line) == 1 and line[0][0] in ("slide", "Slide")]
    for line in lines:
        number = [int(re.sub(r"\D", "", word)) if re.fullmatch(r"\d{1,2}[,.)]*", word) else 0 for word, _ in line]
        number = [one if one <= last else 0 for one in number]
        listed = len(line) > 1 and all(number)
        middle = (line[0][1][0] + line[0][1][2]) / 2
        below = len(line) == 1 and any(head[0] - 6 < middle < head[2] + 6 and line[0][1][3] < head[1] for head in heads)
        follows = False
        for (word, box), one in zip(line, number):
            if one and (listed or below or follows):
                found.append((one, box))
            elif not one:
                follows = bool(re.fullmatch(r"\(?[Ss]lides?", word)) or follows and word in ("and", "to")
    return found


def boxes(drawing: xml.Element, scale: float, height: float) -> list:
    """Every cell of one page of the drawing: its words, the words right inside it, and its box in points."""
    cells, found = {cell.get("id"): cell for cell in drawing.iter("mxCell")}, []
    for name, cell in cells.items():
        at = cell.find("mxGeometry")
        if at is not None and cell.get("vertex") and cell.get("parent") == "1":
            x, y, w, h = (float(at.get(side, 0)) for side in ("x", "y", "width", "height"))
            inside = [one.get("value", "") for one in cells.values() if one.get("parent") == name]
            found.append((cell.get("value", ""), inside, (x * scale, height - (y + h) * scale, (x + w) * scale, height - y * scale)))
    return found


def finish(file: Path) -> None:
    talk, writer, drawn = parts((file.parent / "words.md").read_text("utf8")), PdfWriter(), pypdfium2.PdfDocument(file)
    pages = [page.find(".//mxGraphModel") for page in xml.parse(file.with_suffix(".drawio")).getroot().iter("diagram")]
    writer.append(PdfReader(file), import_outline=False)
    slides = [slide for _, some in talk for slide in some]
    if not len(slides) == len(pages) == len(writer.pages):
        raise SystemExit(f"{len(slides)} slides in words.md, {len(pages)} in the drawing and {len(writer.pages)} in the PDF. Export the PDF again, and give each slide its line.")

    for part, some in talk:
        top = writer.add_outline_item(title=part, page_number=some[0][0] - 1, bold=True)
        for number, title in some:
            writer.add_outline_item(title=f"{number}  {title}", page_number=number - 1, parent=top)

    index, count = talk[-1][1][0][0], 0  # the last part begins with a list of its own slides
    for number, (page, drawing) in enumerate(zip(writer.pages, pages), 1):
        page[NameObject("/Annots")] = ArrayObject(note for note in page.get("/Annots") or [] if "/URI" in note.get_object().get("/A", {}))
        height = float(page.mediabox.height)
        cells = boxes(drawing, float(page.mediabox.width) / float(drawing.get("pageWidth")), height) if number >= index else []
        leads = [(one, (box[0] - 2, box[1] - 2, box[2] + 2, box[3] + 2)) for one, box in named(words(drawn[number - 1]), len(slides))]
        leads += [(int(one), box) for _, inside, box in cells if number == index for one in inside if one.isdigit()]
        leads += [(index, box) for value, _, box in cells if number > index and value.startswith("DETAILS")]
        for to, box in leads:
            writer.add_annotation(number - 1, Link(rect=box, target_page_index=to - 1, fit=Fit.fit(), border=[0, 0, 0]))
        count += len(leads)
        page.compress_content_streams(level=9)

    day = re.search(r"Pitch deck · (\d+ \w+ \d{4})", drawn[0].get_textpage().get_text_range())
    writer.add_metadata({"/Title": "Paved Roads: the pitch", "/Subject": f"Pitch deck, {day[1]}", "/Creator": "draw.io", "/Producer": "draw.io"})
    writer.compress_identical_objects()  # and what an earlier run put in, which nothing leads to any more
    drawn.close()
    writer.write(file)
    print(f"{file.name}: {len(slides)} slides in the outline, {count} links from one slide to another")


finish(Path(sys.argv[1]))
