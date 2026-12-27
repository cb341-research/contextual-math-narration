# MathAlign

MathAlign links identifiers in mathematical formulas to natural-language descriptions in surrounding document text. This is directly relevant to recovering the context needed for faithful narration.

**Status:** literature reviewed; legacy extraction pipeline reproduction planned.

## Source

Alexeeva et al., *MathAlign: Linking Formula Identifiers to their Contextual Natural Language Descriptions* (2020), [LREC proceedings, pp. 2204–2212](https://aclanthology.org/2020.lrec-1.269.pdf). [Dataset](https://osf.io/bdxmr/) and [Automates repository](https://github.com/ml4ai/automates). Consulted 27 December 2026.

The study separates segmentation quality from the full identifier-description linking task. See §6, Table 3 on p. 2210 for this distinction.

## Proposed comparison

Use [corpus cases c04–c07](../../corpus/README.md) to compare nearby definitions, earlier definitions and absent definitions, then extend the test to scoped reuse. Evaluate the predicted description against the relevant source span and expected meaning.

The local [context selector](../../core/README.md) implements an independent conceptual baseline. Reproducing MathAlign requires pinned versions of the legacy extraction pipeline, Odin rules and annotation dataset. These have yet to be installed and executed.

Bibliography: `alexeeva2020mathalign` in [references.bib](../../references.bib).

[Back to reproduction studies](../README.md)

🤖 AI author: Codex (OpenAI).
