#!/usr/bin/env python3
"""Local fixture selection, provenance, crop generation and validation. AI author: Codex (OpenAI)."""
import hashlib
import json
import re
import subprocess
import sys
import tempfile
import unicodedata
import xml.etree.ElementTree as ET
from pathlib import Path

from jsonschema import Draft202012Validator

HERE = Path(__file__).resolve().parent
NS = {"pdf": "http://www.w3.org/1999/xhtml"}
DATA = HERE / "packets.json"


def load():
    return json.loads(DATA.read_text())


def pdf_pages(path):
    result = subprocess.run(["pdftotext", "-bbox-layout", str(path), "-"],
                            check=True, capture_output=True, text=True)
    return ET.fromstring(result.stdout).findall(".//pdf:page", NS)


def locate(page, number):
    """Locate the centered equation at the printed right-margin equation number."""
    width, height = (float(page.attrib[k]) for k in ("width", "height"))
    lines = page.findall(".//pdf:line", NS)
    labels = [line for line in lines if "".join(line.itertext()).strip() == f"({number})"]
    assert len(labels) == 1, (number, len(labels))
    label = labels[0]
    baseline_center = (float(label.attrib["yMin"]) + float(label.attrib["yMax"])) / 2
    selected = []
    for line in lines:
        left, top, right, bottom = (float(line.attrib[k]) for k in ("xMin", "yMin", "xMax", "yMax"))
        # Fixture's centered displays have short math lines within the central band.
        # Include numerator and denominator rows, but exclude the prose and number.
        if left >= width * 0.33 and right <= width * 0.67 and abs((top + bottom) / 2 - baseline_center) < 12:
            selected.append((left, top, right, bottom, " ".join(w.text or "" for w in line.findall("pdf:word", NS))))
    assert selected, number
    bbox = [min(r[0] for r in selected), min(r[1] for r in selected),
            max(r[2] for r in selected), max(r[3] for r in selected)]
    return {"page": 1, "page_width_pt": round(width, 4), "page_height_pt": round(height, 4),
            "bbox_pt": [round(v, 4) for v in bbox],
            "extracted_text": " ".join(r[4] for r in selected)}



def gather_prefix(page, blocks):
    """Gather source prose and prior formula evidence in PDF reading order."""
    lines = page.findall(".//pdf:line", NS)
    evidence = []
    for b in blocks:
        formula = b["locator"]
        anchor = " ".join(b["prose"].split()[:4])
        starts = [i for i, line in enumerate(lines)
                  if " ".join(w.text or "" for w in line.findall("pdf:word", NS)).startswith(anchor)]
        assert len(starts) == 1, (b["id"], starts)
        prose_lines = []
        for line in lines[starts[0]:]:
            if float(line.attrib["yMax"]) >= formula["bbox_pt"][1]:
                break
            prose_lines.append(line)
        text = " ".join(w.text or "" for line in prose_lines for w in line.findall("pdf:word", NS))
        assert " ".join(text.split()) == " ".join(b["prose"].split()), (b["id"], text)
        bbox = [min(float(q.attrib["xMin"]) for q in prose_lines),
                min(float(q.attrib["yMin"]) for q in prose_lines),
                max(float(q.attrib["xMax"]) for q in prose_lines),
                max(float(q.attrib["yMax"]) for q in prose_lines)]
        evidence.append({"id": b["prose_id"], "kind": "prose", "page": 1,
                         "bbox_pt": [round(v, 4) for v in bbox], "extracted_text": text})
        yield list(evidence)
        evidence.append({"id": b["id"], "kind": "formula", "page": formula["page"],
                         "bbox_pt": formula["bbox_pt"], "extracted_text": formula["extracted_text"]})


def editorial_contexts(prefixes):
    """Extract neighboring prose sentences for editorial fit, independently of grounding."""
    for index, prefix in enumerate(prefixes):
        before = prefix[-1]
        after = prefixes[index + 1][-1] if index + 1 < len(prefixes) else None
        assert before["kind"] == "prose"
        assert after is None or after["kind"] == "prose"
        before_sentences = re.split(r"(?<=[.!?])\s+", before["extracted_text"])
        after_sentences = re.split(r"(?<=[.!?])\s+", after["extracted_text"]) if after else []
        yield {
            "scope": "editorial-cohesion-only",
            "preceding_prose_id": before["id"],
            "preceding_sentence": before_sentences[-1],
            "following_prose": after,
            "following_sentence": after_sentences[0] if after else None,
        }


def pdf_text(path):
    return subprocess.check_output(["pdftotext", str(path), "-"], text=True)



def spoken_reference_number(number):
    """Say a printed integer reference. Longer identifiers can be read digit by digit."""
    small = ("zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine",
             "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen",
             "seventeen", "eighteen", "nineteen")
    tens = ("", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety")
    assert isinstance(number, int) and number >= 0
    if number < 20:
        return small[number]
    if number < 100:
        quotient, remainder = divmod(number, 10)
        return tens[quotient] + (" " + small[remainder] if remainder else "")
    return " ".join(small[int(digit)] for digit in str(number))


def reference_cues(kind, number, policy):
    """Render a verified object label; this fixture locates numbered equations."""
    assert kind in {"equation", "figure", "table", "formula"}
    assert policy in {"none", "start", "start-end"}
    if policy == "none":
        return None, None
    spoken_label = kind.capitalize()
    if number is not None:
        spoken_label += " " + spoken_reference_number(number)
    return spoken_label + ".", "End " + kind + "." if policy == "start-end" else None


def assemble_spoken(block, profile, text):
    start, end = reference_cues("equation", block["equation_number"], profile["boundary_cues"])
    return {
        "cue_start": start,
        "cue_end": end,
        "spoken_text": " ".join(part for part in (start, text, end) if part),
    }


def add_cues(data):
    profiles = {p["id"]: p for p in data["profiles"]}
    for block in data["blocks"]:
        for transcript in block["transcripts"]:
            transcript.update(assemble_spoken(block, profiles[transcript["profile"]], transcript["text"]))

def plain_text(data):
    body = ["The average and the difference", "AI author: Codex (OpenAI)."]
    for b in data["blocks"]:
        body.extend([b["prose"], next(t["spoken_text"] for t in b["transcripts"] if t["profile"] == data["selected_clean_profile"])])
    return "\n\n".join(body) + "\n"


def validate(data):
    schema = json.loads((HERE / "packets.schema.json").read_text())
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(data)
    assert data["source"]["sha256"] == hashlib.sha256((HERE / "source.pdf").read_bytes()).hexdigest()
    profiles = {p["id"]: p for p in data["profiles"]}
    assert len(profiles) == len(data["profiles"]) == 3
    assert not profiles[data["selected_clean_profile"]]["allow_page_cues"]
    assert profiles[data["selected_clean_profile"]]["delivery_mode"] == "audio-only"
    previous = set()
    pages = pdf_pages(HERE / "source.pdf")
    assert len(pages) == 1
    prefixes = list(gather_prefix(pages[0], data["blocks"]))
    editorial = list(editorial_contexts(prefixes))
    for index, b in enumerate(data["blocks"], 1):
        assert b["id"] == f"F{index}" and b["prose_id"] == f"P{index}"
        permitted = previous | {b["prose_id"]}
        assert b["preceding_evidence"] == prefixes[index - 1]
        assert b["editorial_context"] == editorial[index - 1]
        following = b["editorial_context"]["following_prose"]
        if following is not None:
            assert following["id"] not in permitted
            assert following["page"] == b["locator"]["page"]
            assert following["bbox_pt"][1] > b["locator"]["bbox_pt"][3]
        assert {item["id"] for item in b["preceding_evidence"]} == permitted
        claims = b["assumptions"] + b["other_context"] + [b["writer_intention"]]
        assert all(set(c["evidence"]) <= permitted for c in claims)
        # Exact quotes returned by the extraction model are checked against actual PDF text.
        regions = {item["id"]: item["extracted_text"] for item in b["preceding_evidence"]}
        for claim in claims:
            assert {span["region_id"] for span in claim["evidence_spans"]} == set(claim["evidence"])
            for span in claim["evidence_spans"]:
                text = regions[span["region_id"]]
                assert 0 <= span["start"] < span["end"] <= len(text)
                assert text[span["start"]:span["end"]] == span["quote"]
        mathematical_claims = b["assumptions"] + b["other_context"]
        assert len({c["claim_id"] for c in mathematical_claims}) == len(mathematical_claims)
        assert all(c["scope_formula_id"] == b["id"] for c in mathematical_claims)
        assert b["writer_intention"]["method"] == "llm-inference"
        assert b["locator"] == locate(pages[0], b["equation_number"])
        left, top, right, bottom = b["locator"]["bbox_pt"]
        assert 0 < left < right < b["locator"]["page_width_pt"]
        assert 0 < top < bottom < b["locator"]["page_height_pt"]
        assert {t["profile"] for t in b["transcripts"]} == set(profiles)
        assert len(b["transcripts"]) == len(profiles)
        for t in b["transcripts"]:
            expected = assemble_spoken(b, profiles[t["profile"]], t["text"])
            assert all(t[k] == value for k, value in expected.items()), (b["id"], t["profile"])
            start, end = reference_cues("equation", b["equation_number"], "start-end")
            assert not t["text"].startswith(start) and not t["text"].endswith(end)
            assert t["text"].isascii(), t
            assert not re.search(r"[0-9=+*/<>]", t["text"]), t
            if not profiles[t["profile"]]["allow_page_cues"]:
                assert not re.search(r"\b(look at|above the bar|below the bar|on the right|on the left|follow the equation)\b", t["text"].lower())
        previous = permitted | {b["id"]}
    assert len(data["blocks"]) == 2
    # Each reading is a replacement inside source prose, not an isolated explanation.
    for profile in profiles:
        assembled = " ".join(b["prose"] + " " + next(t["text"] for t in b["transcripts"]
                               if t["profile"] == profile) for b in data["blocks"]).lower()
        for definition in ("the greek letter mu names", "the greek letter delta names"):
            assert assembled.count(definition) == 1, (profile, definition)
    extracted = [unicodedata.normalize("NFKC", b["locator"]["extracted_text"]).replace(" ", "") for b in data["blocks"]]
    assert extracted == ["2+4+6μ==43", "δ=6−μ=2"], extracted
    assert (2 + 4 + 6) / 3 == 4 and 6 - 4 == 2
    assert (HERE / "clean.txt").read_text() == plain_text(data)


def prepare():
    data = load()
    source = HERE / "source.pdf"
    pages = pdf_pages(source)
    assert len(pages) == 1
    data["source"]["sha256"] = hashlib.sha256(source.read_bytes()).hexdigest()
    for b in data["blocks"]:
        b["locator"] = locate(pages[0], b["equation_number"])
    prefixes = list(gather_prefix(pages[0], data["blocks"]))
    for b, prefix, editorial in zip(data["blocks"], prefixes, editorial_contexts(prefixes)):
        b["preceding_evidence"] = prefix
        b["editorial_context"] = editorial
        regions = {item["id"]: item["extracted_text"] for item in prefix}
        for claim in b["assumptions"] + b["other_context"] + [b["writer_intention"]]:
            for span in claim["evidence_spans"]:
                source_text = regions[span["region_id"]]
                assert source_text.count(span["quote"]) == 1, span
                span["start"] = source_text.index(span["quote"])
                span["end"] = span["start"] + len(span["quote"])
    add_cues(data)
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    (HERE / "clean.txt").write_text(plain_text(data))
    validate(data)
    with tempfile.TemporaryDirectory(prefix="m02-pdfkit-") as cache:
        subprocess.run(["swift", "-module-cache-path", cache, str(HERE / "mark.swift"),
                        str(DATA), str(source), str(HERE / "selected.pdf")], check=True)


def crops():
    from PIL import Image, ImageDraw, ImageFont
    out = HERE / "images"
    out.mkdir(exist_ok=True)
    # End the clean crop before the next source paragraph so the entire spoken replacement is visible.
    clean_page = pdf_pages(HERE / "clean.pdf")[0]
    next_prose_anchor = " ".join(load()["blocks"][1]["prose"].split()[:4])
    next_prose = next(line for line in clean_page.findall(".//pdf:line", NS)
                      if " ".join(w.text or "" for w in line.findall("pdf:word", NS)).startswith(next_prose_anchor))
    clean_crop_bottom = float(next_prose.attrib["yMin"]) - 2
    # Crop the full first source/replacement pair, including its visual borders.
    diff_page = pdf_pages(HERE / "diff.pdf")[0]
    diff_lines = diff_page.findall(".//pdf:line", NS)
    formula_label = next(line for line in diff_lines
                         if "Original formula" in " ".join(w.text or "" for w in line.findall("pdf:word", NS)))
    diff_next_prose = next(line for line in diff_lines
                          if " ".join(w.text or "" for w in line.findall("pdf:word", NS)).startswith(next_prose_anchor))
    diff_top = float(formula_label.attrib["yMin"]) - 6
    diff_bottom = float(diff_next_prose.attrib["yMin"]) - 2
    # Locate the packet and first inline formula dynamically after editorial fields are added.
    inline_page = pdf_pages(HERE / "inline.pdf")[0]
    inline_lines = inline_page.findall(".//pdf:line", NS)
    assumption_line = next(line for line in inline_lines
                           if " ".join(w.text or "" for w in line.findall("pdf:word", NS)).startswith("Assumptions."))
    inline_formula = next(line for line in inline_lines
                          if " ".join(w.text or "" for w in line.findall("pdf:word", NS)).startswith("Formula F1"))
    packet_top = float(assumption_line.attrib["yMin"]) - 6
    inline_top = float(inline_formula.attrib["yMin"]) - 7
    packet_bottom = inline_top - 2
    inline_bottom = max(float(line.attrib["yMax"]) for line in inline_lines
                        if float(line.attrib["yMin"]) < 750) + 6
    # Crops are taken from the actual rendered PDF pages. Coordinates in PDF points.
    regions = {
        "source": ("source.pdf", 1, (105, 135, 490, 342)),
        "selected": ("selected.pdf", 1, (105, 135, 490, 342)),
        "packet": ("inline.pdf", 1, (108, packet_top, 488, packet_bottom)),
        "inline": ("inline.pdf", 1, (108, inline_top, 488, inline_bottom)),
        "clean": ("clean.pdf", 1, (108, 117, 488, clean_crop_bottom)),
        "diff": ("diff.pdf", 1, (108, diff_top, 488, diff_bottom)),
    }
    with tempfile.TemporaryDirectory(prefix="m02-packet-crops-") as temp:
        for name, (file, page, rect) in regions.items():
            prefix = Path(temp) / name
            subprocess.run(["pdftoppm", "-r", "150", "-f", str(page), "-l", str(page),
                            "-png", "-singlefile", str(HERE / file), str(prefix)], check=True)
            image = Image.open(prefix.with_suffix(".png")).convert("RGB")
            crop = image.crop(tuple(round(v * 150 / 72) for v in rect))
            credited = Image.new("RGB", (crop.width, crop.height + 24), "white")
            credited.paste(crop, (0, 0))
            draw = ImageDraw.Draw(credited)
            draw.text((4, crop.height + 3), "AI-authored sample: Codex (OpenAI)",
                      fill="black", font=ImageFont.load_default(size=15))
            credited.save(out / f"{name}.png")


def check():
    """Validate tracked evidence. Derived review PDFs are checked at build time."""
    validate(load())
    assert reference_cues("figure", 1, "start") == ("Figure one.", None)
    assert reference_cues("equation", 12, "start-end") == ("Equation twelve.", "End equation.")
    assert reference_cues("equation", 1, "none") == (None, None)
    print("Validated two formula packets, preceding evidence, six readings, source-label cues and clean text.")


def check_renders():
    """Compare the locally built PDFs with the packet record."""
    data = load()
    assert " ".join(pdf_text(HERE / "source.pdf").split()) == " ".join(pdf_text(HERE / "selected.pdf").split())
    clean = pdf_text(HERE / "clean.pdf")
    assert not re.search(r"[\u0370-\u03ff\u1f00-\u1fff\U0001d400-\U0001d7ff=+*/<>]", clean)
    normalized = " ".join(clean.split())
    assert normalized == " ".join((HERE / "clean.txt").read_text().split())
    # Fixture-specific regression check: the source introduces these names once.
    for definition in ("the greek letter mu names", "the greek letter delta names"):
        assert normalized.lower().count(definition) == 1, definition
    for b in data["blocks"]:
        t = next(t["spoken_text"] for t in b["transcripts"] if t["profile"] == data["selected_clean_profile"])
        assert " ".join(t.split()) in normalized
    inline = pdf_text(HERE / "inline.pdf")
    for b in data["blocks"]:
        for t in b["transcripts"]:
            assert " ".join(t["spoken_text"].split()) in " ".join(inline.split()), (b["id"], t["profile"])
    for label in ("Assumptions", "Other context", "Writer intention (LLM hypothesis)", "Reader parameters", "Editorial context", "Formula", "Transcript"):
        assert inline.count(label) >= 2, label
    diff = " ".join(pdf_text(HERE / "diff.pdf").split())
    assert diff.count("Original formula") == len(data["blocks"])
    assert diff.count("Replacement transcript") == len(data["blocks"])
    for b in data["blocks"]:
        chosen = next(t["spoken_text"] for t in b["transcripts"] if t["profile"] == data["selected_clean_profile"])
        assert " ".join(chosen.split()) in diff
        assert " ".join(b["prose"].split()) in diff
    pipeline = pdf_text(HERE / "pipeline.pdf")
    for label in ("TOOL", "LLM", "READER", "no model", "high", "low"):
        assert label in pipeline, label
    print("Validated rendered source, inline, diff, clean and pipeline PDFs.")


if __name__ == "__main__":
    {"prepare": prepare, "crops": crops, "check": check, "check-renders": check_renders}[sys.argv[1]]()
