#!/usr/bin/env python3
"""Execute two MathCAT speech styles, retain the source and generate a reading comparison.
AI author: Codex (OpenAI)."""
import argparse
import html
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3]))
from core.mathcat import MathCAT, STYLES

PAPER = "https://doi.org/10.1007/s10649-025-10394-0"
DEMO = "https://daisy.github.io/MathCATDemo/"


def math(body):
    return '<math xmlns="http://www.w3.org/1998/Math/MathML" display="block">' + body + "</math>"


def fraction(numerator, denominator):
    return f"<mfrac><mrow>{numerator}</mrow><mrow>{denominator}</mrow></mfrac>"


def case(identifier, source, body, context, reading, hint, assessment):
    return dict(id=identifier, source=source, mathml=math(body), context=context,
                authored_reading=reading, optional_hint=hint, assessment=assessment)


def fixtures():
    minus = "<mo>−</mo>"
    plus = "<mo>+</mo>"
    equal = "<mo>=</mo>"
    one = "<mn>1</mn>"
    x = "<mi>x</mi>"
    n = "<mi>n</mi>"
    a = "<mi>a</mi>"
    b = "<mi>b</mi>"
    c = "<mi>c</mi>"
    f2 = fraction(one, n + plus + "<mn>2</mn>")
    f3 = fraction(one, n + plus + "<mn>3</mn>")
    group = fraction(one, "<mn>4</mn>") + minus + fraction(x, x + minus + one)
    paren = "<mo>(</mo>" + group + "<mo>)</mo>"
    task = "Declared reader goal: audio-only, reconstruct the equation independently; mathematical familiarity: beginning algebra; detail: explicit grouping. Optional hints are requested separately."
    bars = '<mrow><mo>|</mo><mi>A</mi><mo>|</mo></mrow><mo>=</mo><mn>3</mn>'
    yield case("quadratic", "MathCAT demo default quadratic formula; user supplied",
               x + equal + fraction(minus + b + "<mo>±</mo><msqrt><mrow><msup>" + b +
               "<mn>2</mn></msup>" + minus + "<mn>4</mn>" + a + c +
               "</mrow></msqrt>", "<mn>2</mn>" + a),
               "Declared context: a, b and c are real coefficients of a quadratic equation; a is nonzero. Reader goal: audio-only, reconstruct the formula; familiarity: beginning algebra; detail: explicit grouping.",
               "X equals a fraction. Its numerator is negative b, plus or minus the square root of the quantity b squared minus four times a times c. Its denominator is two times a.",
               "The plus and minus choices describe two candidate roots. Real roots exist when the quantity inside the square root is nonnegative.",
               "The spoken structure retains the fraction and root scopes. The coefficient condition and real-root condition depend on declared context or mathematical inference. The engine's phonetic spelling ‘eigh’ and digits are intended for speech synthesis; the authored reading uses ordinary text.")
    yield case("figure-a", "Maffia et al. (2025), Fig. 1, first equation; Fig. 2 A",
               one + minus + f2 + minus + "<mo>(</mo>" + one + minus + f2 + "<mo>)</mo>" + equal + fraction(one, "<mn>110</mn>"),
               task,
               "One minus the fraction one over the quantity n plus two, minus the entire quantity one minus the fraction one over the quantity n plus two, equals one over one hundred and ten.",
               "The expression being subtracted is the same as the expression before the subtraction.",
               "The hint calls attention to identical groups; it is a derived observation. For n different from negative two the first side is zero, so there is no solution. Giving that conclusion would change an independent solving task.")
    yield case("figure-c", "Maffia et al. (2025), Fig. 1, second equation; Fig. 2 C",
               one + minus + f3 + minus + one + plus + f3 + equal + fraction(one, "<mn>72</mn>"),
               task,
               "One minus the fraction one over the quantity n plus three, minus one, plus the fraction one over the quantity n plus three, equals one over seventy-two.",
               "Look for pairs of terms that undo one another.",
               "Recognizing opposite terms demands algebraic structure sense beyond reading fraction boundaries. For n different from negative three the first side is zero; no solution exists.")
    yield case("figure-y", "Maffia et al. (2025), Fig. 1, third equation; Fig. 2 Y",
               paren + minus + x + equal + "<mn>6</mn>" + plus + paren,
               task,
               "The quantity one quarter minus the fraction x over the quantity x minus one, all minus x, equals six plus the quantity one quarter minus the fraction x over the quantity x minus one.",
               "Find the common quantity on both sides of the equality.",
               "The repeated grouped quantity can be subtracted from both sides, provided x is not one. This leaves negative x equals six, hence x equals negative six. The source brackets help expose the group.")
    yield case("figure-x", "Maffia et al. (2025), Fig. 1, fourth equation; Fig. 2 X",
               group + minus + x + equal + "<mn>5</mn>" + plus + paren,
               task,
               "One quarter minus the fraction x over the quantity x minus one, minus x, equals five plus the entire quantity one quarter minus the fraction x over the quantity x minus one.",
               "Can you identify a quantity on the first side equivalent to the bracketed quantity on the second?",
               "The first side has no enclosing brackets around the repeated expression. Recognizing the same additive structure is an algebraic judgment. With x different from one the equation reduces to negative x equals five; x equals negative five.")
    yield case("bars-unresolved", "Original M01 intent probe; no supplied definition", bars,
               "Declared reader goal: audio-only, meaning; familiarity: unknown; detail: concise. No preceding mathematical definition.",
               "Capital A between vertical bars equals three. The meaning of the bars is unresolved.",
               None,
               "Engine speech chooses a default interpretation. The source evidence does not support that commitment.")
    yield case("bars-set", "Original matched intent probe; set context",
               '<mrow intent="cardinality($a)"><mo>|</mo><mi arg="a">A</mi><mo>|</mo></mrow><mo>=</mo><mn>3</mn>',
               "Earlier statement: A is a finite set. Declared reader goal: audio-only, meaning; familiarity: beginning algebra; detail: concise.",
               "The set A contains three elements.",
               None,
               "The supplied preceding definition licenses cardinality. The tested intent annotation is authored, with no automatic inference claim.")
    yield case("bars-matrix", "Original matched intent probe; determinant context",
               '<mrow intent="determinant($a)"><mo>|</mo><mi arg="a">A</mi><mo>|</mo></mrow><mo>=</mo><mn>3</mn>',
               "Earlier statement: A is a square matrix and the bars denote its determinant. Declared reader goal: audio-only, meaning; familiarity: linear algebra; detail: concise.",
               "The determinant of A equals three.",
               None,
               "Identical visible bars can support a different interpretation. The explicitly defined notation licenses the authored intent.")


def validate(report):
    schema = json.loads((HERE / "results.schema.json").read_text())
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(report)
    expected = list(fixtures())
    actual = report["cases"]
    assert len(actual) == len(expected)
    for record, fixture in zip(actual, expected):
        assert {key: record[key] for key in fixture} == fixture
        assert [result["style"] for result in record["engine_outputs"]] == list(STYLES)
        assert all(result["status"] == "ok" for result in record["engine_outputs"])
    assert "end fraction" in actual[0]["engine_outputs"][0]["transcript"]
    assert "cardinality" in actual[-2]["engine_outputs"][1]["transcript"]
    assert "determinant" in actual[-1]["engine_outputs"][1]["transcript"]


def render(report):
    e = html.escape
    groups = {
        "quadratic": ("1. Nested mathematical structure", "Quadratic formula"),
        "figure-a": ("2. Algebraic structure sense", "Equation A"),
        "figure-c": (None, "Equation C"),
        "figure-y": (None, "Equation Y"),
        "figure-x": (None, "Equation X"),
        "bars-unresolved": ("3. Context-dependent notation", "Unresolved meaning"),
        "bars-set": (None, "Set context"),
        "bars-matrix": (None, "Matrix context"),
    }
    sections = []
    for record in report["cases"]:
        group, label = groups[record["id"]]
        if group:
            sections.append(f'<h2>{e(group)}</h2>')
        speeches = "".join(
            f'<div class="reading-row"><dt>{e(output["style"])}</dt>'
            f'<dd><blockquote>{e(output["transcript"] or output["error"])}</blockquote></dd></div>'
            for output in record["engine_outputs"]
        )
        hint = (f'<details><summary>Optional algebra hint</summary><p>{e(record["optional_hint"])}</p></details>'
                if record["optional_hint"] else "")
        sections.append(f"""<section id="{e(record['id'])}">
<h3>{e(label)}</h3>
<figure>
<div class="formula">{record['mathml']}</div>
<figcaption>{e(record['source'])}</figcaption>
</figure>
<dl class="readings">
{speeches}
<div class="reading-row"><dt>Reader-aware</dt><dd><blockquote>{e(record['authored_reading'])}</blockquote></dd></div>
</dl>
<details><summary>Reader context and task</summary><p>{e(record['context'])}</p></details>
{hint}
<details><summary>Research assessment (may reveal solutions)</summary><p>{e(record['assessment'])}</p></details>
<details><summary>Exact MathML passed to the engine</summary><pre>{e(record['mathml'])}</pre></details>
</section>""")
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Structural speech and algebraic structure sense — M02-E08</title>
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='8' fill='%23222222'/%3E%3Ctext x='32' y='47' fill='white' text-anchor='middle' font-size='44'%3EΣ%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="../../../../docs/templates/academic-article.css">
</head><body>
<header>
<h1>Structural speech and algebraic structure sense</h1>
<p>MathCAT as a baseline for contextual mathematical transcription</p>
<p>Dani Bengl (research direction)<br>Codex (OpenAI) (AI author)<br>M02-E08 · 30 December 2026</p>
<p class="screen-only"><a href="comparison.pdf">Academic PDF</a> · <a href="README.md">Experiment record</a></p>
</header>
<main>
<div class="abstract"><h2>Abstract</h2>
<p>Sixteen local MathCAT 0.7.2 calls compare SimpleSpeak and ClearSpeak across eight MathML inputs. The comparisons retain engine pronunciation spellings and punctuation. Reader-aware readings are authored candidates. Hints and solution assessments can be opened independently.</p></div>
<nav aria-label="Contents"><ol>
<li><a href="#quadratic">Nested mathematical structure</a></li>
<li><a href="#figure-a">Algebraic structure sense</a></li>
<li><a href="#bars-unresolved">Context-dependent notation</a></li>
</ol></nav>
{''.join(sections)}
<h2>References</h2>
<p>Maffia, A., Manolino, C., and Miragliotta, E. (2025). There is more to algebra than meets the eye: the case of blindness. <i>Educational Studies in Mathematics</i>, 119(1), 63–77. <a href="{PAPER}">DOI: 10.1007/s10649-025-10394-0</a>.</p>
<p>Soiffer, N., and MathCAT contributors. MathCAT 0.7.2. <a href="{DEMO}">Official interactive demo</a>. <a href="https://daisy.github.io/MathCAT/users.html">User guide</a>.</p>
</main>
<footer><a href="results.json">Exact MathML and recorded transcripts</a> · <a href="comparison.typ">Typst source</a></footer>
</body></html>
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--binary", type=Path)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--render-only", action="store_true", help="Regenerate HTML from recorded results without rerunning MathCAT")
    args = parser.parse_args()
    if args.check or args.render_only:
        report = json.loads((HERE / "results.json").read_text())
        validate(report)
        if args.render_only:
            (HERE / "index.html").write_text(render(report))
        else:
            assert (HERE / "index.html").read_text() == render(report)
        print("Validated M02-E08 results, fixture identities and HTML.")
        return
    engine = MathCAT(args.binary)
    report = {"attribution": "Codex (OpenAI), AI author; MathCAT by Neil Soiffer and contributors",
              "engine_version": engine.version, "language": "en",
              "cases": []}
    for record in fixtures():
        outputs = []
        for style in STYLES:
            try:
                transcript = engine.speak(record["mathml"], language="en", style=style)
                outputs.append(dict(style=style, status="ok", transcript=transcript, error=None))
            except RuntimeError as error:
                outputs.append(dict(style=style, status="error", transcript=None, error=str(error)))
        report["cases"].append(dict(record, engine_outputs=outputs))
    (HERE / "results.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    (HERE / "index.html").write_text(render(report))
    validate(report)
    print(f"Executed {len(report['cases']) * len(STYLES)} local MathCAT calls.")


if __name__ == "__main__":
    main()
