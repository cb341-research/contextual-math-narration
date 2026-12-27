# Qwen3 local model pilot

🤖 AI author: Codex (OpenAI), 27 December 2026.

**Status:** executed partial local-model trial with failed transcript outputs. Ollama 0.40.14, installed Qwen3:4b, GGUF, Q4_K_M, digest `359d7dd4bcdab3d86b87d73ac27966f4dbb9f5efdfcc75d34a8764a09474fae7`. The system was an Apple M1 Pro Mac with 32 GB memory. No new model was pulled. The test uses local loopback only, with an isolated temporary service on `127.0.0.1:11435` and disabled cloud. The server is stopped afterward.

Run from the root (requires Ollama and the same installed model):

```sh
python3 reproductions/ollama-qwen3/run.py --start-server --cases c04 c06 --scopes none prior --output benchmarks/ollama-results.json
python3 benchmarks/run.py --include-ollama
```

The prompt template and exact rendered prompts are in the output, together with runtime version, model digest, configuration and returned response text. The run provides no case references or expected claims to the model. `temperature=0`, `seed=42`, max 120 output tokens, 2048-token context, `think=false`, `/no_think` in prompt. A prior synthetic probe at 160 tokens and an initial c01/c04/c06 trial were executed, but their full artifacts were lost during a concurrent workspace update. This directory retains the actual rerun of eight c04/c06 cases with two languages and two scopes.

## Results and limitations

All eight requests ended with `done_reason=length` and no accepted transcript. Public response text included response-planning commentary and was marked as error; the script never records the separate internal `thinking` field. Median observed request time was 3.69 s; median first response text 195 ms. First response text is not the first valid spoken transcript or audio. No playback occurred. Model load and generation counts/timings are in `model_metrics` (Ollama reports nanoseconds).

The installed template blob (`sha256:2d54db2b9bb29ce7db54fea63a891f5859603813c555b1f88b5e0994652897f9`) contains an unconditional opening `<think>` following the final user message. The application-level `think=false` and `/no_think` failed to produce a short transcript with this installation. An attempted raw prompt recovery was interrupted by the workspace loss, and no output is reported for it.

🤖 This is evidence of a configuration/integration failure. It does not decide whether Qwen3 4B or a stronger model can preserve meaning with a working non-thinking chat template, structured response, or larger budget. A future comparison should first validate short response generation, then test held-out ambiguous inputs and score individual claims. The 8B model was present locally but not run.
