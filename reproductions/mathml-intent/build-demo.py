#!/usr/bin/env python3
"""Build a static, inspectable experiment table from recorded runs. AI author: Codex (OpenAI)."""
import html
import json
from pathlib import Path

root = Path(__file__).resolve().parent
fixtures = json.loads((root / "fixtures.json").read_text())["cases"]
sre = json.loads((root / "sre-results.json").read_text())["results"]
mathcat = json.loads((root / "mathcat-results.json").read_text())["results"]
escape = html.escape

def transcript(rows, language, style, case):
    match = next(r for r in rows if r["language"] == language and r["style"] == style and r["case_id"] == case)
    return escape(match["transcript"] or match["status"])

parts = [
    '<!doctype html><html lang="en"><head><meta charset="utf-8">',
    '<meta name="viewport" content="width=device-width, initial-scale=1">',
    '<title>MathML author intent comparison</title><link rel="icon" href="../../demos/favicon.svg">',
    '<link rel="stylesheet" href="../../demos/style.css"></head><body>',
    '<header><h1>MathML author intent</h1><p>One visible expression, several explicitly annotated meanings.</p>',
    '<nav><a href="README.md">Experiment notes</a><a href="../../demos/index.html">Main demo</a></nav></header>',
    '<p>Both speech engines receive the same glyphs. The annotation changes the intended mathematical reading.</p>',
]
for language, label in (("en", "English"), ("de", "German")):
    parts.append(f'<section class="panel"><h2>{label}</h2><div class="table-wrap"><table><thead><tr><th>Intent / visual input</th><th>MathCAT ClearSpeak</th><th>MathCAT SimpleSpeak</th><th>SRE ClearSpeak default</th></tr></thead><tbody>')
    for fixture in fixtures:
        case = fixture["id"]
        expression = fixture["mathml"]
        parts.append(f'<tr><th>{escape(case)}<p>{expression}</p><details><summary>MathML source</summary><pre>{escape(expression)}</pre></details></th>')
        for rows, style in ((mathcat, "ClearSpeak"), (mathcat, "SimpleSpeak"), (sre, "default")):
            parts.append(f'<td>{transcript(rows, language, style, case)}</td>')
        parts.append('</tr>')
    parts.append('</tbody></table></div><h3>Native ClearSpeak preferences on the unannotated expression</h3><dl>')
    for style in ("AbsoluteValue_Cardinality", "AbsoluteValue_Determinant"):
        parts.append(f'<dt>{escape(style)}</dt><dd>{transcript(sre, language, style, "unannotated")}</dd>')
    parts.append('</dl></section>')
parts.append('<footer>🤖 AI author: Codex (OpenAI). All transcripts are recorded engine outputs; see the experiment README for provenance, versions and limitations.</footer></body></html>')
(root / "index.html").write_text("\n".join(parts) + "\n")
