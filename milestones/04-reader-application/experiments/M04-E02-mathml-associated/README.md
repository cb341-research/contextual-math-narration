# M04-E02 — Formula-associated MathML in PDF 2.0

🤖 AI author: Codex (OpenAI). Research direction: Dani Bengl, 30 December 2026.

## Research question

Can a mathematical PDF preserve its original typeset appearance, attach an inspectable and structurally navigable mathematical representation to each formula, and carry a separate contextual transcript for consumers that need continuous prose?

[M04-E01](../M04-E01-pdf-injection/README.md) demonstrated formula-level alternative descriptions and why adding invisible duplicate text can harm extraction. This experiment tests a native PDF 2.0 mechanism for attaching structured mathematics to the existing logical structure.

## Method

Use the unchanged [M02-E06 source PDF](../../../02-math-to-text/experiments/M02-E06-reader-aware-pipeline/source.pdf), a one-page tagged PDF containing two numbered equations. Use the exact transcriptions in the [M02-E11 baseline result](../../../02-math-to-text/experiments/M02-E11-whole-document-baseline/results.json). Verify that the source hash matches both experiment records. Two independently authored MathML fixtures reproduce the source expression and its verified equation number, including the fraction's nested numerator and denominator.

| Equation | Structured mathematical representation | Spoken alternative description |
|---|---|---|
| (1) | [equation-1.mml](equation-1.mml) | Equation one. Mu equals the sum of two, four and six, divided by three, which equals four. |
| (2) | [equation-2.mml](equation-2.mml) | Equation two. Delta equals six minus mu, which equals two. |

Generate two matched derivatives, retaining the existing source layout, logical Formula elements, marked-content identifiers, and attribution. The PDF writer updates the header, catalog and XMP version to 2.0. The optional descriptions attach to the existing Formula elements, alongside the structured MathML.

- [mathml-associated.pdf](mathml-associated.pdf) contains MathML associated with both formulas.
- [mathml-with-alt.pdf](mathml-with-alt.pdf) additionally contains the exact spoken alternatives from E11.

The derivative uses the associated-file mechanism described by the [PDF Association, *Best Practice Guide: Math in PDF* (2026), pp. 4–6 and 8–9](https://pdfa.org/download-area/publications/BPG-Math-in-PDF.pdf#page=5). Each Formula structure element carries one associated file specification, also indexed in the EmbeddedFiles name tree for ordinary attachment retrieval.

```text
/StructTreeRoot
  /K  Document
       /K  Formula
            /K  [original marked-content identifiers]
            /AF [file specification reference]
            /Alt (contextual transcript)       [optional]

file specification
  /AFRelationship /Supplement
  /F  (equation-1.mml)
  /UF (equation-1.mml)
  /EF << /F embedded-file-ref /UF embedded-file-ref >>

embedded file
  /Type /EmbeddedFile
  /Subtype /application#2Fmathml+xml
  stream … MathML … endstream
```

The MathML follows the guide's equation-number pattern using the `mtable` and `mtd` intent attributes `:system-of-equations` and `:equation-label`. The experiment checks XML well-formedness and the exact expected expression and fraction structure. It falls short of complete MathML schema validation and PDF/UA-2 conformance testing.

All steps use deterministic local tools. Codex authored the MathML fixtures for this known source. Automatic extraction and conversion remain outside this experiment. No API model call or cloud transfer occurred.

## Results

Both derivatives passed the following local probes on 30 December 2026.

| Probe | Observation |
|---|---|
| pypdf 7.4.1 | PDF header, catalog and XMP report 2.0. Both existing Formula elements have one correctly typed `/AF` reference. The reference matches the embedded-file index, and the recovered file bytes match the MathML fixtures. Both retain their source marked-content identifiers and the identical decoded page content stream. Optional `/Alt` matches E11 exactly. |
| Poppler 26.02.0 | `pdfinfo` reports tagged PDF 2.0. At 100 dpi, both page rasters have the identical PNG hash as the source. `pdftotext -raw` preserves the original symbolic text. `pdfinfo -struct-text` exposes the two Formula alternative descriptions in the hybrid PDF. `pdfdetach` recovers both exact XML files from each PDF. |
| PDF.js 5.6.205 (Node 25.9.0) | In each derivative, `page.getStructTree()` exposes both formulas with a `mathML` field that exactly matches the respective source XML; the hybrid derivative exposes both `mathML` and `alt`. `doc.getAttachments()` recovers both originals. Ordinary text extraction is the source's text; the marked-content sequence is retained despite changed page object numbers. |
| PDFKit and CoreGraphics (macOS 26.6.2) | Both derivatives preserve `PDFPage.string`. The low-level CoreGraphics PDF dictionary and stream API follows the Formula `/AF` association and reads both mathematically structured files and the optional `/Alt` values. |
| MathCAT 0.7.2 | The extracted MathML, recovered from each Formula's own `/AF` reference in the hybrid derivative, is read by the local engine using both ClearSpeak and SimpleSpeak. The spoken outputs retain the variable bindings, equation numbers, and both equalities. |

For example, the recovered equation (1) produces these actual MathCAT results.

| Style | Speech string |
|---|---|
| ClearSpeak | 1 line, with label 1; mu is equal to; the fraction with numerator; 2 plus 4 plus 6; and denominator 3; is equal to 4 |
| SimpleSpeak | 1 equation, with label 1; mu is equal to; fraction, 2 plus 4 plus 6, over 3, end fraction; is equal to 4 |

Both styles produce the equivalent second expression, beginning respectively “1 line, with label 2” and “1 equation, with label 2”, then “delta is equal to 6 minus mu, is equal to 2”.

These are engine outputs produced directly from the associated XML. The PDF.js and CoreGraphics tests use library APIs. The experiment has yet to observe actual screen-reader speech, keyboard exploration, the subexpression navigation interface or fallback precedence on a live viewer. The source structure was already available. Generalizing to scanned or untagged PDFs requires a separate validated extraction and reconstruction stage.

## Reader architecture

A reader application can use a native Formula-associated MathML document as the canonical structural representation. The local PDF.js API demonstrates that a reader can retrieve this representation, and the contextual alternative, from the same logical Formula node. A reader could offer a continuous document narration mode based on the alternative and an exploratory math mode using the structured representation, with the original typeset equation available for visual reference. An implementation must also handle documents missing these structures, ambiguous formula locators, and differences in reading order. E01 records the alternative annotation and shadow-text options.

Mittelbach et al. (2025) describe both associated MathML files and an in-tree alternative using MathML structure elements. The in-tree representation offers finer alignment between subexpressions and visual source content. This experiment attaches an entire MathML document to each Formula while retaining its original marked-content children. It establishes formula-level correspondence, without proving glyph-level or subexpression-level visual synchronization. [Mittelbach et al., *MathML and other XML Technologies for Accessible PDF from LaTeX*, DocEng 2025](https://doi.org/10.1145/3704268.3748669).

The PDF Association's March 2026 report describes Foxit and Firefox support for both mechanisms, Adobe Reader support for in-tree MathML at that date, and selected Windows assistive technology configurations. The guide describes optional alternate descriptions as a fallback for consumers unable to interpret MathML. Therefore a standard viewer may prefer the structured representation to the contextual transcript. A custom narration mode can make that choice explicit. The actual user-facing behavior of any particular reader, viewer and math add-in remains a separate empirical question. [PDF Association, *Accessible math in PDF – finally!* (2026)](https://pdfa.org/accessible-math-in-pdf-finally/).

## Reproduction

See the [MathML author-intent reproduction](../../../../reproductions/mathml-intent/README.md) for the pinned MathCAT build. From the repository root:

```sh
exp=milestones/04-reader-application/experiments/M04-E02-mathml-associated

# Generate both PDFs and verify structure, extraction and unchanged rendering.
uv run --with pypdf==7.4.1 python "$exp/run.py"

# Check the committed evidence with Python and Poppler only.
python3 "$exp/run.py" --check

# Inspect PDF objects and embedded math independently.
uv run --with pypdf==7.4.1 python "$exp/run.py" --check-objects

# Validate academic page typography and dimensions.
python3 docs/templates/check.py "$exp/mathml-associated.pdf" "$exp/mathml-with-alt.pdf"

# Optional local MathCAT, following the repository's MathCAT build instructions.
uv run --with pypdf==7.4.1 python "$exp/run.py" --mathcat

# Optional standalone PDF.js 5.6.205, passing its installed legacy module.
node "$exp/probe-pdfjs.mjs" /path/to/pdfjs-dist/legacy/build/pdf.mjs

# Optional on macOS with Swift and PDFKit.
swift "$exp/probe.swift"
```

The build uses the existing shared-template source PDF and does not create a second typesetting source. Both evidence pages passed the shared template checker and were inspected using a rendered derivative. There were no visible changes. The PDF header and metadata version changes do not establish formal PDF/UA conformance. A production version should be validated against the relevant PDF 2.0 and PDF/UA-2 rules and evaluated on the exact viewer and assistive technology configurations.
