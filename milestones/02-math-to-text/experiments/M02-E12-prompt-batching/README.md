# M02-E12 — Structured prompts, context retrieval and batched substitution

**Status:** executed, including source extraction, 12 generation calls, 48 candidate bodies (including MathCAT), 4 masked model-review batches, automatic acceptance and a complete substituted reading copy. Synthetic development evidence; no independent human review or general PDF parser.

[Original source PDF](source.pdf) · [Highlighted formulas](highlight.pdf) · [Clean substituted transcript](clean.txt) · [Formula-by-formula diff](diff.md) · [Raw prompts, responses and scores](results.json)

Research direction: Dani Bengl. 🤖 AI author: Codex (OpenAI).

## Question and design

Does a structured prompt, scope-sensitive context retrieval or batching improve a mathematical transcript relative to the equivalent plain prompt or a single whole-document model call? Can we produce a continuous reading copy from a source without manual formula replacement?

The original synthetic source has six numbered displays. The identical notation for vertical bars around capital A changes from set cardinality to matrix determinant across a section boundary. Later expressions depend on invertibility, previous equations and left-multiplication order. The final expression quantifies over every right-hand-side vector and asserts a unique solution. The [source specification and prewritten reference claims](source.json) are fixed before the model calls. Thirteen required claim units, forbidden additions and sixteen required prior-region links are retained for evaluation; the reference rubric is withheld from generation. The synthetic prose spells inline identifiers as words, so this implements a bounded displayed-formula substitution workflow rather than arbitrary inline math detection.

The PDF was compiled in the shared academic template. Poppler extracts all six equation-number labels and the adjacent formula boxes, including the multi-block quantified display, and verifies all prose in reading order. The original structured MathML and LaTeX are supplied from the authored source rather than reconstructed from the PDF glyph stream. This is the known-structure acquisition condition. PDFKit marks the actual source coordinates, yielding the independently inspectable highlighted PDF.

## Executed pipeline

```mermaid
flowchart TD
    P["Source PDF + authored structured formula source"] --> X["Tool: locate numbered displays and ordered prose"]
    X --> B["Tool: scope index / full prefix / BM25"]
    B --> F["Tool: flat / per-target XML / shared XML"]
    F --> L["LLM low: typed context claims + replacement bodies"]
    M["Tool: MathCAT structural speech"] --> L
    L --> V["Tool: schema, exact prior quote and body checks"]
    V --> R["Separate LLM high: masked claim review against prewritten rubric"]
    R -->|"Pass"| S["Tool: choose supported candidate, add source cue, substitute"]
    R -->|"Failed / unresolved"| W["Tool: try other verified condition or withhold"]
    S --> C["Clean continuous reading copy + diff"]
```

The [shared model-call adapter](../../../../core/codex_exec.py) retains raw output even when validation fails. The prompt asks for relevant typed claims (type, definition, assumption, previous statement, derived property or notation) with an exact preceding-region quote plus a possible writer-purpose hypothesis and a concise spoken body. Quote support is checked mechanically against the permitted prefix. The output schema distinguishes candidate versus withhold. Purpose is a hypothesis. Following prose appears only as editorial context. The source label and reference cue are tool-owned.

Review is a separate high-effort model pass, with candidate IDs shuffled using a fixed seed and generation method hidden. Review uses the prewritten reference claims plus preceding context; it records preserved, omitted, distorted, unresolved and invented assertions. Automatic selection prefers retrieved XML, then shared XML, full XML, single calls, flat batch and MathCAT-assisted variants; only a mechanically valid candidate with a complete passing claim review and no invented assertion is eligible. If none qualifies, insert an explicit withheld cue. All six accepted readings in the actual output come from the retrieved XML condition. The reviewer is another call to the same model and the rubric is authored; this is automated model assessment rather than an independently validated ground truth or a proof of semantic fidelity.

## Context retrieval

Compare three eligible evidence policies. Earlier regions are the only source of mathematical grounding. The lexical baseline uses BM25 over that prefix, appends the immediate preceding paragraph, and restores reading order. The scope-index method filters by the authored section binding scope, includes obvious declarations and notation changes, selects lexical candidates, and follows explicitly referenced earlier equation numbers plus the most recent prior formula. Scope metadata is known source structure, not an automatically learned scope resolver. Ordinary author wording and retrieval rules are inspected together in [run.py](run.py).

| Policy | Required evidence hits (of 16) | Sum of selected regions across six targets |
| --- | ---: | ---: |
| Full prefix | 16 | 47 |
| BM25 + immediate paragraph | 13 | 17 |
| Scope index + BM25 + prior reference | 16 | 26 |

BM25 alone loses evidence around the system and inverse proof. Scope-sensitive retrieval retains all predeclared regions while omitting the superseded set context from matrix requests. There is a size/recall tradeoff; these rules are tailored development heuristics. The [retrieval and training literature](../../../../literature/context-retrieval-ml.md) motivates independently trained candidate extractors and hard negatives.

## Prompt and request conditions

All structured-output generation conditions use the **same** schema and reader profile. Flat prose and per-target nested XML carry the same semantic information; flat is a labelled prose serialization rather than an unlabelled document. Shared XML indexes source regions once and includes only permitted preceding IDs per target. The batch instruction expressly disallows cross-target mathematical grounding. The full-document visual baseline receives every rendered page (180 DPI), one general plain-text instruction and no extracted packet. Since a multi-target batch physically contains later source regions for other targets, exclusion of cross-target information cannot be independently guaranteed by instructions or quote checks alone. Section-separated batching or individually isolated calls should remain experimental controls for leakage.

| Condition | Input serialization/context | Calls | Prompt characters (including instructions) | CLI input tokens | Output tokens | Sum of per-call wall seconds |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Flat batch | Repeated full prefixes | 1 | 13,303 | 16,813 | 1,621 | 37.532 |
| XML batch | Repeated full prefixes | 1 | 16,188 | 17,834 | 1,646 | 37.963 |
| XML retrieved | Scoped subset | 1 | 13,355 | 16,978 | 1,657 | 38.151 |
| XML shared | Shared region catalog and allowed IDs | 1 | 9,319 | 16,176 | 1,637 | 37.965 |
| XML + MathCAT | Full prefix plus raw engine speech | 1 | 16,701 | 17,995 | 1,597 | 36.876 |
| XML single | Same full XML packet, individually | 6 | 22,743 | 87,228 | 1,579 | 57.544 |
| Whole document | All full-page PDF images, plain response | 1 | 801 (+ image) | 17,242 | 363 | 11.134 |

GPT-6.2-Sol low effort, authenticated Codex CLI, concurrent generation with four workers. Model output schemas apply only to the formula-level conditions, which produce both extracted claim records and bodies; the whole-document baseline returns plain continuous text. The exact total input tokens include Codex runtime/schema and image overhead; cached input tokens differ and are retained per call. The six individual calls ran concurrently with other conditions, so their summed latency is service-call time rather than measured end-to-end wall time for a standalone sequential or concurrent method. The complete concurrent generation experiment, including all twelve conditions/calls, took 74.461 seconds wall-clock (recorded console measurement). Total review-phase and end-to-end wall time were not measured for this first run; the new pipeline entrypoint records both on future replicates. These individual observations cannot establish a speed ranking. Shared XML avoids repeated prefixes and reduces prompt characters substantially. On these six targets the long structured output dominates the batching latency despite fewer calls; compare body-only vs claim-plus-body outputs in future.

## Actual masked assessment

| Method | Claim units preserved (of 13) | Passing targets (of 6) | Invented assertions |
| --- | ---: | ---: | ---: |
| Flat batch | 13 | 6 | 0 |
| XML batch | 13 | 6 | 0 |
| XML retrieved | 13 | 6 | 0 |
| XML shared | 13 | 6 | 0 |
| XML + MathCAT | 13 | 6 | 0 |
| XML single | 13 | 6 | 0 |
| Whole document | 13 | 6 | 0 |
| MathCAT only | 11 | 5 | 1 |

These are the exact masked **model review** scores. All structured candidates also passed mechanical quote/body checks. In a direct audit of the raw reading, the MathCAT baseline made two important errors or hazards: it read both bar expressions as determinants, including the finite-set one; and its supplied MathML for the quantified expression contains separate existential and exclamation mark operators, producing “there exists, factorial.” The model reviewer accepted the latter because the preceding prose explains the exclamation mark means uniqueness. This is a concrete **reviewer false pass risk**: the actual spoken wording says factorial rather than existence of exactly one. Do not treat the reported 11/13 score as independent gold fidelity, or infer that MathCAT inevitably makes this error with correctly annotated semantic MathML. Explicit structural checks for this quantifier and meaning are warranted. The accepted clean transcript uses the generated “there exists exactly one” wording. No raw engine reading enters the selected output.

The whole-document approach also preserved every prewritten claim on this small source. We found no demonstrated fidelity advantage for structured serialization, retrieval, MathCAT support or batching over mono prompting in this condition. The full-document baseline is quicker in this run because it returns only prose and no intermediate evidence or review. Our hybrid saves an inspectable packet, source locator and exact evidence quotes, and supports deterministic placement; this is a different output contract. Four reviewer batch calls took a sum of 124.443 seconds for reviewing all 48 candidates. That is experimental comparative review cost, not the cost of independently reviewing just one production transcript.

## Reproduce and inspect

Rebuild and check the stored pipeline with no model calls:

```sh
make m02-batching
```

For a fresh live replicate of the complete generation → review → selection → substitution workflow:

```sh
python3 milestones/02-math-to-text/experiments/M02-E12-prompt-batching/pipeline.py \
  --output-dir /tmp/m02-e12-replicate --model gpt-6.2-sol --workers 4
```

This requires the pinned native MathCAT binary (see [E08](../M02-E08-mathcat-structure/README.md)), Typst/Poppler source, Swift/PDFKit for highlight creation, JSON Schema validation dependencies and authenticated Codex CLI. The new output directory retains raw call records, clean.txt, diff.md and highlight.pdf. [check.py](check.py) validates the source hash and extracted geometry, exact prompt construction, shared run-record output schemas, selected readings and clean text. [source schema](source.schema.json), [generation schema](generation.schema.json), [review schema](review.schema.json), [report schema](results.schema.json). The [two-runner entrypoint](pipeline.py) provides a single reproducible command. Original inputs and previous run outputs are retained.

## Next controlled comparisons

- Hold retrieval fixed and compare plain prose, compact shared XML or JSON input, plus body-only versus schema-constrained claim output in a separate factor. Measure prompt tokens, total latency (including review and caching), fidelity and required-evidence recall. Test batching across and within scopes, using adversarial future-only definitions to expose leakage.
- Replicate on several long held-out documents, with an independently written claim rubric and blind assessment. The current synthetic page is insufficient to demonstrate a fidelity advantage over the monolithic baseline.
- Compare a local trained definition/assumption classifier and reranker on held-out templates with the cheap scope index. See [E13](../M02-E13-assumption-classifier/README.md) and the [context retrieval literature](../../../../literature/context-retrieval-ml.md).
- Separate original structural math from the clean reading text, and compare PDF annotation/replacement transport in [M04-E01](../../../04-reader-application/experiments/M04-E01-pdf-injection/README.md).

[Milestone overview](../../README.md) · [Experiment register](../README.md)
