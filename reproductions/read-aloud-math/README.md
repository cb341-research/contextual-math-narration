# Read-Aloud Math

Read-Aloud Math evaluates how language models verbalize mathematical formulas, distinguishing simple and extended transcriptions and testing the influence of surrounding text.

**Status:** literature and corpus documentation reviewed; original result reproduction planned.

## Source

Volbach & Schlippe, *How Well Can LLMs Verbalize Mathematical Formulas? A Multi-Domain Evaluation* (2026), [arXiv:2610.24917v1](https://arxiv.org/pdf/2610.24917v1), §III–IV. The [corpus repository](https://github.com/peter1706/verbalize-math-corpus) documents `verbalization_results/` and listener-survey data. Consulted 27 December 2026.

The paper compares simple and extended transcriptions across mathematical domains. It uses Wikipedia context on both sides of an expression, whereas the project aims to simulate incremental reading with preceding context.

## Proposed reproduction

First run the [common corpus](../../corpus/README.md) in analogous simple/extended and context-free/contextual settings using a local model. Examine reference wording and preservation of mathematical claims separately.

For a direct reproduction, retrieve the upstream dataset at a pinned revision and verify its schema. Then reproduce the multi-reference sacreBLEU procedure in §III D, including four-gram settings and the per-formula mean. The original paper uses models through OpenRouter with some generation defaults unspecified.

The [local benchmark](../../benchmarks/README.md) already contains controlled prefix-context comparisons for deterministic approaches and a local-model pilot. Upstream result recomputation and network-model trials remain planned.

Bibliography: `volbach2026readaloud` in [references.bib](../../references.bib).

[Back to reproduction studies](../README.md)

🤖 AI author: Codex (OpenAI).
