# Codex (OpenAI), AI author
PYTHON ?= python3
TYPST ?= typst
# Frozen Milestone 1 evidence commit; use its timestamp for reproducible PDF metadata.
MILESTONE_TIMESTAMP = $(shell git show -s --format=%ct fc01ba8bbeada4e7bcde42e9c90d2543fcd32310)
.PHONY: all setup check benchmark summary demo audio report figures intent-probe run milestone milestone-video m02-examples m02-breadth m02-reader-pipeline m02-mathcat m02-mathcat-report m02-isolated m02-whole-document m02-batching m02-assumption-classifier m04-pdf-injection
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
M02 = milestones/02-math-to-text
M02_EXAMPLES = $(M02)/examples
M02_TYPST = $(TYPST) compile --root . --creation-timestamp 1798588800
m02-examples m02-breadth: m02-%:
	$(PYTHON) $(M02_EXAMPLES)/figures.py
	$(TYPST) compile --root . --creation-timestamp 1798502400 $(M02_EXAMPLES)/$*.typ $(M02_EXAMPLES)/$*.pdf
M02_READER = $(M02)/experiments/M02-E06-reader-aware-pipeline
m02-reader-pipeline:
	$(M02_TYPST) $(M02_READER)/source.typ $(M02_READER)/source.pdf
	$(PYTHON) $(M02_READER)/build.py prepare
	$(M02_TYPST) $(M02_READER)/inline.typ $(M02_READER)/inline.pdf
	$(M02_TYPST) $(M02_READER)/clean.typ $(M02_READER)/clean.pdf
	$(M02_TYPST) $(M02_READER)/diff.typ $(M02_READER)/diff.pdf
	$(PYTHON) $(M02_READER)/build.py crops
	$(M02_TYPST) $(M02_READER)/pipeline.typ $(M02_READER)/pipeline.pdf
	$(PYTHON) $(M02_READER)/build.py check-renders
M02_MATHCAT = $(M02)/experiments/M02-E08-mathcat-structure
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
	$(M02_TYPST) $(M02_MATHCAT)/comparison.typ $(M02_MATHCAT)/comparison.pdf
M02_ISOLATED = $(M02)/experiments/M02-E09-isolated-block
m02-isolated:
	$(M02_TYPST) $(M02_ISOLATED)/source.typ $(M02_ISOLATED)/source.pdf
	$(PYTHON) $(M02_ISOLATED)/run.py --check
	$(PYTHON) $(M02_ISOLATED)/run.py --assets
	$(M02_TYPST) $(M02_ISOLATED)/pipeline.typ $(M02_ISOLATED)/pipeline.pdf
M02_WHOLE = $(M02)/experiments/M02-E11-whole-document-baseline
m02-whole-document:
	$(PYTHON) $(M02_WHOLE)/run.py --export
M02_BATCH = $(M02)/experiments/M02-E12-prompt-batching
M02_ASSUMPTION = $(M02)/experiments/M02-E13-assumption-classifier
M02_REAL = $(M02)/experiments/M02-E15-real-context-data
M02_PROFILES = $(M02)/experiments/M02-E16-reader-profiles
M04_INJECTION = milestones/04-reader-application/experiments/M04-E01-pdf-injection
M04_MATHML = milestones/04-reader-application/experiments/M04-E02-mathml-associated
m02-batching:
	$(PYTHON) $(M02_BATCH)/check.py
	$(PYTHON) $(M02_BATCH)/review.py --export
m02-assumption-classifier:
	$(PYTHON) $(M02_ASSUMPTION)/run.py
m04-pdf-injection:
	$(PYTHON) $(M04_INJECTION)/run.py --check
# Each section owns its check. Add new experiments here.
CHECKS = corpus/check.py literature/check.py reproductions/check.py reports/milestone-1/check.py \
	$(M02_EXAMPLES)/check.py $(M02)/experiments/M02-E05-linear-algebra/check.py $(M02_BATCH)/check.py
RUN_CHECKS = $(M02_MATHCAT) $(M02_ISOLATED) $(M02)/experiments/M02-E10-object-classification $(M02_WHOLE) $(M02_ASSUMPTION) $(M02_REAL) $(M02_PROFILES) $(M04_INJECTION) $(M04_MATHML)
check:
	@set -e; for file in $(CHECKS); do $(PYTHON) $$file; done
	$(PYTHON) $(M02_READER)/build.py check
	$(PYTHON) $(M02_READER)/semantic.py --preflight
	@set -e; for folder in $(RUN_CHECKS); do $(PYTHON) $$folder/run.py --check; done
	$(PYTHON) docs/templates/check.py $(M02_MATHCAT)/comparison.pdf $(M02_ISOLATED)/source.pdf $(M02_BATCH)/source.pdf
	$(PYTHON) docs/templates/check.py --allow-diff $(M02_ISOLATED)/pipeline.pdf
	node --check demos/demo.js
run: demo
	$(PYTHON) -m http.server 8765 --bind 127.0.0.1
