# Common-input benchmark

The common benchmark compares deterministic token reading, structural speech generation, contextual rules and a small local-language-model pilot on a shared bilingual corpus. It exposes the transcript and failure status of every attempt.

## Explore the results

Open the [interactive demo](../demos/index.html) to compare actual outputs against the [corpus's reference readings](../corpus/README.md). The English and German attempts are recorded separately.

| Method | Attempts | Completed | Unsupported | Errors |
| --- | ---: | ---: | ---: | ---: |
| Literal reading | 44 | 44 | 0 | 0 |
| Contextual rules (three scopes) | 132 | 132 | 0 | 0 |
| MathSpeak | 44 | 24 | 20 | 0 |
| ClearSpeak | 44 | 24 | 20 | 0 |
| Local Qwen3 4B | 8 | 0 | 0 | 8 |
| **Total** | **272** | **224** | **40** | **8** |

The structural harness supports standalone LaTeX, accounting for its unsupported text and programming-code inputs. A separate [raw ChatML recovery](../reproductions/ollama-qwen3/raw-pilot.md) attempted eight additional model responses. None met the transcript interface; those results are stored independently.

![Mean completed transcript word counts by method, scope and language](word-count.svg)

Word counts measure length, and generation timings are conditioned on the invocation being measured. A concise output can omit mathematical content, while a detailed one can help a listener reconstruct structure.

## Context and lexical probes

![Targeted lexical probe counts by preceding-context scope and language](context-probes.svg)

This figure uses the recorded counts for both languages. The probes target specific lexical cues and were designed on the development corpus. They are a limited measure of contextual responsiveness.

## Literal glyph reading

For all four identical vertical-bar cases, the literal baseline produces:

| Language | Actual transcript |
| --- | --- |
| English | vertical bar capital A vertical bar equal sign 3 |
| German | senkrechter Strich grosses A senkrechter Strich Gleichheitszeichen 3 |

It uses explicit names for the bars, isolated letter case and equality sign, without choosing a mathematical interpretation. In the [demo](../demos/index.html), select **Actual · literal** and compare c04–c07 against MathSpeak, ClearSpeak and the contextual approach. The corpus reference candidates are separate authored alternative readings.

## Selected findings

- The four identical vertical-bar inputs receive the same absolute-value interpretation from the default SRE baseline. Contextual rules select determinant or absolute value from neighboring prose, cardinality from an earlier definition, and explicitly mark ambiguity where context is insufficient.
- Contextual rules pass 10/13 targeted lexical probes per language with no context, 12/13 with neighboring context and 13/13 with prior plus neighboring context.
- SRE misinterprets the image of a linear operator as imaginary part in case c01. German ClearSpeak drops terms in the propositional equivalence chain c17.
- The [AI-marked claim review](claim-review.md) examines selected transcripts at the level of mathematical content and identifies areas for independent review.

## Reproduce

Install Python 3.9+, Node and npm. From the repository root:

```sh
make setup
make benchmark
make demo
make check
```

`make benchmark` includes the recorded Qwen3 trial if its result file exists. It does not invoke the model. To run only deterministic baselines directly, execute `python3 benchmarks/run.py`; the code also accepts an explicit `--no-sre` fallback. See the [local-model experiment](../reproductions/ollama-qwen3/README.md) for separate model generation commands.

## Output files

| File | Contents |
| --- | --- |
| [results.json](results.json) | Common attempt records with case ID, language, method, context scope, transcript, timing, status, word count and lexical probes, plus group medians. Corpus SHA-256 identifies exact input bytes. |
| [sre-results.json](sre-results.json) | Raw MathSpeak and ClearSpeak outputs, MathML and separate setup/extraction timings. |
| [ollama-results.json](ollama-results.json) | Eight initial local-model requests and responses, settings and timing. |
| [ollama-raw-results.json](ollama-raw-results.json) | Eight separate raw ChatML recovery requests with response-format failure classification. |
| [claim-review.md](claim-review.md) | Qualitative AI review of selected claim elements and a proposed listening assessment. |
| [word-count.svg](word-count.svg) | Generated mean word-count visualization. |
| [context-probes.svg](context-probes.svg) | Recorded targeted lexical probe counts by context scope and language. |
| [run.py](run.py) | Common benchmark runner, lexical probes and grouped summary. |

## Evaluation protocol

- `none` supplies no preceding text, `neighbor` immediately preceding prose, and `prior` earlier definitions plus neighboring prose. Later text is withheld.
- `literal` reads token and operator-sign names and distinguishes isolated uppercase and lowercase letters. `sre-mathspeak` and `sre-clearspeak` use default formula-level rules. `contextual` uses a small rule provider with a MathSpeak or literal fallback.
- The `checks` field records narrow lexical probes for kernel, image, direct sum, bar interpretation, quantifier order and deduplication terms. These can pass despite wrong meaning or fail despite a faithful paraphrase.
- Status `ok` means a transcript was emitted at the interface. `unsupported` denotes an out-of-format input, and `error` includes output truncation or invalid transcript format.
- `elapsed_ms` measures invocation wall-clock time. SRE initialization and MathML conversion are recorded separately. Contextual fallback uses an existing MathSpeak result, while Ollama timing includes HTTP and text generation. These measurements cover different computational stages.
- Word counts use whitespace-separated tokens. The corpus was used during development, so probe outcomes are calibrated examples. Independent human claim checks, repeated timing trials and listening comprehension measurements remain pending.

Read the [research protocol](../docs/protocol.md) for the larger evaluation design.

[Back to project overview](../README.md)

🤖 AI author: Codex (OpenAI), 27 December 2026.
