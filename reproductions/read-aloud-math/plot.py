#!/usr/bin/env python3
"""Generate Read-Aloud Math comparison plot. AI author: Codex (OpenAI)."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
conditions = json.loads((HERE / "output.json").read_text())["conditions"]
fig, axes = plt.subplots(1, 2, figsize=(8.4, 4.5), sharey=True)
for level, ax in zip(("simple", "extended"), axes):
    rows = [conditions[f"{level}_{context}_context"] for context in ("without", "with")]
    x = [0, 1]
    exported = ax.bar([v - 0.17 for v in x], [r["exported_mean"] for r in rows],
                      width=0.31, color="#315e87", label="Exported scores")
    recomputed = ax.bar([v + 0.17 for v in x], [r["independent_mean"] for r in rows],
                        width=0.31, color="#cf8754", label="Independent rescoring")
    ax.bar_label(exported, fmt="%.1f", padding=3, fontsize=9)
    ax.bar_label(recomputed, fmt="%.1f", padding=3, fontsize=9)
    ax.set_xticks(x, ("No context", "With context"))
    ax.set_title(f"{level.capitalize()} transcription", fontweight="medium")
    ax.set_ylim(0, 100)
    ax.set_axisbelow(True)
    ax.yaxis.grid(alpha=0.2)
    ax.spines[["top", "right"]].set_visible(False)
axes[0].set_ylabel("Mean BLEU (points, 0–100)")
handles, labels = axes[0].get_legend_handles_labels()
fig.legend(handles, labels, loc="upper center", bbox_to_anchor=(0.5, 0.9), ncols=2, frameon=False)
fig.suptitle("Read-Aloud Math score reproduction", y=0.975, fontsize=16)
fig.text(0.5, 0.015, "120 formulas × 5 models per condition • AI: Codex (OpenAI) • Source: Volbach & Schlippe",
         ha="center", fontsize=8, color="#444444")
fig.subplots_adjust(top=0.78, bottom=0.16, left=0.10, right=0.98, wspace=0.18)
fig.savefig(HERE / "comparison.png", dpi=180, bbox_inches="tight", facecolor="white")
