# Academic document templates

Use [academic-article.typ](academic-article.typ) for single-column research PDFs and [academic-article.css](academic-article.css) for their lightweight HTML counterparts. The PDF template uses A4, 40 mm side, 30 mm top and 35 mm bottom margins, New Computer Modern and its Math companion, a 14 pt title and display equations, 11 pt text and headings, and 9 pt captions, code and footer. The reading grid fixes the 32 mm label, 4 mm gap and 94 mm reading column, with unbreakable rows and boundary rules.

The HTML stylesheet uses the corresponding 130 mm screen measure, A4 print margins, three type sizes, a single-column layout and the same comparison grid. It uses locally available serif fonts, preferring New Computer Modern, and reflows for narrow screens. Use Typst for the canonical PDF with embedded exact fonts.

For an applied example, see [M02-E08](../../milestones/02-math-to-text/experiments/M02-E08-mathcat-structure/comparison.typ). Run `python3 docs/templates/check.py path/to/document.pdf` to verify A4 page dimensions, body bounds, embedded font families, black text and the allowed text sizes (use `--allow-diff` for explicitly requested red/green formula replacement reviews). Render and inspect every actual PDF page, and verify source formulas before distribution. Venue-specific templates take precedence.

AI author: Codex (OpenAI).
