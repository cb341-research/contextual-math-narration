# E03 — Mathematical information retained by PDF extraction

| Field | Value |
| --- | --- |
| Status | Executed, feasibility probe |
| Stage | Extraction |
| Date | Retrospective record of the 2026-12-27 experiment |
| Implementation | [PDF extraction reproduction](../../reproductions/pdf-extraction/README.md) |
| Evidence | [Fixture](../../reproductions/pdf-extraction/sample.pdf), [recorded extraction results](../../reproductions/pdf-extraction/extraction-results.json) |
| Review | Direct comparison of source and output; independent review pending |

## 1. Research question

Does plain-text extraction preserve enough mathematical structure to support faithful subsequent narration?

The expected risk was that spatial grouping may be lost despite recognizable glyphs.

## 2. Experimental design

| Element | Specification |
| --- | --- |
| Unit | One extraction mode applied to one authored PDF |
| Independent variable | Poppler default, layout or raw extraction mode |
| Measured outcomes | Presence of direct-sum and quantifier glyphs, explicit fraction separators, extracted strings, elapsed time |
| Control | Identical born-digital single-page Typst fixture |
| Setup | Typst 0.15.0 and Poppler 26.02.0 |

The fixture contains direct sum, nested fraction and quantified expressions. The Typst source and rendered PDF supply the known mathematical structure.

## 3. Execution

From the repository root, the [script](../../reproductions/pdf-extraction/run.py) compiles the fixture and invokes Poppler in all three modes. Its JSON records the PDF hash and observed timings.

## 4. Observations

![Rendered source fixture](../../reproductions/pdf-extraction/sample-preview.png)

| Mode | Direct sum | Quantifiers | Explicit fraction separator | Elapsed (ms) |
| --- | --- | --- | --- | ---: |
| Plain | Present | Present | Absent | 37.82 |
| Layout | Present | Present | Absent | 26.96 |
| Raw | Present | Present | Absent | 29.95 |

Plain/layout output flatten the inner numerator and denominator into adjacent letters. Raw output places them on separate lines without identifying the fraction relationships. [See all extracted text files.](../../reproductions/pdf-extraction/README.md)

## 5. Interpretation and threats to validity

**Supported conclusion:** this particular born-digital PDF demonstrates loss of explicit nested-fraction structure through standard text extraction.

**Unresolved:** how representative this failure is across PDF producers, complex notation, scans, reading order and mathematical extraction methods.

One page and three modes are insufficient for a general extraction-quality or speed comparison. Elapsed times include subprocess startup. Geometry-aware extraction and OCR were not compared.

## 6. Research decision

**Suggested next experiment:** evaluate a small known-source set of PDF fixtures with fractions, indices, multi-column layout and diagrams, comparing text-only extraction with a structure-aware method. Score mathematical relations separately from glyph recovery.

**Research lead decision:** pending.

🤖 Retrospective record by Codex (OpenAI).
