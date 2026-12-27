# E06 — Raw ChatML recovery

| Field | Value |
| --- | --- |
| Status | Executed, recovery unsuccessful |
| Stage | Verbalization / model integration |
| Date | Retrospective record of the 2026-12-27 experiment |
| Predecessor | [E05](E05-local-model.md) |
| Implementation | [Raw recovery pilot](../../reproductions/ollama-qwen3/raw-pilot.md) |
| Evidence | [Raw model responses](../../benchmarks/ollama-raw-results.json) |

## 1. Research question

Does explicitly bypassing the installed chat template enable the same small model to produce a clean single spoken transcript?

The motivating explanation was that the default chat configuration contributed to the eight E05 truncations.

## 2. Experimental design

| Element | Specification |
| --- | --- |
| Unit | One model request under the alternate interface |
| Input | Matched c04/c06, English/German, no/prior context conditions |
| Independent variable | Raw ChatML and explicitly closed empty thinking block |
| Dependent outcomes | Response completion, format validation, accepted transcript count and request timing |
| Controls | Model, corpus bytes, case IDs, languages, scopes, 120-token limit, temperature 0 and seed 42 |
| Differences | Raw generation, transcript prefill and stop strings; `think=false` omitted in raw mode |

This is a matched recovery attempt. Several interface settings changed together, so it does not isolate a single causal component.

## 3. Execution

The [raw runner](../../reproductions/ollama-qwen3/run_raw.py) produced eight additional requests. Exact rendered prompts, raw options, stop reasons, validation result and timings are preserved in the [separate JSON file](../../benchmarks/ollama-raw-results.json).

## 4. Observations

| Outcome | Count |
| --- | ---: |
| Requests completed | 8 |
| Length-cap termination | 5 |
| Normal transport stop with invalid format | 3 |
| Accepted single transcripts | 0 |

Median request time was 3869.38 ms. Some output fragments expressed the intended cardinality or absolute-value meanings, but the same responses included extra content or formatting markers. No rejected response was accepted into the successful common-benchmark outputs.

## 5. Scientific interpretation and limitation

**Supported conclusion:** the particular raw ChatML intervention improved transport completion in three cases but did not produce an accepted transcript.

**Unresolved:** whether alternative prompts, a different model template, a larger budget or another local model can satisfy the interface and preserve mathematical claims.

Raw ChatML altered several parameters and only one repeat per condition is recorded. Neither pilot establishes the model's general semantic ability.

## 6. Research decision

**Suggested next experiment:** before running a broader benchmark, require a model/provider to pass a bounded interface sanity check on a few trivial transcripts. Once it succeeds, evaluate independent contextual cases with the claim-preservation rubric. Avoid interpreting continued transport or format failures as mathematical inability.

**Research lead decision:** pending.

🤖 Retrospective record by Codex (OpenAI).
