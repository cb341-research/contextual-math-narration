# M02 research metadata

Research lead: Dani Bengl. 🤖 AI documentation assistant: Codex (OpenAI). Snapshot 30 December 2026.

This directory holds the research questions, actual delegated prompts, and evidence links used to steer M02. The [interim results](../interim-results.md) are the reader-oriented linear account. The [experiment register](../experiments/README.md) is the detailed experimental index.

## Research questions and task prompts

The question sequence developed in conversation is:

1. What should be transcribed in a mathematical document?
2. What communicative information should survive the transformation?
3. How much earlier context grounds the target, and which surrounding prose is needed for continuity?
4. How are assumptions, dependencies and possible writer intention extracted and represented?
5. Which reader parameters condition the output, and how does it differ between readers?
6. Which stages can be executed by deterministic tools, and which need an LLM at low, medium or high reasoning effort?
7. How should the replacement be embedded, structured and signposted in the document?
8. How should mathematical fidelity, editorial fit and learning benefit be assessed?
9. Can the same interface generalize to figures, graphs and tables?
10. Which parts of structural transcription can an established speech engine provide, and where does mathematical structure sense require contextual interpretation or task-specific guidance?
11. How can a single isolated equation request encode types, assumptions, previous statements, purpose hypotheses, neighboring text and reader parameters, and how does model latency change across formats and reasoning settings?
12. Can we classify a mathematical object's structure, meaning, type, discourse role and source reference, then allocate deterministic tools, inexpensive ML and LLM reasoning according to the evidence and difficulty?
13. How well does the simplest possible baseline perform when a full document is passed to one model call with a general continuous-reading prompt?

The user's starting motivation, recorded on 27 December, was that formulas function as miniature presentations in prose, and that their non-linear content must be converted to text before an ordinary read-aloud system can speak it. The user subsequently proposed the chain of questions above and requested that the intermediate results and prompting process be retained.

## What we have so far

| Development | Evidence and status |
| --- | --- |
| M01 | [Feasibility review](../../01-narration-feasibility/README.md): documented extraction, narration and benchmark evidence. |
| M02 representation scope | [Catalogue](../examples/catalogue.md): 43 example families and 152 bilingual candidate readings. [Earlier article](../examples/breadth.pdf): nine worked cases, 56 proposed readings and prompts. Authored development examples. |
| M02 context | [M02-E05](../experiments/M02-E05-linear-algebra/README.md): actual 13 authored context responses, two full scripts and exact arithmetic checks. |
| M02 contextual packets | [M02-E06](../experiments/M02-E06-reader-aware-pipeline/README.md): two PDF-located formulas, three profiles, six authored readings, deterministic source-reference cues, validated typed assumption claims and exact quotes, and clean output. |
| M02 model pipeline | [Semantic contract](../experiments/M02-E06-reader-aware-pipeline/semantic-contract.md): model grounding, realization and automated verification prompts, local implementation, schema and preflight checks. No model was installed for live calls at the time of the preflight. |
| M02 proposed object extension | [M02-E07](../experiments/M02-E07-visual-object-transcription/README.md): proposed matched visual-object comparisons. No provider or learner results yet. |
| M02 isolated request | [M02-E09](../experiments/M02-E09-isolated-block/README.md): typed context and source anchors, XML/JSON conditions, measured Codex calls. |
| M02 object classification | [M02-E10](../experiments/M02-E10-object-classification/README.md): 19 synthetic targets, actual mono and hybrid model calls, context-rule baseline and conditional replay. |
| M02 whole-document baseline | [M02-E11](../experiments/M02-E11-whole-document-baseline/README.md): two actual one-call whole-document transcriptions, exact original inputs, shared prompt, raw text and latency. |
| M02 local structural baseline | [M02-E08](../experiments/M02-E08-mathcat-structure/README.md): 16 MathCAT 0.7.2 outputs, exact MathML fixtures, raw structural readings, authored reconstruction and optional hints. |

## Prompt provenance

- [Whole-document baseline](../experiments/M02-E11-whole-document-baseline/results.json) — exact shared instruction, complete page hashes, raw transcripts and measurements.

- [Classification and routing pilot](../experiments/M02-E10-object-classification/results.json) — exact mono-model and tool-assisted classification prompts, evidence and timing.

- [Isolated equation model experiment](../experiments/M02-E09-isolated-block/README.md) — source sketch direction, exact executable prompts, schemas and actual latency results.

- [MathCAT integration and limitations](../experiments/M02-E08-mathcat-structure/README.md#1-research-question) — exact user research prompt, Figure 1 source and executable comparison.
- [Visual-object literature research prompt](visual-literature-prompt.md) — exact prompt dispatched to the research subagent on 30 December 2026.
- [M02-E05 comparison instructions](../experiments/M02-E05-linear-algebra/README.md#design-recorded-before-drafting-the-responses) — exact fixed instructions for target, local and full-prefix readings.
- [M02-E06 model prompts](../experiments/M02-E06-reader-aware-pipeline/semantic.py) — exact executable request construction for grounding, realization, review and automatic repair.
- [M02-E06 revised editorial instruction](../experiments/M02-E06-reader-aware-pipeline/README.md#revision-fit-each-replacement-into-the-surrounding-prose) — decision to use adjacent prose for continuity.

## Steering chronology

The following selected user-origin questions preserve the research progression. Quotes are short excerpts from the conversation. The rest of the table summarizes the ensuing artifacts.

| Date / theme | User's question or direction | Result |
| --- | --- | --- |
| 27 Dec, formulation | “we probably need a whole lot of diagrams and symbols and various ways in which they could be interpereted” | Competing meanings and purposes in an interpretation catalogue. |
| 29 Dec, pedagogical purpose | “the current version is not very useful as you are not exploring many ways in which a transscription could be useful!” | Pedagogical literature, learning tasks and multiple candidate readings. |
| 29 Dec, contextual depth | “I don't like examlples - expriemnt with context, more in depth / linear algebra” | Connected least-squares and projection passage, matched context windows. |
| 29 Dec, presentation | “make it more linearly readable - formula, fomratted transscript (code/highlight??)” | Integrated source and shaded transcript blocks. |
| 30 Dec, reader and pipeline | “what about [Assumptions] - [Other context] - [Reader preferences] - [FORMULA] - [Transscript]” | Located PDF region, context packet, visual and nonvisual profiles, review and clean exports. |
| 30 Dec, source/replacement | “Maybe visualize with diff instead? red the formula, green the transscript” | Red/green formula replacement diff plus tool/LLM reasoning labels. |
| 30 Dec, continuity | “it should fit right in, maybe additional context is needed such as the surrounding text?” | Adjacent prose for editorial fit, preceding-only evidence for mathematics, shorter insertions. |
| 30 Dec, structured extraction | “how do we exctract assumptions? in what format? … there should be zero human involvement needed?” | Typed claims with evidence spans, hypothesized writer intent, defined reader configuration and automated pass/repair/withhold gate. |
| 30 Dec, navigational cue | “maybe it makes sense to still include stuff like (figure 1) or sth / equation 1? … keep it token efficient” | Deterministically generated source-reference cues. |
| 30 Dec, extension and synthesis | “this could theoretically be used globally for annotation of figures / graphs /tables ? any literature?” | This interim question chain, literature delegation and proposed visual-object extension. |
| 30 Dec, structural engine | “whoa can we integrate https://daisy.github.io/MathCATDemo/ … limitations of symbolic transscripts?” | Native MathCAT adapter, paper-based structural comparison and task-conditioned hint distinction. |

[Milestone overview](../README.md) · [Interim results](../interim-results.md)

