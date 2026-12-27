#!/usr/bin/env python3
"""Make a CV and a cover letter as Word files from one JSON file.

Usage: python make_documents.py content.json --out output_folder
Needs: python-docx (pip install python-docx)
See example-content.json for the format.
"""
import argparse
import json
import re
import sys
from pathlib import Path

try:
    from docx import Document
    from docx.enum.text import WD_TAB_ALIGNMENT
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Cm, Pt, RGBColor
except ImportError:
    sys.exit("python-docx is missing. Run: pip install python-docx")

ACCENT = RGBColor(0x1F, 0x4E, 0x5F)
GREY = RGBColor(0x55, 0x55, 0x55)
TEXT_WIDTH = Cm(17)  # A4 (21 cm) minus 2 x 2 cm margins
LANGUAGE_TAGS = {"da": "da-DK", "en": "en-GB"}


def strings(node, path=""):
    """Yield (path, text) for every text in the JSON."""
    if isinstance(node, dict):
        for key, value in node.items():
            yield from strings(value, f"{path}.{key}" if path else key)
    elif isinstance(node, list):
        for i, value in enumerate(node):
            yield from strings(value, f"{path}[{i}]")
    elif isinstance(node, str):
        yield path, node


def check(data):
    """Stop on problems that must never reach an employer."""
    problems = []
    if not data.get("person", {}).get("name"):
        problems.append("person.name is missing")
    if "cv" not in data and "letter" not in data:
        problems.append("there is no 'cv' and no 'letter'")
    if data.get("language", "en") not in LANGUAGE_TAGS:
        problems.append("language must be 'da' or 'en'")
    for path, text in strings(data):
        if re.search(r"\[[^\]]*\]|\bTODO\b|\bXXX\b|lorem ipsum", text, re.I):
            problems.append(f"unfinished text in {path}: {text[:60]!r}")
        if re.search(r"\b[0-3]\d[01]\d{3}[- ]\d{4}\b", text):
            problems.append(f"{path} looks like it contains a CPR number")
    if problems:
        sys.exit("Fix this first:\n- " + "\n- ".join(problems))


def new_document(language):
    doc = Document()
    section = doc.sections[0]
    section.page_width, section.page_height = Cm(21), Cm(29.7)
    section.left_margin = section.right_margin = Cm(2)
    section.top_margin = section.bottom_margin = Cm(1.8)
    style = doc.styles["Normal"]
    style.font.name, style.font.size = "Calibri", Pt(11)
    style.paragraph_format.space_after = Pt(4)
    style.paragraph_format.line_spacing = 1.08
    lang = OxmlElement("w:lang")
    lang.set(qn("w:val"), LANGUAGE_TAGS[language])
    style.element.get_or_add_rPr().append(lang)
    for name, size in (("Title", 24), ("Heading 1", 13), ("Heading 2", 11)):
        s = doc.styles[name]
        fonts = s.element.get_or_add_rPr().get_or_add_rFonts()
        for attr in list(fonts.attrib):
            del fonts.attrib[attr]
        s.font.name, s.font.size, s.font.bold = "Calibri", Pt(size), True
        s.font.color.rgb = RGBColor(0x22, 0x22, 0x22) if name == "Heading 2" else ACCENT
        s.paragraph_format.keep_with_next = True
    doc.styles["Title"].paragraph_format.space_after = Pt(0)
    borders = doc.styles["Title"].element.pPr.find(qn("w:pBdr"))
    if borders is not None:
        doc.styles["Title"].element.pPr.remove(borders)
    doc.styles["Heading 1"].paragraph_format.space_before = Pt(10)
    doc.styles["Heading 1"].paragraph_format.space_after = Pt(3)
    doc.styles["Heading 2"].paragraph_format.space_before = Pt(5)
    doc.styles["Heading 2"].paragraph_format.space_after = Pt(1)
    return doc


def add_header(doc, person, tagline=None, photo=None):
    if photo:
        doc.add_paragraph().add_run().add_picture(str(photo), height=Cm(3.5))
    doc.add_paragraph(person["name"], style="Title")
    if tagline:
        run = doc.add_paragraph().add_run(tagline)
        run.font.size, run.font.color.rgb = Pt(12), GREY
    contact = [person.get(k) for k in ("city", "phone", "email", "linkedin")]
    run = doc.add_paragraph().add_run("  |  ".join(c for c in contact if c))
    run.font.size, run.font.color.rgb = Pt(10), GREY


def add_cv(data, out, base):
    cv, person = data["cv"], data["person"]
    doc = new_document(data.get("language", "en"))
    photo = person.get("photo")
    if photo:
        photo = base / photo
        if not photo.is_file():
            sys.exit(f"Photo not found: {photo}")
    add_header(doc, person, cv.get("tagline"), photo)
    if cv.get("profile"):
        doc.add_paragraph(cv["profile"])
    for section in cv.get("sections", []):
        doc.add_heading(section["heading"], level=1)
        for item in section.get("items", []):
            p = doc.add_heading(item["title"], level=2)
            if item.get("dates"):
                p.paragraph_format.tab_stops.add_tab_stop(TEXT_WIDTH, WD_TAB_ALIGNMENT.RIGHT)
                run = p.add_run("\t" + item["dates"])
                run.bold, run.font.color.rgb = False, GREY
            if item.get("place"):
                p = doc.add_paragraph()
                p.paragraph_format.space_after = Pt(1)
                p.paragraph_format.keep_with_next = bool(item.get("points"))
                p.add_run(item["place"]).font.color.rgb = GREY
            for point in item.get("points", []):
                doc.add_paragraph(point, style="List Bullet").paragraph_format.space_after = Pt(1)
        for line in section.get("lines", []):
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(2)
            label, colon, rest = line.partition(": ")
            if colon:
                p.add_run(label + ": ").bold = True
                p.add_run(rest)
            else:
                p.add_run(line)
    save(doc, out, "CV", data)


def add_letter(data, out):
    letter = data["letter"]
    doc = new_document(data.get("language", "en"))
    add_header(doc, data["person"])
    for key in ("recipient", "date"):
        if letter.get(key):
            doc.add_paragraph(letter[key])
    doc.add_heading(letter["headline"], level=1)
    texts = [letter.get("greeting"), *letter["paragraphs"], letter.get("closing")]
    for text in filter(None, texts):
        doc.add_paragraph(text).paragraph_format.space_after = Pt(8)
    doc.add_paragraph(data["person"]["name"])
    save(doc, out, "Ansøgning" if data.get("language") == "da" else "Cover letter", data)
    words = sum(len(t.split()) for t in letter["paragraphs"])
    if words > 380:
        print(f"Note: the letter has {words} words. Aim for 250 to 350.")


def save(doc, out, kind, data):
    parts = [kind, data["person"]["name"], data.get("job", {}).get("company", "")]
    name = " - ".join(p for p in parts if p)
    doc.core_properties.author = data["person"]["name"]
    doc.core_properties.title = name
    doc.core_properties.comments = ""
    path = out / (re.sub(r"[^\w .\-]", "", name) + ".docx")
    doc.save(path)
    print(f"Saved: {path}")


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("content", type=Path)
    parser.add_argument("--out", type=Path, default=Path("."))
    args = parser.parse_args()
    data = json.loads(args.content.read_text(encoding="utf-8"))
    check(data)
    args.out.mkdir(parents=True, exist_ok=True)
    if "cv" in data:
        add_cv(data, args.out, args.content.parent)
    if "letter" in data:
        add_letter(data, args.out)


if __name__ == "__main__":
    main()
