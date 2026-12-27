#!/usr/bin/env python3
"""Summarize recorded runs for a PDF and SVG. AI author: Codex (OpenAI)."""
import collections
import html
import json
from pathlib import Path
from statistics import mean

root = Path(__file__).resolve().parents[1]
cases = json.loads((root / "corpus/cases.json").read_text())["cases"]
raw = json.loads((root / "benchmarks/results.json").read_text())
groups = collections.defaultdict(list)
for row in raw["results"]:
    groups[(row["method"], row.get("scope", "none"), row["language"])].append(row)
summary = []
for (method, scope, lang), rows in sorted(groups.items()):
    produced = [r for r in rows if r.get("status") == "ok" and r.get("transcript")]
    counts = [r["words"] for r in produced if isinstance(r.get("words"), (int, float))]
    timings = [r["elapsed_ms"] for r in rows if isinstance(r.get("elapsed_ms"), (int, float))]
    summary.append({"method": method, "scope": scope, "language": lang, "outputs": len(produced),
                    "attempts": len(rows), "mean_words": round(mean(counts), 1) if counts else None,
                    "mean_ms": round(mean(timings), 3) if timings else None})
report = {"attribution": "Codex (OpenAI), AI author", "case_count": len(cases), "run_count": len(raw["results"]), "summary": summary}
(root / "reports/summary.json").write_text(json.dumps(report, indent=2) + "\n")
visible = [g for g in summary if g["mean_words"] is not None]
max_words = max([g["mean_words"] for g in visible] + [1])
width, height = 800, 80 + 25 * len(visible)
parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
         '<title>Mean words per completed transcript — Codex (OpenAI), AI author</title>',
         '<rect width="100%" height="100%" fill="white"/>',
         '<g font-family="Arial, sans-serif" font-size="13" fill="#203e49">',
         '<text x="10" y="20" font-size="17" font-weight="bold">Mean words per completed transcript</text>']
for i, g in enumerate(visible):
    y = 38 + 25*i
    label = html.escape(f"{g['method']} · {g['scope']} · {g['language']} ({g['outputs']}/{g['attempts']})")
    bar_width = 345 * g["mean_words"] / max_words
    parts.append(f'<text x="10" y="{y+13}">{label}</text><rect x="365" y="{y}" width="{bar_width:.1f}" height="17" fill="#247368"/><text x="{372+bar_width:.1f}" y="{y+13}">{g["mean_words"]:.1f}</text>')
parts.append(f'<text x="10" y="{height-13}" font-size="11">Completed outputs / attempts in parentheses. Descriptive measurement. AI author: Codex (OpenAI).</text></g></svg>')
(root / "benchmarks/word-count.svg").write_text("\n".join(parts) + "\n")

# Plot the actual lexical probe counts separately from transcript length.
# The contextual rules were calibrated on these cases, so the plot is descriptive.
probe_groups = {
    (g["scope"], g["language"]): g
    for g in raw["summary"] if g["method"] == "contextual"
}
probe_scopes = [
    ("none", "No context"),
    ("neighbor", "Neighboring prose"),
    ("prior", "Prior + neighboring prose"),
]
probe_languages = [("en", "EN", "#247368"), ("de", "DE", "#64569a")]
parts = [
    '<svg xmlns="http://www.w3.org/2000/svg" width="800" height="290" viewBox="0 0 800 290">',
    '<title>Targeted lexical probes passed by context scope and language — Codex (OpenAI)</title>',
    '<desc>Counts from authored common-benchmark cases; these are targeted probes, not independent semantic accuracy measures.</desc>',
    '<rect width="100%" height="100%" fill="white"/>',
    '<g font-family="Arial, sans-serif" font-size="13" fill="#203e49">',
    '<text x="15" y="22" font-size="18" font-weight="bold">Targeted lexical probes passed</text>',
    '<text x="15" y="43" font-size="12">Contextual rule provider · recorded common benchmark</text>',
]
bar_width = 320
for i, (scope, label) in enumerate(probe_scopes):
    top = 64 + 62 * i
    parts.append(f'<text x="15" y="{top + 21}">{html.escape(label)}</text>')
    for j, (language, language_label, color) in enumerate(probe_languages):
        group = probe_groups.get((scope, language))
        if group is None or group["probe_total"] == 0:
            continue
        y = top + j * 24
        passed = group["probe_pass"]
        total = group["probe_total"]
        measured_width = bar_width * passed / total
        parts.extend([
            f'<text x="239" y="{y + 14}" font-weight="bold">{language_label}</text>',
            f'<rect x="275" y="{y}" width="{bar_width}" height="18" fill="#e7ebed"/>',
            f'<rect x="275" y="{y}" width="{measured_width:.1f}" height="18" fill="{color}"/>',
            f'<text x="608" y="{y + 14}">{passed}/{total}</text>',
        ])
parts.append('<text x="15" y="266" font-size="12">Calibrated development examples; lexical checks only. AI author: Codex (OpenAI).</text></g></svg>')
(root / "benchmarks/context-probes.svg").write_text("\n".join(parts) + "\n")
