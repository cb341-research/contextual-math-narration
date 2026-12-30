# Codex (OpenAI), AI author
PYTHON ?= python3
TYPST ?= typst
# Frozen Milestone 1 evidence commit; use its timestamp for reproducible PDF metadata.
MILESTONE_TIMESTAMP = $(shell git show -s --format=%ct fc01ba8bbeada4e7bcde42e9c90d2543fcd32310)
.PHONY: all setup check benchmark summary demo audio report figures intent-probe run milestone milestone-video m02-examples m02-catalogue m02-breadth m02-reader-pipeline m02-interim m02-mathcat m02-mathcat-report m02-isolated m02-classification m02-whole-document
all: demo report
setup:
	cd reproductions/speech-rule-engine && npm ci
benchmark:
	$(PYTHON) benchmarks/run.py $(if $(wildcard benchmarks/ollama-results.json),--include-ollama,)
	$(MAKE) summary
summary:
	$(PYTHON) scripts/summarize.py
intent-probe:
	node reproductions/mathml-intent/run-sre.cjs > reproductions/mathml-intent/sre-results.json
	cargo build --locked --manifest-path reproductions/mathml-intent/mathcat/Cargo.toml
	$(PYTHON) reproductions/mathml-intent/run-mathcat.py
	$(PYTHON) reproductions/mathml-intent/build-demo.py

figures: summary
	pdftoppm -f 1 -l 1 -r 144 -png -singlefile reproductions/pdf-extraction/sample.pdf reproductions/pdf-extraction/sample-preview

demo: summary
	$(PYTHON) scripts/build-demo.py
audio:
	$(PYTHON) scripts/generate-audio.py
	$(MAKE) demo
report: summary
	$(TYPST) compile --root . reports/iteration-1.typ reports/iteration-1.pdf
	$(TYPST) compile --root . reports/experiments.typ reports/experiments.pdf
	$(TYPST) compile --root . reports/reproduction-followup.typ reports/reproduction-followup.pdf
milestone:
	PYTHONDONTWRITEBYTECODE=1 $(PYTHON) scripts/milestone-review.py
	$(TYPST) compile --root . --creation-timestamp $(MILESTONE_TIMESTAMP) reports/milestone-1/review.typ reports/milestone-1/review.pdf
	$(TYPST) compile --root . --creation-timestamp $(MILESTONE_TIMESTAMP) reports/milestone-1/walkthrough.typ reports/milestone-1/walkthrough.pdf
milestone-video: milestone
	$(PYTHON) scripts/milestone-video.py
m02-examples:
	$(PYTHON) scripts/m02-examples.py
	$(TYPST) compile --root . --creation-timestamp 1798502400 milestones/02-math-to-text/examples/examples.typ milestones/02-math-to-text/examples/examples.pdf
m02-breadth:
	$(PYTHON) scripts/m02-examples.py
	$(TYPST) compile --root . --creation-timestamp 1798502400 milestones/02-math-to-text/examples/breadth.typ milestones/02-math-to-text/examples/breadth.pdf
m02-catalogue:
	$(PYTHON) scripts/m02-examples.py
	$(TYPST) compile --root . --creation-timestamp 1798502400 milestones/02-math-to-text/examples/catalogue.typ milestones/02-math-to-text/examples/catalogue.pdf
M02_READER = milestones/02-math-to-text/experiments/M02-E06-reader-aware-pipeline
m02-interim:
	pandoc --from=markdown --to=typst --standalone --wrap=none --syntax-highlighting=none --template=milestones/02-math-to-text/interim-results.template.typ milestones/02-math-to-text/interim-results.md -o milestones/02-math-to-text/interim-results.typ
	$(TYPST) compile --root . --creation-timestamp 1798588800 milestones/02-math-to-text/interim-results.typ milestones/02-math-to-text/interim-results.pdf
m02-reader-pipeline:
	$(TYPST) compile --root . --creation-timestamp 1798588800 $(M02_READER)/source.typ $(M02_READER)/source.pdf
	$(PYTHON) $(M02_READER)/build.py prepare
	$(TYPST) compile --root . --creation-timestamp 1798588800 $(M02_READER)/inline.typ $(M02_READER)/inline.pdf
	$(TYPST) compile --root . --creation-timestamp 1798588800 $(M02_READER)/clean.typ $(M02_READER)/clean.pdf
	$(TYPST) compile --root . --creation-timestamp 1798588800 $(M02_READER)/diff.typ $(M02_READER)/diff.pdf
	$(PYTHON) $(M02_READER)/build.py crops
	$(TYPST) compile --root . --creation-timestamp 1798588800 $(M02_READER)/pipeline.typ $(M02_READER)/pipeline.pdf
	$(PYTHON) $(M02_READER)/build.py check
M02_MATHCAT = milestones/02-math-to-text/experiments/M02-E08-mathcat-structure
MATHCAT_PROJECT = reproductions/mathml-intent/mathcat
MATHCAT_PROBE = $(MATHCAT_PROJECT)/target/debug/narration-mathcat-probe
MATHCAT_BINARY ?= $(MATHCAT_PROBE)
$(MATHCAT_PROBE): $(MATHCAT_PROJECT)/Cargo.toml $(MATHCAT_PROJECT)/Cargo.lock $(MATHCAT_PROJECT)/src/main.rs
	cargo build --locked --manifest-path $(MATHCAT_PROJECT)/Cargo.toml
m02-mathcat: $(MATHCAT_BINARY)
	$(PYTHON) $(M02_MATHCAT)/run.py --binary "$(MATHCAT_BINARY)"
	$(MAKE) m02-mathcat-report
m02-mathcat-report:
	$(PYTHON) $(M02_MATHCAT)/run.py --render-only
	$(TYPST) compile --root . --creation-timestamp 1798588800 $(M02_MATHCAT)/comparison.typ $(M02_MATHCAT)/comparison.pdf
M02_ISOLATED = milestones/02-math-to-text/experiments/M02-E09-isolated-block
m02-isolated:
	$(TYPST) compile --root . --creation-timestamp 1798588800 $(M02_ISOLATED)/source.typ $(M02_ISOLATED)/source.pdf
	$(PYTHON) $(M02_ISOLATED)/run.py --check
	$(PYTHON) $(M02_ISOLATED)/run.py --assets
	$(TYPST) compile --root . --creation-timestamp 1798588800 $(M02_ISOLATED)/pipeline.typ $(M02_ISOLATED)/pipeline.pdf
M02_CLASSIFICATION = milestones/02-math-to-text/experiments/M02-E10-object-classification
m02-classification:
	$(PYTHON) $(M02_CLASSIFICATION)/run.py --check
	$(TYPST) compile --root . --creation-timestamp 1798588800 $(M02_CLASSIFICATION)/classification.typ $(M02_CLASSIFICATION)/classification.pdf
	$(PYTHON) docs/templates/check.py $(M02_CLASSIFICATION)/classification.pdf
M02_WHOLE = milestones/02-math-to-text/experiments/M02-E11-whole-document-baseline
m02-whole-document:
	$(PYTHON) $(M02_WHOLE)/run.py --export
	$(TYPST) compile --root . --creation-timestamp 1798588800 $(M02_WHOLE)/baseline.typ $(M02_WHOLE)/baseline.pdf
	$(PYTHON) docs/templates/check.py $(M02_WHOLE)/baseline.pdf
check:
	$(PYTHON) scripts/check.py
	$(PYTHON) milestones/02-math-to-text/experiments/M02-E05-linear-algebra/check.py
	$(PYTHON) $(M02_READER)/build.py check
	$(PYTHON) $(M02_READER)/semantic.py --preflight
	$(PYTHON) $(M02_MATHCAT)/run.py --check
	$(PYTHON) $(M02_ISOLATED)/run.py --check
	$(PYTHON) $(M02_CLASSIFICATION)/run.py --check
	$(PYTHON) $(M02_WHOLE)/run.py --check
	$(PYTHON) docs/templates/check.py $(M02_MATHCAT)/comparison.pdf milestones/02-math-to-text/interim-results.pdf $(M02_ISOLATED)/source.pdf $(M02_CLASSIFICATION)/classification.pdf $(M02_WHOLE)/baseline.pdf
	$(PYTHON) docs/templates/check.py --allow-diff $(M02_ISOLATED)/pipeline.pdf
	node --check demos/demo.js
run: demo
	$(PYTHON) -m http.server 8765 --bind 127.0.0.1
