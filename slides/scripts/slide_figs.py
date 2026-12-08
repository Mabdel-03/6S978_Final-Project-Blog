"""Slide figures for the 6.S978 final presentation, in the blog's house style."""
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
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0.0,rounding_size={r}", fc=fc, ec=ec,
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
        box(ax, 0.25, 0.55, 5.0, 3.0, fc="#f7f5f1", ec=AXIS)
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
        ax.text(0.25, 3.9, "Variant-effect task: is this DNA change harmful?", fontsize=13, weight="bold",
                color=INK)
        labels = ["mutation present", "mutation undone", "DNA from another gene"]
        ax.text(0.25, 3.25, labels[stage], fontsize=11.5, color=INK2)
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
        cell(ax, 0.9, y1, "#eef3f1", "control cell")
        ax.text(1.65, y1 - 0.05, "+", fontsize=18, color=INK, alpha=a1)
        box(ax, 2.0, y1 - 0.3, 1.9, 0.6, fc="white", ec=CORAL)
        ax.text(2.95, y1, "knock down gene G\nor add drug D", ha="center", va="center", fontsize=9.5, color=INK)
        arrow(ax, 4.0, y1, 4.8, y1)
        box(ax, 4.85, y1 - 0.3, 1.2, 0.6, fc="#f7f5f1", ec=INK2)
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
        box(ax, 4.85, y2 - 0.3, 1.2, 0.6, fc="#f7f5f1", ec=INK2)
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
            box(ax, 3.55, 1.25, 2.55, 1.6, fc="#f7f5f1", ec=AXIS)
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
    box(ax, 0.25, 1.55, 2.9, 2.3, fc="#f7f5f1", ec=AXIS)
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
        box(ax, x, 0.35, 2.05, 3.55, fc=TEAL_L if i == 3 else "#f4f7f6", ec="none")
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


if __name__ == "__main__":
    which = sys.argv[2:] or ["input_tests", "rlm", "wsp", "revert", "forward_inverse", "cell_sentence", "priors",
                             "bio_vs_base", "inverse_benchmark", "knockdowns", "tracks", "circuit"]
    for w in which:
        globals()[w]()
