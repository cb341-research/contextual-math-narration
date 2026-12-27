# PDF extraction probe

🤖 AI author: Codex (OpenAI), 27 December 2026.

**Status:** executed conceptual experiment on an original one-page Typst fixture, using Typst 0.15.0 and Poppler `pdftotext` 26.02.0. No OCR, image recognition or verbalizer runs are involved. This is a text extraction comparison.

Run from the project root with `python3 reproductions/pdf-extraction/run.py`. Inspect `sample.typ`, `sample.pdf`, `plain.txt`, `layout.txt`, `raw.txt` and `extraction-results.json`. Extraction times include subprocess startup. A single short run does not establish extraction throughput.

- All three modes preserve the direct sum sign (⊕), kernel and image letter sequences, and quantifiers. Surrounding context would still be required to understand the image operator and projection assumptions.
- The source is a nested fraction with numerator `1 + x/y` and denominator `z`. Plain and layout output collapse the inner fraction into adjacent italic x and y glyphs. Raw mode separates x, y and z by line breaks without identifying nested numerator and denominator relations. Glyphs alone cannot reliably reconstruct the fraction tree.
- Typst mathematical italics become Unicode mathematical alphabetic symbols. A symbol normalizer can improve name matching, but the glyphs and positions should remain available.
- 🤖 The born-digital single-column probe gives no evidence about scans, columns, diagrams, cross-page proof trees or OCR. Preserve geometry and expose extraction uncertainty before narration.

The local *Exploring notations for proofs* PDF was inspected read-only (`pdftotext -layout ... -`). The first page extracts the set distributivity equation, and the second extracts definition/rule identifiers D1–D7 alongside mathematical glyphs. No full text is redistributed. Source is Dani Bengl's December 2026 writeup with AI collaboration credit preserved.
