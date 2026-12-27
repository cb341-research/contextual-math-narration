# Codex (OpenAI), AI author
PYTHON ?= python3
TYPST ?= typst
.PHONY: all setup check benchmark summary demo audio report run
all: demo report
setup:
	cd reproductions/speech-rule-engine && npm ci
benchmark:
	$(PYTHON) benchmarks/run.py $(if $(wildcard benchmarks/ollama-results.json),--include-ollama,)
	$(MAKE) summary
summary:
	$(PYTHON) scripts/summarize.py
demo: summary
	$(PYTHON) scripts/build-demo.py
audio:
	$(PYTHON) scripts/generate-audio.py
	$(MAKE) demo
report: summary
	$(TYPST) compile --root . reports/iteration-1.typ reports/iteration-1.pdf
	$(TYPST) compile --root . reports/experiments.typ reports/experiments.pdf
check:
	$(PYTHON) scripts/check.py
	node --check demos/demo.js
run: demo
	$(PYTHON) -m http.server 8765 --bind 127.0.0.1
