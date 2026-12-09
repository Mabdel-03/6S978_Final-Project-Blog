"""Slide figures for the 6.S978 final presentation, in the blog's house style."""
import os
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle  # noqa: E402
from PIL import Image  # noqa: E402

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "slides/figures")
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


# ================================================================================================ slide figures
# Every number is copied from the project repository (Mabdel-03/6S978-Project) or the blog post; the source is
# noted beside it. Panels marked "illustration" show a concept, not data.
DPI = 140
plt.rcParams.update({"font.size": 12})
MONO = {"family": "monospace"}


def note(ax, text, w=9):
    ax.text(w - 0.05, 0.06, text, fontsize=8.5, color=INK2, ha="right", style="italic")


# ------------------------------------------------------------------------------------------------ input tests
def input_tests():
    """Three ways to test whether an answer depends on the biological input (illustration)."""
    g = Gif("input_tests.gif")
    cards = [
        ("intact", "ATGGC", "T", "TAGCA", TEAL, "Which disease is this\nvariant linked to?",
         "the reference point"),
        ("shuffle", "GTACA", "T", "GCGTA", TEAL_M, "Which disease is this\nvariant linked to?",
         "same letters, scrambled:\naccuracy should drop"),
        ("remove", "", "", "", SAND, "Which disease is this\nvariant linked to?",
         "no biology at all:\naccuracy should drop"),
        ("conflict", "ATGGC", "T", "TAGCA", TEAL, "Variant in a gene linked\nto disease B. Which disease?",
         "DNA says A, text says B:\na reader should answer A"),
    ]

    def draw(k):
        fig, ax = canvas(9, 4.2)
        ax.text(0.25, 3.9, "Change the biology, keep the text, and watch whether the answer moves",
                fontsize=13, weight="bold", color=INK)
        for i, (name, a, m, b, col, q, out) in enumerate(cards):
            x = 0.25 + i * 2.2
            on = (k is None) or (i == k)
            alpha = 1.0 if on else 0.28
            box(ax, x, 0.55, 2.0, 3.05, fc="white", ec=INK if (k == i) else AXIS, lw=1.8 if k == i else 1.1)
            ax.text(x + 1.0, 3.3, name, ha="center", fontsize=13, weight="bold", color=INK, alpha=alpha)
            ax.text(x + 0.15, 2.95, "DNA input", fontsize=9.5, color=INK2, alpha=alpha)
            if name == "remove":
                ax.text(x + 0.15, 2.62, "(none)", fontsize=12, color=INK2, alpha=alpha, **MONO)
            else:
                ax.text(x + 0.15, 2.62, a, fontsize=12.5, color=col if name != "intact" else INK, alpha=alpha,
                        **MONO)
                ax.text(x + 0.15 + 0.62, 2.62, m, fontsize=12.5, color=CORAL, weight="bold", alpha=alpha, **MONO)
                ax.text(x + 0.15 + 0.78, 2.62, b, fontsize=12.5, color=col if name != "intact" else INK,
                        alpha=alpha, **MONO)
            ax.text(x + 0.15, 2.3, "text question", fontsize=9.5, color=INK2, alpha=alpha)
            ax.text(x + 0.15, 2.17, q, fontsize=9.5, color=CORAL if name == "conflict" else INK, va="top",
                    alpha=alpha, linespacing=1.3)
            ax.plot([x + 0.15, x + 1.85], [1.45, 1.45], color=GRID, lw=1, alpha=alpha)
            ax.text(x + 0.15, 1.3, out, fontsize=10, color=INK, va="top", alpha=alpha, linespacing=1.35)
        note(ax, "illustration")
        return fig

    g.add(draw(None), 1600)
    for k in range(4):
        g.add(draw(k), 2200)
    g.add(draw(None), 2500)
    g.save()


# ------------------------------------------------------------------------------------------------ RLM harness
def rlm():
    """RLM harness schematic + KEGG accuracy (blog post section 3.1; repo experiments/harness_opt)."""
    g = Gif("rlm.gif")
    code = [
        (">>> ctx.keys()", "dict_keys(['dna', 'question'])"),
        (">>> fact = llm(ctx['dna'], 'what does the variant change?')", None),
        (">>> ans = llm(ctx['question'] + fact)", None),
        (">>> FINAL(ans)", None),
    ]

    def draw(n_lines, bars):
        fig, ax = canvas(9, 4.2)
        ax.text(0.25, 3.9, "A recursive LM keeps the prompt in a Python REPL and queries its parts",
                fontsize=13, weight="bold", color=INK)
        box(ax, 0.25, 0.55, 5.0, 3.0, fc=WARM1, ec=AXIS)
        ax.text(0.45, 3.25, "REPL (prompt stored as variable ctx)", fontsize=10, color=INK2)
        y = 2.85
        for i, (c, out) in enumerate(code[:n_lines]):
            ax.text(0.45, y, c, fontsize=8.8, color=INK, **MONO)
            y -= 0.34
            if out:
                ax.text(0.45, y, out, fontsize=9.6, color=INK2, **MONO)
                y -= 0.34
        if n_lines >= 2:
            ax.text(0.45, 0.75, "sub-call 1 reads the DNA, sub-call 2 reads the question",
                    fontsize=10, color=TEAL, style="italic")
        # bars
        bx, by, bw = 5.75, 0.95, 3.0
        ax.text(bx, 3.25, "BioReason, KEGG disease accuracy", fontsize=10.5, color=INK2)
        vals = [("one call", 0.55, TEAL), ("coding REPL", 0.14, SAND), ("RLM harness", 0.13, SAND)]
        for i, (lab, v, c) in enumerate(vals):
            yy = 2.6 - i * 0.62
            ax.text(bx, yy + 0.32, lab, fontsize=10.5, color=INK)
            if bars:
                ax.add_patch(Rectangle((bx, yy), bw * v / 0.8, 0.26, fc=c, ec="none"))
                ax.text(bx + bw * v / 0.8 + 0.08, yy + 0.04, f"{v:.2f}", fontsize=11, color=INK)
        if bars:
            ax.text(bx, 0.62, "93% of RLM answers came from the\nharness fallback: BioReason could\n"
                              "not operate a REPL.", fontsize=9.8, color=CORAL, va="top", linespacing=1.3)
        return fig

    for n in range(0, 5):
        g.add(draw(n, False), 1100 if n else 700)
    g.add(draw(4, True), 5000)
    g.save()


# ------------------------------------------------------------------------------------------------ weight edits
def wsp():
    """Five analytical weight edits to BioReason vs matched originals (integrate/weight-space-programming,
    report/results/native_weight_edit_audit.md). x = change in DNA gap (intact minus mean shuffled, pp),
    y = change in correct minority-label answers (of 22)."""
    edits = [  # name, d_gap, d_minority, intact (edited / original)
        ("centering\n(projector bias)", 0.00, -6, "0/96 vs 52/96"),
        ("gene-name token\nablation", -7.29, -3, "30/96 vs 52/96"),
        ("DNA contrast\namplification", 3.47, 0, "48/96 vs 52/96"),
        ("DNA-attention\nhead gain", -6.60 + 3.82, -1, "45/96 vs 50/96"),
        ("gene-attention\nhead ablation", 3.82 + 3.82, -2, "51/96 vs 50/96"),
    ]
    controls = [(8.68, 5), (-8.68, -5), (-6.60, 4), (3.47 + 3.82, 3), (0.35 + 3.82, 0)]
    fig = plt.figure(figsize=(9, 4.2), dpi=DPI)
    ax = fig.add_axes([0.09, 0.15, 0.6, 0.72])
    ax.axhspan(0, 7, xmin=0.5, xmax=1, color=TEAL_L, alpha=0.5, zorder=0)
    ax.axhline(0, color=AXIS, lw=1)
    ax.axvline(0, color=AXIS, lw=1)
    ax.set_xlim(-12, 12)
    ax.set_ylim(-7, 7)
    ax.text(11.5, 6.3, "goal: both rise", ha="right", fontsize=10.5, color=TEAL, weight="bold")
    for (cx, cy) in controls:
        ax.scatter(cx, cy, s=70, facecolor="white", edgecolor=INK2, lw=1.3, zorder=3)
    offs = [(0.6, -0.2), (0.5, -0.9), (-0.5, -1.0), (-0.5, 0.9), (0.6, -0.4)]
    for (lab, x, y, _), (ox, oy) in zip(edits, offs):
        ax.scatter(x, y, s=95, color=CORAL, zorder=4)
        ax.text(x + ox, y + oy, lab, fontsize=9, color=INK, ha="left" if ox > 0 else "right", va="center",
                linespacing=1.1)
    ax.set_xlabel("change in DNA gap (intact minus shuffled accuracy, points)")
    ax.set_ylabel("change in rare-label answers\n(correct, of 22)")
    ax.set_title("Edits to BioReason's weights vs. the unedited model", loc="left", fontsize=12.5)
    tx = fig.add_axes([0.72, 0.15, 0.27, 0.72])
    tx.axis("off")
    tx.scatter([0.05], [0.93], s=95, color=CORAL)
    tx.text(0.12, 0.93, "targeted edit", va="center", fontsize=10.5)
    tx.scatter([0.05], [0.84], s=70, facecolor="white", edgecolor=INK2, lw=1.3)
    tx.text(0.12, 0.84, "random edit of the\nsame size", va="center", fontsize=10.5, linespacing=1.1)
    tx.text(0.0, 0.66, "No targeted edit raised both\nmetrics, the rule set before\nany edit was scored.\n\n"
                       "Two random controls did,\nso single-split gains here\nare within noise.",
            fontsize=10.5, va="top", color=INK, linespacing=1.35)
    tx.set_xlim(0, 1)
    tx.set_ylim(0, 1)
    save_static(fig, "wsp.png")


# ------------------------------------------------------------------------------------------------ revert
def revert():
    """Undo the mutation (blog 4.1; Mahmoud-PreEval docs/STATUS.md VEP stages). Balanced accuracy on ClinVar indels."""
    g = Gif("revert.gif")
    left, right = "CCTGAAGTTC", "GGACTTCAGA"

    def draw(stage):
        fig, ax = canvas(9, 4.2)
        ax.text(0.25, 3.95, "ClinVar task: is this DNA variant benign or pathogenic?", fontsize=13, weight="bold",
                color=INK)
        ax.text(0.25, 3.62, "input: DNA windows around the variant + the question \"Is this variant benign or "
                "pathogenic?\"     output: one word", fontsize=10, color=INK2)
        labels = ["mutation present", "mutation undone", "DNA from another gene"]
        ax.text(0.25, 3.2, labels[stage], fontsize=11.5, color=INK2, weight="bold")
        if stage < 2:
            ax.text(0.25, 2.7, left, fontsize=17, color=INK, **MONO)
            mid = "GTT" if stage == 0 else "G"
            ax.text(0.25 + 0.152 * len(left), 2.7, mid, fontsize=17, weight="bold",
                    color=CORAL if stage == 0 else TEAL, **MONO)
            ax.text(0.25 + 0.152 * (len(left) + len(mid)), 2.7, right, fontsize=17, color=INK, **MONO)
            ax.text(0.25, 2.25, "an insertion" if stage == 0 else "the reference letter is restored; "
                    "everything else is identical", fontsize=10.5, color=CORAL if stage == 0 else TEAL)
        else:
            ax.text(0.25, 2.7, "TTAGCCAGCATGACGTAGCC", fontsize=17, color=BLUE_X, **MONO)
            ax.text(0.25, 2.25, "a window from a gene with the opposite label", fontsize=10.5, color=INK2)
        # bars
        bx, by = 0.25, 0.55
        vals = [0.627, 0.634, 0.285]
        names = ["present", "undone", "swapped"]
        cols = [CORAL, TEAL, BLUE_X]
        for i in range(stage + 1):
            x = bx + 0.4 + i * 1.6
            h = vals[i] * 2.2
            ax.add_patch(Rectangle((x, by), 1.0, h, fc=cols[i], ec="none", alpha=0.85))
            ax.text(x + 0.5, by + h + 0.06, f"{vals[i]:.3f}", ha="center", fontsize=11.5, color=INK)
            ax.text(x + 0.5, by - 0.2, names[i], ha="center", fontsize=10, color=INK2)
        ax.plot([bx + 0.2, bx + 5.0], [by + 1.1, by + 1.1], ls="--", color=INK2, lw=1)
        ax.text(bx + 5.05, by + 1.1, "chance", fontsize=9.5, color=INK2, va="center")
        ax.text(5.9, 2.0, ["A DNA-trained model scores\n0.627 balanced accuracy.",
                           "If it read the mutation,\naccuracy would fall to chance.\nIt rises to 0.634.",
                           "Its answers follow the\ndonor gene's label (0.285).\nThe DNA tells it where it is,\n"
                           "not what changed."][stage],
                fontsize=11.5, color=INK, va="top", linespacing=1.4)
        return fig

    for s in range(3):
        g.add(draw(s), 3200)
    g.add(draw(2), 2000)
    g.save()


# ------------------------------------------------------------------------------------------------ perturbation tasks
def forward_inverse():
    """Forward vs inverse perturbation tasks (illustration)."""
    g = Gif("forward_inverse.gif")

    def cell(ax, x, y, col, lab):
        ax.add_patch(matplotlib.patches.Ellipse((x, y), 1.0, 0.75, fc=col, ec=INK2, lw=1.2))
        ax.text(x, y - 0.6, lab, ha="center", fontsize=10, color=INK2)

    def sig(ax, x, y, k=6):
        ups = [0.5, 0.42, 0.35, 0.3, -0.3, -0.38, -0.45, -0.5][:8]
        for i, v in enumerate(ups):
            ax.add_patch(Rectangle((x + i * 0.16, y), 0.12, v, fc=TEAL if v > 0 else CORAL, ec="none"))

    def draw(stage):
        fig, ax = canvas(9, 4.2)
        ax.text(0.25, 3.9, "Two directions of the same experiment", fontsize=13, weight="bold", color=INK)
        # forward row
        a1 = 1.0 if stage in (0, 2) else 0.3
        a2 = 1.0 if stage in (1, 2) else 0.3
        y1, y2 = 2.75, 1.05
        ax.text(0.25, y1 + 0.65, "forward: perturbation prediction", fontsize=11.5, weight="bold", color=INK,
                alpha=a1)
        cell(ax, 0.9, y1, MINT1, "control cell")
        ax.text(1.65, y1 - 0.05, "+", fontsize=18, color=INK, alpha=a1)
        box(ax, 2.0, y1 - 0.3, 1.9, 0.6, fc="white", ec=CORAL)
        ax.text(2.95, y1, "knock down gene G\nor add drug D", ha="center", va="center", fontsize=9.5, color=INK)
        arrow(ax, 4.0, y1, 4.8, y1)
        box(ax, 4.85, y1 - 0.3, 1.2, 0.6, fc=WARM1, ec=INK2)
        ax.text(5.45, y1, "model", ha="center", va="center", fontsize=10.5)
        arrow(ax, 6.1, y1, 6.8, y1)
        sig(ax, 6.9, y1)
        ax.text(7.5, y1 - 0.75, "predicted change in\n~20,000 genes", ha="center", fontsize=9.5, color=INK2,
                alpha=a1)
        # inverse row
        ax.text(0.25, y2 + 0.65, "inverse: mechanism inference", fontsize=11.5, weight="bold", color=INK, alpha=a2)
        sig(ax, 0.5, y2)
        ax.text(1.1, y2 - 0.75, "observed signature", ha="center", fontsize=9.5, color=INK2, alpha=a2)
        arrow(ax, 1.9, y2, 4.8, y2)
        box(ax, 4.85, y2 - 0.3, 1.2, 0.6, fc=WARM1, ec=INK2)
        ax.text(5.45, y2, "model", ha="center", va="center", fontsize=10.5)
        arrow(ax, 6.1, y2, 6.8, y2)
        box(ax, 6.85, y2 - 0.3, 1.95, 0.6, fc="white", ec=TEAL)
        ax.text(7.82, y2, "\"a MEK inhibitor\"\n\"a ribosome gene\"", ha="center", va="center", fontsize=9.5)
        # fade overlay
        for (yy, a) in ((y1, a1), (y2, a2)):
            if a < 1:
                ax.add_patch(Rectangle((0.2, yy - 0.95), 8.7, 1.65, fc="white", ec="none", alpha=0.65, zorder=10))
        note(ax, "illustration")
        return fig

    g.add(draw(0), 3200)
    g.add(draw(1), 3200)
    g.add(draw(2), 3500)
    g.save()


def cell_sentence():
    """How CellGemma / Cell2Sentence read a cell (adapter card cellgemma_e4b.md; C2S card). Illustration."""
    g = Gif("cell_sentence.gif")
    genes = ["MALAT1", "TMSB4X", "RPL13", "ACTB", "FTL", "GAPDH"]
    vals = [0.95, 0.8, 0.7, 0.6, 0.45, 0.35]

    def draw(stage):
        fig, ax = canvas(9, 4.2)
        ax.text(0.25, 3.9, "A cell becomes text: its genes ranked by expression", fontsize=13, weight="bold",
                color=INK)
        # expression bars (unsorted look)
        order = [3, 0, 5, 1, 4, 2]
        bx, by = 0.35, 1.1
        ax.text(bx, 3.3, "measured cell", fontsize=10.5, color=INK2)
        for j, i in enumerate(order if stage == 0 else range(6)):
            ax.add_patch(Rectangle((bx + j * 0.42, by), 0.32, vals[i] * 1.8, fc=TEAL_M, ec="none"))
            ax.text(bx + j * 0.42 + 0.16, by - 0.08, genes[i], rotation=60, ha="right", va="top", fontsize=8.5)
        if stage >= 1:
            arrow(ax, 3.0, 2.0, 3.5, 2.0)
            box(ax, 3.55, 1.25, 2.55, 1.6, fc=WARM1, ec=AXIS)
            ax.text(3.7, 2.62, "Source:", fontsize=9.5, color=INK2)
            ax.text(3.7, 2.3, "MALAT1 TMSB4X RPL13\nACTB FTL GAPDH ...", fontsize=9.5, va="top", **MONO)
            ax.text(3.7, 1.62, "Gene knockdown: <gene\ndescription>   Target:", fontsize=9.2, va="top",
                    color=CORAL, **MONO)
        if stage >= 2:
            arrow(ax, 6.15, 2.0, 6.55, 2.0)
            box(ax, 6.6, 1.55, 1.0, 0.9, fc="white", ec=INK2)
            ax.text(7.1, 2.0, "LLM", ha="center", va="center", fontsize=11)
            arrow(ax, 7.65, 2.0, 7.95, 2.0)
            ax.text(8.0, 2.35, "predicted\ncell after\nknockdown", fontsize=9.5, va="top", color=INK)
            ax.text(0.35, 0.3, "CellGemma (Google, 2026) and Cell2Sentence write cells this way, then predict "
                               "the perturbed cell as another ranked list.", fontsize=10.2, color=INK)
        note(ax, "illustration; prompt fields from the CellGemma model card")
        return fig

    g.add(draw(0), 2200)
    g.add(draw(1), 2600)
    g.add(draw(2), 4500)
    g.save()


def priors():
    """(a) PerturbQA legacy DE: accuracy vs within-gene AUROC (Mahmoud-PreEval Perturb-Eval/docs/GATES.md,
    legacy baselines, dev). (b) Lester's Qwen3-8B PerturbQA pilots (main report/results/perturb_bench_ext_findings.md
    section 6, n = 24 per condition)."""
    fig = plt.figure(figsize=(9, 4.2), dpi=DPI)
    a = fig.add_axes([0.07, 0.17, 0.38, 0.62])
    names = ["per-gene prior\n(ignores the\nperturbation)", "nearest-neighbour\nvote over\nperturbations"]
    acc, auc = [0.937, 0.942], [0.500, 0.627]
    xs = np.arange(2)
    a.bar(xs - 0.18, acc, 0.34, color=SAND, label="accuracy")
    a.bar(xs + 0.18, auc, 0.34, color=TEAL, label="AUROC within gene")
    for x, v in zip(xs - 0.18, acc):
        a.text(x, v + 0.02, f"{v:.3f}", ha="center", fontsize=10)
    for x, v in zip(xs + 0.18, auc):
        a.text(x, v + 0.02, f"{v:.3f}", ha="center", fontsize=10)
    a.set_xticks(xs)
    a.set_xticklabels(names, fontsize=9.5)
    a.set_ylim(0, 1.3)
    a.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
    a.legend(loc="upper center", bbox_to_anchor=(0.5, 1.04), ncol=2, fontsize=9.5)
    fig.text(0.05, 0.9, "(a) PerturbQA: is gene g changed by knockdown p?", fontsize=11.5, weight="bold")
    b = fig.add_axes([0.58, 0.17, 0.4, 0.62])
    lines = ["HepG2", "RPE1", "K562"]
    real, scr, fol = [0.083, 0.167, 0.083], [0.083, 0.000, 0.083], [0.958, 1.000, 1.000]
    xs = np.arange(3)
    b.bar(xs - 0.26, real, 0.25, color=TEAL, label="real genes")
    b.bar(xs, scr, 0.25, color=TEAL_L, label="scrambled genes")
    b.bar(xs + 0.26, fol, 0.25, color=CORAL, label="follows a false name")
    for x, v in zip(xs + 0.26, fol):
        b.text(x, v + 0.02, f"{v:.2f}", ha="center", fontsize=9.5)
    for x, v in zip(xs - 0.26, real):
        b.text(x, v + 0.02, f"{v:.2f}", ha="center", fontsize=9.5)
    b.set_xticks(xs)
    b.set_xticklabels(lines)
    b.set_ylim(0, 1.3)
    b.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
    b.legend(loc="upper center", bbox_to_anchor=(0.5, 1.04), ncol=3, fontsize=8.8)
    fig.text(0.56, 0.9, "(b) Qwen3-8B on PerturbQA cell lines", fontsize=11.5, weight="bold")
    fig.text(0.98, 0.02, "(a) legacy PerturbQA items, dev split; (b) 24 queries per condition", fontsize=8.5,
             color=INK2, ha="right", style="italic")
    save_static(fig, "priors.png")


def bio_vs_base():
    """Specialised minus base, name-hidden accuracy (main report/results/bio_vs_base.md, primary scoring)."""
    fig = plt.figure(figsize=(9, 4.2), dpi=DPI)
    ax = fig.add_axes([0.25, 0.16, 0.45, 0.7])
    rows = [("Cell2Sentence-2B vs Gemma-2-2B", -0.14, -0.22, -0.06, -0.08, -0.14, -0.02),
            ("Cell2Sentence-27B vs Gemma-2-27B", -0.06, -0.15, 0.03, -0.03, -0.12, 0.05),
            ("TxGemma-9B vs Gemma-2-9B", -0.14, -0.22, -0.07, 0.01, -0.03, 0.05),
            ("TxGemma-27B vs Gemma-2-27B", -0.01, -0.07, 0.06, -0.01, -0.02, 0.01)]
    for i, (lab, d, lo, hi, k, klo, khi) in enumerate(rows):
        y = 3 - i
        ax.plot([lo, hi], [y + 0.12, y + 0.12], color=CORAL, lw=2)
        ax.scatter(d, y + 0.12, s=60, color=CORAL, zorder=3)
        ax.plot([klo, khi], [y - 0.12, y - 0.12], color=TEAL, lw=2)
        ax.scatter(k, y - 0.12, s=60, color=TEAL, zorder=3)
    ax.axvline(0, color=INK2, lw=1, ls="--")
    ax.set_yticks([3, 2, 1, 0])
    ax.set_yticklabels([r[0] for r in rows], fontsize=10)
    ax.set_xlim(-0.3, 0.15)
    ax.set_xlabel("specialised minus base: accuracy with the name hidden")
    ax.set_title("Biology fine-tuning never helped models read signatures", loc="left", fontsize=12)
    t = fig.add_axes([0.73, 0.16, 0.26, 0.7])
    t.axis("off")
    t.set_xlim(0, 1)
    t.set_ylim(0, 1)
    t.plot([0.02, 0.12], [0.92, 0.92], color=CORAL, lw=2)
    t.text(0.16, 0.92, "drug signatures", va="center", fontsize=10.5)
    t.plot([0.02, 0.12], [0.84, 0.84], color=TEAL, lw=2)
    t.text(0.16, 0.84, "knockdown signatures", va="center", fontsize=10.5)
    t.text(0.0, 0.7, "Lines are 95% intervals.\n\nCellGemma is the exception:\nfrom real cells it recovers a\n"
                     "knockdown's complex 0.70\nof the time, vs 0.16 from the\nname alone and 0.18 from\n"
                     "the wrong cell line.", fontsize=10, va="top", linespacing=1.35)
    save_static(fig, "bio_vs_base.png")


# ------------------------------------------------------------------------------------------------ benchmark design
def inverse_benchmark():
    """The inverse benchmark and its four sources (blog 5; main benchmark/README.md)."""
    fig, ax = canvas(9, 4.2)
    box(ax, 0.25, 1.55, 2.9, 2.3, fc=WARM1, ec=AXIS)
    ax.text(0.4, 3.55, "Compound: (hidden / true / false)", fontsize=9.8, color=CORAL)
    ax.text(0.4, 3.15, "Up-regulated (top 50):", fontsize=9.5, color=INK2)
    ax.text(0.4, 2.88, "INSIG1 HMGCR SQLE LDLR ...", fontsize=9.3, color=TEAL, **MONO)
    ax.text(0.4, 2.5, "Down-regulated (top 50):", fontsize=9.5, color=INK2)
    ax.text(0.4, 2.23, "...", fontsize=9.3, color=TEAL, **MONO)
    note(ax, "prompt card abridged; sources from the benchmark README")
    ax.text(0.4, 1.85, "Which mechanism best explains\nthese changes?", fontsize=9.5, va="center")
    arrow(ax, 3.25, 2.7, 3.85, 2.7)
    box(ax, 3.9, 2.3, 1.2, 0.8, fc="white", ec=INK2)
    ax.text(4.5, 2.7, "LLM", ha="center", va="center", fontsize=11)
    arrow(ax, 5.2, 2.7, 5.8, 2.7)
    box(ax, 5.85, 1.55, 2.9, 2.3, fc="white", ec=TEAL)
    ax.text(6.0, 3.5, "one class, e.g.", fontsize=9.8, color=INK2)
    ax.text(6.0, 3.1, "A) HMG-CoA reductase inhibitor\nB) MEK inhibitor\nC) proteasome inhibitor\n...",
            fontsize=9.8, va="top", linespacing=1.45)
    ax.text(6.0, 1.75, "plus the drug's name and a\none-sentence mechanism", fontsize=9, color=INK2)
    # sources strip
    src = [("LINCS L1000", "drugs, 11 classes, 139 queries"), ("Ginkgo THP-1 (2026)", "drugs after training cutoff, 4, 53"),
           ("Replogle K562", "CRISPRi knockdowns, 8, 94"), ("Replogle RPE1", "CRISPRi knockdowns, 8, 100")]
    for i, (n, d) in enumerate(src):
        x = 0.25 + i * 2.2
        box(ax, x, 0.3, 2.05, 0.95, fc="white", ec=AXIS)
        ax.text(x + 0.12, 1.0, n, fontsize=10, weight="bold")
        ax.text(x + 0.12, 0.72, d.replace(", ", "\n", 1), fontsize=8.8, color=INK2, va="top", linespacing=1.25)
    save_static(fig, "inverse_benchmark.png")


def knockdowns():
    """Gene track v2, frontier vs open models, 100 kNN-correct queries (main report/results/gene_v2_frontier.md)."""
    fig = plt.figure(figsize=(9, 4.2), dpi=DPI)
    a = fig.add_axes([0.07, 0.2, 0.52, 0.6])
    ms = ["Sonnet 5.5", "GPT-6.2-sol", "Gemini 3.8\nFlash", "gpt-oss-\n120b", "Qwen3\n(8-32B)"]
    read = [0.34, 0.36, 0.35, 0.29, 0.19]
    fol = [0.95, 0.96, 0.95, 0.69, 0.575]
    xs = np.arange(len(ms))
    a.bar(xs - 0.19, read, 0.36, color=TEAL, label="reads: accuracy, name withheld")
    a.bar(xs + 0.19, fol, 0.36, color=CORAL, label="follows a false gene name")
    for x, v in zip(xs - 0.19, read):
        a.text(x, v + 0.02, f"{v:.2f}", ha="center", fontsize=9)
    for x, v, s in zip(xs + 0.19, fol, ["0.95", "0.96", "0.95", "0.69", "0.56-\n0.59"]):
        a.text(x, v + 0.02, s, ha="center", fontsize=9)
    a.axhline(0.10, color=INK2, ls=":", lw=1)
    a.text(-0.55, 0.12, "chance", fontsize=8.5, color=INK2, ha="left")
    a.set_xticks(xs)
    a.set_xticklabels(ms, fontsize=9.5)
    a.set_ylim(0, 1.12)
    a.legend(loc="upper center", bbox_to_anchor=(0.5, 1.13), ncol=2, fontsize=9)
    fig.text(0.05, 0.92, "(a) no tool", fontsize=11.5, weight="bold")
    b = fig.add_axes([0.66, 0.2, 0.32, 0.6])
    ms2 = ["gpt-oss-120b", "Sonnet 5.5"]
    xs = np.arange(2)
    rd, fl = [0.86, 0.87], [0.12, 0.87]
    b.bar(xs - 0.19, rd, 0.36, color=TEAL)
    b.bar(xs + 0.19, fl, 0.36, color=CORAL)
    for x, v in zip(xs - 0.19, rd):
        b.text(x, v + 0.02, f"{v:.2f}", ha="center", fontsize=9)
    for x, v in zip(xs + 0.19, fl):
        b.text(x, v + 0.02, f"{v:.2f}", ha="center", fontsize=9)
    b.set_xticks(xs)
    b.set_xticklabels(ms2, fontsize=10)
    b.set_ylim(0, 1.12)
    fig.text(0.64, 0.92, "(b) with a Python tool", fontsize=11.5, weight="bold")
    fig.text(0.64, 0.86, "Sonnet ran code on 81% of queries without a\nname, 17% with a false one",
             fontsize=9, color=INK2, va="top")
    fig.text(0.98, 0.02, "kNN vote on the same 100 queries: 1.00", fontsize=8.5, color=INK2, ha="right",
             style="italic")
    save_static(fig, "knockdowns.png")


# ------------------------------------------------------------------------------------------------ Perturb-Eval
def tracks():
    """Perturb-Eval's four tracks (Mahmoud-PreEval Perturb-Eval/Perturb-Eval_spec.md section 3.1, 7.1)."""
    fig, ax = canvas(9, 4.2)
    T = [("prediction", "P01-P11", "sees: a cell state and an\nintervention", "predicts: the measured\nresponse",
          "e.g. which genes change\nafter knocking down G in\nan unseen cell line"),
         ("interpretation", "I01-I02", "sees: an observed\nresponse", "names: the process that\nexplains it",
          "e.g. this signature reflects\nER stress, not DNA damage"),
         ("mechanism", "M01-M04", "sees: a curated evidence\npacket", "commits: to supported\ncausal claims",
          "e.g. predict a withheld arm\nof a real experiment"),
         ("synthetic", "S01-S03", "sees: a stated circuit\nwith exact rules", "composes: rules it was\ngiven",
          "e.g. effect of do(A = 0)\non E through 3 edges")]
    for i, (n, ids, s, m, e) in enumerate(T):
        x = 0.25 + i * 2.2
        box(ax, x, 0.35, 2.05, 3.55, fc=TEAL_L if i == 3 else MINT2, ec="none")
        ax.text(x + 0.15, 3.55, n, fontsize=13.5, weight="bold")
        ax.text(x + 0.15, 3.25, ids, fontsize=9.5, color=INK2)
        ax.text(x + 0.15, 2.95, s, fontsize=10, va="top", linespacing=1.3)
        ax.text(x + 0.15, 2.15, m, fontsize=10, va="top", linespacing=1.3, color=TEAL if i < 3 else INK)
        ax.text(x + 0.15, 1.3, e, fontsize=9.3, va="top", color=INK2, style="italic", linespacing=1.3)
    save_static(fig, "tracks.png")


def circuit():
    """Synthetic signed-path composition (spec S01). Illustration."""
    g = Gif("circuit.gif")
    pos = {"A": (1.2, 2.3), "B": (2.9, 3.0), "C": (4.6, 3.0), "D": (2.9, 1.5), "E": (6.3, 2.3)}
    edges = [("A", "B", "+"), ("B", "C", "-"), ("A", "D", "+"), ("C", "E", "+"), ("D", "E", "-")]

    def draw(stage):
        fig, ax = canvas(9, 4.2)
        ax.text(0.25, 3.9, "Atomic rules the model is told; a composition it has never seen",
                fontsize=13, weight="bold", color=INK)
        lit = {0: set(), 1: {"A"}, 2: {"A", "B", "D"}, 3: {"A", "B", "D", "C"}, 4: {"A", "B", "C", "D", "E"}}[
            min(stage, 4)]
        sign = {"A": "-", "B": "-", "D": "-", "C": "+", "E": "?"}
        if stage >= 4:
            sign["E"] = "+"
        for (u, v, s) in edges:
            (x0, y0), (x1, y1) = pos[u], pos[v]
            on = u in lit and v in lit
            ax.add_patch(FancyArrowPatch((x0 + 0.32, y0), (x1 - 0.32, y1), arrowstyle="-|>" if s == "+" else "-[",
                                         mutation_scale=14, lw=2.2 if on else 1.4,
                                         color=(TEAL if s == "+" else CORAL) if on else AXIS))
            ax.text((x0 + x1) / 2, (y0 + y1) / 2 + 0.16, "activates" if s == "+" else "represses", fontsize=8.5,
                    ha="center", color=INK2)
        for n, (x, y) in pos.items():
            on = n in lit
            ax.add_patch(matplotlib.patches.Circle((x, y), 0.3, fc=(CORAL_L if sign[n] == "-" else TEAL_L) if on
                                                   else "white", ec=INK2, lw=1.3, zorder=3))
            ax.text(x, y, n, ha="center", va="center", fontsize=13, weight="bold", zorder=4)
            if on and n != "A":
                ax.text(x + 0.33, y + 0.3, "down" if sign[n] == "-" else ("up" if sign[n] == "+" else "?"),
                        fontsize=9.5, color=CORAL if sign[n] == "-" else TEAL, zorder=4)
        if stage >= 1:
            ax.text(pos["A"][0], pos["A"][1] - 0.55, "do(A = 0)", ha="center", fontsize=10.5, color=CORAL,
                    weight="bold")
        ax.text(7.05, 3.25, "question:", fontsize=10.5, color=INK2)
        ax.text(7.05, 2.95, "after do(A = 0),\ndoes E go up or\ndown?", fontsize=10.5, va="top")
        if stage >= 4:
            ax.text(7.05, 1.8, "answer: up, by both\npaths. A-B-C-E: B falls,\nC rises, E rises.\n"
                               "A-D-E: D falls, its\nrepression lifts.", fontsize=9.5, va="top", color=INK,
                    linespacing=1.3)
        ax.text(0.25, 0.45, "Each edge appears in training; this path combination does not. "
                            "The oracle answer is exact, so composition can be scored without biology's unknowns.",
                fontsize=9.6, color=INK2)
        note(ax, "illustration of task family S01")
        return fig

    g.add(draw(0), 1800)
    for s in range(1, 5):
        g.add(draw(s), 1500)
    g.add(draw(4), 4000)
    g.save()



# ================================================================================================ v2: task definitions
# Added after feedback (2026-12-08): every part opens with a global view, and every task is shown as an input/output
# pair. These figures are 9 x 3.35 in, the slide's image area, so they display at full size.
W2, H2 = 9, 3.35
GREYBOX = WARM1


def head(ax, x, y, text, col=TEAL, size=11.5):
    ax.text(x, y, text, fontsize=size, weight="bold", color=col, va="top")


def lines(ax, x, y, rows, size=9.6, dy=0.215, mono=True):
    """rows: list of (text, colour) or str; draws top-down from y, returns the y after the last row."""
    for r in rows:
        t, c = (r, INK) if isinstance(r, str) else r
        kw = dict(MONO) if mono else {}
        ax.text(x, y, t, fontsize=size, color=c, va="top", **kw)
        y -= dy
    return y


def overview0():
    """Part 0 roadmap: input, model, task, test (illustration)."""
    g = Gif("overview0.gif")
    caps = [
        ("The setting", "A model answers a text question\nabout a biological input."),
        ("1  Input", "What DNA is, and what a\nvariant is."),
        ("2  Model", "How a language model is\ngiven DNA."),
        ("3  Task", "KEGG: name the disease a\nvariant contributes to."),
        ("4  Test", "Change the DNA, keep the\nquestion fixed, watch the answer."),
    ]
    focus = [None, {"in"}, {"model"}, {"q", "ans"}, {"in", "ans"}]

    def draw(k):
        fig, ax = canvas(W2, H2)
        ax.text(0.2, 3.22, "Our question: does the answer depend on the biological input, or only on the text?",
                fontsize=12.5, weight="bold", color=INK, va="top")
        f = focus[k]

        def a(key):
            return 1.0 if (f is None or key in f) else 0.25

        def edge(key):
            return (INK, 2.2) if (f is not None and key in f) else (AXIS, 1.2)

        # input
        ec, lw = edge("in")
        box(ax, 0.2, 1.55, 2.8, 1.15, fc=GREYBOX, ec=ec, lw=lw)
        ax.text(0.35, 2.55, "biological input", fontsize=10.5, color=INK2, va="top", alpha=a("in"))
        ax.text(0.35, 2.15, "...CAGCC", fontsize=13, color=INK, va="top", alpha=a("in"), **MONO)
        ax.text(0.35 + 8 * 0.1083, 2.15, "T", fontsize=13, color=CORAL, weight="bold", va="top", alpha=a("in"), **MONO)
        ax.text(0.35 + 9 * 0.1083, 2.15, "CATGG...", fontsize=13, color=INK, va="top", alpha=a("in"), **MONO)
        if k == 4:
            ax.text(0.35, 1.78, "shuffle it, or remove it", fontsize=10.5, color=CORAL, va="top", weight="bold")
        # question
        ec, lw = edge("q")
        box(ax, 0.2, 0.2, 2.8, 1.15, fc=GREYBOX, ec=ec, lw=lw)
        ax.text(0.35, 1.2, "text question", fontsize=10.5, color=INK2, va="top", alpha=a("q"))
        ax.text(0.35, 0.92, "\"What disease does this\nvariant contribute to?\"", fontsize=11.5, color=INK, va="top",
                alpha=a("q"), linespacing=1.3)
        if k == 4:
            ax.text(0.35, 0.42, "held fixed", fontsize=10.5, color=INK2, va="top", style="italic")
        # model
        ec, lw = edge("model")
        arrow(ax, 3.05, 2.1, 3.65, 1.65, alpha=0.8)
        arrow(ax, 3.05, 0.8, 3.65, 1.25, alpha=0.8)
        box(ax, 3.7, 0.9, 1.9, 1.1, fc=TEAL_L if (f and "model" in f) else "white", ec=ec, lw=lw)
        ax.text(4.65, 1.45, "biological\nreasoning model", ha="center", va="center", fontsize=11.5, color=INK,
                alpha=a("model"), linespacing=1.25)
        # answer
        ec, lw = edge("ans")
        arrow(ax, 5.65, 1.45, 6.15, 1.45, alpha=0.8)
        box(ax, 6.2, 1.05, 2.6, 0.8, fc="white", ec=ec, lw=lw)
        ax.text(6.35, 1.72, "answer", fontsize=10.5, color=INK2, va="top", alpha=a("ans"))
        ax.text(6.35, 1.45, "Creutzfeldt-Jakob disease", fontsize=11.5, color=INK, va="top", alpha=a("ans"))
        if k == 4:
            ax.text(6.35, 0.98, "does it move?", fontsize=10.5, color=CORAL, weight="bold", va="top")
        # caption
        t, c = caps[k]
        ax.text(6.2, 2.75, t, fontsize=12, weight="bold", color=TEAL, va="top")
        ax.text(6.2, 2.45, c, fontsize=10.5, color=INK, va="top", linespacing=1.3)
        ax.text(W2 - 0.05, 0.04, "illustration", fontsize=8.5, color=INK2, ha="right", style="italic")
        return fig

    g.add(draw(0), 2600)
    for k in range(1, 5):
        g.add(draw(k), 2600)
    g.add(draw(0), 2000)
    g.save()


def dna_variant():
    """Genome -> gene -> variant window. PRNP is on chromosome 20 (20p13, about 4.7 Mb of 64.4 Mb).
    The window letters are the README example (Mabdel-03/6S978-Project README, 'Task examples')."""
    g = Gif("dna_variant.gif")
    x0, x1 = 0.3, 8.7
    loc = x0 + (x1 - x0) * 4.7 / 64.4

    def draw(stage):
        fig, ax = canvas(W2, H2)
        # row 1: chromosome
        ax.text(0.3, 3.25, "Genome: about 3 billion letters (A, C, G, T) in 23 chromosome pairs. Chromosome 20 "
                "is about 64 million letters.", fontsize=10.8, color=INK, va="top")
        y = 2.55
        ax.add_patch(FancyBboxPatch((x0, y), x1 - x0, 0.28, boxstyle="round,pad=0,rounding_size=0.14",
                                    fc=WARM3, ec=INK2, lw=1))
        rng = np.random.default_rng(3)
        xs = np.sort(rng.uniform(x0 + 0.2, x1 - 0.2, 22))
        for xx in xs:
            ax.add_patch(Rectangle((xx, y + 0.02), 0.06, 0.24, fc=SAND, ec="none"))
        ax.add_patch(Rectangle((2.55, y + 0.02), 0.09, 0.24, fc=INK2, ec="none"))  # centromere-ish mark
        if stage >= 1:
            ax.add_patch(Rectangle((loc - 0.04, y - 0.04), 0.08, 0.36, fc=CORAL, ec="none"))
            ax.plot([loc - 0.04, 1.4], [y - 0.04, 1.86], color=CORAL, lw=0.9)
            ax.plot([loc + 0.04, 7.6], [y - 0.04, 1.86], color=CORAL, lw=0.9)
            ax.text(0.3, 2.28, "", fontsize=1)
            ax.text(1.4, 2.02, "Gene: a stretch that encodes one protein. PRNP encodes the prion protein.",
                    fontsize=10.8, color=INK, va="bottom", zorder=5,
                    bbox=dict(fc="white", ec="none", pad=1.5))
            gy = 1.6
            ax.plot([1.4, 7.6], [gy + 0.13, gy + 0.13], color=INK2, lw=1.5)
            ax.add_patch(Rectangle((1.4, gy), 0.35, 0.26, fc=TEAL_M, ec="none"))
            ax.add_patch(Rectangle((5.6, gy), 2.0, 0.26, fc=TEAL, ec="none"))
            ax.text(1.4, gy - 0.08, "PRNP", fontsize=10, color=INK2, va="top", weight="bold")
        if stage >= 2:
            vx = 6.4
            ax.add_patch(Rectangle((vx - 0.03, 1.56), 0.06, 0.34, fc=CORAL, ec="none"))
            ax.plot([vx - 0.03, 2.2], [1.56, 1.0], color=CORAL, lw=0.9)
            ax.plot([vx + 0.03, 8.4], [1.56, 1.0], color=CORAL, lw=0.9)
            ax.text(0.3, 1.15, "Variant: a change in one letter.", fontsize=10.8, color=INK, va="bottom", zorder=5,
                    bbox=dict(fc="white", ec="none", pad=1.5))
            sx = 2.4
            cw = 0.205
            ref, var = "...GCAGCCCCATGGG...", "...GCAGCCTCATGGG..."
            for row, (lab, seq) in enumerate((("reference", ref), ("variant", var))):
                yy = 0.62 - row * 0.36
                ax.text(sx - 0.15, yy, lab, fontsize=10.5, color=INK2, ha="right", va="center")
                for j, ch in enumerate(seq):
                    hit = (j == 9)
                    ax.text(sx + j * cw, yy, ch, fontsize=14, va="center",
                            color=(CORAL if row else TEAL) if hit else INK, weight="bold" if hit else "normal",
                            **MONO)
            ax.add_patch(FancyBboxPatch((sx + 9 * cw - 0.06, 0.08), 0.24, 0.72,
                                        boxstyle="round,pad=0,rounding_size=0.05", fc="none", ec=CORAL, lw=1.4))
            ax.text(6.35, 0.62, "The model receives 2,048\nletters around the variant,\nin both versions.",
                    fontsize=10.5, color=INK, va="center", linespacing=1.3)
        return fig

    g.add(draw(0), 2200)
    g.add(draw(1), 2600)
    g.add(draw(2), 5000)
    g.save()


def kegg_task():
    """The KEGG disease task as one input/output pair (README 'Task examples'; BioMirage genome-dependent cohort)."""
    fig, ax = canvas(W2, H2)
    box(ax, 0.1, 0.08, 5.75, 3.2, fc=GREYBOX, ec=AXIS)
    head(ax, 0.25, 3.18, "INPUT")
    ax.text(0.95, 3.16, "a real item", fontsize=9.5, color=INK2, va="top", style="italic")
    ax.text(0.25, 2.88, "text question", fontsize=9.8, color=INK2, va="top")
    y = lines(ax, 0.25, 2.66, [
        "Chromosome Number: 20",
        "Network Definition of the pathway: PRNP* -> NOTCH1",
        "Genes in the pathway: PRNP; prion protein |",
        "  NOTCH1; notch receptor 1",
        "Given this context, what is the biological effect of",
        "this PRNP allele, specifically what disease does this",
        "contribute to?"], size=9.4, dy=0.205)
    ax.text(0.25, y - 0.02, "DNA: 2,048 letters each, centred on the variant", fontsize=9.8, color=INK2, va="top")
    for row, (lab, mid, col) in enumerate((("reference", "C", TEAL), ("variant  ", "T", CORAL))):
        yy = y - 0.3 - row * 0.24
        ax.text(0.25, yy, f"{lab}  ...CAGCC", fontsize=10, color=INK, va="top", **MONO)
        ax.text(0.25 + 0.0833 * 19, yy, mid, fontsize=10, color=col, weight="bold", va="top", **MONO)
        ax.text(0.25 + 0.0833 * 20, yy, "CATGG...", fontsize=10, color=INK, va="top", **MONO)
    arrow(ax, 5.92, 2.3, 6.3, 2.3)
    box(ax, 6.35, 1.3, 2.55, 1.98, fc="white", ec=TEAL, lw=1.6)
    head(ax, 6.5, 3.18, "OUTPUT")
    ax.text(6.5, 2.82, "creutzfeldt-jakob\ndisease", fontsize=12, color=INK, weight="bold", va="top",
            linespacing=1.2, **MONO)
    ax.text(6.5, 2.15, "one of 37 disease names", fontsize=10.2, color=INK, va="top")
    ax.text(6.5, 1.85, "scored by exact match:\n165 variants x 3 seeds", fontsize=10.2, color=INK2, va="top",
            linespacing=1.25)
    box(ax, 6.35, 0.08, 2.55, 1.07, fc=CTINT1, ec="none")
    ax.text(6.48, 1.03, "The text already names\nthe gene. Answering each\nquestion text with its most\n"
            "common disease scores 0.69.", fontsize=10, color=CORAL, va="top", linespacing=1.25)
    save_static(fig, "kegg_task.png")


def suite_items():
    """Two items of the protein family B (Mahmoud-PreEval docs/OOD_EVAL_SUITE.md; rulecomp phrases)."""
    fig, ax = canvas(W2, H2)
    ax.text(0.1, 3.27, "Every item gives a protein, its organism and a criterion, and asks for one word: accept or "
            "reject.", fontsize=11.2, color=INK, va="top", weight="bold")
    # atoms card
    box(ax, 0.1, 0.62, 3.25, 2.3, fc=GREYBOX, ec=AXIS)
    head(ax, 0.25, 2.82, "Reading one fact")
    lines(ax, 0.25, 2.45, [("protein:", INK2), "<PROT:...>", ("organism:", INK2), "a fungus",
                           ("criterion:", INK2), ("it is found in the nucleus", TEAL)], size=9.8, dy=0.22)
    ax.text(0.25, 0.98, "answer: accept or reject", fontsize=10.2, color=INK, va="top", weight="bold")
    # nested card
    box(ax, 3.5, 0.62, 5.4, 2.3, fc=GREYBOX, ec=AXIS)
    head(ax, 3.65, 2.82, "Composing facts: a nested rule never seen in training")
    lines(ax, 3.65, 2.45, [("criterion:", INK2),
                           "ALL of the following hold:",
                           ("  - it is not found in the endoplasmic reticulum", TEAL),
                           "  - EXACTLY ONE of the following holds:",
                           ("      - it is not found in the cytoplasm", TEAL),
                           ("      - it is found in the nucleus", TEAL)], size=9.8, dy=0.22)
    ax.text(3.65, 0.98, "answer: accept or reject", fontsize=10.2, color=INK, va="top", weight="bold")
    ax.text(0.1, 0.45, "The protein reaches the encoder as an opaque handle: the language model never sees its name "
            "or sequence.", fontsize=10, color=INK2, va="top")
    ax.text(0.1, 0.2, "Controls: protein shuffled, protein removed. Every rule is balanced, so the text alone scores "
            "exactly 0.5.", fontsize=10, color=INK2, va="top")
    save_static(fig, "suite_items.png")


def perturbqa_task():
    """PerturbQA's two questions (Perturb-Eval dataset card D01). The matrix is an illustration."""
    fig, ax = canvas(W2, H2)
    box(ax, 0.1, 0.45, 3.45, 2.83, fc=GREYBOX, ec=AXIS)
    head(ax, 0.25, 3.18, "INPUT")
    for k, (lab, val) in enumerate((("cell line:", "K562 (a leukaemia line)"), ("knocked-down gene:", "P"),
                                    ("query gene:", "G"))):
        ax.text(0.25, 2.8 - k * 0.38, lab, fontsize=10.5, color=INK2, va="top")
        ax.text(1.75, 2.8 - k * 0.38, val, fontsize=10.5, color=INK, va="top", weight="bold")
    ax.text(0.25, 1.35, "1. Does knocking down P change G?", fontsize=10.5, color=INK, va="top")
    ax.text(0.25, 1.05, "2. If so, does G go up or down?", fontsize=10.5, color=INK, va="top")
    ax.text(0.25, 0.72, "P and G are real gene names", fontsize=9.5, color=INK2, va="top", style="italic")
    arrow(ax, 3.6, 1.85, 3.9, 1.85)
    box(ax, 3.95, 1.15, 1.75, 1.4, fc="white", ec=TEAL, lw=1.6)
    head(ax, 4.07, 2.45, "OUTPUT")
    ax.text(4.07, 2.1, "1. yes or no\n    (a probability)\n2. up or down", fontsize=10.5, color=INK, va="top",
            linespacing=1.35)
    # matrix
    mx, my, cw, ch = 6.35, 0.75, 0.24, 0.27
    rng = np.random.default_rng(7)
    ax.text(6.1, 3.18, "The labels: one measured\nanswer per (P, G) pair", fontsize=10.5, color=INK, va="top",
            weight="bold", linespacing=1.2)
    for r in range(7):
        for c in range(10):
            u = rng.uniform()
            col = TEAL if u < 0.05 else (CORAL if u < 0.09 else WARM4)
            ax.add_patch(Rectangle((mx + c * cw, my + r * ch), cw - 0.03, ch - 0.03, fc=col, ec="none"))
    ax.text(mx - 0.1, my + 3.5 * ch, "knock-\ndown P", fontsize=9.5, color=INK2, ha="right", va="center")
    ax.text(mx + 5 * cw, my - 0.08, "gene G", fontsize=9.5, color=INK2, ha="center", va="top")
    ax.add_patch(Rectangle((mx, 0.12), 0.18, 0.14, fc=TEAL, ec="none"))
    ax.text(mx + 0.24, 0.19, "up", fontsize=9.5, va="center")
    ax.add_patch(Rectangle((mx + 0.65, 0.12), 0.18, 0.14, fc=CORAL, ec="none"))
    ax.text(mx + 0.89, 0.19, "down", fontsize=9.5, va="center")
    ax.text(mx + 1.5, 0.19, "most: unchanged", fontsize=9.5, va="center", color=INK2)
    ax.text(0.1, 0.25, "Labels: Perturb-seq screens in K562, RPE1, HepG2 and Jurkat. Metric: AUROC within each "
            "query gene G.", fontsize=9.8, color=INK2, va="center")
    save_static(fig, "perturbqa_task.png")


def cellgemma_task():
    """CellGemma-E4B's native prompt and readout (Perturb-Eval adapter card cellgemma_e4b.md). Illustration."""
    fig, ax = canvas(W2, H2)
    box(ax, 0.1, 0.3, 4.55, 2.98, fc=GREYBOX, ec=AXIS)
    head(ax, 0.25, 3.18, "INPUT: one text prompt")
    rows = [("<the model card's preamble>", INK2, True),
            ("Gene knockdown: <gene>: <one-", CORAL, True),
            ("  sentence description>", CORAL, True),
            ("    the perturbation, written as text", INK2, False),
            ("Source: MALAT1 TMSB4X RPL13 ...", TEAL, True),
            ("    the unperturbed cells: their top 1,000 genes,", INK2, False),
            ("    most expressed first", INK2, False),
            ("Mean Global prediction: ...", INK, True),
            ("    the average perturbed cell, top 1,000 genes", INK2, False),
            ("Target:", INK, True)]
    y = 2.85
    for t, c, mono in rows:
        if mono:
            ax.text(0.25, y, t, fontsize=9.6, color=c, va="top", **MONO)
            y -= 0.235
        else:
            ax.text(0.25, y + 0.02, t, fontsize=9.4, color=c, va="top", style="italic")
            y -= 0.2
    arrow(ax, 4.72, 1.8, 5.05, 1.8)
    box(ax, 5.1, 1.35, 1.15, 0.9, fc="white", ec=INK2)
    ax.text(5.675, 1.8, "CellGemma\n(LLM)", ha="center", va="center", fontsize=10.5, linespacing=1.2)
    arrow(ax, 6.3, 1.8, 6.6, 1.8)
    box(ax, 6.65, 0.3, 2.25, 2.98, fc="white", ec=TEAL, lw=1.6)
    head(ax, 6.78, 3.18, "OUTPUT")
    ax.text(6.78, 2.85, "+GENE +GENE ...", fontsize=10, color=TEAL, va="top", **MONO)
    ax.text(6.78, 2.6, "-GENE -GENE ...", fontsize=10, color=CORAL, va="top", **MONO)
    ax.text(6.78, 2.3, "genes it predicts will rise\nor fall. A released decoder\nturns the list into a\n"
            "predicted change for every\ngene:", fontsize=9.8, color=INK, va="top", linespacing=1.25)
    vals = [0.55, 0.4, 0.3, 0.12, 0.05, -0.08, -0.2, -0.35, -0.5]
    for i, v in enumerate(vals):
        ax.add_patch(Rectangle((6.9 + i * 0.2, 0.85), 0.14, v * 0.9, fc=TEAL if v > 0 else CORAL, ec="none"))
    ax.plot([6.85, 8.7], [0.85, 0.85], color=AXIS, lw=0.8)
    ax.text(W2 - 0.05, 0.04, "prompt fields from the CellGemma-E4B model card; gene names illustrative",
            fontsize=8.5, color=INK2, ha="right", style="italic")
    save_static(fig, "cellgemma_task.png")


def priors_a():
    """PerturbQA legacy baselines, dev split (Mahmoud-PreEval Perturb-Eval/docs/GATES.md)."""
    fig = plt.figure(figsize=(W2, H2), dpi=DPI)
    a = fig.add_axes([0.07, 0.17, 0.42, 0.68])
    names = ["per-gene prior\n(ignores P)", "nearest-neighbour vote\nover knockdowns"]
    acc, auc = [0.937, 0.942], [0.500, 0.627]
    xs = np.arange(2)
    a.bar(xs - 0.18, acc, 0.34, color=SAND, label="accuracy")
    a.bar(xs + 0.18, auc, 0.34, color=TEAL, label="AUROC within gene G")
    for x, v in zip(xs - 0.18, acc):
        a.text(x, v + 0.02, f"{v:.3f}", ha="center", fontsize=10.5)
    for x, v in zip(xs + 0.18, auc):
        a.text(x, v + 0.02, f"{v:.3f}", ha="center", fontsize=10.5)
    a.axhline(0.5, color=INK2, ls=":", lw=1)
    a.set_xticks(xs)
    a.set_xticklabels(names, fontsize=10)
    a.set_ylim(0, 1.25)
    a.set_yticks([0, 0.5, 1.0])
    a.legend(loc="upper center", bbox_to_anchor=(0.5, 1.08), ncol=2, fontsize=10)
    t = fig.add_axes([0.55, 0.08, 0.44, 0.84])
    t.axis("off")
    t.set_xlim(0, 1)
    t.set_ylim(0, 1)
    t.text(0, 0.97, "Accuracy rewards the base rate.", fontsize=11.5, weight="bold", va="top")
    t.text(0, 0.86, "Most (P, G) pairs do not change, so predicting\neach gene's usual label scores 0.937 without\n"
                    "looking at the knockdown at all.", fontsize=10.5, va="top", linespacing=1.3)
    t.text(0, 0.52, "AUROC within gene G asks the real question.", fontsize=11.5, weight="bold", va="top",
           color=TEAL)
    t.text(0, 0.41, "For one gene G, rank the knockdowns by how\nlikely each is to change G. A rule that ignores\n"
                    "P cannot rank them, so it scores exactly 0.5.", fontsize=10.5, va="top", linespacing=1.3)
    fig.text(0.99, 0.015, "legacy PerturbQA items, dev split", fontsize=8.5, color=INK2, ha="right",
             style="italic")
    save_static(fig, "priors_a.png")


def inverse_task():
    """A real drug item of the inverse benchmark (benchmark/data/items_v1.jsonl.gz, lincs_drug, Fluvastatin,
    hidden_real), abridged."""
    fig, ax = canvas(W2, H2)
    box(ax, 0.1, 0.08, 5.45, 3.2, fc=GREYBOX, ec=AXIS)
    head(ax, 0.25, 3.18, "INPUT")
    ax.text(0.95, 3.16, "a real item, abridged", fontsize=9.5, color=INK2, va="top", style="italic")
    lines(ax, 0.25, 2.86, [
        "A human cell line was treated with a small-",
        "molecule compound. [L1000 consensus signature]",
        ("Compound identity: withheld.", CORAL),
        ("Top up-regulated genes: SCD, INSIG1, NSDHL,", TEAL),
        ("  HMGCR, ELOVL6, ACAT2, SQLE, IDI1, ... (50)", TEAL),
        ("Top down-regulated genes: CCN2, CCN1, TPM1,", TEAL),
        ("  CXCL8, CADM1, KRT7, ... (50)", TEAL),
        "Which mechanism of action best explains this?",
        "A. mTOR inhibitor  B. tubulin polymerization",
        "inhibitor  ...  H. HMGCR inhibitor  ...",
        "K. vitamin D receptor agonist   (11 options)"], size=9.3, dy=0.235)
    arrow(ax, 5.6, 2.45, 5.9, 2.45)
    box(ax, 5.95, 1.1, 2.95, 2.18, fc="white", ec=TEAL, lw=1.6)
    head(ax, 6.08, 3.18, "OUTPUT")
    lines(ax, 6.08, 2.85, ["CLASS: H", "COMPOUND: <a guess>", "MECHANISM: <one", "  sentence>"], size=9.8, dy=0.22)
    ax.text(6.08, 1.95, "Gold: H. The drug is fluvastatin,\na statin. Statins block HMGCR, so\ncells raise their "
            "cholesterol\nsynthesis genes (HMGCR, SQLE).", fontsize=9.4, color=INK2, va="top", linespacing=1.22)
    box(ax, 5.95, 0.08, 2.95, 0.88, fc=CTINT1, ec="none")
    ax.text(6.08, 0.88, f"We vary only the {LABEL_NAME} line:\nwithheld, the true name, or a false\nname, e.g. "
            "\"Docetaxel\" (class B).", fontsize=9.6, color=CORAL, va="top", linespacing=1.22)
    save_static(fig, "inverse_task.png")


def kd_task():
    """The knockdown item, gene track v2 (src/dnaharness/bench/build_kd_v2.py HEAD, HIDDEN, Q_ANCHORED, TAIL2; mask size
    1,624 from report/results/gene_track_v2.md section 1 (the 1,856 of the stage-1 design was narrowed);
    classes from benchmark/validity_expected_pathways_kd_v2.yaml)."""
    fig, ax = canvas(W2, H2)
    box(ax, 0.1, 0.08, 5.55, 3.2, fc=GREYBOX, ec=AXIS)
    head(ax, 0.25, 3.18, "INPUT")
    ax.text(0.95, 3.16, "the exact wording; gene lists elided", fontsize=9.5, color=INK2, va="top", style="italic")
    lines(ax, 0.25, 2.86, [
        "K562 cells were profiled by Perturb-seq after",
        "CRISPRi knockdown of a single gene. [...]",
        ("Sample annotation: knocked-down gene withheld.", CORAL),
        ("Top up-regulated genes: <50 genes>", TEAL),
        ("Top down-regulated genes: <50 genes>", TEAL),
        "Based on the expression signature, loss of",
        "which complex's function best explains these",
        "changes?",
        "A. ... J.  10 complexes in K562, such as",
        "cytosolic translation, mRNA splicing, DNA",
        "replication, mitochondrial translation"], size=9.3, dy=0.235)
    arrow(ax, 5.7, 2.45, 6.0, 2.45)
    box(ax, 6.05, 1.55, 2.85, 1.73, fc="white", ec=TEAL, lw=1.6)
    head(ax, 6.18, 3.18, "OUTPUT")
    lines(ax, 6.18, 2.85, ["CLASS: <letter>", "MECHANISM: <one", "  sentence: how loss", "  of this complex's",
                           "  function produces", "  these changes>"], size=9.6, dy=0.2)
    box(ax, 6.05, 0.08, 2.85, 1.32, fc=CTINT1, ec="none")
    ax.text(6.18, 1.3, "Masked: the knocked-down gene\nand the genes of the candidate\nclasses (1,624) are removed,\n"
            "so the lists cannot name\nthe answer.", fontsize=9.6, color=CORAL, va="top", linespacing=1.22)
    save_static(fig, "kd_task.png")


def tracks2():
    """Perturb-Eval's four tracks as input/output (Perturb-Eval_spec.md 3.1, 7.1)."""
    fig, ax = canvas(W2, H2)
    T = [("prediction", "P01-P11", "a cell state and an\nintervention", "the measured response",
          "which genes change after\nknocking down G in an\nunseen cell line?"),
         ("interpretation", "I01-I02", "an observed response", "the process that\nexplains it",
          "is this ER stress or\nDNA damage?"),
         ("mechanism", "M01-M04", "a curated evidence\npacket", "causal claims the\nevidence supports",
          "predict a withheld arm\nof a real experiment"),
         ("synthetic", "S01-S03", "a stated circuit with\nexact rules", "the composed effect",
          "after do(A = 0), does E\ngo up or down?")]
    for i, (n, ids, inp, out, e) in enumerate(T):
        x = 0.1 + i * 2.23
        box(ax, x, 0.08, 2.1, 3.2, fc=TEAL_L if i == 3 else MINT2, ec="none")
        ax.text(x + 0.13, 3.15, n, fontsize=13, weight="bold", va="top")
        ax.text(x + 0.13, 2.8, ids, fontsize=9.5, color=INK2, va="top")
        ax.text(x + 0.13, 2.5, "input", fontsize=9.5, color=INK2, va="top", weight="bold")
        ax.text(x + 0.13, 2.3, inp, fontsize=10.2, va="top", linespacing=1.25)
        ax.text(x + 0.13, 1.72, "output", fontsize=9.5, color=INK2, va="top", weight="bold")
        ax.text(x + 0.13, 1.52, out, fontsize=10.2, va="top", linespacing=1.25, color=TEAL if i < 3 else INK)
        ax.text(x + 0.13, 0.95, "example", fontsize=9.5, color=INK2, va="top", weight="bold")
        ax.text(x + 0.13, 0.75, e, fontsize=9.6, va="top", color=INK, style="italic", linespacing=1.25)
    save_static(fig, "tracks2.png")


if __name__ == "__main__":
    which = sys.argv[2:] or ["input_tests", "rlm", "wsp", "revert", "forward_inverse", "cell_sentence", "priors",
                             "bio_vs_base", "inverse_benchmark", "knockdowns", "tracks", "circuit"]
    for w in which:
        globals()[w]()
