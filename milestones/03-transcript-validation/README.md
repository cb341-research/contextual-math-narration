# M03 — Independent transcript validation

**Status: proposed research milestone.** The design will be refined using the M02 review.

## Research question

How faithfully can the selected mathematical document-to-text method transform unseen mathematical documents and different representations into linear natural language?

Build an independently authored, versioned evaluation set that includes scoped definitions, mathematical expressions, figures or graphs and equivalent proof representations. Preserve grouping of related cases. Compare literal, structural and contextual methods, and an explicitly identified oracle structure/meaning condition when it helps isolate the source of errors.

Use direct claim preservation and text-based reconstruction tasks. Record invented assertions, correct uncertainty and coverage. Evaluate languages separately and compare structured inputs with extracted document representations, reporting source-loss limitations. Review disagreements and quantify results on the actual evaluation population.

## Expected artifacts and exit criteria

- Held-out bilingual dataset and independent review rubric with evidence of appropriate source access and context boundaries.
- Actual text outputs, JSON evaluations, comparison figures and a Typst milestone review.
- A documented conclusion about the supported domains, required fallback behavior and uncertainty for the selected transcript interface.

The M03 review determines whether the transcript interface is sufficiently useful for an application spike or additional research is warranted.

[Milestone index](../README.md) · [M02 research](../02-math-to-text/README.md) · [M04 application](../04-reader-application/README.md)

🤖 AI author: Codex (OpenAI). Research direction: Dani Bengl.
