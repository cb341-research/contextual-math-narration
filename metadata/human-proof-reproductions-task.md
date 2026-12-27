# Listening and proof reproduction agent

AI author: Codex (OpenAI), 2026-12-27.

## Assigned prompt (verbatim)

> User noted pending reproductions. Own ClearSpeak evaluation, Roychowdhury listening, and formal proof informalization directories. Make meaningful runnable partial reproductions (e.g. instrument controlled synthetic local audio and listening-study materials without fabricating participants or human results; compare known proof-state transitions using actual source/Lean tooling or original transformations, demonstrate faithful step extraction with explicit scope). Investigate and pin original sources/components where available; timebox unavailable human participants or installation. Document actual outputs, limitations, commands, versions, source/author credits, visible AI attribution; write metadata/human-proof-reproductions-task.md exact task prompt and findings, backup /private/tmp. No cloud provider or document transfer. Do not commit; root will group commits. Report early.

Agent: /root/corpus. Exact underlying model identifier not separately exposed. No other model was used to generate discourse or assess participant results.

## Sources consulted directly

- [Frankel et al. ETS RR-16-23](https://files.eric.ed.gov/fulltext/ED570857.pdf), printed 8–11, 19 (PDF 10–13, 21, one-based): controlled speech styles, counterbalancing, prerecorded Microsoft Anna voice and nesting bug.
- [Roychowdhury et al. Interspeech 2025](https://www.isca-archive.org/interspeech_2025/roychowdhury25_interspeech.pdf), §§2.2, 3.1–3.3, Table 4: formula transcription and subjective clarity, fixed pronunciation stage, multiple TTS systems and human reference comparison.
- [Hattori et al. INLG 2025](https://aclanthology.org/2025.inlg-main.23.pdf), §§4.2–4.4 (printed 379–380, PDF 4–5): tactic evidence, premises, template-guided informalization and dependency structure.
- Local benchmark `benchmarks/sre-results.json` (SRE 4.1.6, MathJax 3.2.2), and `corpus/cases.json` with original bilingual transcript candidates. Exact input hashes in each stimulus manifest.
- Local source `/Users/cb341/p/math-writeups/exploring-notations-for-proofs/SetDistributivity.lean`, commit aa5ff50a489d9345ddc236f1093e8a6a0689c437. SHA-256 recorded by runner.

## Commands and runs

- `say -v '?'`, `lean +leanprover/lean4:v4.35.0 --version`, `ffmpeg -version`, `ffprobe -version`, `shasum -a 256 <source>`.
- Initial local sandbox attempts at synthesis with Daniel, Samantha and Eddy yielded return code zero but only 520-byte files with duration N/A. Retried one escalated local command writing only to temporary output directory: `python3 reproductions/clearspeak-evaluation/run.py --out /private/tmp/narration-listening-output/clearspeak-evaluation && python3 reproductions/roychowdhury-listening/run.py --out /private/tmp/narration-listening-output/roychowdhury-listening`. All 20 genuine clips generated. No cloud provider or document transfer.
- Synthesis requested 175 words/minute. Fixed voice Daniel/Anna for style study; voice contrast Daniel/Samantha and Anna/Eddy (German (Germany)) for fixed-transcript test. The host reported macOS 26.6.2.
- `ffmpeg -v error -y -i <raw-m4a> -c:a aac -b:a 96k <browser-file>`: standard AAC conversion because macOS say emitted PCM in M4A. Subsequent checks used `ffprobe -v error -show_entries stream=codec_name,format=duration` and `ffmpeg -hide_banner -nostats -i <file> -af volumedetect -f null -`. All decoded with nonzero durations. Per-clip timings, level, hashes and exact input strings in `stimuli.json`. Encoding and file generation timing are separate.
- `python3 reproductions/proof-informalization/run.py` instrumented a temporary copy with Lean `trace_state`, exit 0, 19/19 observed snapshots, 12/12 explicit local-name scope probes. Lean version 4.35.0, commit eb6cafb7290e8bd5f2937522d8d804f58f02bafc, arm64.
- Node syntax checks of generated trial JavaScript and shared UI passed. Python AST syntax checks passed. A Python bytecode cache write was sandbox-blocked under the host system cache, so AST parsing was used instead; scripts were already executed successfully.

## Externally reportable findings

🤖 ClearSpeak evaluation generated 12 actual recordings of three formulas in English and German. All paired ClearSpeak recordings had shorter durations than MathSpeak recordings at the same voice/rate configuration. The procedure provides no human preference or intelligibility measurements.

🤖 Roychowdhury-inspired material generated eight actual recordings from two cases in each language with exactly equal candidate transcript content per voice pair. This controls the text and exposes downstream speaker/accent/timing differences. The original five TTS implementations, human recordings, listeners and published experiment were not replicated.

🤖 The formal proof experiment extracted source-anchored Lean states for the entire proof, including both directions. It confirmed that hB and hC are isolated by sibling branch scopes and forward assumptions are unavailable in the reverse implication. Manually authored step templates are candidate narrations, not generated model outputs or independent human ratings.

No participant data were generated or collected. The self-administered offline instrument exports responses only if a human elects to save the file.

A Node stub-DOM smoke test exercised both German form selection, trial progression and completion without exporting responses. Manifest checks verified all 20 file hashes, bytes, positive duration, AAC codec metadata, balanced complementary form lengths and empty human participant/result fields. Proof output structurally verified after the run.
