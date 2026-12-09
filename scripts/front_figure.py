"""Front-page findings figure (Parts 2 and 4), in the CSAIL palette of the talk.

Usage: python3 scripts/front_figure.py figures

Numbers:
  (a) Compositional suite, six benchmarks: best biological reasoning model reading its input vs a text-only
      LLM handed the true atomic facts (blog Part 2, figures/compose_gap.png). Bars are means, dots are benchmarks.
  (b) LINCS drugs, evidence-sufficient items, Claude Opus 5.5 (6S978-Project benchmark/README.md, table at
      line ~525: hidden accuracy 0.80, follows false name 0.95; Opus's own LINCS scrambled-gene accuracy 0.04,
      from $B/results/score_report.txt, hidden_scramble column; 0.06 was the mean over all 8 models).
"""
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "figures")
OUT.mkdir(parents=True, exist_ok=True)

DARK, GREY, LIGHT, ORANGE = "#444444", "#898d8d", "#c4c6c6", "#ba4600"
INK, INK2, GRID, AXIS = "#1f1f1f", "#5c5c5c", "#e6e6e6", "#bdbdbd"

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["STIXGeneral", "DejaVu Serif"], "mathtext.fontset": "stix",
    "font.size": 11, "axes.edgecolor": AXIS, "axes.linewidth": 0.8, "xtick.color": INK, "ytick.color": INK2,
    "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
})


def panel(ax, part, title, labels, vals, colors, chance=None, dots=None, fmt="{:.2f}"):
    x = np.arange(len(vals))
    ax.bar(x, vals, width=0.62, color=colors, zorder=2)
    tops = [max([v] + (list(dots[i]) if dots is not None else [])) for i, v in enumerate(vals)]
    for xi, v, t in zip(x, vals, tops):
        ax.text(xi, t + 0.04, fmt.format(v), ha="center", va="bottom", fontsize=13, weight="bold", color=INK)
    if dots is not None:
        for xi, ds in zip(x, dots):
            jit = np.linspace(-0.16, 0.16, len(ds))
            ax.scatter(xi + jit, ds, s=16, color="white", edgecolor=INK, lw=0.8, zorder=3)
    if chance is not None:
        ax.axhline(chance, color=INK, ls=(0, (4, 3)), lw=1, zorder=2.5)
        ax.text(-0.58, chance + 0.015, "chance", ha="left", va="bottom", fontsize=9.5, color=INK2)
    ax.set_xticks(x, labels, fontsize=10.5)
    ax.tick_params(axis="x", length=0)
    ax.set_ylim(0, 1.12)
    ax.set_yticks([0, 0.5, 1.0])
    ax.tick_params(axis="y", length=0, labelsize=9.5)
    ax.grid(axis="y", color=GRID, zorder=0)
    ax.set_xlim(-0.6, len(vals) - 0.4)
    ax.text(0.0, 1.27, part, transform=ax.transAxes, fontsize=10.5, color=ORANGE, weight="bold")
    ax.text(0.0, 1.03, title, transform=ax.transAxes, fontsize=12, color=INK, weight="bold", va="bottom",
            linespacing=1.15)


fig, axes = plt.subplots(1, 2, figsize=(9, 4.3), dpi=170)
fig.subplots_adjust(left=0.05, right=0.99, top=0.70, bottom=0.14, wspace=0.3)

native = [0.610, 0.523, 0.533, 0.503, 0.493, 0.503]
facts = [1.000, 1.000, 0.997, 0.950, 1.000, 1.000]
panel(axes[0], "(a)  PART 2", "Given the facts as text, an LLM composes\nthem: reading the input is the bottleneck",
      ["biological model\nreads the input", "text-only LLM is\nhanded the facts"],
      [np.mean(native), np.mean(facts)], [GREY, DARK], chance=0.5, dots=[native, facts])
axes[0].set_ylabel("accuracy", fontsize=10.5, color=INK2)

panel(axes[1], "(b)  PART 4", "Frontier LLMs read a drug's signature,\nthen follow a false drug name",
      ["correct,\nname hidden", "correct,\ngenes scrambled", "follows a\nfalse name"],
      [0.80, 0.04, 0.95], [DARK, LIGHT, ORANGE])
fig.savefig(OUT / "front_findings.png", facecolor="white", bbox_inches="tight", pad_inches=0.15)
print(OUT / "front_findings.png")
