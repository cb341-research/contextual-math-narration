# M02-E09 — Isolated structured equation request

**Status: executed synthetic pilot.** Four recorded authenticated OpenAI Codex calls, with seven extracted assumptions, four preceding statements, two writer-intention hypotheses and three independently generated candidate outputs.

[Five-stage academic PDF](pipeline.pdf) · [Source PDF](source.pdf) · [Highlighted source](highlight.pdf) · [Exact XML request](request.xml) · [Measured responses and prompts](results.json)

Research question and annotated sketch: Dani Bengl, 30 December 2026. 🤖 AI author: Codex (OpenAI).

## Research question

How can a tool isolate a single equation and assemble all the information a model needs to verbalize it faithfully? Does the serialization (XML or JSON) or reasoning setting change the result or measured latency?

The original user direction specified:

> 1. Source, 2. Highlight, 3. Contxet/Asusmptin extraction (for step 3 i want in document to be clear that part is isolated (maybe hroizontal ruler or box - this shoudl include all information needed for llm to process this individual block), 4. LLM output, 5 (optional) diff

The user also asked for explicit types in a linear-algebra example, context before and after the target, possible inferred writer intention, structured output resembling MCP tool schemas, actual OpenAI model experiments and latency. The user authorized invoking the authenticated Codex CLI.

## Five stages

1. **Source.** An original synthetic one-page document defines a field, an invertible two-by-two matrix, two column vectors and a linear system.
2. **Highlight.** Poppler locates the source target F2. The reused PDFKit annotator persists the exact bounding box in a separate PDF. The report embeds crops of the actual source and highlight.
3. **Isolate.** The extraction model sees the target and ordered earlier evidence only. Its structured output contains typed field, matrix and vector declarations, invertibility, prior statements and hypotheses about writer purpose. A tool verifies source quotes, constructs XML and JSON encodings and adds adjacent editorial prose and declared reader preferences. The entire equation block is reproduced in a bordered region on page two of the PDF. The linked XML and JSON are the exact request representations, including normalized LaTeX expressions, original quotes and explicit null values.
4. **Realize.** A schema-constrained model returns a candidate body, referenced assumption or statement IDs, status and a short public justification. The XML/JSON formats carry identical semantic content. Three conditions vary serialization and reasoning effort.
5. **Diff (optional).** One accepted candidate is displayed after the deterministic equation-start cue and within the original neighboring prose. The report selects JSON/low because the candidate explicitly communicates the multiplication order and vector terminology. The diff uses red for the removed formula and green for the inserted transcript.

## Result

All four recorded calls used the authenticated Codex CLI 0.180.0, requested model `gpt-6.2-sol`. There was no standalone OpenAI API key; the experiment invokes Codex with read-only sandboxing, no user configuration, an ephemeral session in a separate temporary directory and an explicit JSON output schema. Only the synthetic fixture and request were supplied. Wall-clock elapsed seconds include CLI startup, service time and final response writing. Realization conditions executed concurrently.

| Stage | Effort | Seconds | Input tokens | Cached input | Output tokens | Reasoning output |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Grounding | low | 23.695 | 14,196 | 0 | 935 | 0 |
| XML | low | 7.292 | 15,116 | 12,800 | 57 | 0 |
| JSON | low | 7.762 | 15,316 | 12,800 | 65 | 0 |
| XML | high | 12.987 | 15,116 | 0 | 332 | 268 |

**Outputs (verbatim model candidate bodies)**

- XML/low: “The unique solution x is the inverse of A multiplied by b.”
- JSON/low: “The unique solution x is the product of the inverse of A and the vector b, in that order.”
- XML/high: “The unique solution x is the product of the inverse of A and b, in that order.”

The context returned seven assumptions including the real field, dimensions of A, invertibility, types of b and x, existence of the inverse, and the derived type of the inverse. The dependency list includes the earlier equation and derived inverse-multiplication steps. The two hypotheses about author purpose are grounded in source cues and explicitly labelled hypotheses.

The actual structured results pass schema validation, quote matching against preceding PDF text, exact input identity, and candidate claim-ID and basic formula-body checks. The token totals include substantial Codex runtime prompt overhead. Cache state differs and there is only one retained observation per condition. Further repetitions are needed to estimate a latency or quality difference. No independent semantic reviewer or learner study was run.

The first realization batch encountered an assertion on a returned claim ID after the grounding result had already been saved. The faulty harness did not persist those first candidate responses. The prompt was tightened to allow only extracted A- and S-number claim IDs, the XML was made more compact, and the successful realization batch reused the saved extraction. The retained results therefore contain one extraction and three recorded realization calls. The corrected harness persists outputs before any candidate checks.

## Design choice: XML input, JSON Schema output

XML can make nested context and the equation boundary visible. The compact serialization uses nested elements for source regions, claims and statements, attributes for typed properties, and explicit null-field names. JSON carries the same information and is the canonical structured record. Schema-constrained output helps separate the spoken body from machine-readable status and evidence references. The [OpenAI Structured Outputs guide](https://developers.openai.com/api/docs/guides/structured-outputs?api-mode=responses) distinguishes structured responses from function calling. A tool call would be appropriate for retrieving additional source regions on demand; this pilot gives the model a fully isolated request instead.

The request is sent as text, with a separate output schema supplied through Codex's `--output-schema` option. The checked stage-3 XML contains actual model-extracted data. Further work can compare flat prefix, structured JSON, XML and source retrieval via tool calls with fixed content and repeated sampling.

## Reproduction

From the repository root, rebuild the five-stage report from stored model evidence without remote calls:

```sh
make m02-isolated
```

Run an independent replicate (requires an authenticated Codex CLI and the model to be available):

```sh
python3 milestones/02-math-to-text/experiments/M02-E09-isolated-block/run.py \
  --model gpt-6.2-sol --output-dir /tmp/m02-e09-replicate
```

The runner preserves existing output paths unless updating an explicitly resumed realization batch. Every model request is constructed in [run.py](run.py); the exact prompts and responses from the measured calls are retained in [results.json](results.json). The [grounding schema](grounding.schema.json), [realization schema](realization.schema.json) and [results schema](results.schema.json) are Draft 2020-12. The `make check` target validates the actual instance and the exact isolated request. Source and highlight are generated with Typst, Poppler and PDFKit. All content is synthetic. Generalized PDF extraction, automated semantic review and wider experiment sampling remain research tasks.

[Milestone overview](../../README.md) · [Experiment register](../README.md)
