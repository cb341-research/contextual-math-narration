# Extended research and experiment delegation

🤖 AI author: Codex (OpenAI). Research direction: Dani Bengl, 30 December 2026.

The user asked for further literature on blind and low-vision tools, context retrieval and machine learning, structured versus unstructured prompts, batch processing, end-to-end substitution, PDF hidden/interactive text, and training a specialized model. The following are the exact delegated task prompts. Outputs and primary citations are linked separately; no agent accessed private documents or uploaded them to a model service.

## Reader access

> Research current literature and tools specifically for blind readers versus low-vision/visually impaired readers of mathematical documents. Compare NVDA/JAWS/VoiceOver, MathCAT/SRE, braille, navigation, magnification/synchronized highlighting and sighted listening/reading; distinguish what is actually measured, independent user preferences and mathematical familiarity. Find primary sources, research papers, pedagogical resources; cite clickable DOI/publisher/official links, specific locators, scope/limitations. Read current project AGENTS and existing literature/screen-reader-mathematics.md (untracked existing work; preserve it). Save a new reader-oriented Markdown note under literature/reader-access-math.md (or distinct name if overlap), with visible Codex AI attribution and useful research design implications. Do not edit shared references.bib, Zotero manifests, root or milestone index; send me exact new bibliographic metadata/citation keys and source evidence so I can integrate. No external data upload; no fabricated evidence. Aim focused, substantial, actionable.

Output: [Reader access and mathematical document reading](../../../literature/reader-access-math.md).

## Retrieval and trainable context models

> Investigate literature and existing tools for context retrieval from mathematical documents, identifying assumptions/definitions, symbol types and scoped bindings, and machine learning/trained models for those tasks (MathAlign, math NLP, sentence/entity/relation classifiers, retrieval BM25/dense/reranking/dependency graph, long-context vs retrieval, training data and feasible training objectives). Seek primary papers, actual code/data availability, precise metrics/limitations and practical proposed experiments or architectures for this project. Read current project AGENTS and existing literature to avoid duplication. Write one reader-oriented Markdown research note literature/context-retrieval-ml.md with specific citations and reproducible candidate tools/hypotheses, recognizable taxonomy; visible AI attribution. Do not edit shared references.bib, manifest or indexes; send exact new citation keys/metadata needing integration. No private documents sent to cloud. Distinguish literature reports, proposed methods and executed evidence.

Output: [Context retrieval and learning mathematical grounding](../../../literature/context-retrieval-ml.md).

Follow-up:

> Please implement a small honest additional experiment M02-E13 in milestones/02-math-to-text/experiments/M02-E13-assumption-classifier: train and evaluate a local inexpensive ML model (e.g. TF-IDF + logistic regression or Naive Bayes; use available local dependencies, stdlib if needed) on original synthetic labelled statement regions (definition/type declaration, assumption, result/proof goal, other), with distinct train/test template families and negation/rebinding/conditional examples. Include rule or majority baseline, label semantics, exact data and actual measured scores, error analysis, limitations, reproducible runner, companion schema as needed, visible AI attribution. If time, demonstrate scope selector separately or use role scores to nominate candidates; avoid claim that synthetic classifier generalizes. Do not edit shared Makefile, indexes, bibliography or commit. Send exact instructions for adding check/make target and actual results. Keep this focused and finish promptly.

Output: [M02-E13 local classifier](../experiments/M02-E13-assumption-classifier/README.md).

## PDF transport and interactive inspection

> Research how PDF screen readers obtain reading order and math text (tagged PDF, Formula, /ActualText, /Alt, artifact/hidden text, annotation /Contents, popup/links, PDF/UA and viewer compatibility) and investigate shadow writing/injected text versus interactive click-to-reveal transcript. Consult authoritative current documentation and primary studies with clickable citations; clearly distinguish spec from real reader behavior. Build a small reproducible local M04-E01 synthetic PDF proof-of-concept if feasible, using existing project source and an authored formula transcript, with original PDF appearance and clickable/popup annotation plus an accessible alternative text strategy (do not misrepresent actual screen-reader support; verify actual PDF objects and extraction where possible). Record local evidence and specific unverified behavior; preserve original source, use shared academic template for any new PDF inputs, Markdown default, visible AI attribution. Put new experiment in milestones/04-reader-application/experiments/M04-E01-pdf-injection, and literature note may be within README. No shared bibliography/index edits; send citation keys metadata and exact findings. Do not actually modify user's documents, no cloud processing. User explicitly wants interactive PDF and hidden text exploration.

Follow-up:

> Great. Please use the exact E11 baseline equation bodies (mu equals four, delta equals two) for the injected spoken copies, avoiding the known E06 lost-binding defect. Include comparison of invisible text vs ActualText/Alt, note PDF structure with MathML preserved when possible, and record what Poppler observes, not claims about actual screen reader.

Output: [M04-E01 PDF transport experiment](../../04-reader-application/experiments/M04-E01-pdf-injection/README.md).

## Parent-controlled experiment

[M02-E12](../experiments/M02-E12-prompt-batching/README.md) compares structured and flat input, retrieval, individual and batched calls, shared context, MathCAT assistance and whole-document visual input on a controlled synthetic source with scope rebinding and quantification. The exact model prompts, schemas, masked claim reviews, selection and complete substituted output are stored in its experiment record.

[Architecture proposal](../architectures.md) synthesizes the new evidence without duplicating experiment measurements.

## Real-data context linking (E15)

> Continue the user's research with M02-E15: attempt a real-data, local definition/symbol-context candidate extraction or ranking baseline using a publicly available annotated research dataset from your literature (e.g. Symlink, Variable Typing, SymDef/TaDDEx), only if accessible and license/terms allow. Read primary source/repository license, do not redistribute restricted/gateway/raw full texts; materialize permitted public dataset locally or in /tmp, retain exact version/hash/split/source provenance and executable reproduction that checks input hash, measured performance, error analysis and limits. Use a fair document/template-held-out split and inexpensive lexical/rule or trainable model, preferably contrast to E13. If genuine access/licensing blocks data, identify the blocker and perform a permitted alternative (e.g., publicly released labelled samples or an original tougher corpus) rather than pretend. Use the common project instructions, local processing, Markdown default, visible Codex AI attribution, validate machine-readable records. Write into milestones/02-math-to-text/experiments/M02-E15-real-context-data (or rename descriptive path, keep ID); do not edit shared Makefile/indexes or commit. Send precise measured results, check instructions, bibliography metadata if new papers. Focus on a realistic, limited executed experiment.

Output: [M02-E15 real-data linking](../experiments/M02-E15-real-context-data/README.md).

## Reader profiles (E16)

> Continue with a focused executed M02-E16 reader-profile experiment, using original synthetic E12 or E08 formulas and exact prior context. Hold mathematical input and ground claims fixed, vary one reader access/goal axis at a time: audio-only versus low-vision source-visible with requested orientation, optionally matched novice versus familiar. Use authenticated Codex via core/codex_exec.py on only synthetic fixtures if feasible, exact prompts & schema output, run-record schema, measured latency, and predeclared claim and reader-profile checks (no inference of ability from disability; distinguish visual cues only when supplied; detect omission/repetition and explicit grouping when required). 4–6 small conditions, keep focused, no actual participant claims; compare to deterministic MathCAT/reader cue where useful. Record original inputs, actual outputs, observations/limitations, reproduction and visible AI attribution in milestones/02-math-to-text/experiments/M02-E16-reader-profiles. Do not edit shared Makefile/indexes or commit. Report precise findings and check instructions. If live model unavailable, retain failed raw records and execute a valid local baseline.

Output: [M02-E16 reader profiles](../experiments/M02-E16-reader-profiles/README.md).

## Native MathML in PDF (M04-E02)

> Continue the user's downstream research with M04-E02: investigate and implement a minimal native MathML-in-PDF derivative using the known synthetic source. Use the current PDF Association/LaTeX PDF 2.0 guidance, if feasible embed valid MathML associated file(s) on relevant tagged Formula structure elements (or a known authoring tool), preserve original visible source and optional contextual alternative/transcript, verify actual object associations, XML validity, PDF extraction and any available PDF.js/PDFKit library exposure. Explicitly distinguish documented viewer/AT support from actual local library tests; do not claim PDF/UA conformance or real screen reader speech without real tests. If native PDF 2.0 syntax is impractical, produce strongest feasible local evidence and document blocker/potential authoring route. No live user library changes, no external uploads. Use existing E06/E11 exact transcript or M02-E12 known source if accessible. Put reproducible Markdown/readme, code and evidence PDFs in milestones/04-reader-application/experiments/M04-E02-mathml-associated. Do not edit shared indices/Makefile or commit; send check instructions and precise findings. User's prior authorization for subagents and PDF experiments continues.

Output: [M04-E02 MathML associated files](../../04-reader-application/experiments/M04-E02-mathml-associated/README.md).
