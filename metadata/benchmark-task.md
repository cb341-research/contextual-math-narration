# Benchmark task log

🤖 AI author: Codex (OpenAI), 27 December 2026. Agent task name `/root/benchmark`. Model identifier unavailable in this agent's tools; inherits root model.

## Actual delegated task

> Own core/, benchmarks/, reproductions/ runnable local baseline experiments per /Users/cb341/Downloads/contextual-math-narration-codex-brief.md. Coordinate corpus schema immediately with corpus agent. Compare deterministic token/structural and genuinely context-sensitive deterministic behavior with actual runs on corpus in EN/DE, try Speech Rule Engine and installed local LLM only if readily feasible/timeboxed (no document cloud). Investigate installed say/voice options and extraction as feasible; make raw results machine-readable, measure time/word counts, evaluate with transparent rubric or targeted checks. Record actual versions commands results, per-method statuses and limitations. Save exact task prompt and externally reportable findings in metadata/benchmark-task.md, visible AI attribution. No git commits. Tell root output schema early for demo/report.

## Local environment and run log

- Apple MacBook Pro model MacBookPro18,1, M1 Pro, 10 cores (8 performance, 2 efficiency), 32 GB RAM. macOS 26.6.2, arm64. Python 3.9.6, Node 25.9.0, npm 11.12.1, Typst 0.15.0, Poppler 26.02.0, ffmpeg 8.1.1, Ollama 0.40.14. Hardware fields verified through `system_profiler SPHardwareDataType` (unique device identifiers excluded from this metadata).
- `npm view speech-rule-engine version` failed DNS in sandbox. Escalated public package metadata query/installation confirmed latest tag was 5.0.0-rc.5 and stable 4.x latest was 4.1.6. Chose 4.1.6 with MathJax-full 3.2.2. Installed with `npm --cache /tmp/context-math-npm-cache install --ignore-scripts --no-audit --no-fund --fetch-retries=0 --fetch-timeout=30000` and recovered lockfile offline after concurrent workspace update.
- `node run.mjs ../../corpus/cases.json` converted LaTeX using MathJax and narrated via SRE defaults in EN and DE. `node_modules/.bin/sre --locale de --opt` listed relevant speech domains and bar preferences.
- `python3 benchmarks/run.py` generated the common comparison. Initial 264 rows, 224 emitted. Regenerated with same case IDs and latest localized text fields after workspace update; 264 rows, 224 emitted. Raw timings differ by run.
- `say -v '?'` lists Daniel (en_GB), Anna (de_DE), several other de_DE voices and no de_CH entries. Sandbox `say -v Daniel -r 175 -o /tmp/contextual-math-voice-en.aiff ...` and equivalent Anna command produced empty 4,096-byte containers with 0 duration. Escalated synthetic tests generated valid local AIFF (Daniel 2.737551 s, Anna 2.713787 s). Root owns recorded corpus audio and provider disclosure.
- `python3 reproductions/pdf-extraction/run.py` built original Typst PDF and logged three `pdftotext` modes. Direct sum and quantifiers preserved, inner fraction flattened. No OCR. Inspected first pages of local proof PDF read-only and retained no full extraction.
- Ollama loopback blocked in sandbox. Escalated local-only service probe succeeded using installed Qwen3:4b Q4_K_M, model digest `359d7dd4bcdab3d86b87d73ac27966f4dbb9f5efdfcc75d34a8764a09474fae7`. `think:false` probe emitted commentary and reached 160-token limit (time 10.08 s, first text 2.93 s). Initial 12-attempt pilot with `/no_think`, cap 120, temperature 0, seed 42, none/prior, c01/c04/c06, EN/DE reached length cap in every run. The model's installed chat template unconditionally opens `<think>` on the last user message. Raw prompt experiment was interrupted during workspace disappearance. First pilot files were lost during concurrent escalated Git operation, so only observations preserved here; repeat experiment outputs stored separately rather than reconstructed.
- Unexpected workspace rollback after root's escalation deleted benchmark scripts and results. Recreated scripts from actual task history and reran deterministic and PDF experiments. Temporary recovery copy `/tmp/narration-bench-backup` maintained prior to publication into workspace.

## Externally reportable conclusion

Formula-level rule engines can preserve nested structure, yet assign the wrong mathematical sense without context. A small explicit resolver correctly changes the bar interpretation as preceding prose becomes available in the authored corpus. It can also preserve direct-sum terminology. Both languages require independent tests: c17 German ClearSpeak omits terms even though English preserves them. Current small-model trial tested integration/prompt configuration and exposed output-truncation failure; this cannot establish inability of a properly configured local model. No human intelligibility, general claim-preservation accuracy, PDF OCR, or end-to-end playback latency was measured by this agent.

## Recovered model rerun

`python3 /tmp/narration-bench-backup/reproductions/ollama-qwen3/run.py --start-server --corpus /tmp/narration-bench-backup/cases.json --cases c04 c06 --scopes none prior --output /tmp/narration-bench-backup/benchmarks/ollama-results.json` completed all 8 attempts with actual responses (2 cases × 2 languages × 2 preceding-context scopes), all with output budget exhaustion. Median wall time 3691.4509165 ms, median first response text 194.788354 ms. The rerun's exact public response text and prompt/configuration are retained. The process was stopped by the runner. Combined benchmark includes these unsuccessful model rows explicitly.

## Raw recovery follow-up

Exact delegated task:

> One final timeboxed local-model recovery attempt, if feasible within 2 minutes: use raw ChatML prompt with Qwen3 prefilled closed empty think block to bypass broken template (or validated native raw completion). Run small identical c04/c06 EN/DE none/prior pilot, preserve separate actual raw outputs/params and limit, record success/failure honestly. Keep existing failed artifacts unchanged; only merge valid new rows after checking statuses and corpus SHA, distinguish method id. If blocked or too expensive, stop with exact reason. Back up before syncing. No commits.

Eight requests completed. Five hit the length limit and three had invalid format. No clean outputs were accepted or merged. Corpus SHA-256 matches original common benchmark and original model pilot. Exact prompts, timing, response text, options and reproduction command are in the separate raw-pilot artifacts.


## Explicit letter-case and sign-name baseline refinement

At Dani Bengl's request, the existing deterministic literal reader now distinguishes isolated uppercase and lowercase ASCII letter tokens and speaks explicit names for equality, plus, minus, and comparison signs. In case c04–c07 the resulting English reading is `vertical bar capital A vertical bar equal sign 3`, and German is `senkrechter Strich grosses A senkrechter Strich Gleichheitszeichen 3`. The 272-row common benchmark was regenerated using `make benchmark`, then the demo and both PDFs were rebuilt using `make all`. Existing model responses and corpus bytes were preserved, and `make check` asserts the eight exact recorded literal-bar outputs.
