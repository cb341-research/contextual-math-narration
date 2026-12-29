#!/usr/bin/env python3
"""Render original mathematical pictures for the M02 example atlas.

AI author: Codex (OpenAI). The graph and plot use the explicit mathematical
data in examples.json. Figure text matches the atlas typography. User-provided screenshots are preserved as supplied.
"""
import json
import math
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "milestones/02-math-to-text/examples"
CASES = {case["id"]: case for case in json.loads((ROOT / "examples.json").read_text())["cases"]}
FIGURES = ROOT / "figures"
# Convert document point sizes to the 600-unit SVG view box at 130 mm width.
LABEL_SIZE = 11 * 600 / (130 * 72 / 25.4)
CREDIT_SIZE = 9 * 600 / (130 * 72 / 25.4)


def diamond(graph):
    positions = {"A": (93, 102), "B": (300, 45), "C": (300, 159), "D": (507, 102)}
    elements = ['<svg xmlns="http://www.w3.org/2000/svg" width="600" height="216" viewBox="0 0 600 216">',
                '<rect width="600" height="216" fill="white"/>',
                '<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#555555"/></marker></defs>']
    for edge in graph["edges"]:
        start, end = edge["from"], edge["to"]
        x1, y1 = positions[start]
        x2, y2 = positions[end]
        dx, dy = x2 - x1, y2 - y1
        length = (dx * dx + dy * dy) ** .5
        pad = 29 / length
        ax, ay = x1 + dx * pad, y1 + dy * pad
        bx, by = x2 - dx * pad, y2 - dy * pad
        elements.append(f'<line x1="{ax:.2f}" y1="{ay:.2f}" x2="{bx:.2f}" y2="{by:.2f}" stroke="#555555" stroke-width="2.5" marker-end="url(#arrow)"/>')
    for node in graph["nodes"]:
        x, y = positions[node]
        elements.extend([f'<circle cx="{x}" cy="{y}" r="26" fill="#f2f2f2" stroke="#222222" stroke-width="2"/>',
                         f'<text x="{x}" y="{y+7}" text-anchor="middle" font-family="New Computer Modern" font-size="{LABEL_SIZE:.4f}" font-style="italic" fill="#000000">{node}</text>'])
    elements.append(f'<text x="590" y="208" text-anchor="end" font-family="New Computer Modern" font-size="{CREDIT_SIZE:.4f}" fill="#000000">AI-authored figure · Codex (OpenAI)</text></svg>')
    return "\n".join(elements)


def plot(spec):
    assert spec["function"]["kind"] == "power"
    exponent = spec["function"]["exponent"]
    xmin, xmax = spec["domain"]["minimum"], spec["domain"]["maximum"]
    ymin, ymax = spec["display_y_range"]["minimum"], spec["display_y_range"]["maximum"]
    width, height = 600, 270
    left, right, top, bottom = 75, 550, 18, 225

    def x(value):
        return left + (value - xmin) / (xmax - xmin) * (right - left)

    def y(value):
        return bottom - (value - ymin) / (ymax - ymin) * (bottom - top)

    items = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
             f'<rect width="{width}" height="{height}" fill="white"/>']
    for tick in range(math.ceil(xmin), math.floor(xmax) + 1):
        items.append(f'<line x1="{x(tick)}" x2="{x(tick)}" y1="{top}" y2="{bottom}" stroke="#dddddd" stroke-width="1"/>')
        items.append(f'<text x="{x(tick)}" y="{bottom+19}" text-anchor="middle" font-family="New Computer Modern" font-size="{LABEL_SIZE:.4f}" fill="#000000">{tick}</text>')
    for tick in range(math.ceil(ymin), math.floor(ymax) + 1):
        items.append(f'<line x1="{left}" x2="{right}" y1="{y(tick)}" y2="{y(tick)}" stroke="#dddddd" stroke-width="1"/>')
        items.append(f'<text x="{left-12}" y="{y(tick)+5}" text-anchor="end" font-family="New Computer Modern" font-size="{LABEL_SIZE:.4f}" fill="#000000">{tick}</text>')
    items.append(f'<line x1="{left}" x2="{right+15}" y1="{y(0)}" y2="{y(0)}" stroke="#111111" stroke-width="2"/>')
    items.append(f'<line x1="{x(0)}" x2="{x(0)}" y1="{top-8}" y2="{bottom}" stroke="#111111" stroke-width="2"/>')
    # Uniform samples of the exact function on the declared interval.
    values = [xmin + (xmax-xmin)*i/100 for i in range(101)]
    points = " ".join(f"{x(v):.2f},{y(v**exponent):.2f}" for v in values)
    items.append(f'<polyline points="{points}" fill="none" stroke="#222222" stroke-width="3" stroke-linecap="round"/>')
    items.append(f'<text x="{right+20}" y="{bottom+5}" font-family="New Computer Modern" font-size="{LABEL_SIZE:.4f}" font-style="italic" fill="#000000">{spec["axes"]["x"]}</text>')
    items.append(f'<text x="{x(0)+10}" y="{top+6}" font-family="New Computer Modern" font-size="{LABEL_SIZE:.4f}" font-style="italic" fill="#000000">{spec["axes"]["y"]}</text>')
    items.append(f'<text x="590" y="260" text-anchor="end" font-family="New Computer Modern" font-size="{CREDIT_SIZE:.4f}" fill="#000000">AI-authored figure · Codex (OpenAI)</text></svg>')
    return "\n".join(items)


def schematic(spec):
    """Render the explicitly authored visual primitives in their paint order."""
    colors = {"ink": "#111111", "teal": "#222222", "blue": "#555555", "rose": "#777777"}
    items = ['<svg xmlns="http://www.w3.org/2000/svg" width="600" height="240" viewBox="0 0 600 240">',
             '<rect width="600" height="240" fill="white"/>', '<defs>']
    for style, color in colors.items():
        items.append(f'<marker id="arrow-{style}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="{color}"/></marker>')
    items.append('</defs>')
    for element in spec["elements"]:
        kind = element["kind"]
        style = element["style"]
        color = colors[style]
        stroke_width = 3.2 if style == "teal" and kind == "segment" else 2.2
        stroke = f'stroke="{color}" stroke-width="{stroke_width}" stroke-linejoin="round" stroke-linecap="round"'
        if kind == "segment":
            x1, y1 = element["start"]
            x2, y2 = element["end"]
            marker = f' marker-end="url(#arrow-{style})"' if element["arrow"] else ''
            dash = ' stroke-dasharray="7 5"' if element["dashed"] else ''
            items.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" {stroke}{marker}{dash}/>')
        elif kind == "label":
            x, y = element["position"]
            label = element["text"]
            italic = ' font-style="italic"' if (len(label) == 1 and label.isalpha()) or label.startswith("¬") else ''
            items.append(f'<text x="{x}" y="{y}" text-anchor="middle" font-family="New Computer Modern" font-size="{LABEL_SIZE:.4f}"{italic} fill="#000000">{escape(label)}</text>')
        elif kind == "ellipse":
            x, y = element["center"]
            rx, ry = element["radii"]
            fill = color if element["filled"] else 'white'
            opacity = 0.18 if element["filled"] and max(rx, ry) > 10 else 1
            items.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" {stroke} fill="{fill}" fill-opacity="{opacity}"/>')
        elif kind == "rectangle":
            x, y = element["position"]
            width, height = element["size"]
            fill = color if element["filled"] else 'none'
            items.append(f'<rect x="{x}" y="{y}" width="{width}" height="{height}" {stroke} fill="{fill}" fill-opacity="0.28"/>')
        elif kind == "polyline":
            points = ' '.join(f'{x},{y}' for x, y in element["points"])
            tag = 'polygon' if element["closed"] else 'polyline'
            fill = color if element["filled"] else 'none'
            items.append(f'<{tag} points="{points}" {stroke} fill="{fill}" fill-opacity="0.18"/>')
    items.append(f'<text x="590" y="235" text-anchor="end" font-family="New Computer Modern" font-size="{CREDIT_SIZE:.4f}" fill="#000000">AI-authored figure · Codex (OpenAI)</text></svg>')
    return '\n'.join(items)


FIGURES.mkdir(parents=True, exist_ok=True)
(FIGURES / "diamond.svg").write_text(diamond(CASES["G02"]["source"]) + "\n")
(FIGURES / "square-plot.svg").write_text(plot(CASES["G03"]["source"]) + "\n")
schematics = [case for case in CASES.values() if case["source"]["kind"] == "schematic"]
for case in schematics:
    (FIGURES / f'{case["id"].lower()}.svg').write_text(schematic(case["source"]) + "\n")
print(f"Generated {2 + len(schematics)} original figures from the atlas data.")
