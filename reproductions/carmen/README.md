# CARMEN

CARMEN aims to identify, normalize and verbalize mathematical expressions using sentence-level cues, then reintegrate the spoken form into surrounding prose. Our experiment implements the three-stage concept with a real LaTeX2Text library and independently authored rules.

**Status:** conceptual reimplementation executed locally, 27 December 2026. No upstream CARMEN code was run.

## Source

Joice & Sathya, *Context-Aware Rule-Based Math Expression Normaliser and Verbalizer Using Latex2Text for Enhanced Document Preprocessing* (2025), [publisher PDF](https://arhivzatehnickenauke.com/article/802/pdf), printed pp. 921–922, Tables 1–2 and Figure 3. The three stages are expression detection, symbolic normalization with LaTeX2Text patterns, and contextual verbalization. Exact implementation/version, full dictionary and evaluation data selection were not identified by searching the title and CARMEN with author names and source-code terms.

For the normalization stage, this experiment uses the independent upstream Python library [pylatexenc v2.10](https://github.com/phfaist/pylatexenc/tree/v2.10), Philippe Faist, MIT license. The source commit is 4acd5adbe634b8b51f71cb6d09680e6eb4df638a, tag v2.10, 6 April 2021. The paper does not specify a pylatexenc version; this is our pinned implementation choice. Retrieved 14 library files through the GitHub connector because PyPI DNS had previously failed, and verified all Git blob hashes against the tree metadata. [dependency-provenance.json](dependency-provenance.json) records exact hashes. No upstream package files are redistributed in this repo.

## Run

Python 3.9.6. The only third-party Python dependency is pinned in [requirements.txt](requirements.txt). From the repository root:

```sh
python3 -m venv /tmp/carmen-experiment
/tmp/carmen-experiment/bin/python -m pip install -r reproductions/carmen/requirements.txt
/tmp/carmen-experiment/bin/python reproductions/carmen/reproduce.py
# Actual run using the recovered local package source:
PYTHONPATH=/private/tmp/carmen-pylatexenc-2.10 python3 reproductions/carmen/reproduce.py
```

The code identifies inline dollar math, bracket display math and equation blocks by regex, records the actual output of LatexNodes2Text, selects a limited bilingual speech template, and reinserts the result. Explicitly ambiguous expressions keep a warning; detected normalization loss keeps the original expression for a future structured renderer.

```mermaid
flowchart LR
    A["Prose + delimited LaTeX"] --> B["Regex extraction"]
    B --> C["pylatexenc 2.10"]
    C --> D["Inspect normalized form"]
    E["Allowed preceding prose"] --> F["Limited context-sensitive rules"]
    D --> F
    F --> G["Spoken reading or ambiguity"]
    D --> H["Defer detected structure loss"]
    G --> I["Reintegrate"]
    H --> I
```

## Actual results

The test uses six cases selected from the common corpus (c01, c04–c07, c10), seven expression families from Table 2 instantiated as short formulas, and two authored function/application disambiguation cases. Each of the 15 formulas was processed in English and German with no context and with preceding context.

| Scope (per language) | Transcribed | Explicit ambiguity | Deferred |
| --- | ---: | ---: | ---: |
| No context | 7/15 | 6/15 | 2/15 |
| Prefix context | 12/15 | 1/15 | 2/15 |

Examples from [output.json](output.json):

| Source | Actual normalized text | Rule outcome |
| --- | --- | --- |
| `\frac{a}{b}` | `a/b` | a divided by b |
| `\|A\|=3` with cardinality definition | `\|A\|=3` | the cardinality of A equals 3 |
| Same bars, no definition | `\|A\|=3` | explicitly ambiguous |
| `V=\ker(T)\oplus\operatorname{im}(T)` | `V=(T)⊕im(T)` | deferred: kernel operator lost |
| `f(x)=\frac{1}{1+\frac{x}{2}}` | `f(x)=1/1+x/2` | deferred: nested fraction structure lost |

All seven simple pattern families produced text in both languages, and five ambiguities (three barred meanings, two function/product meanings) were resolved with explicit context. These are fixture coverage counts, not judged mathematical accuracy or a replication of the paper's ROUGE evaluation.

🤖 This actual normalization step shows how the proposed preprocessing architecture can lose operators or grouping even before speaking. A robust system should retain the source or a structural representation and detect losses. Our limited context patterns also do not resolve negation or scope changes; they were built against the chosen cases. The official CARMEN scripts and corpus were not located; its exact reported metrics remain unreplicated.

Bibliography: `joice2025carmen`, `faist2021pylatexenc` in [references.bib](../../references.bib).

[Back to reproduction studies](../README.md)

🤖 AI author: Codex (OpenAI). Upstream pylatexenc by Philippe Faist; paper and conceptual architecture by J. Joice and C. Sathya.
