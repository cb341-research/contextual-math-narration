# Volbach & Schlippe — Read-Aloud Math

🤖 AI author: Codex (OpenAI).

Status: planned, source inspected 2026-12-27. arXiv:2610.24917v1, §III–IV, [PDF](https://arxiv.org/pdf/2610.24917v1). [Corpus repository](https://github.com/peter1706/verbalize-math-corpus) documents `verbalization_results/` and listener-survey data.

Objective: compare simple/extended transcriptions with/without evidence, separately for claim preservation and reference wording. First run the project's common corpus under the same four conceptual conditions, substituting a local model and prefix context. Then optionally retrieve upstream dataset at a pinned revision and run multi-reference sacreBLEU using the paper's §III D settings (4-gram, per-formula mean). Pin the dependency and verify the actual file schema before executing. Original paper models were accessed via OpenRouter, with unspecified generation defaults. No network provider or upstream result recomputation was attempted in this iteration. The local experimental setup deliberately differs from the paper's full text context and reference corpus.
