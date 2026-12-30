# Local verbalizer core

A small, deterministic M01 prototype demonstrates how preceding definitions can change the linear reading of an otherwise identical expression. It returns an explicit transcript suitable for inspection or local synthesis. The active [M02 mathematical document-to-text milestone](../milestones/02-math-to-text/README.md) uses this implementation as an exploratory baseline while investigating a richer, grounded transcript contract.

## MathCAT structural narration

[M02-E08](../milestones/02-math-to-text/experiments/M02-E08-mathcat-structure/README.md) integrates the existing pinned native MathCAT harness through [mathcat.py](mathcat.py). Pass complete MathML to get a real deterministic structural speech string. It preserves engine punctuation and pronunciation spellings for inspection.

```sh
make m02-mathcat
```

```python
from core.mathcat import MathCAT

engine = MathCAT()
print(engine.speak("<math><mfrac><mn>1</mn><mi>x</mi></mfrac></math>"))
```

Set `MATHCAT_BINARY` to an existing compatible binary when the Cargo build lives elsewhere. The command-line entry point `python3 -m core.mathcat` reads MathML from standard input or an optional file. The adapter supports both SimpleSpeak and ClearSpeak, validates XML, and raises on failed engine calls. Structural speech is available as a baseline for the contextual transformation. The acquisition of MathML from arbitrary PDFs and automatic semantic grounding remain separate work.

## Model calls

[codex_exec.py](codex_exec.py) runs one isolated Codex CLI call and returns a [run record](run-record.schema.json) with prompt, raw response, usage, latency and status. E09, E10 and E11 use it. Records made before it was introduced lack `raw_text` in E09 and E10.

## Try the literal reader

From the repository root, the same source always gives the same reading in a given language:

```python
from core.verbalizer import literal

print(literal("|A|=3", "en"))
# vertical bar capital A vertical bar equal sign 3

print(literal("|A|=3", "de"))
# senkrechter Strich grosses A senkrechter Strich Gleichheitszeichen 3
```

The baseline names glyphs and marks isolated upper- and lowercase ASCII letters. Word tokens and numbers remain in their written form for speech synthesis. It uses no document context.

## Try the context resolver

From the project root, using Python 3.9+:

```python
from core.verbalizer import contextual

case = {
    "input": {"format": "latex", "text": "|A|=3"},
    "context": {
        "prior": {"en": "A is a finite set."},
        "neighboring": {"en": "We obtain the following value."},
    },
}

print(contextual(case, "en", "none"))
# ('A between vertical bars equals 3. The meaning of the bars is ambiguous.',
#  'bar-ambiguous')

print(contextual(case, "en", "prior"))
# ('The cardinality of A is 3.', 'bar-cardinality')
```

The second return value records which rule or fallback was selected.

## Components

| Function in [verbalizer.py](verbalizer.py) | Purpose |
| --- | --- |
| `literal(source, language)` | Speak tokens and explicit glyph names, including letter case. |
| `scoped_context(item, language, scope)` | Select no text, neighboring text or prior plus neighboring text. |
| `contextual(item, language, scope, structural=None)` | Resolve a limited set of mathematical and programming expressions from source syntax and context, otherwise use a structural or literal fallback. |

Supported rules include simple barred quantities, kernel/image direct sums, rank-nullity, ordinary subspace sums and the JavaScript Set/spread idiom. German inputs can use a localized source string where the corpus supplies one.

## How context changes the output

```mermaid
flowchart TD
    A["Source expression and permitted preceding text"] --> B["Recognize limited syntax patterns"]
    B -->|"Barred quantity"| C{"Unique meaning cue?"}
    C -->|Yes| D["Explicit cardinality, determinant or absolute-value reading"]
    C -->|No| E["Retain bars and state ambiguity"]
    B -->|"Other recognized pattern"| F["Pattern-specific spoken transcript"]
    B -->|"No matching rule"| G{"Structural reading available?"}
    G -->|Yes| H["MathSpeak fallback"]
    G -->|No| I["Literal fallback"]
    D --> J["Transcript and decision"]
    E --> J
    F --> J
    H --> J
    I --> J
```

The diagram follows the current `contextual` function. Each path returns the text and a decision label. 🤖 Diagram authored by Codex (OpenAI).

## Limits and evaluation

Keyword cues do not reliably handle negation, scope shadowing or irrelevant mentions. The rule provider was developed against the same corpus used for evaluation. Its controlled results demonstrate context responsiveness within those examples. Arbitrary notation and complete proof interpretation require broader analysis.

Run the [common benchmark](../benchmarks/README.md) using `make benchmark` from the repository root. The core itself uses only the standard library. For cases and reference readings, see the [corpus](../corpus/README.md).

[Back to project overview](../README.md)

🤖 AI author: Codex (OpenAI).
