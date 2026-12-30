#!/usr/bin/env python3
"""AI author: Codex (OpenAI). PDF 2.0 Formula-associated MathML probe.

Build two evidence PDFs from the immutable tagged E06 source: MathML alone
and MathML plus E11 alternate text. Generation uses pypdf 7.4.1.
Poppler-only checks need only the standard library and Poppler binaries.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
M02 = ROOT / "milestones/02-math-to-text/experiments"
E06 = M02 / "M02-E06-reader-aware-pipeline"
SOURCE = E06 / "source.pdf"
E11 = M02 / "M02-E11-whole-document-baseline" / "results.json"
FILES = ("mathml-associated.pdf", "mathml-with-alt.pdf")
MATHML_NAMES = ("equation-1.mml", "equation-2.mml")
NS = {"m": "http://www.w3.org/1998/Math/MathML"}
MIME = "/application/mathml+xml"


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def validate_mathml(blob, i):
    """Check well-formed XML, the selected MathML subset and exact fixture content.

    This does not run a complete MathML schema or a PDF/UA validator.
    """
    math = ET.fromstring(blob)
    assert math.tag == "{http://www.w3.org/1998/Math/MathML}math"
    assert math.attrib["display"] == "block"
    table = math.find("m:mtable", NS)
    assert len(math) == 1 and table.attrib["intent"] == ":system-of-equations"
    row = table.find("m:mtr", NS)
    assert len(table) == 1 and len(row) == 2
    label, expression = row
    assert label.attrib["intent"] == ":equation-label"
    assert label.find("m:mtext", NS).text == f"({i + 1})"
    tokens = [element.text for element in expression.iter() if len(element) == 0]
    if i == 0:
        assert tokens == ["μ", "=", "2", "+", "4", "+", "6", "3", "=", "4"]
        numerator, denominator = expression.find("m:mfrac", NS)
        assert numerator.tag.endswith("}mrow") and "".join(numerator.itertext()) == "2+4+6"
        assert denominator.tag.endswith("}mn") and denominator.text == "3"
    else:
        assert tokens == ["δ", "=", "6", "−", "μ", "=", "2"]
        assert expression.find("m:mfrac", NS) is None


def source_material():
    packets = json.loads((E06 / "packets.json").read_text())
    original = next(row for row in json.loads(E11.read_text())["results"] if row["id"] == "average")
    assert original["source_sha256"] == digest(SOURCE) == packets["source"]["sha256"]
    spoken = re.findall(r"^Equation (?:one|two)\. .+$", original["raw_text"], flags=re.M)
    assert len(spoken) == len(packets["blocks"]) == 2
    assert [b["equation_number"] for b in packets["blocks"]] == [1, 2]
    assert [b["formula_typst"] for b in packets["blocks"]] == [
        "mu = frac(2 + 4 + 6, 3) = 4",
        "delta = 6 - mu = 2",
    ]
    assert "Mu equals" in spoken[0] and "equals four" in spoken[0]
    assert "Delta equals" in spoken[1] and "equals two" in spoken[1]
    blobs = [(HERE / name).read_bytes() for name in MATHML_NAMES]
    for i, blob in enumerate(blobs):
        validate_mathml(blob, i)
    return spoken, blobs


def formulas(root):
    document = root["/StructTreeRoot"]["/K"][0].get_object()
    elements = [child.get_object() for child in document["/K"]]
    result = [element for element in elements if element.get("/S") == "/Formula"]
    assert len(result) == 2
    assert all(f["/A"][0].get_object()["/Placement"] == "/Block" for f in result)
    return result


def generate():
    from pypdf import PdfReader, PdfWriter
    from pypdf.generic import ArrayObject, NameObject, NumberObject, TextStringObject

    spoken, blobs = source_material()
    for with_alt, name in enumerate(FILES):
        reader = PdfReader(SOURCE)
        writer = PdfWriter(clone_from=reader)
        # pypdf clone defaults to 1.3, independent of the source header.
        writer.pdf_header = "%PDF-2.0"
        writer.root_object[NameObject("/Version")] = NameObject("/2.0")
        metadata = writer.root_object["/Metadata"]
        contents = metadata.get_data()
        old = b"<pdf:PDFVersion>1.7</pdf:PDFVersion>"
        new = b"<pdf:PDFVersion>2.0</pdf:PDFVersion>"
        assert contents.count(old) == 1
        metadata.set_data(contents.replace(old, new))
        writer.add_metadata({
            "/Subject": "M04-E02 · Formula-associated MathML"
            + (" plus contextual Alt" if with_alt else "") + " · AI author: Codex (OpenAI)",
        })
        for i, (formula, filename, blob) in enumerate(zip(formulas(writer.root_object), MATHML_NAMES, blobs)):
            attachment = writer.add_attachment(filename, blob)
            attachment.subtype = NameObject(MIME)
            attachment.associated_file_relationship = NameObject("/Supplement")
            attachment.alternative_name = TextStringObject(filename)
            attachment.description = TextStringObject(
                f"MathML for equation {i + 1}; AI author: Codex (OpenAI)"
            )
            attachment.size = NumberObject(len(blob))
            ef = attachment.pdf_object["/EF"]
            ef[NameObject("/UF")] = ef.raw_get("/F")
            # The same indirect file specification is indexed in the catalog's
            # embedded-file name tree and explicitly associated with this Formula.
            assert attachment.pdf_object.indirect_reference
            formula[NameObject("/AF")] = ArrayObject([attachment.pdf_object.indirect_reference])
            if with_alt:
                formula[NameObject("/Alt")] = TextStringObject(spoken[i])
        writer.write(HERE / name)
    check_objects()
    check_poppler()


def check_objects():
    from pypdf import PdfReader

    spoken, blobs = source_material()
    original = PdfReader(SOURCE)
    for with_alt, name in enumerate(FILES):
        reader = PdfReader(HERE / name, strict=True)
        root = reader.trailer["/Root"]
        assert reader.pdf_header == "%PDF-2.0"
        assert root["/Version"] == "/2.0"
        assert b"<pdf:PDFVersion>2.0</pdf:PDFVersion>" in root["/Metadata"].get_data()
        assert root["/MarkInfo"]["/Marked"]
        assert reader.pages[0]["/Contents"].get_data() == original.pages[0]["/Contents"].get_data()
        tree = root["/Names"]["/EmbeddedFiles"]["/Names"]
        assert [str(name) for name in tree[::2]] == list(MATHML_NAMES)
        assert len(tree) == 4
        source_formula = formulas(original.trailer["/Root"])
        for i, formula in enumerate(formulas(root)):
            assert formula["/K"] == source_formula[i]["/K"]
            assert len(formula["/AF"]) == 1
            ref = formula["/AF"][0]
            assert ref == tree[2 * i + 1]
            spec = ref.get_object()
            assert spec["/Type"] == "/Filespec"
            assert spec["/AFRelationship"] == "/Supplement"
            assert spec["/F"] == spec["/UF"] == MATHML_NAMES[i]
            assert spec["/EF"].raw_get("/F") == spec["/EF"].raw_get("/UF")
            stream = spec["/EF"]["/F"]
            assert stream["/Type"] == "/EmbeddedFile" and stream["/Subtype"] == MIME
            assert stream["/Params"]["/Size"] == len(blobs[i])
            recovered = stream.get_data()
            assert recovered == blobs[i]
            validate_mathml(recovered, i)
            assert formula.get("/Alt") == (spoken[i] if with_alt else None)
    print("Verified PDF 2.0 header, catalog version, XMP, unchanged page stream, both Formula tags,")
    print("their AF file references, Supplement relationships, MIME types, file bytes and optional Alt.")


def pdftotext(path):
    return subprocess.check_output(["pdftotext", "-raw", str(path), "-"], text=True)


def render(path, prefix):
    subprocess.run(["pdftoppm", "-f", "1", "-l", "1", "-r", "100", "-singlefile",
                    "-png", str(path), str(prefix)], check=True)
    return digest(prefix.with_suffix(".png"))


def check_poppler():
    spoken, blobs = source_material()
    original_text = pdftotext(SOURCE)
    with tempfile.TemporaryDirectory(prefix="m04-e02-check-") as temp:
        scratch = Path(temp)
        original_pixels = render(SOURCE, scratch / "source")
        for with_alt, name in enumerate(FILES):
            path = HERE / name
            info = subprocess.check_output(["pdfinfo", str(path)], text=True)
            assert re.search(r"PDF version:\s+2\.0", info)
            assert re.search(r"Tagged:\s+yes", info)
            assert render(path, scratch / path.stem) == original_pixels
            assert pdftotext(path) == original_text
            structural = subprocess.check_output(["pdfinfo", "-struct-text", str(path)], text=True)
            assert structural.count("Formula") == 2
            for replacement in spoken:
                assert (replacement in structural) == bool(with_alt)
            listing = subprocess.check_output(["pdfdetach", "-list", str(path)], text=True)
            assert "2 embedded files" in listing
            for i, filename in enumerate(MATHML_NAMES):
                assert filename in listing
                extracted = scratch / filename
                subprocess.run(["pdfdetach", "-savefile", filename, "-o", str(extracted), str(path)], check=True)
                assert extracted.read_bytes() == blobs[i]
                validate_mathml(extracted.read_bytes(), i)
            print(f"{name}: two byte-identical MathML attachments; original text and 100 dpi page raster retained.")
    print("Both tagged Formula entries remain present; contextual Alt appears only in the second variant.")


def check_mathcat():
    """Read the exact PDF-derived MathML locally, independent of viewer speech."""
    from pypdf import PdfReader
    sys.path.insert(0, str(ROOT))
    from core.mathcat import MathCAT

    reader = PdfReader(HERE / FILES[1])
    engine = MathCAT()
    for i, formula in enumerate(formulas(reader.trailer["/Root"])):
        blob = formula["/AF"][0]["/EF"]["/F"].get_data()
        validate_mathml(blob, i)
        print(f"Equation {i + 1} (MathCAT {engine.version}, ClearSpeak):",
              engine.speak(blob.decode("utf-8"), style="ClearSpeak"))
        print(f"Equation {i + 1} (MathCAT {engine.version}, SimpleSpeak):",
              engine.speak(blob.decode("utf-8"), style="SimpleSpeak"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Poppler-only check of stored evidence")
    parser.add_argument("--check-objects", action="store_true", help="pypdf object inspection")
    parser.add_argument("--mathcat", action="store_true", help="Read PDF-derived attachment via local MathCAT")
    args = parser.parse_args()
    if args.check:
        check_poppler()
    elif args.check_objects:
        check_objects()
    elif args.mathcat:
        check_mathcat()
    else:
        generate()


if __name__ == "__main__":
    main()
