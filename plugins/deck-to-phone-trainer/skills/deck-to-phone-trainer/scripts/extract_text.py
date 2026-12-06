#!/usr/bin/env python3
"""Extract readable text from .pptx, .docx, .pdf, .md and .txt files.

Uses only the Python standard library for .pptx and .docx. For .pdf it tries
pypdf, then the pdftotext command. Prints plain text to stdout.
Part of the deck-to-phone-trainer plugin by KAF World Digital Ltd (MIT licence).
"""
import html
import os
import re
import shutil
import subprocess
import sys
import zipfile

MAX_CHARS = 200_000


def _xml_text(xml, tag):
    # Pull the text runs (<a:t> for slides, <w:t> for Word) in document order.
    parts = re.findall(r"<%s(?:\s[^>]*)?>(.*?)</%s>" % (tag, tag), xml, flags=re.S)
    return [html.unescape(p) for p in parts]


def _slide_number(name):
    m = re.search(r"(\d+)\.xml$", name)
    return int(m.group(1)) if m else 0


def pptx_text(path):
    out = []
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        slides = sorted((n for n in names if re.match(r"ppt/slides/slide\d+\.xml$", n)), key=_slide_number)
        for s in slides:
            num = _slide_number(s)
            xml = z.read(s).decode("utf-8", "replace")
            # Keep paragraph breaks: split on </a:p>
            paras = []
            for p in xml.split("</a:p>"):
                t = "".join(_xml_text(p, "a:t")).strip()
                if t:
                    paras.append(t)
            out.append(f"--- Slide {num} ---")
            out.extend(paras)
            note = f"ppt/notesSlides/notesSlide{num}.xml"
            if note in names:
                nxml = z.read(note).decode("utf-8", "replace")
                nparas = []
                for p in nxml.split("</a:p>"):
                    t = "".join(_xml_text(p, "a:t")).strip()
                    # Skip the slide-number placeholder that notes pages carry
                    if t and not t.isdigit():
                        nparas.append(t)
                if nparas:
                    out.append("Notes: " + " ".join(nparas))
    return "\n".join(out)


def docx_text(path):
    with zipfile.ZipFile(path) as z:
        xml = z.read("word/document.xml").decode("utf-8", "replace")
    paras = []
    for p in xml.split("</w:p>"):
        t = "".join(_xml_text(p, "w:t")).strip()
        if t:
            paras.append(t)
    return "\n".join(paras)


def pdf_text(path):
    try:
        import pypdf  # type: ignore
        reader = pypdf.PdfReader(path)
        pages = []
        for i, page in enumerate(reader.pages, 1):
            pages.append(f"--- Page {i} ---\n" + (page.extract_text() or "").strip())
        return "\n".join(pages)
    except ImportError:
        pass
    except Exception as e:  # pypdf installed but could not parse this file
        sys.stderr.write(f"pypdf could not read the PDF ({e}); trying pdftotext.\n")
    if shutil.which("pdftotext"):
        res = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, text=True)
        if res.returncode == 0:
            return res.stdout
    sys.stderr.write(
        "No PDF text extractor found (install pypdf or poppler's pdftotext). "
        "Read the PDF with Claude's Read tool instead.\n"
    )
    sys.exit(3)


def main():
    if len(sys.argv) != 2:
        sys.stderr.write("Usage: extract_text.py <file>\n")
        sys.exit(2)
    path = sys.argv[1]
    if not os.path.isfile(path):
        sys.stderr.write(f"File not found: {path}\n")
        sys.exit(2)
    ext = os.path.splitext(path)[1].lower()
    try:
        if ext == ".pptx":
            text = pptx_text(path)
        elif ext == ".docx":
            text = docx_text(path)
        elif ext == ".pdf":
            text = pdf_text(path)
        elif ext in (".md", ".markdown", ".txt"):
            with open(path, encoding="utf-8", errors="replace") as f:
                text = f.read()
        else:
            sys.stderr.write(f"Unsupported file type: {ext}. Use .pptx, .docx, .pdf, .md or .txt.\n")
            sys.exit(2)
    except zipfile.BadZipFile:
        sys.stderr.write("The file is not a valid Office file (it may be the older .ppt or .doc format). Save it as .pptx or .docx and try again.\n")
        sys.exit(2)
    words = len(text.split())
    if len(text) > MAX_CHARS:
        text = text[:MAX_CHARS] + "\n[... truncated: the source is very long; the lesson should cover the first part or ask the user which section matters]"
    print(text)
    sys.stderr.write(f"[extract_text] {words} words extracted from {os.path.basename(path)}\n")


if __name__ == "__main__":
    main()
