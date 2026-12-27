# Research reports

Short, compiled Typst documents describe the first iteration of the project. They distinguish measured results, literature findings and open questions.

| Document | What to read it for | Source |
| --- | --- | --- |
| [Contextual mathematical narration — first iteration](iteration-1.pdf) | Two-page overview of the problem, common benchmark, key failures and proposed Zotero direction. | [Typst](iteration-1.typ) |
| [Experiment notes](experiments.pdf) | Two-page record of the structural, extraction, local model, plugin lexical and synthesis experiments. | [Typst](experiments.typ) |
| [Reproduction follow-up](reproduction-followup.pdf) | Three-page synthesis of published score reaggregation, executed upstream components, proof tracing, and listening-study preparation. | [Typst](reproduction-followup.typ) |
| [Milestone 1 review](milestone-1/README.md) | Evidence audit, adversarial context probes, known and unresolved questions, proposed software architecture and next milestone; report PDF, guided presentation PDF, TXT, JSON and narrated MP4. | [Typst report](milestone-1/review.typ) · [Typst presentation](milestone-1/walkthrough.typ) |

The first report includes a plot of [mean completed transcript word counts](../benchmarks/word-count.svg). The [context-probe plot](../benchmarks/context-probes.svg) additionally shows the recorded lexical checks by context scope. The figures and [summary data](summary.json) are generated from actual benchmark results. The full attempt records, status counts, timings and evaluation caveats are in [Benchmarks](../benchmarks/README.md).

## Build

From the repository root, with Python 3.9+, Make and Typst 0.15.0 installed:

```sh
make report
```

This regenerates the summary and plot, then compiles the three PDFs. The reports use local corpus, benchmark and speech artifacts. The compiler is documented in [references.bib](../references.bib) under citation key `typst0150`. See [Scripts](../scripts/README.md) for the build steps.

Run `make milestone` for the separate, revision-pinned milestone review. `make milestone-video` also regenerates the locally narrated walkthrough. See the [milestone bundle](milestone-1/README.md) for artifact formats and dependencies.

[Back to project overview](../README.md)

🤖 AI author: Codex (OpenAI). Project brief and original proof: Dani Bengl.
