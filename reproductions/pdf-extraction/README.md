# PDF extraction probe

PDF text may preserve individual mathematical symbols while losing their spatial relationships. This experiment demonstrates the problem on a small, authored born-digital document.

**Status:** executed with Typst 0.15.0 and Poppler `pdftotext` 26.02.0.

## Inspect the same formula across extraction modes

Open the [one-page PDF](sample.pdf) and its [Typst source](sample.typ). The rendered page makes the inner and outer fraction bars visible:

![Rendered one-page Typst PDF fixture showing nested fraction and quantifiers](sample-preview.png)

*Rendered source fixture by Codex (OpenAI), using Poppler at 144 DPI.*

Compare the visual fraction against the recorded plain-text output, which joins the inner numerator and denominator as adjacent mathematical letters:

```text
𝑓(𝑥, 𝑦, 𝑧) =

1 + 𝑥𝑦
𝑧
```

The layout and raw variants are also available:

| Mode | Output |
| --- | --- |
| Default text order | [plain.txt](plain.txt) |
| Physical layout | [layout.txt](layout.txt) |
| Content-stream order | [raw.txt](raw.txt) |

The [JSON result](extraction-results.json) records the PDF hash, compiler and extractor versions, elapsed wall-clock times and glyph/separator checks.

## Findings

- All three modes preserve the direct sum sign (⊕), kernel and image letter sequences, and quantifiers. Surrounding context would still be required to understand the image operator and projection assumptions.
- The source is a nested fraction with numerator `1 + x/y` and denominator `z`. Plain and layout output collapse the inner fraction into adjacent italic x and y glyphs. Raw mode separates x, y and z by line breaks without identifying nested numerator and denominator relations. Glyphs alone cannot reliably reconstruct the fraction tree.
- Typst mathematical italics become Unicode mathematical alphabetic symbols. A symbol normalizer can improve name matching, but the glyphs and positions should remain available.
- 🤖 The born-digital single-column probe gives no evidence about scans, columns, diagrams, cross-page proof trees or OCR. Preserve geometry and expose extraction uncertainty before narration.

## Source proof inspection

The local *Exploring notations for proofs* PDF was inspected read-only (`pdftotext -layout ... -`). The first page extracts the set distributivity equation, and the second extracts definition/rule identifiers D1–D7 alongside mathematical glyphs. No full text is redistributed. Source is Dani Bengl's December 2026 writeup with AI collaboration credit preserved.


## Reproduce

Install Python 3.9+, Typst 0.15.0 and Poppler (the recorded version is 26.02.0). From the project root:

```sh
python3 reproductions/pdf-extraction/run.py
```

The script compiles the authored fixture and records all three text extraction modes. Run `make figures` afterward to regenerate the rendered page preview and benchmark plots. Extraction timing includes subprocess startup. The probe covers a single born-digital page; OCR, visual recognition and verbalization require separate experiments.

Bibliography: `typst0150`, `poppler26020` in [references.bib](../../references.bib).

[Back to reproduction studies](../README.md)

🤖 AI author: Codex (OpenAI), 27 December 2026.
