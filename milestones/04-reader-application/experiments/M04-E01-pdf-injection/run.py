#!/usr/bin/env python3
"""AI author: Codex (OpenAI). PDF replacement/annotation transport probes.

Generation requires pypdf 7.4.1. The Poppler checks use only the standard library.
These are experimental PDF objects, not a declaration of PDF/UA conformance.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
M02 = HERE.parents[2] / "02-math-to-text" / "experiments"
E06 = M02 / "M02-E06-reader-aware-pipeline"
SOURCE = E06 / "source.pdf"
E11 = M02 / "M02-E11-whole-document-baseline" / "results.json"
ALT = "formula-alt.pdf"
ACTUAL = "span-actualtext.pdf"
TAG_ACTUAL = "tag-span-actualtext.pdf"
CLICK = "click-to-reveal.pdf"
CONTEXT_CLICK = "click-to-reveal-contextual.pdf"
# Authored popup readings for the same lesson, grounded in the preceding prose.
CONTEXT_NOTES = (
    "Equation one. The mean, mu, is four books per friend. Add Ada's two, "
    "Ben's four and Cleo's six books, then divide by the three friends.",
    "Equation two. Subtract the mean of four books, mu, from Cleo's six books. "
    "Delta is the difference of two books above the average.",
)
SHADOW = "shadow-negative.pdf"
FILES = (ALT, ACTUAL, TAG_ACTUAL, CLICK, SHADOW, CONTEXT_CLICK)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def source_material():
    packets = json.loads((E06 / "packets.json").read_text())
    original = next(row for row in json.loads(E11.read_text())["results"] if row["id"] == "average")
    assert original["source_sha256"] == digest(SOURCE) == packets["source"]["sha256"]
    replacements = re.findall(r"^Equation (?:one|two)\. .+$", original["raw_text"], flags=re.M)
    assert len(replacements) == len(packets["blocks"]) == 2
    assert "Mu equals" in replacements[0] and "equals four" in replacements[0]
    assert "Delta equals" in replacements[1] and "equals two" in replacements[1]
    return packets["blocks"], replacements


def structure_formulas(root):
    """Only target the two top-level display formula tags of this fixture."""
    document = root["/StructTreeRoot"]["/K"][0].get_object()
    formulas = []
    for child in document["/K"]:
        element = child.get_object()
        if element.get("/S") == "/Formula":
            formulas.append(element)
        elif element.get("/S") == "/Annot":
            nested = [c.get_object() for c in element["/K"]]
            formulas.extend(c for c in nested if c.get("/S") == "/Formula")
    assert len(formulas) == 2
    assert all(formula["/A"][0].get_object()["/Placement"] == "/Block" for formula in formulas)
    return document, formulas


def coordinate_rect(block):
    x0, y0, x1, y1 = block["locator"]["bbox_pt"]
    h = block["locator"]["page_height_pt"]
    assert block["locator"]["page"] == 1
    return x0 - 1, h - y1 - 1, x1 + 1, h - y0 + 1


def generate():
    from pypdf import PdfReader, PdfWriter
    from pypdf.annotations import Highlight, Popup
    from pypdf.generic import (
        ArrayObject, ContentStream, DictionaryObject, FloatObject, NameObject,
        NumberObject, TextStringObject,
    )

    blocks, texts = source_material()

    def clone(subject):
        reader = PdfReader(SOURCE)
        writer = PdfWriter(clone_from=reader)
        writer.pdf_header = reader.pdf_header
        writer.add_metadata({"/Subject": "M04-E01 · " + subject + " · AI author: Codex (OpenAI)"})
        return writer

    # Variant 1: semantic alternative on the Formula structure element.
    alt = clone("Formula alternate text")
    _, formulas = structure_formulas(alt.root_object)
    for formula, replacement in zip(formulas, texts):
        formula[NameObject("/Alt")] = TextStringObject(replacement)
    alt.write(HERE / ALT)

    # Variant 2: place the complete spoken replacement on a Span marked-content
    # sequence covering the contiguous existing glyph spans (including label).
    # Leave the original MCIDs, original /Formula structure and drawing intact.
    actual = clone("Span ActualText replacement")
    _, formulas = structure_formulas(actual.root_object)
    page = actual.pages[0]
    stream = ContentStream(page["/Contents"], actual)
    operations = stream.operations
    starts = {}
    ends = {}
    open_mcid = None
    for i, (operands, operator) in enumerate(operations):
        if operator == b"BDC" and "/MCID" in operands[1]:
            assert open_mcid is None
            open_mcid = int(operands[1]["/MCID"])
            starts[open_mcid] = i
        elif operator == b"EMC" and open_mcid is not None:
            ends[open_mcid] = i
            open_mcid = None
    before, after = {}, set()
    for formula, replacement in zip(formulas, texts):
        ids = [int(mcid) for mcid in formula["/K"]]
        assert ids == list(range(ids[0], ids[-1] + 1))
        assert ids == sorted(ids, key=starts.__getitem__)
        before[starts[ids[0]]] = replacement
        after.add(ends[ids[-1]])
    edited = []
    for i, (operands, operator) in enumerate(operations):
        if i in before:
            edited.append((
                [NameObject("/Span"), DictionaryObject({NameObject("/ActualText"): TextStringObject(before[i])})],
                b"BDC",
            ))
        edited.append((operands, operator))
        if i in after:
            edited.append(([], b"EMC"))
    stream.operations = edited
    page.replace_contents(stream)
    actual.write(HERE / ACTUAL)

    # Variant 2b: preserve the Formula tag, placing ActualText on one child
    # Span structure element that owns the existing MCIDs. Remap the page
    # ParentTree to that child Span. This isolates tag-level consumption.
    tag_actual = clone("Span structure ActualText replacement")
    _, formulas = structure_formulas(tag_actual.root_object)
    parent_array = tag_actual.root_object["/StructTreeRoot"]["/ParentTree"]["/Nums"][1].get_object()
    for formula, replacement in zip(formulas, texts):
        mcids = formula["/K"]
        span = DictionaryObject({
            NameObject("/Type"): NameObject("/StructElem"),
            NameObject("/S"): NameObject("/Span"),
            NameObject("/P"): formula.indirect_reference,
            NameObject("/Pg"): tag_actual.pages[0].indirect_reference,
            NameObject("/K"): mcids,
            NameObject("/ActualText"): TextStringObject(replacement),
        })
        span_ref = tag_actual._add_object(span)
        for mcid in mcids:
            assert parent_array[int(mcid)] == formula.indirect_reference
            parent_array[int(mcid)] = span_ref
        formula[NameObject("/K")] = ArrayObject([span_ref])
    tag_actual.write(HERE / TAG_ACTUAL)

    # Variant 3: optional note over the located formula. This is independent
    # of the alternative speech layer; original text extraction is unchanged.
    click = clone("Selectable transcript notes")
    page = click.pages[0]
    document, formulas = structure_formulas(click.root_object)
    document_children = document["/K"]
    tree = click.root_object["/StructTreeRoot"]
    parent_map = tree["/ParentTree"]["/Nums"]
    for block, formula, replacement in zip(blocks, formulas, texts):
        left, bottom, right, top = coordinate_rect(block)
        annotation = Highlight(
            rect=(left, bottom, right, top),
            quad_points=ArrayObject([
                FloatObject(n) for n in (left, top, right, top, left, bottom, right, bottom)
            ]),
            highlight_color="d9d9d9",
        )
        annotation.update({
            NameObject("/Contents"): TextStringObject(replacement),
            NameObject("/T"): TextStringObject("🤖 Codex (OpenAI)"),
            NameObject("/Subj"): TextStringObject("AI-generated spoken transcript"),
            NameObject("/CA"): FloatObject(0.35),
        })
        inserted = click.add_annotation(page, annotation)
        width, height = 200, 96
        popup_left = min(right + 10, float(page.mediabox.width) - width - 8)
        popup_bottom = max(bottom - height, 10)
        click.add_annotation(page, Popup(
            rect=(popup_left, popup_bottom, popup_left + width, popup_bottom + height),
            parent=inserted, open=False,
        ))
        # Associate the markup with the tag tree by wrapping the original
        # Formula and the annotation object reference in an Annot structure
        # element. Popup is a child annotation of the markup itself.
        key = NumberObject(int(tree["/ParentTreeNextKey"]))
        inserted[NameObject("/StructParent")] = key
        objr = DictionaryObject({
            NameObject("/Type"): NameObject("/OBJR"),
            NameObject("/Obj"): inserted.indirect_reference,
            NameObject("/Pg"): page.indirect_reference,
        })
        tag = DictionaryObject({
            NameObject("/Type"): NameObject("/StructElem"),
            NameObject("/S"): NameObject("/Annot"),
            NameObject("/P"): document.indirect_reference,
            NameObject("/Pg"): page.indirect_reference,
            NameObject("/K"): ArrayObject([formula.indirect_reference, objr]),
            NameObject("/Alt"): TextStringObject("AI-generated note for equation " + str(block["equation_number"])),
        })
        ref = click._add_object(tag)
        document_children[document_children.index(formula.indirect_reference)] = ref
        formula[NameObject("/P")] = ref
        parent_map.extend([key, ref])
        tree[NameObject("/ParentTreeNextKey")] = NumberObject(int(key) + 1)
    page[NameObject("/Tabs")] = NameObject("/S")
    click.write(HERE / CLICK)
    generate_contextual()

    # Variant 4, negative control only: invisible text at each formula's
    # coordinate without suppressing the original glyphs or updating tags.
    shadow = clone("NEGATIVE CONTROL, duplicate invisible text")
    page = shadow.pages[0]
    font = DictionaryObject({
        NameObject("/Type"): NameObject("/Font"),
        NameObject("/Subtype"): NameObject("/Type1"),
        NameObject("/BaseFont"): NameObject("/Helvetica"),
        NameObject("/Encoding"): NameObject("/WinAnsiEncoding"),
    })
    page["/Resources"]["/Font"][NameObject("/ShadowFont")] = shadow._add_object(font)
    stream = ContentStream(page["/Contents"], shadow)
    operations = list(stream.operations)
    for block, replacement in zip(blocks, texts):
        _, bottom, _, top = coordinate_rect(block)
        # Append a new text object at a physical vicinity of the formula.
        # The original marked content remains intact, which is the deliberate
        # flaw of this negative control.
        operations.extend([
            ([], b"q"),
            ([], b"BT"),
            ([NameObject("/ShadowFont"), NumberObject(8)], b"Tf"),
            ([NumberObject(3)], b"Tr"),
            ([NumberObject(1), NumberObject(0), NumberObject(0), NumberObject(1),
              NumberObject(113), FloatObject((bottom + top) / 2)], b"Tm"),
            ([TextStringObject(replacement)], b"Tj"),
            ([], b"ET"),
            ([], b"Q"),
        ])
    stream.operations = operations
    page.replace_contents(stream)
    shadow.write(HERE / SHADOW)

    check_objects()
    check_poppler()


def generate_contextual():
    """Keep the verified highlight geometry and swap only the note text."""
    from pypdf import PdfReader, PdfWriter
    from pypdf.generic import NameObject, TextStringObject

    reader = PdfReader(HERE / CLICK)
    writer = PdfWriter(clone_from=reader)
    writer.pdf_header = reader.pdf_header
    writer.add_metadata({"/Subject": "M04-E01 contextual notes · AI author: Codex (OpenAI)"})
    notes = [ref.get_object() for ref in writer.pages[0]["/Annots"]
             if ref.get_object()["/Subtype"] == "/Highlight"]
    assert len(notes) == len(CONTEXT_NOTES)
    for note, body in zip(notes, CONTEXT_NOTES):
        note[NameObject("/Contents")] = TextStringObject(body)
        note[NameObject("/Subj")] = TextStringObject("AI-authored contextual transcript")
    writer.write(HERE / CONTEXT_CLICK)


def check_objects():
    from pypdf import PdfReader
    from pypdf.generic import ContentStream

    _, texts = source_material()
    for name in FILES:
        reader = PdfReader(HERE / name)
        document, formulas = structure_formulas(reader.trailer["/Root"])
        page = reader.pages[0]
        with SOURCE.open("rb") as source_handle:
            assert reader.pdf_header == source_handle.readline().decode().strip()
        assert reader.trailer["/Root"]["/MarkInfo"]["/Marked"]
        if name == ALT:
            assert [str(f["/Alt"]) for f in formulas] == texts
        elif name == ACTUAL:
            operations = ContentStream(page["/Contents"], reader).operations
            props = [
                str(args[1]["/ActualText"]) for args, op in operations
                if op == b"BDC" and len(args) == 2 and "/ActualText" in args[1]
            ]
            assert props == texts
        elif name == TAG_ACTUAL:
            spans = [f["/K"][0].get_object() for f in formulas]
            assert [s["/S"] for s in spans] == ["/Span", "/Span"]
            assert [str(s["/ActualText"]) for s in spans] == texts
            parent_array = reader.trailer["/Root"]["/StructTreeRoot"]["/ParentTree"]["/Nums"][1].get_object()
            for span in spans:
                for mcid in span["/K"]:
                    assert parent_array[int(mcid)] == span.indirect_reference
        elif name in (CLICK, CONTEXT_CLICK):
            expected = texts if name == CLICK else list(CONTEXT_NOTES)
            notes = [annotation.get_object() for annotation in page["/Annots"]]
            assert [str(a["/Contents"]) for a in notes if a["/Subtype"] == "/Highlight"] == expected
            assert len([a for a in notes if a["/Subtype"] == "/Popup"]) == 2
            tags = [child.get_object() for child in document["/K"]]
            assert len([tag for tag in tags if tag["/S"] == "/Annot"]) == 2
            for annot in notes:
                if annot["/Subtype"] != "/Highlight":
                    continue
                popup = annot["/Popup"]
                assert popup["/Parent"].indirect_reference == annot.indirect_reference
                assert "/StructParent" in annot
                parent_tree = reader.trailer["/Root"]["/StructTreeRoot"]["/ParentTree"]["/Nums"]
                idx = list(parent_tree)[::2].index(annot["/StructParent"]) * 2 + 1
                tag = parent_tree[idx].get_object()
                assert tag["/K"][1]["/Obj"].indirect_reference == annot.indirect_reference
                assert tag["/K"][0]["/S"] == "/Formula"
                assert tag["/K"][0]["/P"].indirect_reference == tag.indirect_reference
        else:
            operations = ContentStream(page["/Contents"], reader).operations
            assert sum(op == b"Tr" and args == [3] for args, op in operations) == 2
    print("Checked Formula tags, replacement spans, two popup links and annotation tag-tree associations.")


def flatten_for_check(text):
    return " ".join(text.split())


def extraction(path, structural=False):
    args = ["pdfinfo", "-struct-text", str(path)] if structural else ["pdftotext", "-raw", str(path), "-"]
    return subprocess.check_output(args, text=True)


def render(path, prefix, *, no_annotations=False):
    args = ["pdftoppm", "-f", "1", "-l", "1", "-r", "100", "-singlefile"]
    if no_annotations:
        args.append("-hide-annotations")
    subprocess.run([*args, "-png", str(path), str(prefix)], check=True)
    return digest(prefix.with_suffix(".png"))


def check_poppler():
    _, texts = source_material()
    baseline = flatten_for_check(extraction(SOURCE))
    assert all(text not in baseline for text in texts)
    observed = {}
    with tempfile.TemporaryDirectory(prefix="m04-e01-render-") as temp:
        tmp = Path(temp)
        baseline_pixels = render(SOURCE, tmp / "source", no_annotations=True)
        for name in FILES:
            path = HERE / name
            assert path.read_bytes().splitlines()[0] == SOURCE.read_bytes().splitlines()[0]
            plain = flatten_for_check(extraction(path))
            default = flatten_for_check(subprocess.check_output(["pdftotext", str(path), "-"], text=True))
            struct = extraction(path, structural=True)
            assert struct.count("Formula") == 2
            pixels = render(path, tmp / path.stem, no_annotations=True)
            assert pixels == baseline_pixels, f"Underlying rendering changed in {name}"
            observed[name] = (tuple(plain.count(text) for text in texts), plain, default, struct)
        assert render(HERE / CLICK, tmp / "literal-popup") == render(
            HERE / CONTEXT_CLICK, tmp / "contextual-popup"
        ), "Closed-page highlight appearance changed"

    for name, (counts, plain, default, struct) in observed.items():
        print(name, "raw replacement occurrence counts", counts, "; structure tags:",
              struct.count("Formula"), "Formula,", struct.count("Annot"), "Annot")
    assert observed[CONTEXT_CLICK][1] == baseline
    assert all(body not in observed[CONTEXT_CLICK][1] for body in CONTEXT_NOTES)
    assert observed[ALT][0] == observed[CLICK][0] == observed[TAG_ACTUAL][0] == (0, 0)
    assert observed[ALT][1] == observed[CLICK][1] == observed[TAG_ACTUAL][1] == baseline
    assert observed[ACTUAL][0] == observed[SHADOW][0] == (1, 1)
    plain, default = observed[ACTUAL][1:3]
    assert all(glyph not in plain for glyph in ("𝜇", "𝛿", "(1)", "(2)"))
    assert plain.index("Three friends") < plain.index(texts[0]) < plain.index("We can now compare") < plain.index(texts[1])
    assert default.index(texts[1]) < default.index(texts[0]) < default.index("Three friends")
    shadow = observed[SHADOW][1]
    assert all(glyph in shadow for glyph in ("𝜇", "𝛿", "(1)", "(2)"))
    assert shadow.index("(2)") < shadow.index(texts[0]) < shadow.index(texts[1])
    assert all(t in observed[ALT][3] for t in texts)
    print("All variants have identical underlying 100 dpi page rendering (annotations suppressed).")
    print("Raw ActualText substitutes in order; default extraction reorders; shadow appends duplicates.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check stored artifacts using Poppler only")
    parser.add_argument("--check-objects", action="store_true", help="Inspect stored PDF object dictionaries (pypdf)")
    parser.add_argument("--contextual", action="store_true", help="Build the contextual note derivative from the stored click-to-reveal PDF")
    args = parser.parse_args()
    if args.contextual:
        generate_contextual()
        check_objects()
        check_poppler()
    elif args.check_objects:
        check_objects()
    elif args.check:
        check_poppler()
    else:
        generate()


if __name__ == "__main__":
    main()
