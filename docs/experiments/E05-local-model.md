# E05 — Local Qwen3 chat-template pilot

| Field | Value |
| --- | --- |
| Status | Executed, interface failure |
| Stage | Verbalization / model integration |
| Date | Retrospective record of the 2026-12-27 experiment |
| Implementation | [Qwen3 local model pilot](../../reproductions/ollama-qwen3/README.md) |
| Evidence | [Recorded model requests](../../benchmarks/ollama-results.json) |
| Follow-up | [E06](E06-raw-recovery.md) |

## 1. Research question

Can the installed Qwen3 4B model emit a usable single transcript, and if it can, does earlier context help resolve identical ambiguous notation?

The first question is a prerequisite for assessing the second. An accepted response must be usable as a spoken transcript without extra planning text.

## 2. Experimental design

| Element | Specification |
| --- | --- |
| Unit | A single local model request |
| Input | Cases c04 and c06, English and German, none/prior context: 8 attempts |
| Independent variables | Case context scope and language |
| Dependent outcomes | Accepted transcript count, raw response, stop reason, request timing |
| Controls | Same installed model, prompt template, temperature 0, seed 42, 120 output tokens, 2048-token context |
| Scope | Single transcript generation, no audio playback or model training |

The model ran via local loopback. Exact versions, model digest, prompts and options are recorded in the linked JSON.

## 3. Execution

The [runner](../../reproductions/ollama-qwen3/run.py) sent the eight installed-model requests. It requested `think=false` with the `/no_think` instruction. Earlier exploratory trials without retained full artifacts are documented in provenance notes. This record uses the eight retained pilot rows.

## 4. Observations

| Outcome | Count |
| --- | ---: |
| Requests completed | 8 |
| Length-cap termination | 8 |
| Accepted transcripts | 0 |

Median request time was approximately 3.69 s. The public response text contained commentary and reached the output budget. First returned text is not evidence of a valid transcript or audible playback.

## 5. Scientific interpretation and limitation

**Supported conclusion:** the installed model and chat-template configuration did not meet the transcript interface within this budget and these conditions.

**Unresolved:** whether the model can produce truthful contextual readings given a working chat interface and appropriate generation constraints.

The apparent failure is consistent with the template opening a thinking block despite options discouraging it. It could also reflect the prompt, output budget or model behavior. Semantic accuracy cannot be established using rejected outputs.

## 6. Research decision

**Observed follow-up:** [E06](E06-raw-recovery.md) bypassed the installed chat template to isolate a possible configuration cause.

**Research lead decision after follow-up:** pending.

🤖 Retrospective record by Codex (OpenAI).
