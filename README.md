# Contextual mathematical narration

This research project explores **mathematical document-to-text**. It asks how symbolic and visually structured mathematical discourse can be transformed into faithful, linear natural language in English and Swiss High German. A practical Zotero reader is a downstream application.

Mathematical formulas can be understood as miniature presentations, communicating through structure, grouping and context. The target is an inspectable transcript that preserves the intended mathematical claims. Text-to-speech is an existing application component.

## Start with the milestones

| Milestone | Status | Focus |
| --- | --- | --- |
| [M01 · Narration feasibility](milestones/01-narration-feasibility/README.md) | Reviewed | Context experiments, speech engines, extraction and component reproductions. |
| [M02 · Mathematical document-to-text](milestones/02-math-to-text/README.md) | **Active** | Structural linearization, contextual grounding and equivalent presentations. |
| [M03 · Independent transcript validation](milestones/03-transcript-validation/README.md) | Proposed | Held-out bilingual evaluation and text-based reconstruction. |
| [M04 · Reader application](milestones/04-reader-application/README.md) | Proposed | Integrating the transcript interface with a local Zotero reading application. |

The [reader-aware formula pipeline](milestones/02-math-to-text/experiments/M02-E06-reader-aware-pipeline/pipeline.pdf) illustrates contextual packets, annotated source formulas and clean text-only narration. The [MathCAT structural comparison](milestones/02-math-to-text/experiments/M02-E08-mathcat-structure/index.html) uses the native MathCAT 0.7.2 engine on the quadratic formula and four source-paper equations, with separately authored reader-aware readings and hints. The [isolated equation pipeline (PDF)](milestones/02-math-to-text/experiments/M02-E09-isolated-block/pipeline.pdf) shows five stages and structured OpenAI model calls with measured latency. The [object classification and hybrid comparison (PDF)](milestones/02-math-to-text/experiments/M02-E10-object-classification/classification.pdf) compares structural and contextual categories across nineteen synthetic targets. The [whole-document baseline (PDF)](milestones/02-math-to-text/experiments/M02-E11-whole-document-baseline/baseline.pdf) records two single-model-call full-page transcriptions for direct comparison. The [milestone index](milestones/README.md) explains the research sequence and the evidence required to close each milestone. The M02 [protocol](milestones/02-math-to-text/protocol.md) and [experiment register](milestones/02-math-to-text/experiments/README.md) define the active research work. The [linear algebra context comparison](milestones/02-math-to-text/examples/examples.pdf) presents a sustained exposition with three preceding-context conditions and two complete narration scripts.

## Example of the research problem

Consider `|A| = 3`. Depending on the document, this might mean that a set has three elements, the determinant of a matrix equals three, or a real number has absolute value three. A reader needs the preceding discourse to select the intended meaning. If that information is unavailable, an explicit ambiguity is a faithful outcome.

```mermaid
flowchart LR
    F["Expression |A| = 3"]
    F -->|"Finite set context"| S["Cardinality of A is 3"]
    F -->|"Square matrix context"| M["Determinant of A is 3"]
    F -->|"Real number context"| R["Absolute value of A is 3"]
    F -->|"Insufficient context"| U["Meaning of the bars is ambiguous"]
```

*Conceptual illustration of cases c04–c07; AI author: Codex (OpenAI).*

The literal baseline deliberately reads the visible symbols, regardless of which interpretation applies:

> Vertical bar capital A vertical bar equal sign 3.

The structural baseline and contextual reading can then be compared against this explicit glyph-name reading.

## Explore the first milestone

Start with the [interactive demonstration](demos/index.html). Select cases c04–c07 to compare the same expression under different contexts. Switch between English and German, compare reference readings with generated transcripts, and optionally listen to the result. The demo includes recorded speech samples and works directly from the checked-in files.

For a concise account of the motivation, experiments and findings, read the [first iteration report](reports/iteration-1.pdf) (2 pages). The [experiment notes](reports/experiments.pdf) (2 pages) describe setup, results and limitations. The [reproduction follow-up](reports/reproduction-followup.pdf) (3 pages) documents the subsequent experiments on the previously planned papers.

The [Milestone 1 review](reports/milestone-1/README.md) audits the actual experiment coverage, tests five adversarial context examples, identifies the open questions and proposes a narrow software integration milestone. It includes a compiled Typst report, text and JSON evidence, a visual guided presentation, and a narrated MP4 with local reference audio.

## M01 findings

| Experiment | Result |
| --- | --- |
| Context-sensitive rules | Earlier definitions resolve cardinality, determinant and absolute-value cues in the authored examples. The targeted lexical probes improve from 10/13 to 13/13 in both languages when preceding definitions are available. |
| Structural speech | Speech Rule Engine can preserve nested grouping but sometimes assigns the wrong mathematical meaning. ClearSpeak reads the image of a linear operator as its imaginary part in one case. |
| Local language model | Qwen3 4B produced no clean single-transcript response in either the initial eight-request pilot or the separate eight-request recovery trial. The results identify an interface and configuration failure. |
| PDF extraction | Three Poppler text extraction modes retain direct-sum and quantifier glyphs but lose explicit nested-fraction boundaries in a one-page fixture. |
| Speech synthesis | Two local macOS voices generated verifiable English and German audio samples. Listener comprehension and first-audible latency remain unmeasured. |

The evaluation is exploratory. The 22 cases were available during rule development, and the 176 reference transcripts are AI-authored candidates awaiting independent validation.

## M01 follow-up reproductions

The [reproduction index](reproductions/README.md) now records executable work or prepared study materials for each previously planned method. Highlights include the actual MathReader T5 checkpoint, Read-Aloud Math's released score aggregation, MathAlign's historical evaluator, MathCAT's author-intent support, and a real Lean proof-state trace. Two local listening instruments contain 20 verified audio clips; human measurements remain pending.

## Repository guide

| Section | Contents |
| --- | --- |
| [Milestones](milestones/README.md) | Active research question, status, protocols, experiments and later application. |
| [Demos](demos/README.md) | Browse cases, compare readings and play audio. |
| [Reports](reports/README.md) | Compiled Typst reports and generated figures. |
| [Corpus](corpus/README.md) | Bilingual cases, definitions, hypotheses, claims, provenance and data schema. |
| [Benchmarks](benchmarks/README.md) | 272 common benchmark attempts, result formats, timings and claim review. |
| [Reproductions](reproductions/README.md) | Executed experiments, source versions, results and planned literature replications. |
| [Literature](literature/README.md) | Reading guide, verified sources, Zotero tooling and bibliography. |
| [Core](core/README.md) | Deterministic verbalizers and their input contract. |
| [Research design](docs/README.md) | Current and historical experimental protocols and evaluation. |
| [Scripts](scripts/README.md) | Build, validate and regenerate project artifacts. |
| [Provenance](metadata/README.md) | Original brief, environment, agent assignments and reproducibility records. |

## Reproduce the experiments

To browse the checked-in HTML and PDF files, a web browser and PDF reader are sufficient. To regenerate the results, install Python 3.9+, Node.js with npm, Make and [Typst](https://typst.app/) 0.15.0. The experiment uses MathJax 3.2.2 and Speech Rule Engine 4.1.6, installed from a lockfile.

From the repository root:

```sh
make setup       # Install pinned Node dependencies
python3 -m pip install -r requirements-check.txt  # Install schema validation dependencies in the active Python environment
make benchmark   # Run deterministic baselines and include recorded model attempts
make             # Regenerate the HTML demo data and all three PDF reports
make check       # Validate data, bibliography keys and JavaScript syntax
```

For optional local playback and further experiments:

| Command | Purpose |
| --- | --- |
| `make run` | Serve the demo at [localhost:8765/demos/](http://127.0.0.1:8765/demos/). |
| `make figures` | Regenerate benchmark figures and PDF fixture preview (Poppler required for the latter). |
| `make audio` | Regenerate two local macOS speech samples. Requires `say`; `ffprobe` verifies duration when available. |
| `python3 reproductions/pdf-extraction/run.py` | Reproduce the text extraction probe with Typst and Poppler. |
| [Qwen3 instructions](reproductions/ollama-qwen3/README.md) | Rerun the optional local-model pilot with an installed Ollama model. |

`make benchmark` reuses recorded Ollama responses if their result file is present. Running the language model itself is a separate optional experiment. No cloud document processing is required.

## Current research direction

M01 demonstrates context responsiveness and specific limitations on development examples. In the milestone review, 88 of 132 contextual attempts used a fallback, and four of five targeted adversarial probes made unsupported interpretations. M02 studies mathematical document-to-text transformation itself through deliberately separated representation, grounding and transcript-generation comparisons. Independent validation follows in M03. The existing MIT-licensed [TTS for Math](reproductions/tts-for-math/README.md) plugin remains a candidate for the M04 reader application.

The [research reframing record](metadata/research-reframing.md) documents the rationale and transition from the original brief. The previous reports preserve their historical recommendations and measured results.

The Zotero Literature subcollection has 31 verified bibliographic records, 31 AI research notes, 14 locally stored PDFs and 40 actual PDF highlights. The [task-oriented M02 literature review](literature/pedagogy.md) adds 16 local references and the [visual annotation review](literature/visual-annotation.md) adds 17. The [algebraic structure-sense case study](https://doi.org/10.1007/s10649-025-10394-0) adds one reference for M02-E08. All 34 new references have local reading notes pending Zotero import. The [M02 interim question chain](milestones/02-math-to-text/interim-results.md) records the current decisions and next tests. See the [verified Zotero hierarchy and provenance](literature/zotero-status.md), [bibliography](references.bib) and [import manifest](literature/zotero-manifest.json).

## Authorship

Dani Bengl supplied the project brief and original mathematical proof material. 🤖 Codex (OpenAI) authored the exploratory implementation, reference candidates, experiments, reports and documentation. The source proof's existing human and AI authorship credits are preserved. Third-party code retains its upstream license.
