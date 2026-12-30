# M02-E10 — Mathematical object classification and hybrid routing

**Status:** executed a 19-case synthetic development pilot. Two actual Codex batch calls compare monolithic classification and tool-assisted classification. A third, conditional routing policy is evaluated by replaying the recorded results. The wider document-to-transcript pipeline and held-out evaluation remain open.

[Academic report](classification.pdf) · [Exact fixtures, prompts, predictions and measurements](results.json) · [Reproduction code](run.py)

Research direction: Dani Bengl. 🤖 AI author: Codex (OpenAI).

## 1. Research question

Can a reading identify what a mathematical object actually is, rather than producing generic references to formulas? Which classifications can be obtained from presentation structure or inexpensive context methods, and which require more extensive mathematical or discourse reasoning? Compare a mono-model classifier, deterministic tools and a hybrid architecture.

The user proposed labels such as “matrix three” while reading a script about matrices. The important distinction is between four independent properties.

| Property | Example | Evidence |
| --- | --- | --- |
| Source reference | Equation (2), Matrix 3, or unnumbered | Printed source label, document identifier and location |
| Presentation structure | Equation, inequality, matrix display, system of equations, expression | Validated MathML tree or structured source |
| Mathematical meaning and type | Inverse-matrix product, vector, determinant, cardinality, matrix, function | Operator structure, explicit declarations and scoped definitions |
| Discourse role | Definition, example, hypothesis, result, solution, property, proof goal | Earlier context and stated purpose, with appropriate uncertainty |

A matrix display labelled **Matrix 3** can be introduced as “Matrix three. A two-by-two matrix with rows…”. If the author labels the matrix definition Equation (4), preserve that reference. A candidate can say “Equation four. Matrix A is defined by…”. For an unnumbered matrix, “A two-by-two matrix example” gives context without inventing a source label. An internal generated locator is a separate identifier and may be exposed as a tool-assigned navigation marker.

The same equation `x=A^{-1}b` can describe the solution to a system or introduce a vector for a subsequent proof. The cue can therefore be “Equation two. The unique solution…” or “Equation five. We define the vector x…”. The role can inform the sentence implicitly; an additional spoken category label is useful only when it helps orientation and avoids repetition.

A proposed XML addition to the E09 isolated request would encode independently grounded attributes rather than overload a generic formula type.

```xml
<object id="F2" source-label="Equation 2">
  <structure kind="equation"/>
  <meaning kind="inverse-product" output-type="vector"
           evidence="P1 F1 P2" status="supported"/>
  <role kind="solution" evidence="P2" status="supported"/>
  <reader-cue anchor="Equation two." focus="solution for x"/>
</object>
```

The source label is deterministic, the shape is structural, and the meaning and role depend on evidence. Inferred writer intention remains a separate hypothesis. The optional descriptor can be omitted when adjacent prose already identifies the role.

## 2. Executed comparison

The fixtures contain 13 direct examples and six challenge cases added after writing the direct keyword rules (paraphrase, rebinding, negation, implicit exercise, missing convention). Several pairs hold the MathML fixed and vary only the preceding context. The authored labels are development references, not independent gold annotations. The MathML, source labels and context are synthetic. The model prompts exclude expected categories. The following methods were executed or replayed:

- **Structure only.** An XML parser categorizes the outer presentation and records table dimensions. It returns unknown for context-dependent categories. Source cues are deterministic.
- **Context rules.** The same structural parser with deliberately small, explicit context keyword rules. This demonstrates an inexpensive baseline; no supervised model was trained.
- **Mono model.** GPT-6.2-Sol classifies presentation, mathematical subject, meaning, role and source cue directly from the MathML and preceding text.
- **Hybrid model.** The same GPT model receives the tool's shape and source cue and emits only subject, meaning, role and evidence quote. Tool results are retained as authoritative.
- **Routed replay.** A simulated rule-first policy escalates missing categories, scope cues or negation to the recorded hybrid prediction and uses local output for the rest. This routes 7 of 19 cases. It is a retrospective classification replay, not a separately timed model run.

All model calls use the same requested model, low effort and fresh ephemeral read-only Codex CLI sessions. Each batch contains all 19 cases. Exact prompts and schema-constrained outputs are stored in the [result record](results.json). The fixed structure and table dimensions are observed from prepared MathML, not extracted from arbitrary PDFs.

## 3. Results

Accuracy is count of exact reference-category matches. The exact reference subject category was ambiguous on three cases, discussed below. A normalized source cue ignores terminal punctuation and case.

| Method (n = 19) | Shape | Subject | Meaning | Role | Reference cue, normalized |
| --- | ---: | ---: | ---: | ---: | ---: |
| Structure only | 19 | 2 | 2 | 2 | 19 |
| Context rules | 19 | 17 | 16 | 14 | 19 |
| Mono model | 19 | 16 | 19 | 19 | 19 |
| Hybrid model | 19 | 16 | 19 | 19 | 19 |
| Routed replay | 19 | 16 | 19 | 19 | 19 |

On the six added challenges, context rules got 3/6 meanings and 1/6 roles; both model conditions got 6/6 on each. Rules incorrectly take an earlier cardinality convention as still active after rebinding, and interpret a negated assumption as an assumption. Missing keyword cues also cause deferral. The model recovered the contextual differences. The three subject-category disagreements illustrate a requirement for a more precise ontology: bars equated to three support a scalar result even if its operator is unresolved; the subject might refer to the operand or the result. One commutation case did not explicitly state the types of A and B, so the model's unknown subject is defensible. Retain these reference disagreements rather than retrospectively changing the gold labels.

Mono and hybrid both preserved all source reference semantics. The model omitted terminal periods on 17 numbered cues, giving only 2/19 on exact textual formatting despite 19/19 normalized. The tool-rendered cue guarantees the selected boundary punctuation. Every non-null evidence quote returned by the two model conditions occurs in the preceding text. Quote occurrence is a mechanical check rather than proof of adequate semantic support.

| Batch | Seconds | Input tokens | Output tokens |
| --- | ---: | ---: | ---: |
| Mono model | 24.799 | 16,010 | 1,029 |
| Hybrid model | 21.633 | 16,654 | 841 |

One observation per condition with concurrent execution, including startup and service time. Hybrid supplies additional structure and emits fewer fields. This trial does not establish a latency advantage, especially for truly routed or multi-stage pipelines. No live latency was measured for the routed replay.

## 4. Work allocation

| Stage | Deterministic / inexpensive ML option | Escalation criterion |
| --- | --- | --- |
| Locate source object | PDF tags, equation labels, geometric heuristics; layout classifier / detector for untagged or scanned pages | Uncertain reading order, merged objects, extraction errors |
| Structural classification | Parse MathML, AST, operators, fences, dimensions, quantifier binders | Missing or ambiguous structure after acquisition, e.g. a matrix vs a piecewise table |
| Ground symbol declarations | Scoped definition index, regex/type grammar, named-entity or relation extraction model | Rebinding, negation, implicit constraints or domain conventions |
| Mathematical meaning | Explicit MathML intent, typed operators, symbol table, domain rules, CAS or proof checker for formal expressions | Underspecified notation and links across explanations; return unsupported/unknown if evidence is insufficient |
| Discourse classification | Keywords, sparse supervised classifier, small encoder; train from labelled source passages | Context-dependent proof goal vs conclusion, indirect intent, competing purposes |
| Realization | MathCAT structural speech, cue generation, templates for simple resolved cases | Natural-language synthesis, reader-specific guidance and editorial fit |
| Verification | JSON Schema, reference checks, type/dimension checks, symbolic calculation | Independent semantic review for extended or derived claims; bounded repair or withholding |

An LLM is not mathematically necessary for a task simply because it is difficult. The allocation is empirical: measure where a lower-cost method suffices and where contextual reasoning improves correctness or useful coverage. A simple supervised model would require labelled data and independent tests. Retrieval and explicit types can reduce how much contextual reasoning a larger model must perform.

## 5. Mono versus hybrid document-to-text

| Criterion | Mono-model method | Hybrid method |
| --- | --- | --- |
| Context | Jointly considers formula, types, role, interpretation and prose | Explicit fields and evidence retrieval; can preserve them between stages |
| Engineering | One call and one output contract, few handoffs | More contracts, acquisition/grounding dependencies, possible cascaded errors |
| Reliability | May integrate information across levels; inconsistent output or reference formatting possible | Deterministic source labels and structure; wrong upstream decisions can restrict interpretation |
| Cost and latency | One model call per target or batch; potentially large prompt and output | Route only unresolved work, reuse cached extraction and structure; sequential LLM stages can increase latency |
| Evaluation | Compare final claims and full trace if available | Diagnose structure, meaning, role and realization independently |
| Fallback | Explicit uncertain or withheld output | Retain validated structure and source cue, escalate or withhold unsupported meaning |

Test both end-to-end, with the same document targets and reader goals. Score classification and transcript fidelity separately. A good label does not ensure a useful natural-language reading. Measure total latency, token usage, coverage, error propagation and reconstruction accuracy on a held-out set. Compare a single joint model, tool-assisted joint model, and a genuinely executed routed pipeline, with repeated timings. Use abstention as a valid result, and preserve provenance of any generated descriptor.

## 6. Reproduce

```sh
make m02-classification
python3 milestones/02-math-to-text/experiments/M02-E10-object-classification/run.py \
  --live --model gpt-6.2-sol --output /tmp/m02-e10-replicate.json
```

The first command validates stored evidence and rebuilds the academic report without model calls. The second requires an authenticated Codex CLI and makes two synthetic-model requests. Every input, output schema and latency record is retained in the new result file. The companion [schema](results.schema.json) validates the record. No data was transmitted from a private source document. The runner also supports an inexpensive local-only condition (omit `--live`).

[Milestone overview](../../README.md) · [Experiment register](../README.md)
