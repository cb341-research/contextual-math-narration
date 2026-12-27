# Common-input baseline benchmark

🤖 AI author: Codex (OpenAI), 27 December 2026.

## Run

Install the pinned Node dependencies using `reproductions/speech-rule-engine/README.md`. Execute `python3 benchmarks/run.py` at project root. `--no-sre` is an explicit fallback. Use `--include-ollama` only after running the optional local model experiment; it merges stored rows without making model calls.

`results.json` stores each attempted output (language, method, scope, transcript, timing, status, word count, narrow probes, optional method decisions). `sre-results.json` retains MathML and raw SRE outputs. Summary has each method/language/scope group with counts, medians and lexical check totals. The SHA-256 identifies exact corpus bytes.

## Evaluation protocol

- `none` has no preceding context; `neighbor` is immediately preceding prose; `prior` combines earlier paragraphs and neighboring prose. No later text is passed to the verbalizer. Full-document context was not tested.
- `literal` reads token names. `sre-mathspeak` and `sre-clearspeak` use default formula-level speech rules. `contextual` applies a small independently executed rule provider with fallback to stored MathSpeak or literal output. The rules are tuned to these examples, so no out-of-sample performance claim is made.
- The `checks` field holds **lexical probes** for explicit kernel/image/direct-sum words, document-appropriate bar interpretation, quantifier order, and deduplication/insertion order terms. They can pass despite wrong meaning or fail despite correct paraphrase. A context-free model is expected to abstain for ambiguous bars and is penalized for failing to express the document-specific meaning. No claim-preservation accuracy or human intelligibility score is reported.
- `ok` means an output was emitted and accepted at the interface, never proof of correctness. `unsupported` means the baseline deliberately accepts another format. `error` includes truncations.
- `elapsed_ms` means invocation wall-clock. SRE setup and MathML conversion have separate times. Contextual fallback uses a precomputed MathSpeak string and measures selection only. Ollama includes HTTP, model load if necessary and text generation. These medians are **not end-to-end pipeline comparisons**. Whitespace-delimited words approximate length only.
- No listening panel, semantic proof checker, general resource profiling, repeated trials, or audio playback-latency evaluation has been conducted here. Audio generation is documented elsewhere in the project.

## Findings from the deterministic run

264 attempted rows, 224 emitted and 40 SRE attempts unsupported. On each language, contextual rule probes are 10/13 with no context, 12/13 with neighbor context and 13/13 with prior definitions. SRE default reads all four identical bars as absolute value, while contextual rules identify determinant and absolute value from neighboring prose, cardinality only from prior definitions, and preserve ambiguity when no reading is established. The contextual provider changes wording in the direct-sum case only when projection terminology appears. Formula-level SRE output can misinterpret image as imaginary, and German ClearSpeak loses variables in c17.

🤖 These are calibrated development cases and the checks are not a ground-truth semantic metric. The appropriate next experiment is independently authored held-out inputs with misleading/conflicting context, full claim-by-claim human review, incremental context limits, and varied PDF extraction quality.
