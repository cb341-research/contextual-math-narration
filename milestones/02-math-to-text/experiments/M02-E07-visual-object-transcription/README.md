# M02-E07 — Contextual transcription of figures, graphs and tables

**Status: proposed, not executed.** Research direction Dani Bengl. 🤖 AI author of proposed design: Codex (OpenAI), 30 December 2026.

## Research question

Which parts of the M02 contextual formula-to-text pipeline transfer to scientific figures, mathematical plots and graphs, diagrams and tables, and which require representation-specific acquisition or semantic claim types?

This is a follow-up direction from the formula prototype rather than a new milestone. It tests document-object transcription fidelity before reader-application integration.

## Hypothesis and alternatives

A representation-neutral context packet can preserve a source location, preceding discourse, relevant definitions, assumptions, reader profile, inferred purpose, and multiple candidate descriptions. The object acquisition and claim derivation layer may differ substantially across formulas, figures and tables. A generic image caption may omit important quantitative or logical facts. A complete data reconstruction may be unnecessary for a reading whose purpose is conceptual orientation.

## Proposed design

Use small original or authorized fixtures, with each available in a rendered page and a structured source where possible.

| Unit | Matched conditions | Required claims |
| --- | --- | --- |
| Line or scatter plot | Crop only vs crop plus preceding prose; known backing data vs image extraction; trend vs precise measurement reading | Axis quantities, scale/units, legend bindings, supported comparison or trend, uncertainty for visual estimates |
| Table | Whole table vs selected cells with row and column headers; target-only vs preceding text; concise comparison vs reconstruction | Header-to-cell links, units, selected values, aggregation or denominator/conditioning |
| Mathematical graph / diagram | Same topology under two edge semantics; graphical reconstruction vs semantic explanation | Nodes, directed edges, labels, stipulated edge meaning, active assumptions |
| Scientific figure or multi-panel diagram | Figure and original caption vs added preceding mention text; panel-specific vs whole-object description | Panel identity, visual structure, observed features, caption claims and locators |

### Concrete transfer comparisons

1. Object acquisition: locate the object and its caption, choose the correct label and extract the structured data or visual relationships where possible. Record confidence/status, page and bounding boxes. Keep actual accessible structure and the visual raster as separate evidence.
2. Context selection: compare target alone, preceding prefix and relevant earlier figure mentions. Preserve the scope of mathematical claims. Use adjacent following prose for editorial cohesion only.
3. Meaning and claims: normalize region-linked claims (axis definition, cell value, direction, trend, comparison, graph edge, inference), distinguish observed from derived quantities and explicitly hypothesized domain interpretation.
4. Reading profile: hold object and purpose constant while varying visual access, prior knowledge and requested detail. Use an audible “Figure one.”, “Graph one.” (where source calls it a graph) or “Table one.” with the verified label. Compare compact overview, precise verbal reconstruction and source-linked guidance.
5. Presentation: hold the actual description fixed and compare an inline prose insertion, an attached object description and localized/synchronized guidance. Keep a clean text-only export and review representation. Source tagging and reader playback tests belong to M04.
6. Automatic verification: deterministic checks of numbers/units, cell/header mapping, edges and claims against backing data or typed structure. Semantic verification uses a separate model call, bounded repair or withholding; no mandatory human operational gate. Independent assessors may score the research outputs separately.

## Expected evidence and evaluation

Use claim-level reference units recorded before the model run. Distinguish exact values from estimates and observable features from domain hypotheses. Count support, omission, distortion and appropriate deferral. Hold out assessment questions and reference claims from the generator. Compare extraction loss, context dependencies, reader-goal fit, coherence with surrounding prose, actual model reasoning effort and output length. A later participant study can compare takeaways, reconstruction, lookup, proof or inference questions and task time. For visual readers, test whether guidance changes the noticed feature or takeaway. Human assessment is research measurement, not an approval gate.

## Further literature and prerequisite

[Visual annotation literature map](../../../../literature/visual-annotation.md). Key adjacent resources cover semantic content levels, accessible data navigation, contextual figure captioning, controlled table descriptions, chart-to-text accuracy and document description placement.

First make the existing M02-E06 model routing measurable on formulas. Retain the same region/provenance and reader-profile contract for the E07 pilot, adding object-specific data structures and claim types as the cases require.

No new visual extraction, captioning provider, learner study or PDF tagging test has been executed for E07.

[Back to M02 interim results](../../interim-results.md) · [Experiment register](../README.md)
