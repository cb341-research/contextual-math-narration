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
| `make check` | [check.py](check.py), `node --check demos/demo.js` | Case and result consistency, bibliography/manifest key consistency and JavaScript syntax validation. |
| `make run` | Demo generation and Python HTTP server | Local browser access at `127.0.0.1:8765`. |

Scripts use the Python 3.9+ standard library. Some operations invoke Node, Typst, macOS `say` or optional `ffprobe`. The [Makefile](../Makefile) is the executable command reference. Data regeneration updates checked-in artifacts, so inspect the resulting Git diff when rerunning experiments.

[Back to project overview](../README.md)

🤖 AI author: Codex (OpenAI).
