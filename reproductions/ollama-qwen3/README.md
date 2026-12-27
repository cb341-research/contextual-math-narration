# Qwen3 local model pilot

This experiment tests whether a small installed language model can turn the same ambiguous mathematical notation into a faithful single spoken transcript as preceding definitions become available.

**Status:** executed two bounded local-model pilots. Both exposed response-format failures.

## Read the results

| Experiment | Attempts | Accepted transcripts | Results |
| --- | ---: | ---: | --- |
| Standard chat template | 8 | 0 | [Raw responses and settings](../../benchmarks/ollama-results.json) |
| [Raw ChatML recovery](raw-pilot.md) | 8 | 0 | [Raw responses and settings](../../benchmarks/ollama-raw-results.json) |

Both use cases c04/c06, English and German, and no context versus prior plus neighboring context. The original trial appears in the [common benchmark](../../benchmarks/README.md); recovery results are stored separately. No response was accepted as a clean single transcript because of truncation or extra commentary.

## Configuration and reproduction

Ollama 0.40.14, installed Qwen3:4b, GGUF, Q4_K_M, digest `359d7dd4bcdab3d86b87d73ac27966f4dbb9f5efdfcc75d34a8764a09474fae7`. The system was an Apple M1 Pro Mac with 32 GB memory. No new model was pulled. The test uses local loopback only, with an isolated temporary service on `127.0.0.1:11435` and disabled cloud. The server is stopped afterward.

Install Python 3.9+, Ollama and the same local model. From the repository root:

```sh
python3 reproductions/ollama-qwen3/run.py --start-server --cases c04 c06 --scopes none prior --output benchmarks/ollama-results.json
python3 benchmarks/run.py --include-ollama
```

The prompt template and exact rendered prompts are in the output, together with runtime version, model digest, configuration and returned response text. The run provides no case references or expected claims to the model. `temperature=0`, `seed=42`, max 120 output tokens, 2048-token context, `think=false`, `/no_think` in prompt. A prior synthetic probe at 160 tokens and an initial c01/c04/c06 trial were executed, but their full artifacts were lost during a concurrent workspace update. This directory retains the actual rerun of eight c04/c06 cases with two languages and two scopes.

## Results and limitations

All eight initial requests ended with `done_reason=length` and no accepted transcript. Public response text included response-planning commentary and was marked as error; the script never records the separate internal `thinking` field. Median observed request time was 3.69 s; median first response text 195 ms. First response text is not the first valid spoken transcript or audio. No playback occurred. Model load and generation counts/timings are in `model_metrics` (Ollama reports nanoseconds).

The installed template blob (`sha256:2d54db2b9bb29ce7db54fea63a891f5859603813c555b1f88b5e0994652897f9`) contains an unconditional opening `<think>` following the final user message. The application-level `think=false` and `/no_think` failed to produce a short transcript with this installation. An earlier recovery attempt was interrupted by workspace loss. The later independent [raw ChatML recovery](raw-pilot.md) completed eight requests, but all failed the clean-single-transcript check.

🤖 This is evidence of a configuration/integration failure. It does not decide whether Qwen3 4B or a stronger model can preserve meaning with a working non-thinking chat template, structured response, or larger budget. A future comparison should first validate short response generation, then test held-out ambiguous inputs and score individual claims. The 8B model was present locally but not run.

Bibliography: `ollama04014`, `qwen2025qwen3_4b` in [references.bib](../../references.bib).

[Back to reproduction studies](../README.md)

🤖 AI author: Codex (OpenAI), 27 December 2026.
