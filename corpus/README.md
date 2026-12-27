# Bilingual pilot corpus

Read the material that drives the project: small mathematical expressions, related proof fragments and a technical code example. Each case pairs source notation and preceding discourse with candidate spoken readings.

[cases.json](cases.json) contains 22 case records, 12 independent examples or adaptations of established mathematical concepts and 10 versions of a related set-theoretic argument. Each has four English and four Swiss High German candidate transcripts (176 total). They are starting points for human review. They have not been independently validated or rated by listeners.

## Explore the cases

Start with the [interactive demo](../demos/index.html). Cases c04–c07 share the same written formula, while the interpretation changes with the context. Cases c13–c22 use related proof presentations to examine how different notations affect narration.

The [raw dataset](cases.json) is machine-readable. Use the case IDs to locate corresponding outputs in the [benchmark results](../benchmarks/results.json).

## Case index

| IDs | Focus |
|---|---|
| c01–c03 | Projection, ordinary sum, rank–nullity |
| c04–c07 | Identical input `\|A\|=3`; cardinality from prior context, determinant and absolute value from neighboring text, and unresolved ambiguity |
| c08–c09 | Universal/existential quantifier order and negative scope |
| c10 | Nested expression, denominator scope, function domain |
| c11 | Ordered JavaScript deduplication |
| c12 | One-way implication for integer multiples |
| c13–c22 | Proof sketch, compact prose, Venn, hybrid, equivalence chain, sequent, Gentzen, Fitch, tactics and Lean |

## Data format and use

See the machine-readable [JSON Schema](cases.schema.json). Each record contains a stable ID, bilingual title, source provenance, input object and context object. The input has a format (`latex`, `text`, or `code`), source string as `text`, and optionally a German-language translation as `text_de`. In German runs use that translation when present; formulas and programming code remain common across languages.

The context object has earlier discourse in `prior` and immediately preceding prose in `neighboring`, each with `en` and `de`. For context experiments supply:

- No context — only the input.
- Neighboring context — the language-specific neighboring text followed by the input.
- Prior and neighboring context — the language-specific prior text, then neighboring text, then input.

🤖 The context prefixes deliberately exclude conclusions from later in the document. Treat `definitions`, `hypotheses`, `claims`, `references`, `acceptable_alternatives` and `failure_modes` as evaluator-facing information. Feeding those fields to a system during no-context experiments leaks the target meaning, particularly for c04–c07. Document-level context is a future extension.

Reference levels:

- **Literal** speaks visible tokens in their order. It may sound awkward and intentionally leaves symbol ambiguity unresolved.
- **Structural** preserves syntactic grouping, binding or proof-state organization (for example "a fraction with numerator one …").
- **Semantic** expresses equivalent mathematical or programming content in conventional language, retaining essential scope and logical relations.
- **Contextual** uses licensed surrounding discourse to resolve meanings and relate the expression to its role in the argument.

Semantic and contextual references are authored with knowledge of the full supplied case. Where prior information is missing, a system may legitimately retain notation or flag ambiguity. Compare claim units against the available prefix and track unjustified assumptions, not only matches with the full-context reference. In c07, unresolved notation is the intended faithful response. In c01, the word "projection" requires prior context. Exact syntax remains useful for code and proof mechanics.

`claims` and `hypotheses` are bilingual proposition lists for reviewer checks, not a gold string or automated accuracy metric. Alternative wordings can be correct even when absent from `acceptable_alternatives`. In the proof group, certain compact reference variants suppress repeated routine transitions; reviewers should assess whether the context supports the remaining inferential information.

## Provenance and limitations

Dani Bengl’s local [math-writeups repository](https://github.com/cb341/math-writeups) (located at `/Users/cb341/p/math-writeups`) was read at commit `aa5ff50a489d9345ddc236f1093e8a6a0689c437`. Its local PDF is 16 pages, with printed numbering matching PDF page indices (one-based). The December 2026 document *Exploring notations for proofs* presents ten related representations on pp. 4–13. Its original authorship is preserved in the case metadata. Pages were verified with `pdfinfo` and `pdftotext -layout`. Source Typst metadata and the Lean file were inspected directly. Each derived case names its original section and page, rather than claiming the benchmark adapted passage is word-for-word source data.

c13–c22 are hand-selected, normalized derivations or paraphrases of the forward inclusion. The equivalence chain retains bidirectionality, and consequently has one additional logical obligation for the reviewer. Venn and hybrid inputs contain manually authored descriptions of regions, and the Gentzen input is a hand-linearization. They test verbalization of already supplied structure. They do not measure visual extraction or diagram understanding. The Lean excerpt is a proof fragment from source lines 21–30, not a standalone runnable program.

c02 and c03 use independently authored examples from standard results in the ETH notes identified in the [literature review](../literature/README.md), with page locators in the case metadata. c01 and c11 include expressions supplied in the user brief; their expansions are original. No Velleman excerpt is reproduced.

🤖 The cases do not constitute a representative benchmark or a human reference standard. The proof variants are correlated rather than independent samples, and source length and modality differ. Report per-case comparisons and avoid treating all 22 cases as independent observations. German source translations are AI-authored; they have not been independently assessed for native-language discourse quality.

[Back to project overview](../README.md)

🤖 AI author: Codex (OpenAI), 27 December 2026. Benchmark contexts, candidate references and evaluation notes are AI-authored. The source proof is by Dani Bengl, with assistance from Codex GPT-6.1 Sol as disclosed in the original document.
