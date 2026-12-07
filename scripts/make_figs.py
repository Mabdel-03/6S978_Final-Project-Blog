"""Front-page figures for the 6.S978 blog post.

All numbers are copied from the project repository (Mabdel-03/6S978-Project); the source of each is noted beside it.
Usage: python make_figs.py <out_dir>
"""
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch  # noqa: E402
from PIL import Image  # noqa: E402

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "figures")
OUT.mkdir(parents=True, exist_ok=True)

BLUE, ORANGE = "#257de0", "#f47230"  # same slots as benchmark/figures (evidence = blue, label/shortcut = orange)
INK, INK2, GRID, AXIS, FAINT = "#191919", "#666666", "#e7e7e7", "#c2c2c2", "#efefef"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": AXIS,
                     "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
                     "axes.spines.top": False, "axes.spines.right": False})


def fig_to_img(fig, dpi=110):
    fig.canvas.draw()
    w, h = fig.canvas.get_width_height(physical=True)
    img = Image.frombuffer("RGBA", (w, h), fig.canvas.buffer_rgba()).convert("RGB")
    return img


def save_gif(frames, durations, name):
    pal = [f.convert("P", palette=Image.ADAPTIVE, colors=64) for f in frames]
    pal[0].save(OUT / name, save_all=True, append_images=pal[1:], duration=durations, loop=0, optimize=True)
    frames[-1].save(OUT / name.replace(".gif", "_final.png"))
    print("wrote", OUT / name)


# ---------------------------------------------------------------------------------------------------------------
# Figure 1 (GIF): the mirage. BioReason reading native Evo2 embeddings on the KEGG disease task.
# Source: Mahmoud-PreEval docs/STATUS.md, Stage 3 table "BioReason base (Exp B)": intact 0.55, no DNA 0.38,
# scrambled 0.57 (3 seeds x 165 rows).
# ---------------------------------------------------------------------------------------------------------------
def fig_mirage():
    rng = np.random.default_rng(7)
    seq = list("ATGGCCTTAGCAGTCCGATAAGCTTGCAGGTACCATGCGTAG")
    conds = [("intact DNA", 0.55), ("shuffled DNA", 0.57), ("no DNA", 0.38)]

    def draw(seq_state, seq_label, n_bars, grow=1.0, seq_alpha=1.0, highlight=None):
        fig = plt.figure(figsize=(8, 3.3), dpi=110)
        fig.patch.set_facecolor("white")
        ax_s = fig.add_axes([0.04, 0.70, 0.92, 0.2])
        ax_s.axis("off")
        ax_s.set_xlim(0, len(seq))
        ax_s.set_ylim(0, 1)
        ax_s.text(0, 1.25, "Input to BioReason (Evo2 DNA encoder + LLM)", fontsize=10, color=INK, weight="bold")
        ax_s.text(len(seq), 1.25, seq_label, fontsize=10, color=INK2, ha="right")
        if seq_state is not None:
            for i, ch in enumerate(seq_state):
                c = ORANGE if (highlight is not None and highlight[i]) else INK2
                ax_s.text(i + 0.5, 0.35, ch, family="DejaVu Sans Mono", fontsize=12, ha="center", va="center",
                          color=c, alpha=seq_alpha)
        else:
            ax_s.plot([0, len(seq)], [0.35, 0.35], color=AXIS, lw=1, ls=(0, (3, 3)))
        ax = fig.add_axes([0.20, 0.17, 0.74, 0.42])
        ax.set_xlim(0, 1)
        ax.set_ylim(-0.6, 2.6)
        ax.invert_yaxis()
        ax.set_yticks(range(3), [c[0] for c in conds])
        for t in ax.get_yticklabels():
            t.set_color(INK)
        ax.set_xticks([0, 0.25, 0.5, 0.75, 1.0])
        ax.grid(axis="x", color=GRID, lw=0.8)
        ax.set_axisbelow(True)
        ax.spines["left"].set_visible(False)
        ax.tick_params(axis="y", length=0)
        ax.set_xlabel("KEGG disease accuracy")
        for i in range(n_bars):
            v = conds[i][1] * (grow if i == n_bars - 1 else 1.0)
            col = BLUE if i < 2 else AXIS
            ax.barh(i, v, height=0.5, color=col)
            if grow >= 1.0 or i < n_bars - 1:
                ax.text(v + 0.012, i, f"{conds[i][1]:.2f}", va="center", fontsize=10, color=INK)
        return fig

    frames, durs = [], []

    def add(fig, d):
        frames.append(fig_to_img(fig))
        durs.append(d)
        plt.close(fig)

    add(draw(seq, "intact", 0), 700)
    for g in (0.35, 0.7, 1.0):
        add(draw(seq, "intact", 1, g), 120)
    add(draw(seq, "intact", 1), 1300)
    cur = seq[:]
    moved = np.zeros(len(seq), bool)
    for _ in range(6):
        idx = rng.permutation(len(seq))[:12]
        vals = [cur[i] for i in idx]
        rng.shuffle(vals)
        for i, v in zip(idx, vals):
            cur[i] = v
        moved[idx] = True
        add(draw(cur, "shuffling...", 1, highlight=moved), 130)
    for g in (0.35, 0.7, 1.0):
        add(draw(cur, "shuffled", 2, g, highlight=moved), 120)
    add(draw(cur, "shuffled", 2, highlight=moved), 1600)
    for a in (0.6, 0.25):
        add(draw(cur, "removing...", 2, seq_alpha=a, highlight=moved), 140)
    for g in (0.35, 0.7, 1.0):
        add(draw(None, "removed", 3, g), 120)
    add(draw(None, "removed", 3), 3200)
    save_gif(frames, durs, "fig1_mirage.gif")


# ---------------------------------------------------------------------------------------------------------------
# Figure 2 (static): what the evaluations were measuring.
# (a) Mahmoud-PreEval docs/STATUS.md, "VEP projection-trained ablation" eval: balanced accuracy on ClinVar indels,
#     wt 0.627 [0.593, 0.661], revert_ref 0.634 (variant replaced by the reference allele).
# (b) Mahmoud-PreEval docs/FINAL_EVAL.md, sections 5.1 and 5.2: best released native model per benchmark vs.
#     Qwen3-32B handed the true atomic facts as text.
# ---------------------------------------------------------------------------------------------------------------
def fig_evals():
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 3.5), gridspec_kw={"width_ratios": [1, 2.1]}, dpi=200)
    # (a)
    labels = ["variant\npresent", "variant\nremoved"]
    vals = [0.627, 0.634]
    a.bar([0, 1], vals, width=0.55, color=[BLUE, AXIS])
    for x, v in zip([0, 1], vals):
        a.text(x, v + 0.015, f"{v:.3f}", ha="center", fontsize=10, color=INK)
    a.axhline(0.5, color=INK2, lw=1, ls="--")
    a.text(1.7, 0.515, "chance", fontsize=8, color=INK2, va="bottom", ha="right")
    a.set_xticks([0, 1], labels)
    for t in a.get_xticklabels():
        t.set_color(INK)
    a.set_ylim(0, 0.8)
    a.set_xlim(-0.5, 1.7)
    a.set_ylabel("balanced accuracy")
    a.grid(axis="y", color=GRID, lw=0.8)
    a.set_axisbelow(True)
    a.set_title("(a) Variant-effect task: the answer\ndoes not depend on the variant", loc="left", fontsize=10,
                color=INK, weight="bold")
    # (b)
    bms = ["B atoms", "B flat-id", "B relational", "M k2", "R atoms", "R pairs-ood"]
    native = [0.610, 0.523, 0.533, 0.503, 0.493, 0.503]
    facts = [1.000, 1.000, 0.997, 0.950, 1.000, 1.000]
    y = np.arange(len(bms))
    b.axvline(0.5, color=INK2, lw=1, ls="--")
    for yi, n, f in zip(y, native, facts):
        b.plot([n, f], [yi, yi], color=AXIS, lw=2, zorder=1)
    b.scatter(native, y, s=60, color=ORANGE, edgecolor="white", linewidth=1.5, zorder=3,
              label="best native model, reading its own input")
    b.scatter(facts, y, s=60, color=BLUE, edgecolor="white", linewidth=1.5, zorder=3,
              label="text-only LLM given the atomic facts")
    b.set_yticks(y, bms)
    for t in b.get_yticklabels():
        t.set_color(INK)
    b.invert_yaxis()
    b.set_xlim(0.4, 1.04)
    b.set_xlabel("accuracy (chance = 0.5)")
    b.grid(axis="x", color=GRID, lw=0.8)
    b.set_axisbelow(True)
    b.spines["left"].set_visible(False)
    b.tick_params(axis="y", length=0)
    b.legend(frameon=False, fontsize=8.5, loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=2)
    b.set_title("(b) Compositional tasks: composing is easy,\nreading the input is not", loc="left", fontsize=10,
                color=INK, weight="bold")
    fig.tight_layout(w_pad=3)
    fig.savefig(OUT / "fig2_evals.png", dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("wrote", OUT / "fig2_evals.png")


# ---------------------------------------------------------------------------------------------------------------
# Figure 4 (GIF): the takeaway. Conceptual schematic, no data.
# ---------------------------------------------------------------------------------------------------------------
def fig_takeaway():
    boxes = {"in": (0.03, 0.42, 0.25, 0.30), "mid": (0.375, 0.42, 0.25, 0.30), "out": (0.72, 0.42, 0.25, 0.30)}

    def base(stage, t=1.0, show_short=0.0):
        fig = plt.figure(figsize=(8, 3.4), dpi=110)
        ax = fig.add_axes([0, 0, 1, 1])
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.axis("off")
        heads = [("in", "What we can collect", "high-dimensional\nmeasurements,\nplus names and context", INK, "-"),
                 ("mid", "What we do not know", "the low-level rules\nthat connect them", INK2, (0, (4, 3))),
                 ("out", "What we can grade", "questions and\nhigh-level answers", INK, "-")]
        for k, title, body, col, ls in heads:
            x, y, w, h = boxes[k]
            ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.005,rounding_size=0.02",
                                        fc="white" if k != "mid" else FAINT, ec=AXIS, lw=1.4, ls=ls))
            ax.text(x + w / 2, y + h + 0.05, title, ha="center", fontsize=10.5, color=INK, weight="bold")
            ax.text(x + w / 2, y + (0.08 if k == "mid" else h / 2), body, ha="center", va="center",
                    fontsize=9.5, color=col)
        ax.text(0.5, 0.61, "?", ha="center", va="center", fontsize=22, color=INK2, weight="bold")
        # intended path: dots flowing from input into the unknown middle, where they stall
        if stage >= 1:
            rng = np.random.default_rng(3)
            ys = 0.53 + 0.15 * rng.random(9)
            for i, yy in enumerate(ys):
                start = 0.29
                stall = 0.39 + 0.025 * (i % 3)
                x = start + (stall - start) * min(1.0, max(0.0, t * 1.4 - 0.05 * i))
                ax.scatter(x, yy, s=26, color=BLUE, zorder=4)
        # shortcut: from the question text directly to the answer
        if show_short > 0:
            arr = FancyArrowPatch((0.30, 0.40), (0.72, 0.40), connectionstyle="arc3,rad=0.35",
                                  arrowstyle="-|>", mutation_scale=14, lw=2, color=ORANGE, alpha=show_short)
            ax.add_patch(arr)
            ax.text(0.5, 0.10, "A model should reason through the input (blue), but the answer is often\nreachable without it (orange): from names, loci, and textbook priors",
                    ha="center", va="center", fontsize=9.5, color=INK, alpha=show_short)
        return fig

    frames, durs = [], []

    def add(fig, d):
        frames.append(fig_to_img(fig))
        durs.append(d)
        plt.close(fig)

    add(base(0), 1400)
    for t in np.linspace(0.1, 1.0, 8):
        add(base(1, t), 110)
    add(base(1, 1.0), 1300)
    for s in (0.3, 0.6, 1.0):
        add(base(1, 1.0, s), 130)
    add(base(1, 1.0, 1.0), 3600)
    save_gif(frames, durs, "fig4_takeaway.gif")


fig_mirage()
fig_evals()
fig_takeaway()
