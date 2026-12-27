# Reproduction studies

Each subdirectory records a specific system or research method, its relevance to contextual narration, source details, execution status and proposed comparison. Some experiments have local runnable code and measured outputs. Others document a reviewed paper and a planned independent replication.

## Executed experiments

| Experiment | Scope | Result |
| --- | --- | --- |
| [Speech Rule Engine + MathJax](speech-rule-engine/README.md) | Standalone LaTeX to MathML to spoken transcript, English and German. | 48 completed and 40 unsupported attempts. Context-independent interpretation errors found. |
| [MathML author intent](mathml-intent/README.md) | Pinned MathCAT 0.7.2 versus SRE 4.1.6, same glyphs with author intent metadata. | 20 MathCAT and 14 SRE outputs. Explicit annotation and preference behavior measured. |
| [PDF extraction](pdf-extraction/README.md) | Original one-page PDF, three Poppler extraction modes. | Quantifier and direct-sum glyphs survived, nested fraction structure was flattened. |
| [Qwen3 via Ollama](ollama-qwen3/README.md) | Two ambiguous-bar cases in two languages and context conditions. | Eight initial attempts plus eight separate recovery attempts; no clean playback-ready transcripts. |
| [TTS for Math](tts-for-math/README.md) | Pinned upstream lexical component, 11 expression probes per language. | Five English outputs, six English deferrals and 11 German deferrals to a later processing stage. |

The local [common benchmark](../benchmarks/README.md) also runs the project's own literal and contextual rule providers. Its case set and evaluation differ from the original studies. The [experiment notes](../reports/experiments.pdf) consolidate these local results.

## Reviewed literature and planned reproductions

| Work | Question |
| --- | --- |
| [Read-Aloud Math](read-aloud-math/README.md) | How do simpler and extended transcriptions change with surrounding text? |
| [Roychowdhury et al.](roychowdhury-listening/README.md) | Which transcript and speech choices improve listener comprehension? |
| [MathReader](mathreader/README.md) | How do OCR and model-based formula translation each affect spoken output? |
| [MathAlign](mathalign/README.md) | Can earlier identifier descriptions reliably resolve notation? |
| [CARMEN](carmen/README.md) | How much context-sensitive behavior is achievable with deterministic rules? |
| [Formula-Speech](formula-speech/README.md) | How does end-to-end speech generation compare with inspectable explicit transcripts? |
| [ClearSpeak evaluation](clearspeak-evaluation/README.md) | How can style preferences and listening comprehension be measured? |
| [Formal proof informalization](proof-informalization/README.md) | Can proof states and dependencies support faithful spoken proof narratives? |

The [literature map](../literature/README.md) identifies consulted versions and page-specific sources. The planned directories record the prerequisites that still need verification before running those systems; no local results are claimed for them.

[Back to project overview](../README.md)

🤖 AI author: Codex (OpenAI). Upstream authorship and licenses are credited in the individual studies.
