# AI transcript review (selected cases)

🤖 Codex (OpenAI), AI reviewer. Based on the recorded benchmark transcripts and corpus reference candidates, 27 December 2026. The review is qualitative and intentionally samples instructive cases. Independent human review and audio comprehension testing are pending.

Rubric for an expected element: **P** preserved (explicit or unambiguously expressed), **O** omitted, **D** distorted (including invented meanings), **U** unresolved but signaled, **?** difficult to determine from the transcript. **N/A** means unsupported input. Review the current formula claim together with available preceding discourse. Hypotheses that were voiced earlier can remain available to the listener, but an isolated standalone transcript must include them.

| Case / element | ClearSpeak EN | ClearSpeak DE | Contextual, prior EN | Contextual, prior DE | Evidence |
|---|---|---|---|---|---|
| c01 — direct sum | ? | ? | P | P | "circled plus" / "eingekreistes Plus" name a glyph; contextual explicitly uses direct sum. |
| c01 — image of T | D | D | P | P | ClearSpeak reads imaginary T / Imaginärteil. The contextual reading says image / Bild. |
| c04 — cardinality equals 3 | D | D | P | P | ClearSpeak assigns absolute value / Betrag. Earlier contextual definition supplies cardinality / Mächtigkeit. |
| c05 — determinant equals 3 | D | D | P | P | The same formula is read as absolute value by ClearSpeak; preceding prose supplies determinant / Determinante. |
| c06 — absolute value equals 3 | P | P | P | P | Both readings resolve the magnitude in this context. |
| c07 — ambiguity retained | D | D | U | U | Contextual output retains the bars and explicitly marks their meaning as ambiguous. ClearSpeak commits to a meaning. |
| c08 — universal before existential, both over reals | P | P | P | P | Quantifier order and double-struck R survive. Structural transcript is wordier than the candidate semantic reading. |
| c10 — nested fraction grouping | ? | ? | P | P | ClearSpeak says numerator 1, denominator 1 plus x over 2. Scope can be understood but grouping may be ambiguous orally. MathSpeak fallback names nested fraction boundaries explicitly. |
| c11 — first occurrence order and duplicate removal | N/A | N/A | P | P | SRE accepts LaTeX only in this harness. A narrow deterministic code pattern states distinct values in first occurrence order. |
| c17 — inner propositional distributivity | P | D | P | P | German ClearSpeak leaves out B and C membership in both disjuncts, whereas MathSpeak fallback preserves them. |

The review examines specified elements, not full proof-equivalence or standalone hypothesis preservation. The pattern-based contextual system was written against this exploratory corpus. Its favorable results on targeted cases therefore provide evidence of feasibility and expose baseline errors, without an unbiased generalization estimate.

## Intelligibility follow-up

The source expressions and recorded transcripts are sufficient to design a listening study. For c10, ask a listener to write the numerator and denominator. For c08/c09, ask what is chosen first and what quantifier has scope over the comparison. For c17, ask which proposition follows in each direction. For c11, test an array with a repeated early value and ask for the resulting order. Keep human ratings, objective reconstruction and latency separate. No human listening results are available in the first iteration.
