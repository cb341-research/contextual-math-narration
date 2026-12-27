# Contextual mathematical narration

An exploratory local implementation for turning mathematics and technical documents into faithful, intelligible spoken discourse. The project tests how preceding definitions and discourse change mathematical narration in English and German.

**🤖 AI disclosure:** project brief and source proof by Dani Bengl. Codex (OpenAI) authored this implementation, reference candidates, notes, reports and demo. Model outputs and reference transcripts require independent human review.

## Setup

Requires Python 3, Node/npm, Make, Typst 0.15.0 and optionally macOS `say` and `ffprobe` for local audio. Speech Rule Engine dependencies are pinned.

```sh
make setup      # npm ci for the MathJax / SRE baseline
make benchmark  # run deterministic baselines; merge recorded model pilot and regenerate figure
make audio      # two local voice examples (macOS)
make            # rebuild static demo data and PDF
make check      # validate corpus and results
make run        # serve locally on 127.0.0.1:8765
```

Open [the static demo](demos/index.html) directly or visit `http://127.0.0.1:8765/demos/` with the local server. Browser playback uses local-service voices. Recorded samples use macOS say.

## Artifacts

- [Corpus](corpus/) — bilingual source, context, references, expected claims and failure modes.
- [Benchmark](benchmarks/) — raw runs, timings, word counts, targeted checks and figure.
- [Reproductions](reproductions/) — independent objectives, runnable experiments, version and limitation records.
- [Literature](literature/) and [BibTeX](references.bib) — source verification and provenance.
- [Report](reports/iteration-1.pdf), [experiment notes](reports/experiments.pdf) and [glossary](demos/glossary.html).
- [Protocol](docs/protocol.md) and [metadata](metadata/) — brief, tasks and environment.

## Status

The first iteration compares deterministic and local model approaches with Speech Rule Engine. Model trial commands and raw outputs are in [the Ollama reproduction](reproductions/ollama-qwen3/README.md). The [raw ChatML recovery](reproductions/ollama-qwen3/raw-pilot.md) is a separate eight-request experiment, with no accepted transcripts. The separate [PDF extraction probe](reproductions/pdf-extraction/README.md) uses Typst and Poppler. A separate reproduction inspects the existing TTS for Math lexical tier. Independent claim-preservation review and listening measurements are pending. Investigate integration with that plugin, focusing on preceding context and editable transcripts. Document processing remains local by default.
