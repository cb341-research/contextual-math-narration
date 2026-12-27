# Raw ChatML recovery pilot

🤖 AI author: Codex (OpenAI), 27 December 2026.

**Status:** executed recovery attempt, no playback-ready transcript accepted. Existing failed trial remains unchanged in `benchmarks/ollama-results.json`.

The same local Qwen3:4b model, corpus, cases c04 and c06, languages EN/DE, scopes none/prior and generation settings (`temperature=0`, `seed=42`, 120-token output budget, 2048-token context) were used. The recovery sends `raw=true` to the generate endpoint, explicitly closes an empty `<think>...</think>` block after the ChatML assistant opening and prefills `Transcript: `, with `<|im_end|>` and `<|im_start|>` as stop strings. It omits `think:false` because raw mode handles the template directly. Complete rendered public prompts, raw response strings, request settings, runtime version, timestamps/durations and digest are in `benchmarks/ollama-raw-results.json`.

Reproduce from project root with the installed model:

```sh
python3 reproductions/ollama-qwen3/run_raw.py --start-server --cases c04 c06 --scopes none prior --output benchmarks/ollama-raw-results.json
```

The executed command used temporary backup copies of the same script and corpus; its result SHA-256 for the corpus was `b1157b6cc456d27b029156a9652b4648b07f50938ce45d45c7393acdf7a02f01`, matching the existing corpus and model trial.

| Outcome | Count |
|---|---:|
| Requests completed | 8 |
| Stop reason `length` | 5 |
| Stop reason `stop` | 3 |
| Clean single-transcript responses | 0 |

Median request time was 3869.38 ms, and median first returned response text was 207.02 ms. These figures are not playback latency. All four context-free requests exhausted the budget while choosing a cardinality interpretation and emitting extra commentary. Three prior-context requests terminated normally, but each included repeated content and a literal closing thinking marker `</think>` in the public response. The final post-marker text for c04 EN did express cardinality, while c04 DE left bars in notation and c06 EN explicitly mentioned absolute value. None was accepted unchanged as a single spoken transcript. The German prior-context absolute-value request ended at the token cap. No cleanup that could hide the response-format failure was applied.

The raw rows' `transport_status` records completion (`stop` with nonempty response). The revised runner and retained records also classify a literal thinking marker or explanation as `format_error` in `validation` and mark `status=error`. All eight rows thus have error status. No response text was altered by classification. Consequently no additional rows were merged into the common benchmark. This separate experiment shows modest context responsiveness amid output-format failures under the installed model, and remains inconclusive about small-model semantic verbalization after proper integration. No further trial was run within the timebox.
