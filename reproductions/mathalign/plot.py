#!/usr/bin/env python3
"""Generate MathAlign fixture-score plot. AI author: Codex (OpenAI)."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
results = json.loads((HERE / "output.json").read_text())["scope_results"]
scopes = ("none", "neighboring", "prior")
x = range(len(scopes))
fig, ax = plt.subplots(figsize=(7.2, 4.4))
for label, key, color, width, marker in (
    ("Strict joint linking", "strict_joint", "#315e87", 2.6, "o"),
    ("Lenient joint linking", "lenient_joint", "#cf8754", 2.6, "s"),
    ("Strict segmentation", "strict_segmentation", "#49815b", 1.8, "^"),
):
    y = [results[scope]["metrics"][key]["f1"] for scope in scopes]
    ax.plot(x, y, marker=marker, markersize=7, linewidth=width, color=color, label=label)
    if key == "strict_joint":
        for i, value in enumerate(y):
            ax.annotate(f"{value:.2f}", (i, value), xytext=(0, -16), textcoords="offset points", ha="center", fontsize=9)
ax.set_xticks(list(x), ("None", "Neighboring", "Prior + neighboring"))
ax.set_ylabel("F1 (0–1)")
ax.set_ylim(0, 1.05)
ax.set_title("MathAlign scorer on local context fixture", fontsize=15)
ax.set_axisbelow(True)
ax.yaxis.grid(alpha=0.2)
ax.spines[["top", "right"]].set_visible(False)
ax.legend(loc="lower right", frameon=False, fontsize=9)
fig.text(0.5, 0.015, "7 selected project cases • 11 identifier annotations • AI: Codex (OpenAI)",
         ha="center", fontsize=8, color="#444444")
fig.subplots_adjust(bottom=0.16, top=0.88, left=0.11, right=0.97)
fig.savefig(HERE / "scope-f1.png", dpi=180, bbox_inches="tight", facecolor="white")
