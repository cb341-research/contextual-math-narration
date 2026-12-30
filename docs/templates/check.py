#!/usr/bin/env python3
"""Inspect compiled academic PDF typography and body bounds. AI author: Codex (OpenAI)."""
import argparse
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

PT_PER_MM = 72 / 25.4
NS = {"p": "http://www.w3.org/1999/xhtml"}


def check(path, allow_diff):
    extracted = subprocess.check_output(["pdftotext", "-bbox-layout", str(path), "-"], text=True)
    pages = ET.fromstring(extracted).findall(".//p:page", NS)
    assert pages, path
    for page in pages:
        width, height = (float(page.attrib[k]) for k in ("width", "height"))
        assert abs(width - 210*PT_PER_MM) < 0.1 and abs(height - 297*PT_PER_MM) < 0.1, path
        for word in page.findall(".//p:word", NS):
            left, top, right, bottom = (float(word.attrib[k]) for k in ("xMin", "yMin", "xMax", "yMax"))
            # Page number is intentionally in the footer area.
            if top > height - 35*PT_PER_MM and (word.text or "").isdigit():
                assert abs((left+right)/2-width/2) < 5, (path, word.text)
                continue
            # A glyph's ink and typographic bounding box can extend slightly beyond the frame.
            assert left >= 40*PT_PER_MM-3 and right <= width-40*PT_PER_MM+3, (path, word.text, left, right)
            assert top >= 30*PT_PER_MM-3 and bottom <= height-35*PT_PER_MM+3, (path, word.text, top, bottom)
    fonts = ET.fromstring(subprocess.check_output(
        ["pdftohtml", "-q", "-i", "-xml", "-zoom", "1", "-stdout", str(path)], text=True))
    colors = {"#000000"} | ({"#9c2525", "#176a32"} if allow_diff else set())
    for spec in fonts.findall(".//fontspec"):
        family, size, color = spec.attrib["family"], int(spec.attrib["size"]), spec.attrib["color"]
        assert color in colors, (path, color)
        if "NewCMMath" in family:
            # Math scripts use the math font's native script scaling.
            continue
        assert "NewCM10" in family or "DejaVuSansMono" in family, (path, family)
        assert size in {9, 11, 14}, (path, family, size)
        if "DejaVuSansMono" in family:
            assert size == 9, (path, family, size)
    print(f"{path.name}: {len(pages)} A4 pages; text bounds, approved fonts and text sizes verified.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--allow-diff", action="store_true")
    parser.add_argument("pdf", type=Path, nargs="+")
    args = parser.parse_args()
    for path in args.pdf:
        check(path, args.allow_diff)
