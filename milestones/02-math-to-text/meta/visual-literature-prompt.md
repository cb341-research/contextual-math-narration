# Delegated literature-research prompt

**Date:** 30 December 2026. **Scope:** M02-E07 (proposed); extension from formulas to figures, graphs and tables.

Research direction: Dani Bengl. 🤖 AI author of the delegation prompt: Codex (OpenAI).

The user explicitly requested a subagent for literature research. The following is the exact task dispatched to the subagent named `visual_literature` in this session.

> Research literature for the proposed extension of contextual mathematical transcription to figures, plots/graphs, and tables. Ground the report in primary publications and official practical guidance; prioritize (1) semantic content levels and reader-specific preferences, (2) contextual scientific figure captioning including surrounding/mention paragraphs, (3) chart/table-to-text with highlighted regions or structured backing data, and (4) how accessible descriptions can be embedded/navigated in documents. Return 6–10 high-value sources with verified bibliographic metadata, direct URLs/DOIs, the specific evidence actually consulted (section, abstract, or guideline), key finding and clear limitation, and a concrete transfer hypothesis for M02. Include relevant benchmarks and state whether evidence is on sighted readers, blind/low-vision readers, automatic text metrics, or general document accessibility. Distinguish what would be new in this project. Do not modify files or import anything into Zotero; send your findings to me. Use the existing project literature as context and add genuinely relevant research where useful.

## Research question

Can the located-formula context packet and automated reader-conditioned spoken replacement be generalized to a document object such as a figure, plot, mathematical graph, diagram or table, with evidence-preserving descriptions and meaningful choices of output and placement?

## Knowledge provided to the researcher

- M02-E05 compared three context windows within a sustained mathematical exposition. The outputs and claim assessments were authored.
- M02-E06 operates a local, two-formula PDF fixture from selection and prefix extraction to inline, diff and clean reading exports. Its model-authored context packets, typed claims, editorial boundaries and reader parameters are independently inspectable.
- General semantic extraction and separate provider verification are implemented as a local runner but remain unexecuted with a local model. Figure and table localization are proposed.
- The project's primary motivation is sighted mathematical learners who read and listen together. Accessibility work for blind and low-vision readers is valuable for faithful nonvisual readings and for contrasting reading needs.

The synthesis of findings is in [visual annotation literature](../../../literature/visual-annotation.md). The proposed transfer design is [M02-E07](../experiments/M02-E07-visual-object-transcription/README.md).

