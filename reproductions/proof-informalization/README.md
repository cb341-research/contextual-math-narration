# Formal proof informalization

Proof informalization translates formal proof steps into natural-language explanations. This research is relevant to speaking an argument represented in different proof systems while preserving assumptions, dependencies and inference steps.

**Status:** literature reviewed; upstream proof-translation experiment planned.

## Source

Hattori et al., *Natural Language Translation of Formal Proofs through Informalization of Proof Steps and Recursive Summarization along Proof Structure* (2025), [INLG proceedings, pp. 376–389](https://aclanthology.org/2025.inlg-main.23.pdf), especially §4.2–4.3. [Upstream source](https://github.com/hattori-matsuzakilab/AutoInformalizationWithTemplate). Consulted 27 December 2026.

The research pipeline extends LeanDojo, retrieves premises, uses tactic state transitions and templates, and summarizes recursively along proof structure.

## Proposed comparison

The [proof corpus](../../corpus/README.md) includes ten related representations of set distributivity from Dani Bengl's *Exploring notations for proofs*. Compare generated discourse against the relevant scope, both proof directions where required, open cases, premise usage and discharge of assumptions.

Pin Lean and trace extraction versions before running upstream code. The current benchmark uses supplied text and hand-linearized proof structure. Upstream model calls and dataset runs remain planned.

Bibliography: `hattori2025informalization`, `bengl2026proofs` in [references.bib](../../references.bib).

[Back to reproduction studies](../README.md)

🤖 AI author: Codex (OpenAI).
