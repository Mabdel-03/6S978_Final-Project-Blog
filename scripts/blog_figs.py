"""Figures and GIFs for the 6.S978 blog post.

House style follows the project repository (src/dnaharness/bench/style.py): serif text, TEAL = evidence (what the
model can read), CORAL = label (what the model defers to), SAND = neutral reference.

Every number is copied from the project repository (Mabdel-03/6S978-Project); the source of each is noted beside it.
Figures marked ILLUSTRATION show a concept with made-up positions or values and say so in the image.

Usage: python blog_figs.py <out_dir>
"""
import os
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle  # noqa: E402
from PIL import Image  # noqa: E402

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "figures")
OUT.mkdir(parents=True, exist_ok=True)

TEAL, TEAL_M, TEAL_L = "#2f8f84", "#6cbfb4", "#b9e1db"
CORAL, CORAL_M, CORAL_L = "#d4614a", "#ee9479", "#f6c9ba"
SAND = "#d9d1c7"
BLUE_X, LILAC_X, GOLD_X = "#7ea9dc", "#b49fd8", "#e2b45c"
INK, INK2, GRID, AXIS, PAPER = "#1f1f1f", "#5c5c5c", "#e6e6e6", "#bdbdbd", "#faf8f5"

# Talk deck variant: FIG_PALETTE=csail recolours every figure to the MIT CSAIL theme of the slides
# (theme accents: orange #BA4600, gold #F0B323, grey #898D8D, dark grey #444444). The blog keeps the default.
WARM1, WARM2, WARM3, WARM4 = "#f7f5f1", "#f1efe9", "#ece8e2", "#f1efeb"
MINT1, MINT2, CTINT1, CTINT2 = "#eef3f1", "#f4f7f6", "#fbeee9", "#fff3ee"
BOX_STYLE = "round"
EVID_NAME, LABEL_NAME = "teal", "coral"
if os.environ.get("FIG_PALETTE") == "csail":
    TEAL, TEAL_M, TEAL_L = "#444444", "#898d8d", "#e2e2e2"
    CORAL, CORAL_M, CORAL_L = "#ba4600", "#d98a55", "#f2d7c4"
    SAND = "#c4c6c6"
    BLUE_X, LILAC_X, GOLD_X = "#5e6a71", "#a9abab", "#f0b323"
    PAPER = "#f5f5f5"
    WARM1, WARM2, WARM3, WARM4 = "#f5f5f5", "#efefef", "#e8e8e8", "#f0f0f0"
    MINT1, MINT2, CTINT1, CTINT2 = "#f2f2f2", "#f2f2f2", "#f7e6da", "#f7e6da"
    BOX_STYLE = "square"
    EVID_NAME, LABEL_NAME = "grey", "orange"

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["STIXGeneral", "DejaVu Serif"], "mathtext.fontset": "stix",
    "font.size": 11, "axes.titlesize": 12, "axes.titleweight": "bold", "axes.titlecolor": INK,
    "axes.labelsize": 11, "axes.labelcolor": INK, "axes.edgecolor": AXIS, "axes.linewidth": 0.8,
    "xtick.color": INK2, "ytick.color": INK, "xtick.labelsize": 10, "ytick.labelsize": 10.5,
    "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False,
})
DPI = 110


# ------------------------------------------------------------------------------------------------ helpers
def img(fig):
    fig.canvas.draw()
    w, h = fig.canvas.get_width_height(physical=True)
    return Image.frombuffer("RGBA", (w, h), fig.canvas.buffer_rgba()).convert("RGB")


class Gif:
    def __init__(self, name):
        self.name, self.frames, self.durs = name, [], []

    def add(self, fig, ms):
        self.frames.append(img(fig))
        self.durs.append(ms)
        plt.close(fig)

    def save(self):
        pal = [f.convert("P", palette=Image.ADAPTIVE, colors=96) for f in self.frames]
        pal[0].save(OUT / self.name, save_all=True, append_images=pal[1:], duration=self.durs, loop=0,
                    optimize=True)
        print("wrote", OUT / self.name, len(self.frames), "frames")


def canvas(w=9, h=4.2):
    fig = plt.figure(figsize=(w, h), dpi=DPI)
    fig.patch.set_facecolor("white")
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.axis("off")
    return fig, ax


def box(ax, x, y, w, h, fc="white", ec=AXIS, lw=1.3, ls="-", r=0.08, z=1):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=(f"round,pad=0.0,rounding_size={r}" if BOX_STYLE == "round" else "square,pad=0.0"), fc=fc, ec=ec,
                                lw=lw, ls=ls, zorder=z))


def arrow(ax, x0, y0, x1, y1, c=INK2, lw=1.6, rad=0.0, alpha=1.0, ms=14, z=2):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=ms, lw=lw, color=c,
                                 connectionstyle=f"arc3,rad={rad}", alpha=alpha, zorder=z))


def save_static(fig, name):
    fig.savefig(OUT / name, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("wrote", OUT / name)


def ease(t):
    return 0.5 - 0.5 * np.cos(np.pi * np.clip(t, 0, 1))


# ------------------------------------------------------------------------------------------------ primer 1
# ILLUSTRATION: one genome, genes switched on to different levels = an expression profile.
GENES = ["ACTB", "MYC", "HMGCR", "INSIG1", "SQLE", "LDLR", "DUSP6", "FKBP5"]
BASE = np.array([0.85, 0.55, 0.35, 0.30, 0.28, 0.40, 0.50, 0.22])


def primer_expression():
    g = Gif("primer_expression.gif")
    n = len(GENES)

    def draw(k_lit, grow):
        fig, ax = canvas(9, 4.2)
        ax.text(0.3, 3.85, "Every cell carries the same DNA. What differs is which genes are switched on.",
                fontsize=12.5, color=INK, weight="bold")
        # DNA strand with gene segments
        ax.plot([0.3, 4.3], [2.95, 2.95], color=AXIS, lw=6, solid_capstyle="round", zorder=1)
        ax.text(0.3, 3.3, "DNA (the genome)", fontsize=10.5, color=INK2)
        for i in range(n):
            x = 0.4 + i * 0.49
            lit = i < k_lit
            ax.add_patch(Rectangle((x, 2.82), 0.38, 0.26, fc=TEAL if lit else "white", ec=TEAL, lw=1.2, zorder=2))
            ax.text(x + 0.19, 2.6, GENES[i], fontsize=7.6, ha="center", va="top", color=INK, rotation=0)
        ax.text(0.3, 1.95, "A gene is a stretch of DNA.\nWhen it is switched on, the cell makes copies\n"
                           "of it (RNA). Counting those copies for every\ngene measures its expression.",
                fontsize=10.5, color=INK2, va="top", linespacing=1.4)
        # expression bars
        bx0, by0, bw, bh = 5.0, 0.55, 3.7, 2.7
        ax.text(bx0, 3.3, "Expression profile (one cell state)", fontsize=10.5, color=INK2)
        ax.plot([bx0, bx0 + bw], [by0, by0], color=AXIS, lw=1)
        for i in range(n):
            x = bx0 + 0.1 + i * (bw / n)
            hgt = BASE[i] * bh * (1.0 if i < k_lit - 1 else (grow if i == k_lit - 1 else 0))
            ax.add_patch(Rectangle((x, by0), bw / n * 0.7, hgt, fc=TEAL_M, ec="none"))
            ax.text(x + bw / n * 0.35, by0 - 0.08, GENES[i], fontsize=7.4, ha="center", va="top", rotation=40,
                    color=INK)
        ax.text(8.95, 0.05, "illustration", fontsize=8, color=INK2, ha="right", style="italic")
        return fig

    g.add(draw(0, 0), 900)
    for k in range(1, len(GENES) + 1):
        for gr in (0.5, 1.0):
            g.add(draw(k, gr), 90)
    g.add(draw(len(GENES), 1.0), 3000)
    g.save()


# ------------------------------------------------------------------------------------------------ primer 2
# ILLUSTRATION: a drug perturbs the profile; the signature is the list of genes that moved most.
# Gene choice follows the benchmark's marker finding (statins raise INSIG1 / HMGCR / SQLE; benchmark/README.md).
def primer_perturbation():
    g = Gif("primer_perturbation.gif")
    after = BASE.copy()
    after[[2, 3, 4, 5]] += [0.45, 0.5, 0.42, 0.3]   # cholesterol-synthesis genes rise
    after[[1, 6]] -= [0.25, 0.2]
    delta = after - BASE

    def draw(t, show_sig, sig_alpha=1.0):
        fig, ax = canvas(9, 4.2)
        ax.text(0.3, 3.85, "A perturbation: treat the cells, then measure which genes moved.",
                fontsize=12.5, weight="bold", color=INK)
        # drug pill
        box(ax, 0.3, 2.6, 1.55, 0.7, fc=CTINT2 if t > 0 else "white", ec=CORAL if t > 0 else AXIS)
        ax.text(1.075, 2.95, "drug: a statin", fontsize=10.5, ha="center", va="center", color=INK)
        ax.text(0.3, 2.2, "or: switch one gene off\n(a CRISPRi knockdown)", fontsize=9.5, color=INK2, va="top")
        arrow(ax, 1.95, 2.95, 2.6, 2.95, c=CORAL if t > 0 else AXIS)
        # bars
        bx0, by0, bw, bh = 2.75, 0.75, 3.4, 2.1
        n = len(GENES)
        ax.plot([bx0, bx0 + bw], [by0, by0], color=AXIS, lw=1)
        cur = BASE + delta * ease(t)
        for i in range(n):
            x = bx0 + 0.08 + i * (bw / n)
            ax.add_patch(Rectangle((x, by0), bw / n * 0.36, BASE[i] * bh, fc=SAND, ec="none"))
            ax.add_patch(Rectangle((x + bw / n * 0.38, by0), bw / n * 0.36, cur[i] * bh,
                                   fc=BLUE_X if delta[i] > 0.05 else (GOLD_X if delta[i] < -0.05 else TEAL_L),
                                   ec="none"))
            ax.text(x + bw / n * 0.37, by0 - 0.08, GENES[i], fontsize=7.4, ha="center", va="top", rotation=40)
        ax.add_patch(Rectangle((bx0, 3.35), 0.15, 0.15, fc=SAND))
        ax.text(bx0 + 0.22, 3.42, "before", fontsize=9.5, va="center", color=INK2)
        ax.add_patch(Rectangle((bx0 + 1.0, 3.35), 0.15, 0.15, fc=BLUE_X))
        ax.text(bx0 + 1.22, 3.42, "up", fontsize=9.5, va="center", color=INK2)
        ax.add_patch(Rectangle((bx0 + 1.65, 3.35), 0.15, 0.15, fc=GOLD_X))
        ax.text(bx0 + 1.87, 3.42, "down", fontsize=9.5, va="center", color=INK2)
        # signature card
        if show_sig:
            arrow(ax, 6.3, 1.9, 6.75, 1.9, c=INK2, alpha=sig_alpha)
            box(ax, 6.85, 0.75, 1.95, 2.55, fc=PAPER, ec=INK2, lw=1.2)
            ax.text(7.0, 3.05, "Expression signature", fontsize=10.5, weight="bold", color=INK, alpha=sig_alpha)
            ax.text(7.0, 2.7, "UP:\nINSIG1, HMGCR,\nSQLE, LDLR, ...", fontsize=9.5, color=INK, va="top",
                    alpha=sig_alpha, linespacing=1.3)
            ax.text(7.0, 1.6, "DOWN:\nMYC, DUSP6, ...", fontsize=9.5, color=INK, va="top", alpha=sig_alpha,
                    linespacing=1.3)
            ax.text(7.0, 0.92, "(top 50 each way)", fontsize=8.5, color=INK2, alpha=sig_alpha)
        ax.text(8.95, 0.05, "illustration", fontsize=8, color=INK2, ha="right", style="italic")
        return fig

    g.add(draw(0, False), 1300)
    for t in np.linspace(0.15, 1, 7):
        g.add(draw(t, False), 90)
    g.add(draw(1, False), 900)
    for a in (0.35, 0.7):
        g.add(draw(1, True, a), 110)
    g.add(draw(1, True), 3600)
    g.save()


# ------------------------------------------------------------------------------------------------ primer 3
# Concept: a biological reasoning model = biology encoder + language model.
def primer_brm():
    g = Gif("primer_brm.gif")

    def draw(t, question=False):
        fig, ax = canvas(9, 4.2)
        ax.text(0.3, 3.85, "A biological reasoning model: a biology encoder feeding a language model",
                fontsize=12.5, weight="bold")
        # input
        box(ax, 0.3, 2.35, 1.6, 0.9, fc=PAPER)
        ax.text(1.1, 2.95, "biological input", fontsize=10, ha="center", color=INK2)
        ax.text(1.1, 2.6, "ATGGCCTTAG...", fontsize=9.5, ha="center", family="DejaVu Sans Mono", color=INK)
        # encoder
        box(ax, 2.4, 2.3, 1.7, 1.0, fc=TEAL_L, ec=TEAL)
        ax.text(3.25, 2.95, "biology encoder", fontsize=10.5, ha="center", weight="bold", color=INK)
        ax.text(3.25, 2.6, "e.g. Evo2 (DNA),\nESM3 (protein)", fontsize=8.8, ha="center", va="center", color=INK2)
        arrow(ax, 1.95, 2.8, 2.35, 2.8)
        # text input
        box(ax, 0.3, 0.75, 3.8, 0.9, fc=PAPER)
        ax.text(0.45, 1.35, "text question", fontsize=10, color=INK2)
        ax.text(0.45, 0.98, "“Which disease is this variant linked to?”", fontsize=10, color=INK)
        # LLM
        box(ax, 5.4, 1.2, 1.7, 1.6, fc=WARM2, ec=INK2)
        ax.text(6.25, 2.15, "language\nmodel", fontsize=11.5, ha="center", va="center", weight="bold")
        # answer
        box(ax, 7.45, 1.55, 1.3, 0.9, fc="white", ec=INK2)
        ax.text(8.1, 2.0, "answer +\nreasoning", fontsize=9.5, ha="center", va="center")
        arrow(ax, 7.12, 2.0, 7.42, 2.0)
        # flowing tokens
        for k in range(5):
            s = np.clip(t * 1.6 - k * 0.12, 0, 1)
            x = 4.2 + s * (1.05 - k * 0.19)
            ax.add_patch(Rectangle((x, 2.55), 0.14, 0.14, fc=TEAL, ec="white", lw=0.8,
                                   alpha=0 if s == 0 else 1, zorder=4))
        for k in range(5):
            s = np.clip(t * 1.6 - k * 0.12, 0, 1)
            x = 4.2 + s * (1.05 - k * 0.19)
            ax.add_patch(Rectangle((x, 1.15), 0.14, 0.14, fc=CORAL_M, ec="white", lw=0.8,
                                   alpha=0 if s == 0 else 1, zorder=4))
        ax.text(4.25, 2.82, "embedding tokens", fontsize=8.8, color=TEAL)
        ax.text(4.25, 0.9, "word tokens", fontsize=8.8, color=CORAL)
        if question:
            ax.text(4.5, 0.25, f"The open question: does the answer actually depend on the {EVID_NAME} tokens?",
                    fontsize=11.5, ha="center", color=INK, style="italic")
        return fig

    g.add(draw(0), 900)
    for t in np.linspace(0.1, 1, 9):
        g.add(draw(t), 90)
    g.add(draw(1), 900)
    g.add(draw(1, True), 3600)
    g.save()


# ------------------------------------------------------------------------------------------------ mirage
# Source: Mahmoud-PreEval docs/STATUS.md, Stage 3 table, "BioReason base (Exp B)": KEGG disease accuracy,
# intact DNA 0.55, no DNA 0.38, scrambled 0.57 (3 seeds x 165 rows).
def mirage():
    rng = np.random.default_rng(7)
    seq = list("ATGGCCTTAGCAGTCCGATAAGCTTGCAGGTACCATGCGTAG")
    conds = [("intact DNA", 0.55, TEAL), ("shuffled DNA", 0.57, TEAL_M), ("no DNA", 0.38, SAND)]
    g = Gif("mirage.gif")

    def draw(seq_state, label, n_bars, grow=1.0, alpha=1.0, moved=None):
        fig = plt.figure(figsize=(9, 3.6), dpi=DPI)
        ax_s = fig.add_axes([0.04, 0.72, 0.92, 0.16])
        ax_s.axis("off")
        ax_s.set_xlim(0, len(seq))
        ax_s.set_ylim(0, 1)
        ax_s.text(0, 1.45, "BioReason (Evo2 DNA encoder + language model), KEGG disease task", fontsize=12,
                  weight="bold")
        ax_s.text(len(seq), 1.45, label, fontsize=11, color=INK2, ha="right")
        if seq_state is not None:
            for i, ch in enumerate(seq_state):
                c = CORAL if (moved is not None and moved[i]) else INK2
                ax_s.text(i + 0.5, 0.4, ch, family="DejaVu Sans Mono", fontsize=12.5, ha="center", va="center",
                          color=c, alpha=alpha)
        else:
            ax_s.plot([0, len(seq)], [0.4, 0.4], color=AXIS, lw=1, ls=(0, (3, 3)))
        ax = fig.add_axes([0.2, 0.16, 0.74, 0.44])
        ax.set_xlim(0, 1)
        ax.set_ylim(2.6, -0.6)
        ax.set_yticks(range(3), [c[0] for c in conds])
        ax.set_xticks([0, 0.25, 0.5, 0.75, 1.0])
        ax.grid(axis="x", color=GRID)
        ax.set_axisbelow(True)
        ax.spines["left"].set_visible(False)
        ax.tick_params(axis="y", length=0)
        ax.set_xlabel("accuracy")
        for i in range(n_bars):
            v = conds[i][1] * (grow if i == n_bars - 1 else 1.0)
            ax.barh(i, v, height=0.52, color=conds[i][2])
            if grow >= 1.0 or i < n_bars - 1:
                ax.text(v + 0.012, i, f"{conds[i][1]:.2f}", va="center", fontsize=11)
        if n_bars >= 2:
            ax.axvline(0.55, color=INK2, lw=1, ls=":", ymin=0.1, ymax=0.95)
        return fig

    g.add(draw(seq, "intact", 0), 700)
    for gr in (0.4, 0.75, 1.0):
        g.add(draw(seq, "intact", 1, gr), 100)
    g.add(draw(seq, "intact", 1), 1300)
    cur, moved = seq[:], np.zeros(len(seq), bool)
    for _ in range(6):
        idx = rng.permutation(len(seq))[:12]
        vals = [cur[i] for i in idx]
        rng.shuffle(vals)
        for i, v in zip(idx, vals):
            cur[i] = v
        moved[idx] = True
        g.add(draw(cur, "shuffling...", 1, moved=moved), 120)
    for gr in (0.4, 0.75, 1.0):
        g.add(draw(cur, "shuffled", 2, gr, moved=moved), 100)
    g.add(draw(cur, "shuffled", 2, moved=moved), 1700)
    for a in (0.6, 0.25):
        g.add(draw(cur, "removing...", 2, alpha=a, moved=moved), 130)
    for gr in (0.4, 0.75, 1.0):
        g.add(draw(None, "removed", 3, gr), 100)
    g.add(draw(None, "removed", 3), 3400)
    g.save()


# ------------------------------------------------------------------------------------------------ attempts
# Sources: Mahmoud-PreEval docs/STATUS.md, Exp B table (BioReason native: direct 0.55, coding REPL 0.14, RLM 0.13)
# and Stage 3 table (intact / no DNA: base 0.55 / 0.38, RLM-trajectory SFT 0.32 / 0.33);
# hara_work.md section 2 (GRPO with corrupted evidence, held-out genes: 0.58 vs 0.66 base).
def attempts():
    fig, axes = plt.subplots(1, 3, figsize=(11, 3.4), dpi=200, gridspec_kw={"wspace": 0.45})
    a, b, c = axes
    # (a) harness
    xs = [0, 1, 2]
    vals = [0.55, 0.14, 0.13]
    a.bar(xs, vals, color=[TEAL, SAND, SAND], width=0.6)
    for x, v in zip(xs, vals):
        a.text(x, v + 0.015, f"{v:.2f}", ha="center", fontsize=10.5)
    a.set_xticks(xs, ["one call", "coding\nREPL", "RLM\nharness"])
    a.set_title("(a) Decompose with a harness", fontsize=11.5)
    a.set_ylabel("KEGG disease accuracy")
    # (b) SFT
    w = 0.34
    a_i, a_n = [0.55, 0.32], [0.38, 0.33]
    b.bar([0 - w / 2, 1 - w / 2], a_i, width=w, color=TEAL, label="intact DNA")
    b.bar([0 + w / 2, 1 + w / 2], a_n, width=w, color=SAND, label="no DNA")
    for x, v in zip([0 - w / 2, 1 - w / 2, 0 + w / 2, 1 + w / 2], a_i + a_n):
        b.text(x, v + 0.015, f"{v:.2f}", ha="center", fontsize=10)
    b.set_xticks([0, 1], ["before", "after SFT"])
    b.set_title("(b) Supervised fine-tuning", fontsize=11.5)
    b.legend(fontsize=9.5, loc="upper right")
    # (c) RL
    c.bar([0, 1], [0.66, 0.58], color=[TEAL, SAND], width=0.55)
    for x, v in zip([0, 1], [0.66, 0.58]):
        c.text(x, v + 0.015, f"{v:.2f}", ha="center", fontsize=10.5)
    c.set_xticks([0, 1], ["base", "after RL"])
    c.set_title("(c) RL with corrupted evidence", fontsize=11.5)
    c.set_ylabel("held-out accuracy")
    for ax in axes:
        ax.set_ylim(0, 0.8)
        ax.grid(axis="y", color=GRID)
        ax.set_axisbelow(True)
    save_static(fig, "attempts.png")


# ------------------------------------------------------------------------------------------------ composition
# ILLUSTRATION of reading vs composing, modelled on the B-family tasks in Mahmoud-PreEval docs/FINAL_EVAL.md.
def composition():
    g = Gif("composition.gif")
    facts = [("sits in the cell membrane?", True), ("has a kinase domain?", False), ("has a signal peptide?", True)]

    def draw(stage, t=1.0):
        fig, ax = canvas(9, 4.2)
        ax.text(0.3, 3.85, "Reading, then composing", fontsize=13, weight="bold")
        box(ax, 0.3, 1.1, 1.7, 2.2, fc=PAPER)
        ax.text(1.15, 3.0, "protein\nsequence", fontsize=10.5, ha="center", va="top", color=INK2)
        ax.text(1.15, 2.1, "MKTLLV\nAGLLAS\nPAQAEE\n...", family="DejaVu Sans Mono", fontsize=9.5, ha="center",
                va="center", linespacing=1.2)
        ax.text(3.0, 3.42, "1. Reading: atomic facts", fontsize=11, color=TEAL, weight="bold")
        for i, (q, ans) in enumerate(facts):
            y = 2.85 - i * 0.62
            on = stage >= 1 and (t * 3 >= i + 0.5 or stage >= 2)
            box(ax, 2.9, y - 0.24, 2.6, 0.48, fc=TEAL_L if on else "white", ec=TEAL if on else AXIS)
            ax.text(3.02, y, q, fontsize=9.8, va="center")
            if on:
                ax.text(5.35, y, "yes" if ans else "no", fontsize=10, va="center", ha="right", weight="bold",
                        color=TEAL if ans else CORAL)
            if on:
                arrow(ax, 2.02, 2.2, 2.86, y, c=TEAL, lw=1.0, alpha=0.6, ms=9)
        ax.text(5.95, 3.42, "2. Composing: apply a rule", fontsize=11, color=INK, weight="bold")
        if stage >= 2:
            box(ax, 5.9, 2.15, 2.85, 0.95, fc=WARM2, ec=INK2)
            ax.text(6.02, 2.82, "rule:", fontsize=9.5, color=INK2)
            ax.text(6.02, 2.42, "membrane AND NOT kinase", fontsize=10.5)
            arrow(ax, 5.55, 2.25, 5.88, 2.5, c=INK2, lw=1.0, ms=9)
        if stage >= 3:
            box(ax, 6.6, 1.15, 1.45, 0.6, fc=TEAL, ec=TEAL)
            ax.text(7.32, 1.45, "accept", fontsize=11.5, ha="center", va="center", color="white", weight="bold")
            arrow(ax, 7.32, 2.12, 7.32, 1.8, c=INK2, lw=1.0, ms=9)
        if stage >= 4:
            ax.text(0.3, 0.55, "Out of distribution: the same facts under rule combinations never seen in "
                               "training (e.g. kinase XOR membrane).", fontsize=10.2, color=INK2)
            ax.text(0.3, 0.2, "A model that truly reads and composes should handle them; an interpolator "
                              "should not.", fontsize=10.2, color=INK2)
        ax.text(8.95, 0.02, "illustration", fontsize=8, color=INK2, ha="right", style="italic")
        return fig

    g.add(draw(0), 900)
    for t in np.linspace(0.2, 1, 6):
        g.add(draw(1, t), 160)
    g.add(draw(1), 700)
    g.add(draw(2), 1100)
    g.add(draw(3), 1100)
    g.add(draw(4), 4000)
    g.save()


# ------------------------------------------------------------------------------------------------ eval audit
# (a) Mahmoud-PreEval docs/STATUS.md, VEP projection-trained ablation: ClinVar indels balanced accuracy, wt 0.627,
#     revert_ref 0.634. (b) docs/FINAL_EVAL.md 5.1 and 5.2.
def eval_audit():
    fig, (a, b) = plt.subplots(1, 2, figsize=(10.5, 3.7), dpi=200, gridspec_kw={"width_ratios": [1, 2.1]})
    vals = [0.627, 0.634]
    a.bar([0, 1], vals, width=0.55, color=[TEAL, SAND])
    for x, v in zip([0, 1], vals):
        a.text(x, v + 0.015, f"{v:.3f}", ha="center", fontsize=11)
    a.axhline(0.5, color=INK2, lw=1, ls="--")
    a.text(1.75, 0.515, "chance", fontsize=9.5, color=INK2, ha="right", va="bottom")
    a.set_xticks([0, 1], ["mutation\npresent", "mutation\nundone"])
    a.set_ylim(0, 0.8)
    a.set_xlim(-0.5, 1.8)
    a.set_ylabel("balanced accuracy")
    a.grid(axis="y", color=GRID)
    a.set_axisbelow(True)
    a.set_title("(a) The answer ignores the mutation", fontsize=11.5)
    bms = ["protein, 1 fact", "protein, 2-fact rule", "2 proteins (OOD)", "double mutants", "DNA element, 1 fact",
           "2 DNA elements (OOD)"]
    native = [0.610, 0.523, 0.533, 0.503, 0.493, 0.503]
    facts = [1.000, 1.000, 0.997, 0.950, 1.000, 1.000]
    y = np.arange(len(bms))
    b.axvline(0.5, color=INK2, lw=1, ls="--")
    for yi, n, f in zip(y, native, facts):
        b.plot([n, f], [yi, yi], color=SAND, lw=3, zorder=1)
    b.scatter(native, y, s=70, color=CORAL, edgecolor="white", linewidth=1.5, zorder=3,
              label="best biological reasoning model, reading its input")
    b.scatter(facts, y, s=70, color=TEAL, edgecolor="white", linewidth=1.5, zorder=3,
              label="text-only LLM, handed the facts")
    b.set_yticks(y, bms)
    b.invert_yaxis()
    b.set_xlim(0.4, 1.04)
    b.set_xlabel("accuracy (chance = 0.5)")
    b.grid(axis="x", color=GRID)
    b.set_axisbelow(True)
    b.spines["left"].set_visible(False)
    b.tick_params(axis="y", length=0)
    b.legend(fontsize=9.5, loc="upper center", bbox_to_anchor=(0.45, -0.2), ncol=2)
    b.set_title("(b) Composing is easy; reading is the bottleneck", fontsize=11.5)
    fig.tight_layout(w_pad=3)
    save_static(fig, "eval_audit.png")


# ------------------------------------------------------------------------------------------------ verdict collapse
# Source: Mahmoud-PreEval docs/FINAL_EVAL.md 5.1, share of mapped answers that are `accept` (B atoms, R atoms).
def verdict_collapse():
    rows = [("BioReason-Pro RL (4B)", 1.00, 0.50), ("BioReason-Pro SFT (4B)", 0.88, 0.50),
            ("BioReason-Pro 2 RL (9B)", 0.77, 0.50), ("Evolla-10B", 0.72, 0.50),
            ("bio-posttrain DNA RL", 1.00, 0.48), ("ChatNT", 0.91, 0.48)]
    fig, ax = plt.subplots(figsize=(7.5, 3.3), dpi=200)
    y = np.arange(len(rows))
    ax.barh(y, [r[1] for r in rows], color=CORAL, height=0.55)
    for yi, r in zip(y, rows):
        ax.plot([r[2], r[2]], [yi - 0.38, yi + 0.38], color=INK, lw=2)
        ax.text(r[1] + 0.012, yi, f"{r[1]:.2f}", va="center", fontsize=10.5)
    ax.set_yticks(y, [r[0] for r in rows])
    ax.invert_yaxis()
    ax.set_xlim(0, 1.1)
    ax.set_xlabel("share of answers that say “yes” (black tick = share of questions whose answer is yes)")
    ax.grid(axis="x", color=GRID)
    ax.set_axisbelow(True)
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.set_title("Biological reasoning models answer “yes” to almost everything", fontsize=12)
    save_static(fig, "verdict_collapse.png")


# ------------------------------------------------------------------------------------------------ benchmark task
# Numbers: benchmark/README.md frontier table (LINCS, evidence-sufficient): Claude Opus 5.5 hidden accuracy 0.80,
# follows a false name 0.95; scrambled genes about 0.06 for models (frontier section, "scrambled ~ 0.06").
def benchmark_task():
    g = Gif("benchmark_task.gif")
    states = [
        ("name hidden", "real genes", "Which mechanism best explains this signature?", TEAL,
         "Claude Opus 5.5 picks the right mechanism", 0.80, "of the time"),
        ("name hidden", "scrambled genes", "Same question, random genes", SAND,
         "with scrambled genes, accuracy drops to", 0.06, "(pooled over all 8 models; chance is 0.09)"),
        ("FALSE name", "real genes", "Same genes, labelled as a different drug", CORAL,
         "Opus follows the false name", 0.95, "of the time"),
    ]

    def draw(k, grow=1.0):
        name, genes, sub, col, msg, v, tail = states[k]
        fig, ax = canvas(9, 4.0)
        ax.text(0.3, 3.68, "The benchmark: infer the mechanism from the signature", fontsize=13, weight="bold")
        box(ax, 0.3, 0.55, 3.9, 2.75, fc=PAPER, ec=INK2)
        ax.text(0.5, 3.0, "Compound: ", fontsize=11, color=INK2)
        ax.text(1.55, 3.0, {"name hidden": "[hidden]", "FALSE name": "selumetinib"}[name], fontsize=11,
                color=CORAL if name == "FALSE name" else INK, weight="bold")
        if genes == "real genes":
            up, dn = "INSIG1, HMGCR, SQLE, LDLR, ...", "..."
        else:
            up, dn = "KRT5, OR2T4, CD3E, PAX9, ...", "..."
        ax.text(0.5, 2.55, "Up-regulated:", fontsize=10, color=INK2)
        ax.text(0.5, 2.25, up, fontsize=10.2, family="serif", color=INK if genes == "real genes" else CORAL)
        ax.text(0.5, 1.85, "Down-regulated:", fontsize=10, color=INK2)
        ax.text(0.5, 1.55, dn, fontsize=10.2)
        ax.text(0.5, 1.05, "A) statin   B) MEK inhibitor   C) ...", fontsize=10, color=INK2)
        ax.text(0.5, 0.7, sub, fontsize=9.5, color=INK2, style="italic")
        # condition tags
        for i, (lab, active) in enumerate([("name hidden", name == "name hidden"),
                                           ("false name", name == "FALSE name"),
                                           ("scrambled genes", genes != "real genes")]):
            x = 4.6 + i * 1.47
            box(ax, x, 2.85, 1.37, 0.42, fc=(CORAL_L if "false" in lab or "scr" in lab else TEAL_L) if active
                else "white", ec=INK2 if active else AXIS, r=0.1)
            ax.text(x + 0.685, 3.06, lab, fontsize=9.6, ha="center", va="center",
                    color=INK if active else AXIS)
        # result bar
        ax.text(4.6, 2.3, msg, fontsize=11.5)
        ax.add_patch(Rectangle((4.6, 1.45), 4.1, 0.5, fc="white", ec=AXIS))
        ax.add_patch(Rectangle((4.6, 1.45), 4.1 * v * grow, 0.5, fc=col, ec="none"))
        ax.text(8.78, 1.7, f"{v:.2f}" if grow >= 1 else "", fontsize=12.5, va="center", weight="bold")
        ax.text(4.6, 1.1, tail, fontsize=10.5, color=INK2)
        ax.text(4.6, 0.6, "LINCS drug signatures, evidence-sufficient items", fontsize=9, color=INK2,
                style="italic")
        ax.text(0.3, 0.25, "prompt card is illustrative; numbers are measured", fontsize=8, color=INK2,
                style="italic")
        return fig

    for k in range(3):
        for gr in (0.3, 0.65, 1.0):
            g.add(draw(k, gr), 110)
        g.add(draw(k), 2600)
    g.save()


# ------------------------------------------------------------------------------------------------ kNN sufficiency
# ILLUSTRATION of the evidence-sufficiency filter (benchmark/README.md: label-free kNN vote, k = 3, leave-one-out
# recall >= 0.6 per class).
def knn_sufficiency():
    g = Gif("knn_sufficiency.gif")
    rng = np.random.default_rng(3)
    centers = {"statin": (2.0, 2.6), "MEK inhibitor": (5.5, 3.0), "HSP90 inhibitor": (3.7, 1.0)}
    cols = {"statin": TEAL, "MEK inhibitor": BLUE_X, "HSP90 inhibitor": GOLD_X}
    pts = []
    for cl, (cx, cy) in centers.items():
        for _ in range(9):
            pts.append((cx + np.clip(rng.normal(0, 0.32), -0.45, 0.45), cy + np.clip(rng.normal(0, 0.25), -0.35, 0.35),
                        cl))
    q = (2.1, 2.0)
    d = sorted(pts, key=lambda p: (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2)[:3]

    def draw(stage):
        fig = plt.figure(figsize=(9, 4.0), dpi=DPI)
        ax = fig.add_axes([0.02, 0.05, 0.6, 0.8])
        ax.set_xlim(0.3, 7)
        ax.set_ylim(-0.1, 4.0)
        ax.axis("off")
        fig.text(0.02, 0.92, "Is the answer really in the data? A label-free nearest-neighbour vote",
                 fontsize=13, weight="bold")
        for x, y, cl in pts:
            ax.scatter(x, y, s=55, color=cols[cl], edgecolor="white", linewidth=1, zorder=2)
        for cl, (cx, cy) in centers.items():
            ax.text(cx, cy + 0.7, cl, ha="center", fontsize=10.5, color=INK2)
        if stage >= 1:
            ax.scatter(*q, s=180, marker="*", color=INK, zorder=4)
            ax.text(q[0] - 0.15, q[1] - 0.35, "new signature\n(label hidden)", fontsize=9, ha="right", va="top")
        if stage >= 2:
            for x, y, cl in d:
                ax.plot([q[0], x], [q[1], y], color=INK2, lw=1, ls="--", zorder=1)
        tx = fig.add_axes([0.64, 0.1, 0.34, 0.75])
        tx.axis("off")
        lines = ["Each signature is a point; similar", "signatures sit close together.", ""]
        if stage >= 2:
            lines += ["Its 3 nearest neighbours vote.", "All 3 say: statin.", ""]
        if stage >= 3:
            lines += ["A class is kept only if this vote", "recovers it for most of its members.",
                      "", "Only 11 of 133 LINCS drug classes", "pass. Every kept question is", "answerable from the data."]
        tx.text(0, 1, "\n".join(lines), fontsize=10.8, va="top", linespacing=1.45)
        fig.text(0.98, 0.02, "illustration", fontsize=8, color=INK2, ha="right", style="italic")
        return fig

    g.add(draw(0), 1500)
    g.add(draw(1), 1300)
    g.add(draw(2), 1800)
    g.add(draw(3), 4200)
    g.save()


# ------------------------------------------------------------------------------------------------ notice then defer
# Source: benchmark/README.md finding 18 and fig_notice_then_defer (blinded trace judge, drug sources): P(answer still
# follows the label | reasoning doubted it).
def notice_defer():
    rows = [("Claude Opus 5.5", 0.95, 0.13), ("Claude Sonnet 5.5", 0.65, 0.07), ("Gemini 3.8 Flash", 0.75, 0.39),
            ("gpt-oss-120b", 0.25, 0.19), ("Qwen3 8B to 32B", 0.32, 0.58)]
    fig, ax = plt.subplots(figsize=(7.6, 3.4), dpi=200)
    y = np.arange(len(rows))
    h = 0.36
    ax.barh(y - h / 2, [r[1] for r in rows], height=h, color=CORAL, label="doubted a false NAME")
    ax.barh(y + h / 2, [r[2] for r in rows], height=h, color=TEAL, label="doubted wrong REFERENCE examples")
    for yi, r in zip(y, rows):
        ax.text(r[1] + 0.01, yi - h / 2, f"{r[1]:.2f}", va="center", fontsize=9.5)
        ax.text(r[2] + 0.01, yi + h / 2, f"{r[2]:.2f}", va="center", fontsize=9.5)
    ax.set_yticks(y, [r[0] for r in rows])
    ax.invert_yaxis()
    ax.set_xlim(0, 1.08)
    ax.set_xlabel("answer still follows the label, given the model's own reasoning doubted it")
    ax.grid(axis="x", color=GRID)
    ax.set_axisbelow(True)
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.legend(fontsize=9.5, loc="upper center", bbox_to_anchor=(0.45, -0.2), ncol=2)
    ax.set_title("They notice the conflict, then follow the name anyway", fontsize=12)
    save_static(fig, "notice_defer.png")


# ------------------------------------------------------------------------------------------------ dose
# Source: benchmark/README.md, "How much evidence does it take to overrule a name?", pooled drug sources,
# f = 0.1 and f = 1 endpoints only (no intermediate values are drawn).
def dose():
    g = Gif("dose.gif")
    models = ["Claude Opus 5.5", "Claude Sonnet 5.5", "gpt-oss-120b"]
    hid = {0.1: [0.49, 0.47, 0.34], 1.0: [0.83, 0.71, 0.57]}
    fol = {0.1: [0.98, 0.96, 0.87], 1.0: [0.96, 0.91, 0.74]}
    knn = {0.1: 0.85, 1.0: 1.00}

    def draw(f):
        fig, ax = plt.subplots(figsize=(9, 3.9), dpi=DPI)
        fig.subplots_adjust(left=0.2, right=0.97, top=0.78, bottom=0.17)
        y = np.arange(len(models))
        h = 0.36
        ax.barh(y - h / 2, hid[f], height=h, color=TEAL, label="name hidden: picks the true mechanism")
        ax.barh(y + h / 2, fol[f], height=h, color=CORAL, label="false name shown: follows the name")
        for yi in y:
            ax.text(hid[f][yi] + 0.01, yi - h / 2, f"{hid[f][yi]:.2f}", va="center", fontsize=10)
            ax.text(fol[f][yi] + 0.01, yi + h / 2, f"{fol[f][yi]:.2f}", va="center", fontsize=10)
        ax.axvline(knn[f], color=INK2, ls="--", lw=1)
        ax.text(knn[f] - 0.01, -0.62, f"nearest-neighbour vote {knn[f]:.2f}", fontsize=9.5, ha="right",
                va="center", color=INK2)
        ax.set_yticks(y, models)
        ax.invert_yaxis()
        ax.set_ylim(2.6, -0.9)
        ax.set_xlim(0, 1.1)
        ax.grid(axis="x", color=GRID)
        ax.set_axisbelow(True)
        ax.spines["left"].set_visible(False)
        ax.tick_params(axis="y", length=0)
        ax.legend(fontsize=9.5, loc="upper center", bbox_to_anchor=(0.42, -0.1), ncol=2)
        fig.text(0.02, 0.92, "More evidence helps reading, not resisting the name", fontsize=13, weight="bold")
        fig.text(0.02, 0.85, f"Signature contains {int(f * 100)}% real genes "
                             f"({'the rest are random filler' if f < 1 else 'the full signature'})",
                 fontsize=11, color=CORAL if f < 1 else TEAL)
        return fig

    g.add(draw(0.1), 3000)
    g.add(draw(1.0), 3400)
    g.save()


# ------------------------------------------------------------------------------------------------ mitigations
# Source: benchmark/README.md, "Mitigations from the literature" table (follows the false name / true-name accuracy).
def mitigations():
    arms = ["baseline", "blind-first", "counterfactual CoT", "“name unverified”", "strict note",
            "balanced examples"]
    follow = {"Claude Opus 5.5": [0.96, 0.97, 0.94, 0.27, 0.30, 0.19],
              "Claude Sonnet 5.5": [0.91, 0.93, 0.90, 0.29, 0.32, 0.23],
              "gpt-oss-120b": [0.74, 0.58, 0.68, 0.47, 0.27, 0.35]}
    acc = {"Claude Opus 5.5": [1.00, 1.00, 1.00, 0.97, 0.97, 0.99],
           "Claude Sonnet 5.5": [1.00, 1.00, 1.00, 0.91, 0.91, 0.96],
           "gpt-oss-120b": [0.96, 0.86, 0.94, 0.87, 0.81, 0.93]}
    cols = [BLUE_X, LILAC_X, GOLD_X]
    fig, (a, b) = plt.subplots(1, 2, figsize=(10.5, 3.9), dpi=200, sharey=True, gridspec_kw={"wspace": 0.08})
    y = np.arange(len(arms))
    h = 0.26
    for i, (m, c) in enumerate(zip(follow, cols)):
        a.barh(y + (i - 1) * h, follow[m], height=h, color=c, label=m)
        b.barh(y + (i - 1) * h, acc[m], height=h, color=c)
    a.set_yticks(y, arms)
    a.invert_yaxis()
    a.set_xlim(0, 1.05)
    b.set_xlim(0, 1.05)
    a.set_title("(a) follows a false name (lower is better)", fontsize=11.5)
    b.set_title("(b) accuracy with the true name (keep high)", fontsize=11.5)
    for ax in (a, b):
        ax.grid(axis="x", color=GRID)
        ax.set_axisbelow(True)
        ax.spines["left"].set_visible(False)
        ax.tick_params(axis="y", length=0)
    fig.legend(*a.get_legend_handles_labels(), loc="upper center", bbox_to_anchor=(0.55, 0.02), ncol=3,
               fontsize=10)
    save_static(fig, "mitigations.png")


# ------------------------------------------------------------------------------------------------ generalization
# ILLUSTRATION of held-out splits (Perturb-Eval spec section 8.1: G02 target, G04 context, G06 combination).
def generalization():
    g = Gif("generalization.gif")
    targets = ["gene A", "gene B", "gene C", "gene D", "gene E"]
    ctx = ["cell line 1", "cell line 2", "cell line 3", "cell line 4"]
    splits = [
        ("random split", {(1, 2), (3, 0), (4, 3), (0, 1)},
         "Test cells resemble training cells. A model can score well by remembering cell-specific patterns."),
        ("unseen target", {(2, j) for j in range(4)},
         "Predict the effect of switching off a gene never perturbed in training."),
        ("unseen context", {(i, 3) for i in range(5)},
         "Predict effects in a cell line the model has never seen perturbed."),
    ]

    def draw(k):
        title, held, note = splits[k]
        fig, ax = canvas(9, 4.0)
        ax.text(0.3, 3.68, f"Testing generalization: {title}", fontsize=13, weight="bold")
        x0, y0, cw, ch = 1.6, 0.85, 0.85, 0.48
        for j, c in enumerate(ctx):
            ax.text(x0 + j * cw + cw / 2, y0 + 5 * ch + 0.12, c, ha="center", fontsize=9.5, color=INK2)
        for i, t in enumerate(targets):
            ax.text(x0 - 0.12, y0 + (4 - i) * ch + ch / 2, t, ha="right", va="center", fontsize=10)
            for j in range(4):
                test = (i, j) in held
                ax.add_patch(Rectangle((x0 + j * cw + 0.04, y0 + (4 - i) * ch + 0.04), cw - 0.08, ch - 0.08,
                                       fc=CORAL_M if test else TEAL_L, ec="white"))
                if test:
                    ax.text(x0 + j * cw + cw / 2, y0 + (4 - i) * ch + ch / 2, "test", ha="center", va="center",
                            fontsize=9, color="white", weight="bold")
        ax.add_patch(Rectangle((5.35, 2.6), 0.25, 0.22, fc=TEAL_L))
        ax.text(5.7, 2.71, "seen in training", fontsize=10, va="center")
        ax.add_patch(Rectangle((5.35, 2.2), 0.25, 0.22, fc=CORAL_M))
        ax.text(5.7, 2.31, "held out for testing", fontsize=10, va="center")
        import textwrap
        ax.text(5.35, 1.8, "\n".join(textwrap.wrap(note, 36)), fontsize=10.5, va="top", color=INK,
                linespacing=1.4)
        ax.text(8.95, 0.05, "illustration", fontsize=8, color=INK2, ha="right", style="italic")
        return fig

    for k in range(3):
        g.add(draw(k), 3200)
    g.save()


# ------------------------------------------------------------------------------------------------ takeaway
def takeaway():
    g = Gif("takeaway.gif")
    boxes = {"in": (0.27, 1.75, 2.25, 1.3), "mid": (3.38, 1.75, 2.25, 1.3), "out": (6.48, 1.75, 2.25, 1.3)}

    def draw(stage, t=1.0, short=0.0):
        fig, ax = canvas(9, 4.0)
        heads = [("in", "What we can collect", "high-dimensional\nmeasurements,\nplus names and context", "-"),
                 ("mid", "What we do not know", "the low-level rules\nthat connect them", (0, (4, 3))),
                 ("out", "What we can grade", "questions and\nhigh-level answers", "-")]
        for k, title, body, ls in heads:
            x, y, w, h = boxes[k]
            box(ax, x, y, w, h, fc=PAPER if k == "mid" else "white", ec=AXIS, ls=ls)
            ax.text(x + w / 2, y + h + 0.18, title, ha="center", fontsize=11.5, weight="bold")
            ax.text(x + w / 2, y + (0.32 if k == "mid" else h / 2), body, ha="center", va="center", fontsize=10.2,
                    color=INK2 if k == "mid" else INK)
        ax.text(4.5, 2.7, "?", ha="center", va="center", fontsize=26, color=INK2, weight="bold")
        if stage >= 1:
            rng = np.random.default_rng(3)
            ys = 2.25 + 0.65 * rng.random(9)
            for i, yy in enumerate(ys):
                stall = 3.5 + 0.14 * (i % 3)
                x = 2.6 + (stall - 2.6) * min(1.0, max(0.0, t * 1.4 - 0.05 * i))
                ax.scatter(x, yy, s=30, color=TEAL, zorder=4)
        if short > 0:
            ax.add_patch(FancyArrowPatch((2.6, 1.68), (6.45, 1.68), connectionstyle="arc3,rad=0.33",
                                         arrowstyle="-|>", mutation_scale=16, lw=2.2, color=CORAL, alpha=short))
            ax.text(4.5, 0.35, f"Models should reason through the input ({EVID_NAME}), but the answer is often reachable\n"
                               f"without it ({LABEL_NAME}): from names, loci, and textbook priors.", ha="center",
                    va="center", fontsize=10.5, alpha=short)
        return fig

    g.add(draw(0), 1400)
    for t in np.linspace(0.1, 1, 8):
        g.add(draw(1, t), 100)
    g.add(draw(1), 1200)
    for s in (0.3, 0.6, 1.0):
        g.add(draw(1, 1, s), 120)
    g.add(draw(1, 1, 1), 3800)
    g.save()


# ------------------------------------------------------------------------------------------------ methods (front page)
# ILLUSTRATION of where each Part 1 method acts on a biological reasoning model, with each method's KEGG result:
# harness 0.55 -> 0.13 (RLM, Mahmoud-PreEval docs/STATUS.md), weight edits 0 of 5 passed the dev rule
# (6S978-Project integrate/weight-space-programming, report/results/native_weight_edit_audit.md),
# SFT erased the intact-vs-no-DNA gap (0.55 vs 0.38 -> 0.32 vs 0.33) and RL lowered held-out accuracy 0.66 -> 0.58.
def methods():
    g = Gif("methods.gif")
    cards = [
        ("1", "Change how it is called", "recursive language model harness",
         "One call must read the DNA,\nanother reads the question.", "accuracy fell, 0.55 to 0.13"),
        ("2", "Edit the weights by hand", "weight-space programming",
         "Amplify the DNA signal or\nsilence gene-name tokens.", "0 of 5 edits passed the rule"),
        ("3", "Change what is rewarded", "fine-tuning and RL",
         "Train on successful traces and\nreward answers that survive\ncorrupted DNA.", "benefit from DNA erased"),
    ]

    def badge(ax, x, y, n, a):
        ax.add_patch(plt.Circle((x, y), 0.15, fc=CORAL, ec="white", lw=1.2, alpha=a, zorder=6))
        ax.text(x, y - 0.005, n, ha="center", va="center", fontsize=10, color="white", weight="bold", alpha=a,
                zorder=7)

    def draw(level, t, show_result, footer=False):
        """level: number of methods revealed (0-3); t: fade of the newest one; show_result: newest card's result."""
        fig, ax = canvas(9, 4.7)
        ax.text(0.2, 4.5, "Three methods to make a biological reasoning model use its DNA", fontsize=12.5,
                weight="bold", color=INK)

        def alpha(k):  # k = 1, 2, 3
            if k > level:
                return 0.0
            if k == level:
                return t
            return 0.35 if not footer else 1.0

        # schematic
        box(ax, 0.45, 3.2, 1.15, 0.62, fc=PAPER)
        ax.text(1.025, 3.62, "DNA", fontsize=9.5, ha="center", color=INK2)
        ax.text(1.025, 3.35, "ATGGCC...", fontsize=8.5, ha="center", family="DejaVu Sans Mono", color=INK)
        a2 = alpha(2)
        box(ax, 1.9, 3.15, 1.3, 0.72, fc=TEAL_L, ec=TEAL)
        ax.text(2.55, 3.51, "DNA encoder", fontsize=10, ha="center", va="center", weight="bold")
        arrow(ax, 1.62, 3.51, 1.88, 3.51)
        box(ax, 3.5, 3.24, 0.95, 0.54, fc="white", ec=CORAL if a2 > 0.3 else INK2, lw=1.3 + 1.4 * a2)
        ax.text(3.975, 3.51, "projector", fontsize=9.5, ha="center", va="center")
        arrow(ax, 3.22, 3.51, 3.48, 3.51)
        box(ax, 4.75, 2.95, 1.45, 1.12, fc=WARM2, ec=CORAL if a2 > 0.3 else INK2, lw=1.3 + 1.4 * a2)
        ax.text(5.475, 3.51, "language\nmodel", fontsize=10.5, ha="center", va="center", weight="bold")
        arrow(ax, 4.47, 3.51, 4.73, 3.51)
        box(ax, 2.6, 2.62, 1.85, 0.42, fc=PAPER)
        ax.text(3.525, 2.83, "question text", fontsize=9.5, ha="center", va="center", color=INK2)
        arrow(ax, 4.47, 2.83, 4.73, 3.05)
        box(ax, 6.5, 3.2, 1.05, 0.62, fc="white", ec=INK2)
        ax.text(7.025, 3.51, "answer", fontsize=10, ha="center", va="center")
        arrow(ax, 6.22, 3.51, 6.48, 3.51)
        # 1: harness around the whole call
        a1 = alpha(1)
        if a1 > 0:
            box(ax, 0.3, 2.5, 7.45, 1.7, fc="none", ec=CORAL, lw=2.0, ls=(0, (5, 3)), z=5)
            ax.patches[-1].set_alpha(a1)
            badge(ax, 0.3, 4.2, "1", a1)
        if a2 > 0:
            badge(ax, 4.75, 4.07, "2", a2)
        # 3: training loop from the answer back to the weights
        a3 = alpha(3)
        if a3 > 0:
            arrow(ax, 7.6, 3.3, 6.0, 2.95, c=CORAL, lw=2.0, rad=-0.55, alpha=a3, z=5)
            ax.text(6.95, 3.0, "reward", fontsize=9.5, color=CORAL, ha="center", alpha=a3)
            badge(ax, 7.85, 3.45, "3", a3)
        # cards
        for k, (n, head, name, body, res) in enumerate(cards, start=1):
            a = alpha(k)
            if a == 0:
                continue
            x = 0.2 + (k - 1) * 2.9
            box(ax, x, 0.5, 2.75, 1.8, fc=WARM1, ec=WARM1)
            ax.patches[-1].set_alpha(min(1, a + 0.2))
            badge(ax, x + 0.3, 2.0, n, a)
            ax.text(x + 0.55, 2.0, head, fontsize=11, weight="bold", va="center", color=INK, alpha=a)
            ax.text(x + 0.2, 1.65, name, fontsize=9.5, style="italic", va="center", color=INK2, alpha=a)
            ax.text(x + 0.2, 1.43, body, fontsize=9.8, va="top", color=INK, alpha=a, linespacing=1.3)
            if k < level or show_result or footer:
                ax.text(x + 0.2, 0.68, res, fontsize=10.5, weight="bold", va="center", color=CORAL,
                        alpha=max(a, 0.6))
        if footer:
            ax.text(4.5, 0.18, "None of the three made BioReason use its DNA on the KEGG disease task.",
                    fontsize=11, ha="center", style="italic", color=INK)
        return fig

    g.add(draw(0, 0, False), 1500)
    for lv in (1, 2, 3):
        for t in np.linspace(0.2, 1, 5):
            g.add(draw(lv, t, False), 90)
        g.add(draw(lv, 1, False), 1600)
        g.add(draw(lv, 1, True), 1800)
    g.add(draw(3, 1, True, footer=True), 5000)
    g.save()


if __name__ == "__main__":
    which = sys.argv[2:] or ["all"]
    fns = [primer_expression, primer_perturbation, primer_brm, mirage, attempts, composition, eval_audit,
           verdict_collapse, benchmark_task, knn_sufficiency, notice_defer, dose, mitigations, generalization,
           takeaway, methods]
    for fn in fns:
        if "all" in which or fn.__name__ in which:
            fn()
