# Build and validation scripts

These Python scripts turn the recorded experiments into the static demo, figures and compiled reports. Run them through Make from the repository root.

| Target | Script or operation | Result |
| --- | --- | --- |
| `make setup` | `npm ci` in the Speech Rule Engine reproduction | Pinned structural baseline dependencies. |
| `make benchmark` | [benchmarks/run.py](../benchmarks/run.py), [summarize.py](summarize.py) | Fresh deterministic outputs, recorded model attempts if available, summary and plot. |
| `make summary` | [summarize.py](summarize.py) | [summary.json](../reports/summary.json), [word-count.svg](../benchmarks/word-count.svg) and [context-probes.svg](../benchmarks/context-probes.svg). |
| `make intent-probe` | [MathML intent experiment](../reproductions/mathml-intent/README.md), Rust/Cargo and Node | Recorded MathCAT/SRE speech and static comparison demo. |
| `make figures` | Summary generation and Poppler `pdftoppm` | Benchmark figures and [PDF fixture preview](../reproductions/pdf-extraction/sample-preview.png). |
| `make demo` | [build-demo.py](build-demo.py) | [data.js](../demos/data.js) containing current corpus, results, summary and speech samples. |
| `make audio` | [generate-audio.py](generate-audio.py) | Two local macOS samples and their [manifest](../demos/audio/manifest.json). |
| `make report` | Summary generation and Typst compilation | Three compiled [reports](../reports/README.md). |
| `make milestone` | [milestone-review.py](milestone-review.py), Typst | Revision-pinned [milestone review](../reports/milestone-1/README.md) in JSON, plain text, report PDF and guided presentation PDF. |
| `make milestone-video` | [milestone-video.py](milestone-video.py), Typst, Poppler, macOS say, ffmpeg | Narrated MP4 with captions and recorded EN/DE reference audio. |
| `make m02-examples` | [m02-examples.py](m02-examples.py), Typst | [M02 task-oriented research article](../milestones/02-math-to-text/examples/README.md) and generated mathematical figures. |
| `make m02-catalogue` | [m02-examples.py](m02-examples.py), Typst | Optional detailed [development catalogue](../milestones/02-math-to-text/examples/catalogue.md). |
| `make check` | [check.py](check.py), JSON Schema validator, `node --check demos/demo.js` | Schema validation, case and result consistency, bibliography/manifest key consistency and JavaScript syntax validation. |
| `make run` | Demo generation and Python HTTP server | Local browser access at `127.0.0.1:8765`. |

Most scripts use the Python 3.9+ standard library. Schema validation in `make check` requires the pinned dependencies in [requirements-check.txt](../requirements-check.txt). Install them in the active project Python environment with `python3 -m pip install -r requirements-check.txt`. Some operations invoke Node, Typst, macOS `say` or optional `ffprobe`. The [Makefile](../Makefile) is the executable command reference. Data regeneration updates checked-in artifacts, so inspect the resulting Git diff when rerunning experiments.

## Zotero synchronization

Requires Zotero 10+ with its local API enabled in Settings → Advanced, Python 3.9+, curl and Poppler. Its native write-authorization dialog grants the local session access. The project uses only the exact verified Literature subcollection.

```sh
python3 scripts/zotero-sync.py                        # Read-only bibliographic reconciliation
python3 scripts/zotero-sync.py --apply                # Create/verify project records, notes and source links
python3 scripts/zotero-high-level-notes.py            # Inspect reading-note coverage
python3 scripts/zotero-high-level-notes.py --apply    # Enrich and verify the existing child notes
python3 scripts/zotero-tags.py                         # Inspect project tag coverage
python3 scripts/zotero-tags.py --apply                 # Add and verify missing tags on bibliography items
python3 scripts/zotero-pdfs.py --attach                # Download public PDFs and verify Zotero storage
python3 scripts/zotero-annotate.py                    # Validate actual PDF word anchors
python3 scripts/zotero-annotate.py --apply             # Create/reconcile highlights and descriptive comments
```

The PDF download directory defaults to `/private/tmp/narration-zotero-pdfs`; both PDF scripts accept `--pdf-dir` to use another local staging directory. Existing project items, stored files and highlights are reconciled by Zotero item keys, source hashes and stable annotation identifiers. The source files remain local to Zotero and the staging directory. [Zotero status](../literature/zotero-status.md) documents the verified collection and all records.

The high-level note script uses the existing child-note keys and adds the structured summaries from [zotero-high-level-notes.json](../literature/zotero-high-level-notes.json). It reads back every updated note, verifies the original text and the new section, and checks for duplicates on reruns.

The tagging script reads [zotero-tags.json](../literature/zotero-tags.json) and adds missing labels while preserving existing tags and tag types. It verifies each item's tags through the local API.

The PDF annotation script updates existing AI-authored highlights with the descriptive sections in [the annotation plan](../literature/zotero-pdf-annotation-plan.json). It preserves existing highlight coordinates and reader edits to comments, then reads the comments back for verification.

[Back to project overview](../README.md)

🤖 AI author: Codex (OpenAI).
