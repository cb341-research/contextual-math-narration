# ClearSpeak evaluation

**Status: partial procedural reproduction.** Both speech styles were rendered and synthesized locally, with participant-facing materials ready. No human listening study has been run.

## Source and objective

Frankel, Brownstein, Soiffer and Hansen, *Development and Initial Evaluation of the ClearSpeak Style for Automated Speaking of Algebra* (2016), ETS RR-16-23, [report](https://files.eric.ed.gov/fulltext/ED570857.pdf), printed pp. 8–11 (PDF pp. 10–13) and p. 19 (PDF p. 21). Bibliography key `frankel2016clearspeak`. Consulted 27 December 2026.

The study varied MathPlayer's three styles across parallel algebra items for 16 learners with visual disabilities, gathering comprehension and preference responses. Their prerecorded clips used Microsoft's Anna voice on Windows 7. The original MathSpeak implementation included unintended nesting phrasing in three of seven expressions. We use modern SRE and macOS speech, preserving observed outputs without pronunciation editing.

Our narrower objective is to build a controlled listening comparison of mathematical speech styles with a fixed speech provider, voice and requested rate within each language. Original authorship and results belong to the cited study.

## Run and listen

- [Open local listening instrument](index.html)
- [Recorded stimuli, voice settings, durations and reviewer answer key](stimuli.json)
- [Common SRE transcripts](../../benchmarks/sre-results.json)

From repository root:

```sh
make setup
make benchmark
python3 reproductions/clearspeak-evaluation/run.py
```

Requires Python 3.9+, macOS 26.6.2 with Daniel (en-GB) and Anna (de-DE) installed, FFmpeg/ffprobe 8.1.1; the SRE outputs are generated with locked MathJax 3.2.2 and SRE 4.1.6. The runner takes the existing SRE JSON records unchanged, invokes `say -v <voice> -r 175 -o <output> <transcript>`, encodes AAC at 96 kbit/s with FFmpeg for browser-compatible playback, and verifies duration and complete decoding. The manifest records both generation and encoding times, file sizes, SHA-256 checksums, exact spoken text and failures.

The offline form presents the expressions by audio without displaying formula, transcript or style. Forms 1 and 2 alternate condition assignments and reverse the order, so each expression occurs once per listener. The user reconstructs the expression and answers a brief comprehension question, then rates perceived clarity on a 1–5 scale. Playback speed and repeat events are tracked. Responses remain in the local page until an optional JSON export. A listener who cannot decode an expression can write "unknown"/"unverstanden" and assign clarity 1.

## Actual outputs

Twelve AAC clips from c08, c10 and c12 (two styles × three inputs × two languages) were generated and verified. All clips decoded, with mean levels from −19.0 to −17.1 dB. No responses or ratings have been collected.

| Language | Voice | Style | Median clip duration (s) | Median synthesis time (ms) |
|---|---|---|---:|---:|
| en | Daniel | MathSpeak | 8.26 | 965 |
| en | Daniel | ClearSpeak | 5.02 | 883 |
| de | Anna | MathSpeak | 8.14 | 1254 |
| de | Anna | ClearSpeak | 5.77 | 1226 |

The samples include a nested denominator, universal-before-existential quantifiers, and divisibility implication. They are a broad mathematical pilot rather than equivalent secondary-school algebra items.

🤖 All six paired ClearSpeak clips were shorter than their MathSpeak counterparts at the same voice setting and requested rate. This is a measured duration difference. In c10, SRE's ClearSpeak output directly identifies the numerator and denominator, while MathSpeak provides nested-fraction markers. The English MathSpeak marker string contains joined tokens, which the downstream synthesizer might pronounce unexpectedly. A participant would hear the actual output.

## Limitations

The original MathPlayer and Windows voice versions, SimpleSpeak condition, clone sets and human population were not reproduced. The local version changes case selection, both language populations, delivery, voices and protocols. Style labels are concealed in the interface, but the UI's source and answer manifest are inspectable for reproducibility. This pilot instrument has not been evaluated with a screen reader or participants. The clarity scale is subjective; semantic reviewer correctness should be judged using the provided expression, expected answer and case claims. Questionnaire wording can itself cue the expected relation, so reconstructing the expression should be assessed independently.

Generation time is the wall-clock file synthesis call, including local startup overhead. It excludes AAC encoding and differs from first-audible playback latency.

[Back to reproduction studies](../README.md)

🤖 AI author and instrument design: Codex (OpenAI). Local audio synthesized by macOS say. Upstream styles: MathSpeak and ClearSpeak via SRE.
