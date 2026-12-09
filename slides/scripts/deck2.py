"""Version 2 of the 6.S978 final presentation (after Mahmoud's feedback of 2026-12-08).

Changes from version 1: every part opens with a global view and then defines its pieces in order; every task is shown
as a real input/output pair; every content slide carries a progress strip naming the part's steps; speaker notes end
with a transition to the next slide. Slide ids start with "v2_" so the new slides can be built beside the old ones.

Usage: python deck2.py <sha>   writes /tmp/v2chunk_NN.json (request batches) and /tmp/v2notes.json
"""
import json
import subprocess
import sys

from PIL import Image

HELPER = ("/root/.claude/skills/synced/8d74d42c-bf6b-421e-8f4b-3171fa2e3475_6ab0be32-e544-4a2f-b328-72b67adfdc33/"
          "google-workspace/scripts/slides_helper.py")
SHA = sys.argv[1] if len(sys.argv) > 1 else "SHA"
RAW = f"https://raw.githubusercontent.com/Mabdel-03/6S978_Final-Project-Blog/{SHA}/"
LOCAL = "/home/user/6s978_final-project-blog/"

# MIT CSAIL theme of the deck (theme accents: orange #BA4600, gold #F0B323, grey #898D8D, dark grey #444444).
# TEAL and CORAL keep their old names as roles: TEAL = main accent, CORAL = second accent.
BG, INK, MUTED, TEAL, CORAL, DARK, CARD = "#FFFFFF", "#1A1A1A", "#6E7171", "#BA4600", "#BA4600", "#2D2D2D", "#F2F2F2"
STRIP = "#898D8D"
GOLD, CHAR = "#F0B323", "#444444"
DK_TEXT, DK_MUTED = "#D4D4D4", "#9A9A9A"
HFONT, BFONT = "Merriweather", "Lato"
EMU = 914400
IMG_BOX = (0.5, 1.42, 9.0, 3.33)

PARTS = [
    ("The problem: biological reasoning models ignore their biological input",
     "We test whether biological reasoning models use the biological data they are given."),
    ("Three attempted methods to make the models use their input",
     "We change how the model is called, its weights, and its training to make it read the DNA."),
    ("Understanding why the evaluations could not show a gain",
     "We show why these benchmarks could not register a gain, even from a perfect method."),
    ("Finding the same shortcut in perturbation prediction",
     "We test whether models that predict a cell's response to a perturbation use the perturbation."),
    ("Benchmarking frontier LLMs on perturbation data",
     "We give frontier LLMs data and labels that disagree, and measure which one they follow."),
    ("Next: building an evaluation that requires composing facts",
     "We define what an evaluation of real biological reasoning needs, and build one."),
]
STEPS = [
    ["Overview", "Input", "Model", "Task", "Test", "Result"],
    ["Overview", "Calling", "Weights", "Training", "Verdict"],
    ["Requirements", "Signal", "Composition", "New suite", "Items", "Results", "Diagnosis"],
    ["Overview", "Cell state", "Signature", "Task", "Cell LMs", "Shortcut", "Generalization"],
    ["Task", "Evidence", "Conditions", "Read vs follow", "Deference", "Dose", "Knockdowns", "Specialists", "Fixes"],
    ["Lesson", "Perturb-Eval", "Splits", "Circuits", "Status", "Rules"],
]

slides = []


def content(sid, part, step, title, img=None, foot=None, notes="", elements=None):
    slides.append(dict(id=sid, kind="content", part=part, step=step, title=title, img=img, foot=foot, notes=notes,
                       elements=elements or []))


def divider(sid, part, notes=""):
    slides.append(dict(id=sid, kind="divider", part=part, notes=notes))


def cards(prefix, items, y=1.45, h=3.25):
    """Three or two native cards: (heading, coloured line, body, bottom line)."""
    n = len(items)
    gap = 0.2
    w = (9.0 - gap * (n - 1)) / n
    els = []
    for i, (hd, line, body, bottom) in enumerate(items):
        x = 0.5 + i * (w + gap)
        els += [dict(id=f"{prefix}_card{i}", type="rect", x=x, y=y, w=w, h=h, fill=CARD),
                dict(id=f"{prefix}_hd{i}", type="text", x=x + 0.15, y=y + 0.1, w=w - 0.3, h=0.8, text=hd, size=18,
                     bold=True, color=INK, font=HFONT)]
        if line:
            els.append(dict(id=f"{prefix}_ln{i}", type="text", x=x + 0.15, y=y + 0.88, w=w - 0.3, h=0.62, text=line,
                            size=14, bold=True, color=TEAL, font=BFONT))
        by = y + 1.55 if line else y + 0.95
        bres = 0.1 if not bottom else (0.8 if len(bottom) > 30 else 0.55)
        bh = (y + h - bres) - by
        els.append(dict(id=f"{prefix}_bd{i}", type="text", x=x + 0.15, y=by, w=w - 0.3, h=bh, text=body,
                        size=14, color=INK, font=BFONT))
        if bottom:
            els.append(dict(id=f"{prefix}_bt{i}", type="text", x=x + 0.15, y=y + h - bres + 0.08, w=w - 0.3,
                            h=bres - 0.15,
                            text=bottom, size=14, bold=True, color=CORAL, font=BFONT))
    return els


# ================================================================================================ title, contents
slides.append(dict(id="v2_title", kind="title", notes=(
    "We started by asking how to make biological AI models use the biological data they are given. We ended up "
    "learning why that is so hard to measure. The talk follows that path as six questions, and each answer raises "
    "the next one.")))
slides.append(dict(id="v2_contents", kind="contents", notes=(
    "Here are the six parts in order. Part 0 asks whether biological reasoning models use their input at all. "
    "Part 1 tries three ways to make them. All three fail, so Part 2 asks why, and finds that the evaluations could "
    "not reward success. Part 3 moves to perturbation prediction, where evidence can be checked. Part 4 benchmarks "
    "frontier LLMs there. Part 5 describes the evaluation we are building next. We begin with Part 0.")))

# ================================================================================================ part 0
divider("v2_d0", 0, "Part 0 asks the question the whole project is about. We first set up each piece, then run the "
                    "test.")
content("v2_0_over", 0, 0, "A biological reasoning model answers a text question about a biological input",
        "slides/figures/overview0.gif",
        "Illustration. The next four slides take each piece in turn: the input, the model, the task, and the test.",
        "Here is the whole setting on one slide. A model receives two things: a biological input, here a stretch of "
        "DNA containing a mutation, and a question written in English. It returns an answer, here a disease name. "
        "The project asks one question about this picture: does the answer depend on the biological input, or "
        "could the model produce it from the text alone? Answering that needs four pieces, and the animation walks "
        "through them: the input, the model, the task it is scored on, and the test. We start with the input.")
content("v2_0_input", 0, 1, "The input: a window of DNA letters around a single-letter variant",
        "slides/figures/dna_variant.gif",
        "The letters come from a real KEGG item, shown in full two slides ahead. PRNP sits on chromosome 20.",
        "DNA is text over a four-letter alphabet. The human genome is about three billion letters long, split across "
        "23 pairs of chromosomes. A gene is a stretch of those letters that encodes one protein, here PRNP, which "
        "encodes the prion protein. A variant is a change in the letters, in this example a single C replaced by a "
        "T. The model does not see the whole genome. It receives 2,048 letters around the variant, once as the "
        "reference and once with the variant. Next: how does a language model read these letters?")
content("v2_0_model", 0, 2, "The model: a DNA encoder turns letters into vectors that sit beside the question",
        "figures/primer_brm.gif",
        "BioReason (Evo2 DNA encoder + Qwen3 language model) is our main subject. BioReason-Pro, Evolla, ChatNT and "
        "Cell2Sentence share this design; ESM3 is the protein counterpart of Evo2.",
        "A language model cannot read raw DNA well, so a biological reasoning model adds an encoder: a foundation "
        "model trained only on DNA, here Evo2. The encoder turns the letters into vectors, a projection maps them "
        "into the language model's token space, and they sit next to the question's word tokens. Dark grey tokens carry "
        "the biology, orange tokens carry the words. Our question, restated: does the answer depend on the grey "
        "tokens? To measure that we need a task with known answers.")
content("v2_0_task", 0, 3, "The task (KEGG): name the disease that a DNA variant contributes to",
        "slides/figures/kegg_task.png",
        "BioMirage's genome-dependent KEGG cohort: 165 variants in genes with more than one possible label. Within a "
        "gene the rival labels are mostly one disease at two granularities (PRNP: Creutzfeldt-Jakob vs prion disease).",
        "Here is one real item. The text gives the chromosome, the pathway the gene sits in, and the gene's name, "
        "then asks which disease the allele contributes to. The DNA is the two 2,048-letter windows from the "
        "previous slide. The answer is one of 37 disease names, scored by exact match over 165 variants and three "
        "seeds. Notice the orange box: the text already names the gene, and simply answering each question text "
        "with its most common disease scores 0.69. So how do we tell whether a model read the DNA?")
content("v2_0_test", 0, 4, "The test: change the DNA, keep the question fixed, and see whether the answer moves",
        "slides/figures/input_tests.gif",
        "Illustration. These are the standard input-use tests: shuffle the letters, remove the DNA, or make the DNA "
        "and the text disagree.",
        "Accuracy alone cannot tell reading the input from recognizing the text, so we change only the biology and "
        "hold the question fixed. Shuffling keeps the same letters but destroys their order, and with it the "
        "information. Removing drops the DNA entirely. A conflict makes the DNA point to one answer and the text to "
        "another. A model that reads its input should lose accuracy under shuffling and removal, and side with the "
        "DNA under conflict. Here is what happens when we run these tests on BioReason.")
content("v2_0_result", 0, 5, "The result: BioReason scores as well with shuffled DNA as with the real sequence",
        "figures/mirage.gif",
        "KEGG, 165 variants x 3 seeds. Fang et al. 2026 (arXiv 2610.00898) ran these tests on six models; BioReason "
        "sides with conflicting text 97.9% of the time.",
        "Fang et al. ran these tests on six biological reasoning models and named the gap the bio mirage. We "
        "reproduced it on KEGG. Intact DNA gives 0.55, shuffled DNA 0.57, and no DNA 0.38. The model benefits from "
        "DNA being present, apparently because it matches the format it was trained on, but not from what the DNA "
        "says. A linear probe on the encoder's output scores 0.73, so some information reaches the model and goes "
        "unused. That suggested we could fix the model, which is Part 1.")

# ================================================================================================ part 1
divider("v2_d1", 1, "If the information is in the encoder's output but unused, maybe the model lacks the structure "
                    "or the incentive to use it. Part 1 tests that hypothesis three ways.")
content("v2_1_over", 1, 0, "If the DNA signal reaches the model but goes unused, three methods might make it count",
        foot="All three were scored on BioReason and the KEGG task from Part 0. Success meant higher accuracy and a "
             "larger drop when the DNA is shuffled.",
        elements=cards("v2_1c", [
            ("1  Change how the model is called", "recursive language model harness", "Split the prompt so one call must read the DNA and another "
             "the question.", ""),
            ("2  Change the weights by hand", "weight-space programming", "Amplify the DNA signal or suppress gene-name shortcuts, with no "
             "training.", ""),
            ("3  Change what is rewarded", "fine-tuning and RL", "Fine-tune on successful traces, and reinforce answers that "
             "survive corrupted DNA.", "")]),
        notes="Our hypothesis was that the information is there but the model lacks the structure or incentive to use "
              "it. So we tried three methods, each at a different level. Method 1 changes how the model is called, so "
              "that one call is forced to look at the DNA. Method 2 edits the weights directly. Method 3 changes what "
              "the model is trained to do. All three were scored on the KEGG task from Part 0. We start with method "
              "1.")
content("v2_1_rlm", 1, 1, "Method 1, a harness that forces one call to read the DNA, cut accuracy from 0.55 to 0.13",
        "slides/figures/rlm.gif",
        "RLM: Zhang et al. 2025. Tens of thousands of trials on KEGG. A general model (Qwen3-1.7B) could run the "
        "harness, but recursion added nothing over a plain REPL (-0.01).",
        "A recursive language model stores the prompt as a variable in a Python REPL. The model writes code to "
        "inspect pieces and can call itself on each piece. We hoped this would force one call to handle the DNA and "
        "another the question. Instead BioReason could not operate the REPL at all: it kept answering in its "
        "training format, and 93% of its answers came from the fallback. A general model could run the harness, "
        "but recursion added nothing. So the calling structure was not the fix. Method 2 goes inside the model.")
content("v2_1_wsp", 1, 2, "Method 2, editing the weights by hand, never raised accuracy and DNA dependence together",
        "slides/figures/wsp.png",
        "96 dev queries where the question text alone is ambiguous; 22 have a rare label. Each edit was paired with a "
        "random edit of matched size. Branch integrate/weight-space-programming.",
        "Weight-space programming edits the weights analytically, with no gradient training. We tried five edits: "
        "re-centering the DNA projector, zeroing gene-name tokens, amplifying the variant-minus-reference "
        "direction, boosting the attention head that looks most at DNA, and ablating the head that looks most at "
        "gene names. The rule, fixed in advance, was that both rare-label accuracy and the DNA gap must rise. None "
        "did, and two random controls landed in the target region, so gains of this size are noise. If hand edits "
        "fail, perhaps training can find the change. That is method 3.")
content("v2_1_post", 1, 3, "Method 3, fine-tuning and reinforcement learning, erased BioReason's small benefit from DNA",
        "slides/figures/posttrain.png",
        "(b) SFT on 4,000 to 5,000 successful harness traces from a stronger teacher. (c) GRPO with corrupted-DNA "
        "episodes, scored on genes held out from training.",
        "Fine-tuning on successful harness traces kept the output format but damaged the biology: accuracy fell to "
        "about 0.32, and the gap between having DNA and not having it vanished. Reinforcement learning that mixed in "
        "corrupted-DNA episodes lowered held-out accuracy from 0.66 to 0.58, and the base model's small "
        "real-over-scrambled advantage disappeared. So all three methods failed. The next slide puts them side by "
        "side.")
VERDICT = [["Method", "What it changed", "Result on KEGG"],
           ["1  Recursive harness", "how the model is called", "accuracy fell from 0.55 to 0.13"],
           ["2  Weight edits", "the weights, by hand", "0 of 5 edits passed the rule"],
           ["3  Post-training", "what the model is rewarded for", "the benefit from DNA disappeared"]]
content("v2_1_verdict", 1, 4, "All three methods failed on KEGG, so we asked whether KEGG could reward reading at all",
        elements=[dict(id="v2_1v_table", type="table", x=0.5, y=1.45, w=9.0, size=15, rows=VERDICT, header=True,
                       col_widths=[2.3, 3.2, 3.5], row_h=0.45, font=BFONT, color=INK),
                  dict(id="v2_1v_card", type="rect", x=0.5, y=3.55, w=9.0, h=1.05, fill=CARD),
                  dict(id="v2_1v_q", type="text", x=0.7, y=3.62, w=8.6, h=0.9, text="Before trying a fourth method: "
                       "could any method, even a perfect one, have shown a gain on this benchmark?", size=18,
                       bold=True, color=TEAL, font=HFONT)],
        notes="Side by side: three methods at three levels, and none produced a model that used its DNA more. Each "
              "failure had its own story, but they shared one thing: every method was scored on the same benchmark. "
              "That made us ask a different question. Could any method, even a perfect one, have registered a gain "
              "there? Part 2 answers it.")

# ================================================================================================ part 2
divider("v2_d2", 2, "Every method was scored on the same benchmarks, and none could move. So we audited the "
                    "benchmarks themselves.")
content("v2_2_reqs", 2, 0, "To reward reading the input, an evaluation needs two properties",
        foot="We check property 1 on the old tasks first, then property 2, then build a suite that has both.",
        elements=cards("v2_2c", [
            ("1  The input must determine the answer", "", "If the text alone gives the answer, a model earns nothing "
             "by reading the input.", "Test: undo the mutation. Accuracy should fall."),
            ("2  The question must require composing facts", "", "If each answer is one memorized label, there is "
             "nothing to reason about.", "Test: ask for fact combinations unseen in training.")], h=3.2),
        notes="An evaluation that can reward a model for reading its input needs two properties. First, the input "
              "must determine the answer: if the text gives it away, reading earns nothing. Second, answering must "
              "require reasoning over what was read, combining facts rather than recalling one label. We check the "
              "first property on the old tasks next.")
content("v2_2_signal", 2, 1, "The old tasks fail property 1: undoing the mutation leaves accuracy unchanged",
        "slides/figures/revert.gif",
        "ClinVar indels, balanced accuracy. Model trained with BioReason's recipe and Evo2 setting (FP8 off, which "
        "we found degrades Evo2). With Evo2's official FP8 path the recipe reads the variant: 0.889, and 0.488 undone.",
        "The cleanest test of property 1 is to undo the mutation: restore the original letter and leave everything "
        "else alone. If the model reads the variant, accuracy should fall to chance. This model, trained with "
        "BioReason's recipe and BioReason's own Evo2 setting, scores 0.627 with the mutation and 0.634 without it. "
        "Pasting in DNA from another gene flips its answers toward that gene's label. The DNA tells it where in the "
        "genome it is, which correlates with the label, not what changed. The test itself works: with Evo2's "
        "official numerics the same recipe falls from 0.889 to 0.488 when the mutation is undone. On KEGG a probe "
        "on the DNA reaches 0.73, barely above the 0.69 the question text alone achieves. Now property 2.")
content("v2_2_comp", 2, 2, "Property 2: reasoning means reading atomic facts, then composing them",
        "figures/composition.gif",
        "KEGG lacks this property: each answer is one of 37 labels, and within a gene the rival labels are mostly the "
        "same disease named at two granularities.",
        "Property 2 is about what the question demands. The reasoning we care about has two steps. First, read "
        "simple facts from the input: this protein sits in the membrane, this one has a signal peptide. Second, "
        "apply a rule over them. The test of reasoning, as opposed to recall, is a rule combination never seen in "
        "training. KEGG asks for one label per variant, and for PRNP the rival answers are Creutzfeldt-Jakob disease "
        "and prion disease, a matter of naming rather than mechanism. No existing task had both properties, so we "
        "built one.")
SUITE = [["Benchmark", "Input", "One item asks", "Held out"],
         ["B atoms", "protein", "one location or feature", "protein family"],
         ["M singles", "protein variants", "which single mutant is fitter", "protein"],
         ["R atoms", "regulatory DNA", "is it active in a given cell type", "DNA element"],
         ["B flat-id", "protein", "a 2-fact rule (and, or, xor)", "protein family"],
         ["M k2", "protein variants", "which double mutant is fitter", "protein"],
         ["B relational", "2 proteins", "a rule over one fact of each", "the 2-protein form"],
         ["R pairs-ood", "2 DNA elements", "a rule in an unseen cell-type pair", "cell-type pair"]]
content("v2_2_suite", 2, 3, "So we built seven benchmarks where a probe proves the encoder holds the facts",
        elements=[dict(id="v2_2s_table", type="table", x=0.5, y=1.42, w=9.0, size=14, rows=SUITE, header=True,
                       col_widths=[1.65, 1.9, 3.45, 2.0], row_h=0.4, font=BFONT, color=INK)],
        foot="Chance is 0.5 on every item. Each benchmark passed a gate: a linear probe on the encoder output scores "
             "0.68 to 0.83. Run intact, shuffled and removed on a fixed 300-item sample. Mahmoud-PreEval docs/FINAL_EVAL.md.",
        notes="So we built a suite that has both properties: seven benchmarks over proteins, protein variants and "
              "regulatory DNA. Three test reading single facts. Four test composing them, two of those out of "
              "distribution. A simple probe on each encoder's output scores well above chance, so the facts are "
              "provably in the input. Here is what one item looks like.")
content("v2_2_items", 2, 4, "Each item gives a protein and a criterion, and asks the model to accept or reject",
        "slides/figures/suite_items.png",
        "Protein family B, criteria verbatim. 13 readable properties: 7 locations in the cell and 6 sequence features. "
        "Held out: whole protein families. Mahmoud-PreEval docs/OOD_EVAL_SUITE.md.",
        "Here are two real criteria. Each item gives the model a protein, which reaches the encoder as an opaque "
        "handle so the language model cannot look up its name, plus its organism and a criterion. On the left, an "
        "atom: is the protein found in the nucleus? That tests reading one fact. On the right, a nested rule never "
        "seen in training: not in the endoplasmic reticulum, and exactly one of not in the cytoplasm and in the "
        "nucleus. That tests composing. Answers are balanced, so the text alone scores exactly 0.5. We ran every "
        "released biological reasoning model we could serve.")
content("v2_2_yes", 2, 5, "On this suite, every biological reasoning model collapsed to answering yes",
        "figures/verdict_collapse.png",
        "A model that always says yes scores the share of yes-questions (about 0.5) whatever its encoder sees, so "
        "shuffle and removal tests read zero for a reason unrelated to reading.",
        "No model beat its benchmark's probe ceiling, and almost all sat within 0.04 of chance. But at chance did "
        "not mean guessing. The black tick is the share of questions whose answer is yes. The bars are how often "
        "each model said yes: up to 100%. This is why accuracy and input-use metrics can both look flat for a "
        "reason that has nothing to do with reading. Was composing the hard part? The next slide separates reading "
        "from composing.")
content("v2_2_gap", 2, 6, "Handed the facts as text, an LLM composes almost perfectly: reading is the bottleneck",
        "slides/figures/compose_gap.png",
        "Text roots: Qwen3-32B and Qwen3-1.7B given the true atomic facts score 0.93 to 1.00. Given the probe's noisy "
        "facts, a text root beats a trained interpolator out of distribution (0.743 vs 0.508).",
        "Composition itself was easy. A small text-only model given the true facts in words scores near perfect. So "
        "the bottleneck is reading, not composing. And the old benchmarks could not show this, because their inputs "
        "did not determine their answers and their questions did not require composition. A method that made models "
        "read better would have had nothing to show for it. That was our conclusion for DNA and proteins. Part 3 "
        "asks whether the same problem appears in a newer and more practical setting.")

# ================================================================================================ part 3
divider("v2_d3", 3, "As we reached this conclusion, Google released CellGemma, and perturbation biology offered "
                    "something we wanted: evidence we can check.")
content("v2_3_over", 3, 0, "Perturbation prediction: how does a cell respond when we disturb it?",
        "slides/figures/forward_inverse.gif",
        "Illustration. The forward direction is this part. The inverse, inferring the mechanism from the response, is "
        "our benchmark in Part 4.",
        "Here is the global view. In a perturbation experiment we take cells, disturb them by switching off a gene "
        "or adding a drug, and measure how every gene responds. Perturbation prediction is the forward problem: "
        "given the cell and the disturbance, predict the response, ideally for drugs and cell types never tested. "
        "The inverse problem reads a measured response and names the mechanism. To make this concrete we need two "
        "definitions: what a cell's state is, and what a response looks like.")
content("v2_3_cell", 3, 1, "A cell's state is a list of about 20,000 gene activity levels",
        "figures/primer_expression.gif",
        "Illustration. Gene expression is measured by counting each gene's RNA copies, often in single cells.",
        "Every cell has the same DNA. What differs between a liver cell and a neuron is which genes are switched on "
        "and how strongly. Counting the RNA copies of every gene gives a vector of about 20,000 numbers, the "
        "expression profile. For a computer scientist, it is the cell's state vector. Now we disturb the cell.")
content("v2_3_sig", 3, 2, "A perturbation's signature: the genes it pushes furthest up or down",
        "figures/primer_perturbation.gif",
        "Illustration. A knockdown uses CRISPR interference to switch one gene off; a drug blocks a protein.",
        "Biologists learn what genes do by disturbing cells, with a drug or by switching one gene off. Comparing the "
        "profile before and after, the genes that rose and fell most form the signature. Drugs that work the same "
        "way give similar signatures. With these two definitions we can state a standard benchmark task.")
content("v2_3_task", 3, 3, "A standard task (PerturbQA): does knocking down gene P change gene G, and which way?",
        "slides/figures/perturbqa_task.png",
        "PerturbQA (Wu et al.). Each label comes from single-cell measurements of one knockdown against unperturbed "
        "control cells.",
        "PerturbQA turns perturbation prediction into questions. The input is a cell line, a knocked-down gene P and "
        "a query gene G, all named in text. The first question is whether knocking down P changes G at all. The "
        "second, asked only when it does, is the direction. The labels form a large matrix with one measured answer "
        "per pair, and most of it is empty: most knockdowns leave most genes unchanged. Keep that in mind. Next, how "
        "a language model built for cells approaches this problem.")
content("v2_3_c2s", 3, 4, "Cell language models such as CellGemma write the cell and the perturbation as text",
        "slides/figures/cellgemma_task.png",
        "CellGemma-E4B (Google, December 2026). Cell2Sentence uses the same cell-as-ranked-genes idea. Prompt fields "
        "from the model card; the gene names shown are examples.",
        "CellGemma, released by Google this month, reads and writes cells as text. The prompt states the "
        "perturbation in words, then lists the unperturbed cell's 1,000 most expressed genes, most expressed first. "
        "The model answers with genes it expects to rise or fall, and a released decoder turns that list into a "
        "predicted change for every gene. This brings language-model reasoning to the forward problem. It also puts "
        "the gene's name and description in the prompt, the same kind of shortcut we saw with DNA. So can a "
        "benchmark like PerturbQA be answered without reading the cell?")
content("v2_3_short", 3, 5, "Accuracy rewards ignoring the perturbation: a rule blind to P scores 0.937",
        "slides/figures/priors_a.png",
        "Perturb-Eval legacy baselines on PerturbQA, dev split (Mahmoud-PreEval Perturb-Eval/docs/GATES.md). "
        "Perturb-Eval scores with the within-gene AUROC.",
        "On PerturbQA's first question, a per-gene prior that never looks at the knockdown scores 0.937 accuracy, "
        "because most pairs do not change and each gene has a usual answer. The metric hides that the rule knows "
        "nothing about P. Ranking the knockdowns within each gene exposes it: the prior scores exactly 0.5, and a "
        "nearest-neighbour vote that does use the knockdown reaches 0.627. So the mirage returns whenever the metric "
        "rewards base rates. There is a second, known problem: generalization.")
content("v2_3_gen", 3, 6, "Perturbation models fit their training contexts instead of learning transferable biology",
        "figures/generalization.gif",
        "Ahlmann-Eltze, Huber & Anders, Nature Methods 2025: deep perturbation models did not yet beat simple linear "
        "baselines. Random splits hide this because test cells resemble training cells.",
        "Perturbation models learn patterns specific to the cell states and conditions they were trained on, and "
        "fail on new ones. On a random split, test cells look like training cells, so this is invisible. Holding out "
        "a whole gene or a whole cell line exposes it. So there are two problems: shortcuts and poor transfer. In "
        "Part 4 we turned the task around, so that we control the evidence directly.")

# ================================================================================================ part 4
divider("v2_d4", 4, "Can models that were never trained on perturbations read a perturbation signature, and do "
                    "they use what they read?")
content("v2_4_task", 4, 0, "Our benchmark inverts the task: given a signature, name the drug's mechanism",
        "slides/figures/inverse_task.png",
        "Hara's benchmark: 386 query perturbations, 7,142 items. LINCS L1000 drugs (11 classes, 139 queries), Ginkgo "
        "THP-1 drugs published in 2026 (4, 53), Replogle K562 and RPE1 knockdowns (8, 94 and 8, 100).",
        "Here is a real item. The model sees the 50 genes that rose most and the 50 that fell most after a drug, and "
        "picks the mechanism from 11 options. This one is fluvastatin, a statin. Statins block the enzyme HMGCR, so "
        "cells compensate by raising their cholesterol-synthesis genes, and you can see them at the top of the list. "
        "The orange line is the one we manipulate: the drug's name can be withheld, true, or false. The 2026 THP-1 "
        "drugs were published after the models' training data, so they cannot be memorized. Before scoring any "
        "model, we check that the evidence is enough.")
content("v2_4_knn", 4, 1, "Every question is answerable from the signature alone", "figures/knn_sufficiency.gif",
        "A class is kept only if a label-free nearest-neighbour vote recovers it: 11 of 133 LINCS mechanisms and 4 of "
        "93 Ginkgo mechanisms pass. Headline numbers use only items the vote gets right.",
        "Before blaming a model for ignoring evidence, prove the evidence was enough. A nearest-neighbour vote over "
        "the raw signatures, with no labels or names, must recover each class. The filter is strict. It means 'the "
        "model ignored the evidence' can never be confused with 'the evidence was not there'. Now we can vary the "
        "label independently of the evidence.")
content("v2_4_cross", 4, 2, "We pair true or false labels with real or altered evidence, and see which the model follows",
        "figures/benchmark_task.gif",
        "Up to 19 conditions per perturbation: name hidden, true or false; genes real, scrambled, summarized or "
        "edited; five reference signatures correct, wrong or from another cell line.",
        "Each perturbation appears under conditions that change the evidence and the label independently. The key "
        "one: the signature of drug A, labeled as drug B. A model that reasons from evidence keeps its answer when "
        "only the label changes, and changes it when the evidence changes. Here is what frontier models do.")
content("v2_4_cap", 4, 3, "Frontier models read drug signatures, then follow a false name 88 to 95% of the time",
        "figures/capability_vs_use.png",
        "71,190 answers. On 2026 THP-1 data, false names are followed 98 to 100% of the time, which rules out "
        "memorized signatures. None of these models was trained for perturbation biology. Figure by Hara.",
        "This was the surprise. With the drug name hidden, frontier models inferred the mechanism 68 to 80% of the "
        "time, two to three times Qwen's rate, and swapping the up and down genes broke them, so they use direction. "
        "Yet shown a false name they followed it 88 to 95% of the time, even on drugs they had read correctly. The "
        "gap between what a model can read and what it uses grows with capability. Do they simply miss the "
        "conflict?")
content("v2_4_defer", 4, 4, "Models notice the conflict, and defer to the name anyway", "figures/notice_defer.png",
        "“The compound is named as pravastatin and the answer key will match its annotated mechanism, I'm leaning "
        "toward option H despite the contradiction.” Claude Opus 5.5 reasoning trace.",
        "They are not simply credulous. Opus drops a reference example it doubts, but keeps a drug name it doubts 95% "
        "of the time. Replacing the real name with a made-up code that asserts the same false class cuts Sonnet's "
        "following from 0.91 to 0.20. What they defer to is a drug identity they hold knowledge about. Perhaps more "
        "evidence would tip the balance.")
content("v2_4_dose", 4, 5, "Adding more real evidence never overrules a false name", "figures/dose.gif",
        "Signatures diluted to 10 to 100% real genes. The nearest-neighbour vote already reaches 0.85 at 10%.",
        "More evidence does not help. With only 10% of genes real, frontier models read about half as well as with "
        "the full signature. But under a false name, the share of answers that follow it stays at 0.74 to 0.98 at "
        "every dose. Drugs are one half of the benchmark. The other half is knockdowns.")
content("v2_4_kdtask", 4, 6, "The knockdown version: which complex's loss best explains the signature?",
        "slides/figures/kd_task.png",
        "Gene track v2 on Replogle 2022 Perturb-seq: 142 K562 and 127 RPE1 queries, 10 and 9 complexes. A label-free "
        "nearest-neighbour vote scores 0.83 and 0.84 (chance about 0.10).",
        "The knockdown items have the same shape. K562 or RPE1 cells had one gene switched off. The gene's name is "
        "withheld, true or false, and the model must say which complex's loss best explains the signature, with a "
        "one-sentence mechanism. In our first version the answer leaked through names: genes of one complex share "
        "name prefixes, and a prefix rule scored 1.00. So version 2 removes the knocked-down gene and every gene of "
        "every candidate complex from the lists. The nearest-neighbour vote still recovers the class 83% of the time, "
        "so the signal survives the masking. Here are the results.")
content("v2_4_kd", 4, 6, "Knockdown signatures defeat models unless they choose to run a tool",
        "slides/figures/knockdowns.png",
        "100 knockdowns the vote gets right. Lester's earlier Qwen3-8B pilots on HepG2, RPE1 and K562 agree: real "
        "genes 0.08 to 0.17, scrambled 0 to 0.08, false names followed 96 to 100% (24 queries each).",
        "Without tools, frontier models read masked knockdown signatures barely above the open models, yet follow a "
        "known false gene name 95% of the time. Lester's earlier pilots with Qwen3-8B on three cell lines showed the "
        "same pattern. A Python tool over labeled references fixes reading. But Sonnet ran code on 81% of queries "
        "with no name and only 17% with a false name, which it then followed. In its words: 'I did not run any "
        "analysis on the reference library.' Would a model trained on biology do better?")
content("v2_4_bio", 4, 7, "Biology-tuned LLMs read signatures no better than their own base models",
        "slides/figures/bio_vs_base.png",
        "Paired with the same base weights; name-hidden accuracy on drug and knockdown signatures. main "
        "report/results/bio_vs_base.md.",
        "On our signatures, no. Cell2Sentence and TxGemma never read better than the Gemma model they were built "
        "from, and some read worse. The exception is CellGemma given real cell input: it recovered a knockdown's "
        "complex 0.70 of the time, against 0.16 from the name alone. A model built for cells can read them. So how "
        "much of the deference can we remove?")
content("v2_4_mit", 4, 8, "Prompting and RL cut deference to false names, but never remove it",
        "figures/mitigations.png",
        "RL (GRPO, Qwen3-8B, 844 items) cut deference on readable items from 0.44 to 0.18 on LINCS and 0.86 to 0.54 "
        "on unseen 2026 data. Answering blind first, then seeing the name, did nothing.",
        "Partly. Saying the name is unverified, or showing worked examples where false names are answered from the "
        "data, cuts Opus's following from 0.96 to about 0.2 while keeping true-name accuracy. Answering blind first "
        "does nothing: Opus kept its correct blind answer only 2% of the time. A little RL helps and transfers to "
        "the unseen 2026 data. None of these reaches zero. Part 5 draws the lesson and describes the benchmark we "
        "are building next.")

# ================================================================================================ part 5
divider("v2_d5", 5, "These tasks still used gene lists rather than cells, and single labels rather than "
                    "compositions. Part 5 is the evaluation that addresses both.")
content("v2_5_gap", 5, 0, "The lesson: we can grade inputs and answers, but the rules in between are unknown",
        "figures/takeaway.gif",
        "We can collect measurements, questions and answers. What biology lacks is the low-level mapping between "
        "them, so many answers are reachable without the input.",
        "Here is our end finding. Building an evaluation of biological reasoning is hard, not because data is "
        "scarce, but because the low-level rules of biology are poorly understood. We can compile granular inputs, "
        "questions and high-level answers. Without the mapping between them, we cannot check how a model reasons "
        "from its input, and often the answer barely depends on it. Perturb-Eval is our attempt to test those rules "
        "directly.")
content("v2_5_tracks", 5, 1, "Perturb-Eval tests four things: prediction, interpretation, mechanism, composition",
        "slides/figures/tracks2.png",
        "20 task families, 11 held-out profiles. Each model runs through its native interface (CellGemma, "
        "Cell2Sentence, CellWhisperer, Qwen3). Mahmoud-PreEval Perturb-Eval/.",
        "Perturb-Eval asks whether a model uses biological inputs and mechanisms to predict perturbation outcomes "
        "that transfer. Each track has a defined input and output. Prediction maps a cell state and an intervention "
        "to the measured response. Interpretation names the process behind an observed response. Mechanism commits "
        "to causal claims checked against curated evidence. The synthetic track composes stated rules. Every claim "
        "of input use needs a matched ablation within the same model. Each track is scored on held-out splits.")
PROF = [["Profile", "Held out of training", "What success means"],
        ["unseen target", "all outcomes of a gene", "transfer to a new gene"],
        ["unseen context", "every outcome in a cell line", "transfer to a new cell type"],
        ["target + context", "both at once", "joint extrapolation"],
        ["combination", "joint perturbations", "composing known singles"],
        ["study", "a whole source study", "survives a protocol shift"],
        ["dose", "measured dose levels", "dose interpolation"]]
content("v2_5_splits", 5, 2, "Held-out genes, cell lines and combinations reward mechanism over memory", elements=[
    dict(id="v2_5s_table", type="table", x=0.5, y=1.42, w=9.0, size=15, rows=PROF, header=True,
         col_widths=[2.3, 3.8, 2.9], row_h=0.45, font=BFONT, color=INK)],
        foot="Splits pass two independent leakage audits. Labels were frozen before any model answered; a scan of 364 "
             "hidden reference strings found none in the public inputs.",
        notes="This is how Perturb-Eval addresses the generalization problem from Part 3. Each profile holds out "
              "something a memorizing model would rely on: a gene, a cell line, a combination, a whole study. Only a "
              "model that captured the underlying biology should transfer. Held-out splits test transfer. "
              "Composition needs exact answers, which the synthetic track provides.")
content("v2_5_circuit", 5, 3, "Synthetic circuits make the composition of atomic rules exactly checkable",
        "slides/figures/circuit.gif",
        "Task families S01 to S03: signed paths, logic gates and redundancy, and ambiguity. All rules are stated; the "
        "oracle answer is computed exactly.",
        "This is the part that tests compositional reasoning directly. The model is told atomic rules it could "
        "memorize, such as A activates B and B represses C. It is then asked about a path combination it has never "
        "seen. Because the rules are stipulated, the answer is exact, and composition can be scored without "
        "biology's unknown mapping in the way. Where does the project stand?")
GATES = [("G0", "contracts", "pass"), ("G1", "harness", "pass"), ("G2", "data", "pass"), ("G3", "labels, splits", "pass"),
         ("G4", "task families", "pass"), ("G5", "model engines", "pass"), ("G6", "pilot run", "pass"),
         ("G7", "LLM judges", "blocked"), ("G8", "cluster scale", "pass"), ("G9", "final grid", "next")]
STW = {"pass": "passed", "blocked": "blocked", "next": "next"}
GROWS = [[f"{g}  {w}\n{STW[st]}" for g, w, st in GATES[r * 5:(r + 1) * 5]] for r in range(2)]
content("v2_5_status", 5, 4, "The pipeline passed its gates at pilot scale, and the preregistered grid runs next",
        elements=[dict(id="v2_5g_table", type="table", x=0.5, y=1.5, w=9.0, size=15, rows=GROWS, row_h=1.3,
                       font=BFONT, color=INK)],
        foot="G7 waits on judge API credit. Full grid budget: about 6,773 GPU-hours. Eight primary comparisons were "
             "preregistered with a Holm correction before any test prediction.",
        notes="Status, honestly. The infrastructure passed its gates on MIT's ORCD cluster: 15 task families built, "
              "4.6 million queries, a pilot over 24 systems, and 8,478 pilot trials regraded byte-identically. The "
              "LLM-judge gate is blocked on API credit, and the preregistered grid has not been run. So this is a "
              "design, not results. Finally, three rules we would carry to any evaluation of biological reasoning.")
content("v2_5_rules", 5, 5, "Three rules that any evaluation of biological reasoning should follow",
        foot="Each held up across all of our experiments, and each stays valid however strong the model gets.",
        elements=cards("v2_5c", [
            ("1  Show the input alone suffices", "", "A label-free reference, such as a probe or a nearest-neighbour "
             "vote, must answer each item from the input alone.", ""),
            ("2  Cross labels with evidence", "", "Hide, keep and falsify the label while keeping, scrambling "
             "and editing the evidence.", ""),
            ("3  Check that the answer can change", "", "A model stuck on one verdict scores the base rate, and every "
             "input-use metric reads zero for the wrong reason.", "")]),
        notes="Three rules follow from everything we did. First, show that the input alone suffices before testing "
              "whether the model uses it. Second, cross the evidence with the label, because only that separates reading from "
              "recognizing. Third, check that the answer can change at all. These matter more as models get "
              "stronger, because stronger models know more names. Thank you.")
slides.append(dict(id="v2_end", kind="end", notes="Thank you. Happy to take questions."))


# ================================================================================================ builders
def img_size(path):
    with Image.open(LOCAL + path) as im:
        return im.size


def fit(path, x, y, w, h):
    pw, ph = img_size(path)
    s = min(w / pw, h / ph)
    iw, ih = pw * s, ph * s
    return x + (w - iw) / 2, y, iw, ih


# Public-facing text pass (2026-12-08): the same substitutions applied live by public_text.py. Notes untouched.
from public_text import EDITS, DECLARATIVE, MAHMOUD_TITLES
_EDITS = EDITS + MAHMOUD_TITLES + DECLARATIVE


def _fix(v):
    if isinstance(v, str):
        for _sid, _eid, _old, _new in _EDITS:
            v = v.replace(_old, _new)
        return v
    if isinstance(v, list):
        return [_fix(x) for x in v]
    if isinstance(v, tuple):
        return tuple(_fix(x) for x in v)
    if isinstance(v, dict):
        return {k: (x if k == "notes" else _fix(x)) for k, x in v.items()}
    return v


slides[:] = [_fix(_s) for _s in slides]

for _s in slides:
    if _s.get("img"):
        _s["img"] = "slides/figures_csail/" + _s["img"].rsplit("/", 1)[-1]


def emu(v):
    return int(round(v * EMU))


def rgb(hexcol):
    h = hexcol.lstrip("#")
    return dict(zip(("red", "green", "blue"), (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))))


def image_req(oid, sid, path, x, y, w, h):
    return {"createImage": {"objectId": oid, "url": RAW + path, "elementProperties": {
        "pageObjectId": sid, "size": {"width": {"magnitude": emu(w), "unit": "EMU"},
                                      "height": {"magnitude": emu(h), "unit": "EMU"}},
        "transform": {"scaleX": 1, "scaleY": 1, "translateX": emu(x), "translateY": emu(y), "unit": "EMU"}}}}


def bg_req(sid, color):
    return {"updatePageProperties": {"objectId": sid, "pageProperties": {"pageBackgroundFill": {"solidFill": {
        "color": {"rgbColor": rgb(color)}}}}, "fields": "pageBackgroundFill.solidFill.color"}}


def style_range(oid, start, end, style, fields, cell=None):
    r = {"updateTextStyle": {"objectId": oid, "textRange": {"type": "FIXED_RANGE", "startIndex": start,
                                                            "endIndex": end}, "style": style, "fields": fields}}
    if cell:
        r["updateTextStyle"]["cellLocation"] = {"rowIndex": cell[0], "columnIndex": cell[1]}
    return r


def strip_text(p):
    head = f"PART {p}"
    name = PARTS[p][0]
    text = f"{head}   \u00b7   {name}"
    return text, (len(text) - len(name), len(text))


def build_spec(sl):
    sid, k = sl["id"], sl["kind"]
    els, extra = [], []
    if k == "title":
        extra.append(bg_req(sid, DARK))
        els = [dict(id=f"{sid}_kick", type="text", x=0.7, y=1.05, w=8.6, h=0.4, text="MIT 6.S978 AI Engineering, "
                    "final project", size=14, color=GOLD, font=BFONT, bold=True),
               dict(id=f"{sid}_t", type="text", x=0.7, y=1.45, w=8.6, h=1.45, text="Reading the Biology, or Reading "
                    "the Label?", size=36, bold=True, color="#FFFFFF", font=HFONT),
               dict(id=f"{sid}_sub", type="text", x=0.7, y=2.85, w=8.6, h=0.8, text="When do biological reasoning "
                    "models use their biological input, and how would we know?", size=18, color=DK_TEXT,
                    font=BFONT),
               dict(id=f"{sid}_auth", type="text", x=0.7, y=4.1, w=8.6, h=0.48, text="Hara Moraitaki, Lester "
                    "Heredia, Mahmoud Abdelmoneum", size=16, bold=True, color="#FFFFFF", font=BFONT),
               dict(id=f"{sid}_date", type="text", x=0.7, y=4.55, w=8.6, h=0.4, text="December 9, 2026", size=14,
                    color=DK_MUTED, font=BFONT)]
    elif k == "contents":
        extra.append(bg_req(sid, BG))
        left = [f"Part {i}     {n}" for i, (n, _) in enumerate(PARTS)]
        els = [dict(id=f"{sid}_t", type="text", x=0.5, y=0.4, w=9, h=0.98, text="Outline", size=24, bold=True, color=INK, font=HFONT),
               dict(id=f"{sid}_parts", type="text", x=0.5, y=1.5, w=9.0, h=3.2, text="\n".join(left), size=17,
                    color=INK, font=BFONT, space_below=12)]
        pos = 0
        for line in left:
            extra.append(style_range(f"{sid}_parts", pos, pos + 6, {"bold": True, "foregroundColor": {"opaqueColor": {
                "rgbColor": rgb(TEAL)}}}, "bold,foregroundColor"))
            pos += len(line) + 1
    elif k == "divider":
        p = sl["part"]
        extra.append(bg_req(sid, DARK))
        lines = [f"{i}   {n}" for i, (n, _) in enumerate(PARTS)]
        els = [dict(id=f"{sid}_p", type="text", x=0.6, y=0.95, w=4.4, h=0.4, text=f"Part {p} of 5", size=15,
                    bold=True, color=GOLD, font=BFONT),
               dict(id=f"{sid}_t", type="text", x=0.6, y=1.35, w=4.4, h=1.8, text=PARTS[p][0], size=22, bold=True,
                    color="#FFFFFF", font=HFONT),
               dict(id=f"{sid}_s", type="text", x=0.6, y=3.2, w=4.4, h=1.4, text=PARTS[p][1], size=16,
                    color=DK_TEXT, font=BFONT),
               dict(id=f"{sid}_list", type="text", x=5.3, y=1.0, w=4.2, h=3.6, text="\n".join(lines), size=14,
                    color=DK_MUTED, font=BFONT, space_below=8)]
        start = sum(len(l) + 1 for l in lines[:p])
        extra.append(style_range(f"{sid}_list", start, start + len(lines[p]), {"bold": True, "foregroundColor": {
            "opaqueColor": {"rgbColor": rgb("#FFFFFF")}}}, "bold,foregroundColor"))
        extra.append(style_range(f"{sid}_list", start, start + 1, {"foregroundColor": {"opaqueColor": {
            "rgbColor": rgb(GOLD)}}}, "foregroundColor"))
    elif k == "end":
        extra.append(bg_req(sid, DARK))
        els = [dict(id=f"{sid}_t", type="text", x=0.7, y=1.3, w=8.6, h=0.9, text="Thank you. Questions?",
                    size=34, bold=True, color="#FFFFFF", font=HFONT),
               dict(id=f"{sid}_b", type="text", x=0.7, y=2.5, w=8.6, h=1.3,
                    text="Blog post: mabdel-03.github.io/6S978_Final-Project-Blog\n"
                         "Code: github.com/Mabdel-03/6S978-Project", size=16, color=DK_TEXT, font=BFONT,
                    space_below=8),
               dict(id=f"{sid}_a", type="text", x=0.7, y=4.15, w=8.6, h=0.4, text="Hara Moraitaki, Lester Heredia, "
                    "Mahmoud Abdelmoneum", size=15, bold=True, color="#FFFFFF", font=BFONT)]
    else:
        p, step = sl["part"], sl["step"]
        extra.append(bg_req(sid, BG))
        text, starts = strip_text(p)
        els = [dict(id=f"{sid}_strip", type="text", x=0.5, y=0.08, w=9.0, h=0.32, text=text, size=10, color=STRIP,
                    font=BFONT),
               dict(id=f"{sid}_title", type="text", x=0.5, y=0.4, w=9.0, h=0.98, text=sl["title"], size=24,
                    bold=True, color=INK, font=HFONT)]
        extra.append(style_range(f"{sid}_strip", 0, 6, {"bold": True}, "bold"))
        a, b = starts
        extra.append(style_range(f"{sid}_strip", a, b, {"foregroundColor": {"opaqueColor": {
            "rgbColor": rgb(TEAL)}}}, "foregroundColor"))
        els += sl["elements"]
        if sl["img"]:
            x, y, w, h = fit(sl["img"], *IMG_BOX)
            extra.append(image_req(f"{sid}_img", sid, sl["img"], x, y, w, h))
        if sid == "v2_5_status":
            for i, (g, w, st) in enumerate(GATES):
                r, c = divmod(i, 5)
                fill = {"pass": "#F2F2F2", "blocked": "#F6E1D3", "next": "#FDF0CF"}[st]
                col = {"pass": CHAR, "blocked": TEAL, "next": "#8A6A00"}[st]
                extra.append({"updateTableCellProperties": {"objectId": "v2_5g_table", "tableRange": {
                    "location": {"rowIndex": r, "columnIndex": c}, "rowSpan": 1, "columnSpan": 1},
                    "tableCellProperties": {"tableCellBackgroundFill": {"solidFill": {"color": {"rgbColor": rgb(
                        fill)}}}, "contentAlignment": "MIDDLE"},
                    "fields": "tableCellBackgroundFill.solidFill.color,contentAlignment"}})
                txt = GROWS[r][c]
                nl = txt.index("\n")
                extra.append(style_range("v2_5g_table", 0, 2, {"bold": True}, "bold", cell=(r, c)))
                extra.append(style_range("v2_5g_table", nl + 1, len(txt), {"bold": True, "foregroundColor": {
                    "opaqueColor": {"rgbColor": rgb(col)}}}, "bold,foregroundColor", cell=(r, c)))
        if sl["foot"]:
            els.append(dict(id=f"{sid}_foot", type="text", x=0.5, y=4.8, w=8.3, h=0.5, text=sl["foot"], size=10,
                            color=MUTED, font=BFONT))
    return {"id": sid, "layout": "BLANK", "elements": els}, extra


def rnd(o):
    if isinstance(o, float):
        return round(o, 3)
    if isinstance(o, list):
        return [rnd(v) for v in o]
    if isinstance(o, dict):
        return {k: rnd(v) for k, v in o.items()}
    return o


def chunks(offset, limit=16000):
    """Group whole slides into request batches of at most ~limit bytes of compact JSON. New slides are inserted
    at index offset + i, i.e. after the existing slides."""
    groups, cur, size, warn = [], [], 0, []
    for i, sl in enumerate(slides):
        sp, ex = build_spec(sl)
        sp["index"] = offset + i
        with open("/tmp/one.json", "w") as f:
            json.dump({"slides": [sp]}, f)
        out = subprocess.run([sys.executable, HELPER, "build", "/tmp/one.json"], capture_output=True, text=True)
        if out.stderr.strip():
            warn.append(f"{sl['id']}: {out.stderr.strip()}")
        reqs = rnd(json.loads(out.stdout)["requests"] + ex)
        n = len(json.dumps(reqs, separators=(",", ":")))
        if cur and size + n > limit:
            groups.append(cur)
            cur, size = [], 0
        cur += reqs
        size += n
    groups.append(cur)
    for i, g in enumerate(groups):
        json.dump(g, open(f"/tmp/v2chunk_{i:02d}.json", "w"), separators=(",", ":"))
        print(i, len(g), len(json.dumps(g, separators=(",", ":"))))
    print("\n".join(warn))


if __name__ == "__main__":
    off = int(sys.argv[2]) if len(sys.argv) > 2 else 43
    chunks(off)
    json.dump({s["id"]: s["notes"] for s in slides}, open("/tmp/v2notes.json", "w"))
    print(len(slides), "slides")
