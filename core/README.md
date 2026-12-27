# Local verbalizer core

🤖 AI author: Codex (OpenAI), conceptual implementation, 2026-12-27.

`verbalizer.py` defines a token reader, a preceding-context scope function, and a deliberately narrow context-aware rule provider. It does not select rules using corpus case IDs, definitions/claims/reference fields, or later document content. It recognizes simple barred quantities, a kernel/image direct sum, rank-nullity identity, an ordinary subspace sum and one JavaScript idiom. It emits an explicit ambiguity statement for barred quantities without a unique keyword cue. Cases outside recognized patterns return a stored MathSpeak transcript or literal glyph reading, with the decision logged. German prose input is independently supplied by the corpus where present.

The cue matching is intentionally weak. It does not handle negation, scope shadowing, irrelevant mentions, arbitrary notation or proof interpretation. It was developed against the same corpus on which it is evaluated. The probe performance is a demonstration of contextual responsiveness and should not be generalized.

Run through `python3 benchmarks/run.py`. The file uses Python 3.9+ standard library only.
