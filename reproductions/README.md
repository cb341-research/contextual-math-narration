# Reproduction studies

These experiments investigate how mathematical documents become spoken discourse, from extracting notation through interpreting it and synthesizing audio. Each study links its consulted source, pinned versions or data, executable steps, recorded results and limitations.

The [follow-up report](../reports/reproduction-followup.pdf) summarizes the second experimental round. The [first iteration report](../reports/iteration-1.pdf) describes the shared bilingual benchmark.

## Published data and upstream components

| Study | Executed scope | Finding |
| --- | --- | --- |
| [Read-Aloud Math](read-aloud-math/README.md) | Reaggregation of the pinned 120-formula score export and an independently implemented BLEU recomputation. | All four reported means reproduced; 2,107 of 2,400 independent scores match within 1e-5. |
| [MathReader](mathreader/README.md) | Actual upstream fine-tuned T5 checkpoint and original splitting/postprocessing functions, local CPU. | 13 translations, all ambiguous-bar conditions read as absolute value. Three actual output transcripts synthesized with a local substitute voice. |
| [MathAlign](mathalign/README.md) | Actual historical evaluator with independently authored identifier-description fixtures and a regex baseline. | Strict-joint F1 0.182 with no context and 0.545 with prior context. Lenient matching accepts a meaning-changing description. |
| [Formula-Speech](formula-speech/README.md) | Actual upstream audio-token demultiplexing and WER functions, original controlled inputs. | 20 token-stream probes and 100 text comparisons. Symbol loss can have zero WER. |
| [MathML author intent](mathml-intent/README.md) | Pinned MathCAT 0.7.2 and SRE 4.1.6 on identical MathML glyphs with annotated intents. | 34 recorded outputs. MathCAT uses explicit intent; SRE ClearSpeak preferences resolve the supplied meaning. |
| [TTS for Math](tts-for-math/README.md) | Pinned upstream lexical component, 11 expression probes per language. | Five English outputs, six English deferrals and 11 German deferrals to a later processing stage. |
| [Speech Rule Engine + MathJax](speech-rule-engine/README.md) | Standalone LaTeX to MathML to MathSpeak/ClearSpeak, English and German. | 48 completed and 40 unsupported attempts; grouping and interpretation failures observed. |

## Conceptual reproductions and study preparation

| Study | Executed scope | Finding or next measurement |
| --- | --- | --- |
| [CARMEN](carmen/README.md) | Pinned LaTeX normalization with an independently authored context-aware pipeline; 60 case-language-scope attempts. | In each language, 7 of 15 without context and 12 of 15 with preceding context transcribed. Two normalization-loss cases deferred. |
| [Formal proof informalization](proof-informalization/README.md) | Actual Lean proof-state extraction on Dani Bengl's source proof, with hand-authored bilingual narration templates. | Verified 19 states, successful proof exit, and 12/12 local-scope checks. |
| [PDF extraction](pdf-extraction/README.md) | Original one-page PDF, three Poppler extraction modes. | Quantifier and direct-sum glyphs survive; nested fraction structure is flattened. |
| [ClearSpeak evaluation](clearspeak-evaluation/README.md) | Local controlled synthesis with fixed voice and alternating style; 12 verified clips. | All six matched ClearSpeak clips shorter than MathSpeak. [Listening instrument](clearspeak-evaluation/index.html) prepared; no participant measurements. |
| [Roychowdhury et al.](roychowdhury-listening/README.md) | Fixed transcript with alternate local voices; eight verified clips. | [Listening instrument](roychowdhury-listening/index.html) prepared; no participant measurements. |
| [Qwen3 via Ollama](ollama-qwen3/README.md) | Two ambiguous-bar cases in both languages and context conditions. | Eight initial attempts and eight recovery attempts; no clean playback-ready transcripts. |

## What remains to fully reproduce the papers

- Independent listening comprehension and preference studies require participants, an agreed study design and accessibility evaluation.
- End-to-end MathReader OCR and VITS synthesis remain unexecuted. Its actual formula-translation component has been run.
- The large Formula-Speech inference and training configurations and original ASR evaluation have not been run. The released token and metric components were executed.
- The original MathAlign dataset and legacy extraction pipeline were unavailable. Its historical evaluator was run on a separate fixture.
- The original CARMEN rule implementation was unavailable. Its described normalization architecture informed the executed conceptual implementation.
- The published proof informalization pipeline's LeanDojo/model/premise-library and summarization stages remain unexecuted. Actual Lean tactic states were obtained locally.
- Read-Aloud Math reaggregation uses the released model outputs. No new cloud model trials were performed.

Read each experiment's own README for exact commands, provenance and scope. The [literature map](../literature/README.md) provides source locators. The [common benchmark](../benchmarks/README.md) evaluates the project-wide fixed dataset independently of these reproduction-specific experiments.

[Back to project overview](../README.md)

🤖 AI author: Codex (OpenAI). Upstream authorship and licenses are credited in the individual studies.
