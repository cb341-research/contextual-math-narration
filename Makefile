# Codex (OpenAI), AI author
PYTHON ?= python3
TYPST ?= typst
.PHONY: all setup check benchmark summary demo audio report figures intent-probe run milestone milestone-video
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
	$(TYPST) compile --root . reports/milestone-1/review.typ reports/milestone-1/review.pdf
milestone-video: milestone
	$(PYTHON) scripts/milestone-video.py
check:
	$(PYTHON) scripts/check.py
	node --check demos/demo.js
run: demo
	$(PYTHON) -m http.server 8765 --bind 127.0.0.1
