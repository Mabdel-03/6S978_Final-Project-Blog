"""Generate the slide spec for the 6.S978 final presentation.

Usage: python deck.py <part: all|a|b|c> <revision> > requests.json
Writes slides as build-spec JSON, runs slides_helper build, then appends image, background requests.
"""
import json
import subprocess
import sys
from PIL import Image

HELPER = ("/root/.claude/skills/synced/8d74d42c-bf6b-421e-8f4b-3171fa2e3475_6ab0be32-e544-4a2f-b328-72b67adfdc33/"
          "google-workspace/scripts/slides_helper.py")
SHA = "10e2312173135583a084b2f0f075e25dd38caba3"
RAW = f"https://raw.githubusercontent.com/Mabdel-03/6S978_Final-Project-Blog/{SHA}/"
LOCAL = "/home/user/6s978_final-project-blog/"

BG, INK, MUTED, TEAL, CORAL, DARK, CARD = "#FFFFFF", "#1F2937", "#6B7280", "#2F8F84", "#D4614A", "#1D2B30", "#EEF4F2"
HFONT, BFONT = "Merriweather", "Lato"
EMU = 914400

PARTS = [
    ("The problem", "Do biological reasoning models use their input?"),
    ("Three attempts", "RLM harness, weight edits, post-training"),
    ("The evaluations", "Inputs carried no signal; no composition needed"),
    ("Perturbation prediction", "The same problem when predicting cell responses"),
    ("Frontier LLM benchmark", "Frontier models read signatures, then defer"),
    ("Next directions", "Perturb-Eval: input use, mechanism, composition"),
]

slides = []  # each: dict(id, kind, ...)


def content(sid, title, img=None, foot=None, notes="", elements=None, img_box=None):
    slides.append(dict(id=sid, kind="content", title=title, img=img, foot=foot, notes=notes,
                       elements=elements or [], img_box=img_box))


def divider(sid, part, notes=""):
    slides.append(dict(id=sid, kind="divider", part=part, notes=notes))


# ------------------------------------------------------------------------------------------------ content
slides.append(dict(id="s01_title", kind="title", notes=(
    "We started by asking how to make biological AI models use the biological data they are given. "
    "We ended up learning why that is so hard to measure. This talk follows that path in six parts.")))
slides.append(dict(id="s02_contents", kind="contents", notes=(
    "Part 0 sets up the problem. Part 1 is three attempts to fix it, all negative. Part 2 explains why: the "
    "evaluations could not reward a fix. Parts 3 and 4 move to perturbation prediction, where evidence can be "
    "checked, and benchmark frontier LLMs. Part 5 is the benchmark we are building next.")))

divider("s03_div0", 0, "First, three pieces of biology you need, and then the problem.")
content("s04_expr", "A cell's state is a list of about 20,000 gene activity levels", "figures/primer_expression.gif",
        "Illustration. Gene expression is measured by counting each gene's RNA copies.",
        "Every cell has the same DNA. What differs between a liver cell and a neuron is which genes are switched on "
        "and how strongly. Counting the RNA copies of every gene gives a vector of about 20,000 numbers, the "
        "expression profile. For a computer scientist: think of it as the cell's state vector.")
content("s05_pert", "A perturbation's signature is the set of genes it pushes up or down most",
        "figures/primer_perturbation.gif",
        "Illustration. A knockdown uses CRISPR to switch one gene off; a drug blocks a protein.",
        "Biologists learn what genes do by disturbing cells: a drug, or switching one gene off. Comparing the "
        "profile before and after, the genes that rose and fell most form the signature. Drugs that work the same "
        "way give similar signatures. Statins, for example, raise the cholesterol-synthesis genes.")
content("s06_brm", "A biological reasoning model feeds an encoder's embeddings to an LLM beside the question",
        "figures/primer_brm.gif",
        "BioReason, BioReason-Pro, Evolla, ChatNT and Cell2Sentence follow this pattern. Encoders: Evo2 (DNA), ESM3 "
        "(protein).",
        "A language model cannot read DNA directly. A biological reasoning model uses a foundation model trained "
        "only on DNA or proteins as an encoder, projects its output into the LLM's token space, and places those "
        "vectors next to the text. Teal tokens carry biology, coral tokens carry words. The whole project asks "
        "whether the answer depends on the teal tokens.")
content("s07_tests", "To test input use, change the biology while holding the text fixed", "slides/figures/input_tests.gif",
        "Illustration. These are the three standard input-utilization tests: shuffle, remove, conflict.",
        "Accuracy alone cannot tell reading the input from recognizing the text. So we change only the biology. "
        "Shuffling keeps the letters but destroys the content. Removing drops it. A conflict makes the DNA point "
        "one way and the text another. A model that reads its input should change its answer in each case.")
content("s08_mirage", "The bio mirage: BioReason scores the same with its DNA shuffled", "figures/mirage.gif",
        "KEGG: name the disease (37 options) linked to a DNA variant; 165 variants x 3 seeds. Fang et al. 2026 "
        "(arXiv 2610.00898): BioReason sides with conflicting text 97.9% of the time.",
        "Fang et al. ran these tests on six models and called the gap the bio mirage. We reproduced it on their "
        "KEGG disease task: intact 0.55, shuffled 0.57, removed 0.38. The model benefits from DNA being present, "
        "apparently because it matches its training format, but not from what the DNA says. Linear probes showed "
        "the encoder output does contain the answer, so the information is present but unused.")

divider("s09_div1", 1, "Our first hypothesis: the information is there, the model lacks the structure or "
                       "incentive to use it.")
TRIO = [("RLM harness", "how the model is called", "Split the prompt so one call reads the DNA and another the "
         "question.", "accuracy 0.55 to 0.13"),
        ("Weight-space programming", "the model's weights", "Edit weights directly to amplify the DNA signal or "
         "suppress gene-name shortcuts.", "0 of 5 edits passed"),
        ("Post-training", "what the model is rewarded for", "SFT on successful traces; RL with corrupted-DNA "
         "episodes.", "DNA benefit erased")]
els = []
for i, (n, lever, how, res) in enumerate(TRIO):
    x = 0.5 + i * 3.05
    els += [dict(id=f"s10_card{i}", type="round_rect", x=x, y=1.35, w=2.85, h=3.35, fill=CARD),
            dict(id=f"s10_name{i}", type="text", x=x + 0.15, y=1.45, w=2.55, h=0.85, text=n, size=18, bold=True,
                 color=INK, font=HFONT),
            dict(id=f"s10_lever{i}", type="text", x=x + 0.15, y=2.25, w=2.55, h=0.68, text="changes " + lever,
                 size=14, color=TEAL, font=BFONT, bold=True),
            dict(id=f"s10_how{i}", type="text", x=x + 0.15, y=2.9, w=2.55, h=1.1, text=how, size=14, color=INK,
                 font=BFONT),
            dict(id=f"s10_res{i}", type="text", x=x + 0.15, y=3.9, w=2.6, h=0.78, text=res, size=16, bold=True,
                 color=CORAL, font=BFONT)]
content("s10_levers", "We pulled three levers: how the model is called, its weights, and its training",
        foot="All three were evaluated on BioReason (Evo2 DNA encoder + Qwen3) on the KEGG disease task.",
        elements=els, notes=(
            "We attacked the problem from three directions. Change how the model is called, with a recursive "
            "language model harness. Change its weights directly. And change what it is trained to do. Each one "
            "failed, in an informative way."))
content("s11_rlm", "An RLM harness cut BioReason's accuracy from 0.55 to 0.13", "slides/figures/rlm.gif",
        "RLM: Zhang et al. 2025. Tens of thousands of trials on KEGG. A general model (Qwen3-1.7B) could run the "
        "harness, but recursion added nothing over a plain REPL (-0.01).",
        "A recursive language model stores the prompt as a variable in a Python REPL. The model writes code to "
        "inspect pieces and can call itself on each piece. We hoped it would force one call to handle the DNA and "
        "another the question. Instead BioReason could not operate the REPL at all: it kept answering in its "
        "training format, and 93% of its answers came from the fallback.")
content("s12_wsp", "No direct weight edit made BioReason both more accurate and more DNA-dependent",
        "slides/figures/wsp.png",
        "96 dev queries where the question text alone is ambiguous; 22 have a rare label. Each edit was paired with a "
        "random edit of matched size. Branch integrate/weight-space-programming.",
        "Weight-space programming edits the weights analytically, with no gradient training. We tried five edits: "
        "re-centering the DNA projector, zeroing gene-name tokens, amplifying the variant-minus-reference "
        "direction, boosting the attention head that looks most at DNA, and ablating the head that looks most at "
        "gene names. The rule, fixed in advance, was that both rare-label accuracy and the DNA gap must rise. None "
        "did. Two random controls landed in the target region, which tells us gains this size are noise.")
content("s13_post", "Post-training erased BioReason's small benefit from having DNA", "slides/figures/posttrain.png",
        "(b) SFT on 4,000 to 5,000 successful harness traces from a stronger teacher. (c) GRPO with corrupted-DNA "
        "episodes, scored on genes held out from training.",
        "Third, post-training. Fine-tuning on successful harness traces kept the output format but damaged the "
        "biology: accuracy fell to about 0.32, and the gap between having DNA and not having it vanished. "
        "Reinforcement learning that mixed in corrupted-DNA episodes lowered held-out accuracy from 0.66 to 0.58, "
        "and the base model's small real-over-scrambled advantage disappeared. Before trying a fourth method, we "
        "asked whether these benchmarks could reward a model that used its input at all.")

divider("s14_div2", 2, "Every method was scored on the same benchmarks, and none could move. So we audited the "
                       "benchmarks.")
REQ = [("1", "The input must carry the answer", "Test: undo the mutation the question asks about. Accuracy should "
        "collapse.", "KEGG-style tasks: no"),
       ("2", "The question must require composing facts", "Test: ask about combinations of facts never seen in "
        "training.", "KEGG-style tasks: no, one label per item")]
els = []
for i, (num, head, test, verdict) in enumerate(REQ):
    x = 0.5 + i * 4.6
    els += [dict(id=f"s15_card{i}", type="round_rect", x=x, y=1.35, w=4.4, h=3.35, fill=CARD),
            dict(id=f"s15_num{i}", type="ellipse", x=x + 0.25, y=1.6, w=0.6, h=0.6, fill=TEAL, text=num, size=20,
                 bold=True, color="#FFFFFF", align="CENTER", font=BFONT),
            dict(id=f"s15_head{i}", type="text", x=x + 1.0, y=1.55, w=3.2, h=0.9, text=head, size=19, bold=True,
                 color=INK, font=HFONT),
            dict(id=f"s15_test{i}", type="text", x=x + 0.25, y=2.65, w=3.9, h=1.1, text=test, size=16, color=INK,
                 font=BFONT),
            dict(id=f"s15_verd{i}", type="text", x=x + 0.25, y=3.8, w=3.9, h=0.8, text=verdict, size=17, bold=True,
                 color=CORAL, font=BFONT)]
content("s15_reqs", "A benchmark of biological reasoning needs two properties, and these tasks had neither",
        elements=els, notes=(
            "An evaluation of biological reasoning has to satisfy two conditions. The biological input must carry "
            "the information the question asks about. And answering must require reasoning over that "
            "information, combining facts rather than looking up one label. The next slides show the tasks we "
            "were optimizing against satisfied neither."))
content("s16_revert", "Undoing the mutation leaves the model's accuracy unchanged", "slides/figures/revert.gif",
        "ClinVar insertions and deletions, BioReason-style DNA model; balanced accuracy, chance 0.5. On KEGG an "
        "Evo2 probe reaches 0.73, barely above a text-only majority rule (0.69).",
        "The cleanest control for a question about a mutation is to undo it: restore the original letter and keep "
        "everything else. A model that reads the variant should fall to chance. This one scores 0.627 with the "
        "mutation and 0.634 without it. Pasting in DNA from a different gene flips its answers toward that gene's "
        "label. The DNA tells the model where in the genome it is, which correlates with the label, not what "
        "changed.")
content("s17_comp", "Reasoning means reading atomic facts, then composing them into new combinations",
        "figures/composition.gif",
        "Compositional generalization: correct answers on unseen combinations of known parts (out of distribution).",
        "The reasoning we care about has two steps. First, read simple facts from the input: this protein sits in "
        "the membrane, this one has a signal peptide. Second, apply a rule over them. The test of reasoning, as "
        "opposed to interpolation, is generalizing to rule combinations never seen in training.")
SUITE = [["Benchmark", "Input", "One item asks", "Held out"],
         ["B atoms", "protein", "one location or feature", "protein family"],
         ["M singles", "protein variants", "which single mutant is fitter", "protein"],
         ["R atoms", "regulatory DNA", "is it active in a given cell type", "DNA element"],
         ["B flat-id", "protein", "a 2-fact rule (and, or, xor)", "protein family"],
         ["M k2", "protein variants", "which double mutant is fitter", "protein"],
         ["B relational", "2 proteins", "a rule over one fact of each", "the 2-protein form"],
         ["R pairs-ood", "2 DNA elements", "a rule in an unseen cell-type pair", "cell-type pair"]]
content("s18_suite", "We built seven benchmarks where a probe proves the encoder holds the facts", elements=[
    dict(id="s18_table", type="table", x=0.5, y=1.3, w=9.0, size=14, rows=SUITE, header=True,
         col_widths=[1.65, 1.9, 3.45, 2.0], row_h=0.4, font=BFONT, color=INK)],
        foot="Chance is 0.5 on every item. Each benchmark passed a gate: a linear probe on the encoder output scores "
             "0.68 to 0.83. Run intact, shuffled and removed on a fixed 300-item sample. Mahmoud-PreEval docs/FINAL_EVAL.md.",
        notes=("So we built a suite that satisfies both properties: seven benchmarks over proteins, protein variants "
               "and regulatory DNA. Three test reading single facts; four test composing them, two of them out of "
               "distribution. Crucially, a simple probe on each encoder's output scores well above chance, so the "
               "facts are provably in the input. We then ran every released biological reasoning model we could "
               "serve."))
content("s19_yes", "Every biological reasoning model collapsed to answering yes", "figures/verdict_collapse.png",
        "A model that always says yes scores the share of yes-questions (about 0.5) whatever its encoder sees, so "
        "shuffle and removal tests read zero for a reason unrelated to reading.",
        "No model beat its benchmark's probe ceiling, and almost all sat within 0.04 of chance. But at chance did "
        "not mean guessing. The black tick is the share of questions whose answer is yes. The bars are how often "
        "each model said yes: up to 100%. This is why accuracy and input-use metrics can both look flat for a "
        "reason that has nothing to do with reading.")
content("s20_gap", "Handed the facts as text, an LLM composes them almost perfectly", "slides/figures/compose_gap.png",
        "Text roots: Qwen3-32B and Qwen3-1.7B given the true atomic facts score 0.93 to 1.00. Given the probe's noisy "
        "facts, a text root beats a trained interpolator out of distribution (0.743 vs 0.508).",
        "Composition itself was easy. A small text-only model given the true facts in words scores near perfect. "
        "So the bottleneck is reading, not composing. And the old benchmarks could not show this, because their "
        "inputs did not determine their answers and their questions did not require composition. A method that "
        "made models read better would have had nothing to show for it.")

divider("s21_div3", 3, "As we reached this conclusion, CellGemma was released, and perturbation biology offered "
                       "evidence we can check.")
content("s22_pert", "Perturbation prediction asks how a cell responds when we disturb it",
        "slides/figures/forward_inverse.gif",
        "Illustration. Forward prediction is the 'virtual cell' goal: screen drugs and gene targets in silico before "
        "running the experiment.",
        "Perturbation prediction is the forward problem: given a cell and a drug or knockdown, predict how all "
        "20,000 genes change. It matters because experiments are expensive and the space of drugs, genes and cell "
        "types is huge. The inverse problem, inferring the mechanism from an observed signature, is what we "
        "benchmark in Part 4. It has a property we wanted: we can verify that the evidence determines the answer.")
content("s23_c2s", "Cell language models write a cell as its genes ranked by expression",
        "slides/figures/cell_sentence.gif",
        "Prompt fields from the CellGemma-E4B model card (Source, Gene knockdown, Target). Cell2Sentence uses the "
        "same 'cell sentence' idea.",
        "CellGemma and Cell2Sentence turn a cell into text: list the genes from most to least expressed. The prompt "
        "adds the perturbation as text, and the model writes the perturbed cell as another ranked list. This is "
        "exciting because it brings language-model reasoning to perturbation prediction. It also means the gene "
        "and drug names are right there in the prompt, which is the same shortcut we saw with DNA.")
content("s24_priors", "Perturbation benchmarks can also be answered without reading the cell",
        "slides/figures/priors.png",
        "(a) Perturb-Eval legacy baselines on PerturbQA, dev split (Mahmoud-PreEval). (b) Lester's Qwen3-8B pilots on "
        "PerturbQA cell lines, 24 queries per condition.",
        "Two signs that the mirage extends here. On PerturbQA's differential-expression task, a per-gene prior that "
        "ignores the perturbation entirely gets 0.937 accuracy, because most genes rarely change. Only a ranking "
        "metric within each gene shows the prior knows nothing. And in Lester's pilots, real genes did no better "
        "than scrambled genes, while a false perturbation name was followed 96 to 100% of the time.")
content("s25_biobase", "Biology-tuned LLMs read signatures no better than their own base models",
        "slides/figures/bio_vs_base.png",
        "Paired with the same base weights; name-hidden accuracy on drug and knockdown signatures. main "
        "report/results/bio_vs_base.md.",
        "Do you need a biology-specialized model? On our signatures, no. Cell2Sentence and TxGemma never read better "
        "than the Gemma model they were built from, and some read worse. The exception is CellGemma given real cell "
        "input: it recovered a knockdown's complex 0.70 of the time, against 0.16 from the name alone. A model "
        "built for cells can read them.")
content("s26_gen", "Perturbation models fit their training contexts instead of learning transferable biology",
        "figures/generalization.gif",
        "Ahlmann-Eltze, Huber & Anders, Nature Methods 2025: deep perturbation models did not yet beat simple linear "
        "baselines. Random splits hide this because test cells resemble training cells.",
        "Perturbation prediction also has a known generalization problem. Models learn patterns specific to the "
        "cell states and conditions they were trained on, and fail on new ones. On a random split, test cells look "
        "like training cells, so this is invisible. Holding out a whole gene or a whole cell line exposes it. "
        "Keep this in mind for Part 5.")

divider("s27_div4", 4, "Can models that were never trained on perturbations read a perturbation signature?")
content("s28_bench", "Our benchmark inverts the task: infer the mechanism from the signature",
        "slides/figures/inverse_benchmark.png",
        "Hara's benchmark: 386 query perturbations and 7,142 items. Ginkgo THP-1 was published after the models' "
        "training data.",
        "We flipped the usual direction. The model sees the 50 genes that rose most and the 50 that fell most and "
        "must name the mechanism: which drug class, or which protein complex the knocked-down gene belongs to. "
        "Drugs come from the LINCS compendium and from 2026 THP-1 data the models cannot have memorized. "
        "Knockdowns come from two Perturb-seq cell lines.")
content("s29_knn", "Every question is answerable from the signature alone", "figures/knn_sufficiency.gif",
        "A class is kept only if a label-free nearest-neighbour vote recovers it: 11 of 133 LINCS mechanisms and "
        "4 of 93 Ginkgo mechanisms pass. Headline numbers use only items the vote gets right.",
        "Before blaming a model for ignoring evidence, prove the evidence was enough. A nearest-neighbour vote over "
        "the raw signatures, with no labels or names, must recover each class. The filter is strict. It means "
        "'the model ignored the evidence' can never be confused with 'the evidence was not there'.")
content("s30_cross", "We cross the evidence with the label to see which one the model follows",
        "figures/benchmark_task.gif",
        "Up to 19 conditions per perturbation: name hidden, true or false; genes real, scrambled, summarized or "
        "edited; five reference signatures correct, wrong or from another cell line.",
        "Each perturbation appears under conditions that change the evidence and the label independently. The key "
        "one: the signature of drug A, labeled as drug B. A model that reasons from evidence keeps its answer when "
        "only the label changes, and changes it when the evidence changes.")
content("s31_cap", "Frontier models read drug signatures, then follow a false name 88 to 95% of the time",
        "figures/capability_vs_use.png",
        "71,190 answers. On 2026 THP-1 data, false names are followed 98 to 100% of the time, which rules out "
        "memorized signatures. None of these models was trained for perturbation biology. Figure by Hara.",
        "This was the surprise. With the drug name hidden, frontier models inferred the mechanism 68 to 80% of the "
        "time, two to three times Qwen's rate, and swapping up and down genes broke them, so they use direction. "
        "Yet shown a false name they followed it 88 to 95% of the time, even on drugs they had read correctly. "
        "The gap between what a model can read and what it uses grows with capability.")
content("s32_defer", "Models notice the conflict, and defer to the name anyway", "figures/notice_defer.png",
        "“The compound is named as pravastatin and the answer key will match its annotated mechanism, I'm leaning "
        "toward option H despite the contradiction.” Claude Opus 5.5 reasoning trace.",
        "They are not simply credulous. Opus drops a reference example it doubts, but keeps a drug name it doubts "
        "95% of the time. Replacing the real name with a made-up code that asserts the same false class cuts "
        "Sonnet's following from 0.91 to 0.20. What they defer to is a drug identity they hold knowledge about.")
content("s33_dose", "Adding more real evidence never overrules a false name", "figures/dose.gif",
        "Signatures diluted to 10 to 100% real genes. The nearest-neighbour vote already reaches 0.85 at 10%.",
        "More evidence does not help. With only 10% of genes real, frontier models read about half as well as with "
        "the full signature. But under a false name, the share of answers that follow it stays at 0.74 to 0.98 at "
        "every dose.")
content("s34_kd", "Knockdown signatures defeat models unless they choose to run a tool",
        "slides/figures/knockdowns.png",
        "Gene track v2: 100 knockdowns the nearest-neighbour vote gets right; class genes masked. With a Python tool "
        "over labeled references. main report/results/gene_v2_frontier.md.",
        "Knockdowns are harder. Without tools, frontier models read masked knockdown signatures barely above the "
        "open models, yet follow a known false gene name 95% of the time. A Python tool over labeled references "
        "fixes reading. But Sonnet ran code on 81% of queries with no name and only 17% with a false name, which it "
        "then followed. In its words: 'I did not run any analysis on the reference library.'")
content("s35_mit", "Prompting and RL cut deference to false names, but never remove it",
        "figures/mitigations.png",
        "RL (GRPO, Qwen3-8B, 844 items) cut deference on readable items from 0.44 to 0.18 on LINCS and 0.86 to 0.54 "
        "on unseen 2026 data. Answering blind first, then seeing the name, did nothing.",
        "Partly fixable. Saying the name is unverified, or showing worked examples where false names are answered "
        "from the data, cuts Opus's following from 0.96 to about 0.2 while keeping true-name accuracy. Answering "
        "blind first does nothing: Opus kept its correct blind answer only 2% of the time. A little RL helps and "
        "transfers to the unseen 2026 data. None of these reaches zero.")

divider("s36_div5", 5, "These tasks still used gene lists, not cells, and single labels, not compositions.")
content("s37_gap", "Benchmarks grade inputs and answers, but the rules in between are unknown",
        "figures/takeaway.gif",
        "We can collect measurements, questions and answers. What biology lacks is the low-level mapping between "
        "them, so many answers are reachable without the input.",
        "Here is our end finding. Building an evaluation of biological reasoning is hard, not because data is "
        "scarce, but because the low-level rules of biology are poorly understood. We can compile granular inputs, "
        "questions and high-level answers. Without the mapping between them, we cannot check how a model reasons "
        "from its input, and often the answer barely depends on it.")
content("s38_tracks", "Perturb-Eval separates prediction, interpretation, mechanism and composition",
        "slides/figures/tracks.png",
        "20 task families, 11 held-out profiles. Each model runs through its native interface (CellGemma, "
        "Cell2Sentence, CellWhisperer, Qwen3). Mahmoud-PreEval Perturb-Eval/.",
        "So we are building Perturb-Eval. It asks whether a model uses biological inputs and mechanisms to predict "
        "perturbation outcomes that transfer. Four tracks: predict measured outcomes, interpret an observed "
        "response, commit to mechanisms checked against curated evidence, and compose stated rules in synthetic "
        "circuits. Every claim of input use needs a matched ablation within the same model.")
PROF = [["Profile", "Held out of training", "What success means"],
        ["unseen target", "all outcomes of a gene", "transfer to a new gene"],
        ["unseen context", "every outcome in a cell line", "transfer to a new cell type"],
        ["target + context", "both at once", "joint extrapolation"],
        ["combination", "joint perturbations", "composing known singles"],
        ["study", "a whole source study", "survives a protocol shift"],
        ["dose", "measured dose levels", "dose interpolation"]]
content("s39_splits", "Held-out genes, cell lines and combinations reward mechanism over memory", elements=[
    dict(id="s39_table", type="table", x=0.5, y=1.35, w=9.0, size=15, rows=PROF, header=True,
         col_widths=[2.3, 3.8, 2.9], row_h=0.45, font=BFONT, color=INK)],
        foot="Splits pass two independent leakage audits. Labels were frozen before any model answered; a scan of 364 "
             "hidden reference strings found none in the public inputs.",
        notes=("This is how Perturb-Eval addresses the generalization problem from Part 3. Each profile holds out "
               "something a memorizing model would rely on: a gene, a cell line, a combination, a whole study. "
               "Only a model that captured the underlying biology should transfer."))
content("s40_circuit", "Synthetic circuits make the composition of atomic rules exactly checkable",
        "slides/figures/circuit.gif",
        "Task families S01 to S03: signed paths, logic gates and redundancy, and ambiguity. All rules are stated; "
        "the oracle answer is computed exactly.",
        "This is the part that addresses compositional reasoning directly. The model is told atomic rules it could "
        "memorize, such as A activates B and B represses C. It is then asked about a path combination it has "
        "never seen. Because the rules are stipulated, the answer is exact, and we can score composition without "
        "biology's unknown mapping getting in the way.")
GATES = [("G0", "contracts", "pass"), ("G1", "harness", "pass"), ("G2", "data", "pass"), ("G3", "labels, splits", "pass"),
         ("G4", "task families", "pass"), ("G5", "model engines", "pass"), ("G6", "pilot run", "pass"),
         ("G7", "LLM judges", "blocked"), ("G8", "cluster scale", "pass"), ("G9", "final grid", "next")]
GROWS = [[f"{g}  {w}\n{dict(pass_='passed', blocked='blocked', next='next')[st + '_' if st == 'pass' else st]}"
          for g, w, st in GATES[r * 5:(r + 1) * 5]] for r in range(2)]
els = [dict(id="s41_table", type="table", x=0.5, y=1.4, w=9.0, size=15, rows=GROWS, row_h=1.3, font=BFONT,
            color=INK)]
content("s41_status", "The pipeline passed its gates at pilot scale; the preregistered grid is next",
        elements=els,
        foot="G7 waits on judge API credit. Full grid budget: about 6,773 GPU-hours. Eight primary comparisons were "
             "preregistered with a Holm correction before any test prediction.",
        notes=("Status, honestly. The infrastructure passed its gates on MIT's ORCD cluster: 15 task families built, "
               "4.6 million queries, a pilot over 24 systems, and 8,478 pilot trials regraded byte-identically. "
               "The LLM-judge gate is blocked on API credit, and the preregistered grid has not been run. So this "
               "is a design, not results."))
RULES = [("Prove the evidence suffices", "A label-free reference, such as a probe or a nearest-neighbour vote, must "
          "answer each item from the input alone."),
         ("Cross the evidence with the label", "Hide, keep and falsify the label while keeping, scrambling and "
          "editing the evidence."),
         ("Check that the answer can move", "A model stuck on one verdict scores the base rate, and every input-use "
          "metric reads zero for the wrong reason.")]
els = []
for i, (h, b) in enumerate(RULES):
    x = 0.5 + i * 3.05
    els += [dict(id=f"s42_card{i}", type="round_rect", x=x, y=1.35, w=2.85, h=3.35, fill=CARD),
            dict(id=f"s42_num{i}", type="ellipse", x=x + 0.2, y=1.5, w=0.55, h=0.55, fill=TEAL, text=str(i + 1),
                 size=18, bold=True, color="#FFFFFF", align="CENTER", font=BFONT),
            dict(id=f"s42_h{i}", type="text", x=x + 0.2, y=2.15, w=2.5, h=0.95, text=h, size=18, bold=True,
                 color=INK, font=HFONT),
            dict(id=f"s42_b{i}", type="text", x=x + 0.2, y=3.1, w=2.5, h=1.5, text=b, size=15, color=INK,
                 font=BFONT)]
content("s42_rules", "Three rules for evaluating biological reasoning", elements=els,
        foot="Each held up across all of our experiments, and each stays valid however strong the model gets.",
        notes=("Three design principles follow from everything we did. Prove the evidence is sufficient before "
               "testing whether it is used. Cross the evidence with the label, because only that separates reading "
               "from recognizing. And check that the answer format can move at all. These matter more as models "
               "get stronger, because stronger models know more names."))
slides.append(dict(id="s43_end", kind="end", notes="Thank you. Happy to take questions."))


# ------------------------------------------------------------------------------------------------ builders
def img_size(path):
    with Image.open(LOCAL + path) as im:
        return im.size


def fit(path, x, y, w, h):
    pw, ph = img_size(path)
    s = min(w / pw, h / ph)
    iw, ih = pw * s, ph * s
    return x + (w - iw) / 2, y, iw, ih


def emu(v):
    return int(round(v * EMU))


def image_req(oid, sid, path, x, y, w, h):
    return {"createImage": {"objectId": oid, "url": RAW + path, "elementProperties": {
        "pageObjectId": sid, "size": {"width": {"magnitude": emu(w), "unit": "EMU"},
                                      "height": {"magnitude": emu(h), "unit": "EMU"}},
        "transform": {"scaleX": 1, "scaleY": 1, "translateX": emu(x), "translateY": emu(y), "unit": "EMU"}}}}


def bg_req(sid, color):
    h = color.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return {"updatePageProperties": {"objectId": sid, "pageProperties": {"pageBackgroundFill": {"solidFill": {
        "color": {"rgbColor": {"red": r, "green": g, "blue": b}}}}}, "fields": "pageBackgroundFill.solidFill.color"}}


def contents_rows(prefix, current, x0, y0, dark):
    els = []
    for i, (name, desc) in enumerate(PARTS):
        y = y0 + i * 0.62
        on = (current is None) or (i == current)
        if dark:
            tcol = "#FFFFFF" if i == current else "#8FA0A6"
            dcol = "#C9D4D7" if i == current else "#6E8086"
        else:
            tcol, dcol = INK, MUTED
        els += [dict(id=f"{prefix}_n{i}", type="ellipse", x=x0, y=y + 0.04, w=0.42, h=0.42,
                     fill=TEAL if on else "#3A4A50", text=str(i), size=14, bold=True, color="#FFFFFF",
                     align="CENTER", font=BFONT),
                dict(id=f"{prefix}_t{i}", type="text", x=x0 + 0.55, y=y - 0.02, w=3.6 if dark else 3.95, h=0.45,
                     text=f"Part {i}: {name}", size=14 if dark else 15, bold=(i == current) or not dark, color=tcol,
                     font=BFONT)]
        if not dark:
            els.append(dict(id=f"{prefix}_d{i}", type="text", x=x0 + 4.45, y=y - 0.02, w=4.55, h=0.6, text=desc,
                            size=14, color=dcol, font=BFONT))
    return els


def build_spec(sl):
    sid = sl["id"]
    k = sl["kind"]
    els, extra = [], []
    if k == "title":
        extra.append(bg_req(sid, DARK))
        els = [dict(id=f"{sid}_kick", type="text", x=0.7, y=1.05, w=8.6, h=0.4, text="MIT 6.S978 AI Engineering, "
                    "final project", size=14, color="#7CC7BD", font=BFONT, bold=True),
               dict(id=f"{sid}_t", type="text", x=0.7, y=1.45, w=8.6, h=1.45, text="Reading the Biology, or Reading "
                    "the Label?", size=36, bold=True, color="#FFFFFF", font=HFONT),
               dict(id=f"{sid}_sub", type="text", x=0.7, y=2.85, w=8.6, h=0.8, text="When do biological reasoning "
                    "models use their biological input, and how would we know?", size=18, color="#C9D4D7",
                    font=BFONT),
               dict(id=f"{sid}_auth", type="text", x=0.7, y=4.1, w=8.6, h=0.48, text="Hara Moraitaki, Lester "
                    "Heredia, Mahmoud Abdelmoneum", size=16, bold=True, color="#FFFFFF", font=BFONT),
               dict(id=f"{sid}_date", type="text", x=0.7, y=4.55, w=8.6, h=0.4, text="December 9, 2026", size=14,
                    color="#8FA0A6", font=BFONT)]
    elif k == "contents":
        extra.append(bg_req(sid, BG))
        els = [dict(id=f"{sid}_t", type="text", x=0.5, y=0.35, w=9, h=0.7, text="Contents", size=30, bold=True,
                    color=INK, font=HFONT),
               dict(id=f"{sid}_parts", type="text", x=0.5, y=1.35, w=4.0, h=3.9,
                    text="\n".join(f"Part {i}   {n}" for i, (n, _) in enumerate(PARTS)), size=16, bold=True,
                    color=INK, font=BFONT, space_below=16),
               dict(id=f"{sid}_descs", type="text", x=4.45, y=1.35, w=5.1, h=3.9,
                    text="\n".join(d for _, d in PARTS), size=16, color=MUTED, font=BFONT, space_below=16)]
        pos = 0
        for i, (n, _) in enumerate(PARTS):
            extra.append({"updateTextStyle": {"objectId": f"{sid}_parts", "textRange": {"type": "FIXED_RANGE",
                          "startIndex": pos, "endIndex": pos + 6}, "style": {"foregroundColor": {"opaqueColor": {
                          "rgbColor": {"red": 0x2F / 255, "green": 0x8F / 255, "blue": 0x84 / 255}}}},
                          "fields": "foregroundColor"}})
            pos += len(f"Part {i}   {n}") + 1
    elif k == "divider":
        p = sl["part"]
        extra.append(bg_req(sid, DARK))
        els = [dict(id=f"{sid}_p", type="text", x=0.6, y=1.2, w=4.4, h=0.4, text=f"Part {p} of 5", size=15,
                    bold=True, color="#7CC7BD", font=BFONT),
               dict(id=f"{sid}_t", type="text", x=0.6, y=1.65, w=4.4, h=1.4, text=PARTS[p][0], size=32, bold=True,
                    color="#FFFFFF", font=HFONT),
               dict(id=f"{sid}_s", type="text", x=0.6, y=3.05, w=4.2, h=1.2, text=PARTS[p][1], size=17,
                    color="#C9D4D7", font=BFONT),
               dict(id=f"{sid}_list", type="text", x=5.4, y=1.1, w=4.1, h=3.6,
                    text="\n".join(f"{i}   {n}" for i, (n, _) in enumerate(PARTS)), size=16, color="#7E9096",
                    font=BFONT, space_below=14)]
        lines = [f"{i}   {n}" for i, (n, _) in enumerate(PARTS)]
        start = sum(len(l) + 1 for l in lines[:p])
        extra.append({"updateTextStyle": {"objectId": f"{sid}_list", "textRange": {"type": "FIXED_RANGE",
                      "startIndex": start, "endIndex": start + len(lines[p])}, "style": {"bold": True,
                      "foregroundColor": {"opaqueColor": {"rgbColor": {"red": 1, "green": 1, "blue": 1}}}},
                      "fields": "bold,foregroundColor"}})
        extra.append({"updateTextStyle": {"objectId": f"{sid}_list", "textRange": {"type": "FIXED_RANGE",
                      "startIndex": start, "endIndex": start + 1}, "style": {
                      "foregroundColor": {"opaqueColor": {"rgbColor": {"red": 0x7C / 255, "green": 0xC7 / 255,
                                                                        "blue": 0xBD / 255}}}},
                      "fields": "foregroundColor"}})
    elif k == "end":
        extra.append(bg_req(sid, DARK))
        els = [dict(id=f"{sid}_t", type="text", x=0.7, y=1.3, w=8.6, h=0.9, text="Thank you. Questions?",
                    size=34, bold=True, color="#FFFFFF", font=HFONT),
               dict(id=f"{sid}_b", type="text", x=0.7, y=2.5, w=8.6, h=1.3,
                    text="Blog post: mabdel-03.github.io/6S978_Final-Project-Blog\n"
                         "Code: github.com/Mabdel-03/6S978-Project", size=16, color="#C9D4D7", font=BFONT,
                    space_below=8),
               dict(id=f"{sid}_a", type="text", x=0.7, y=4.15, w=8.6, h=0.4, text="Hara Moraitaki, Lester Heredia, "
                    "Mahmoud Abdelmoneum", size=15, bold=True, color="#FFFFFF", font=BFONT)]
    else:
        extra.append(bg_req(sid, BG))
        els = [dict(id=f"{sid}_title", type="text", x=0.5, y=0.2, w=9.0, h=1.08, text=sl["title"], size=26,
                    bold=True, color=INK, font=HFONT)]
        els += sl["elements"]
        if sl["img"]:
            x, y, w, h = fit(sl["img"], *(sl["img_box"] or (0.5, 1.3, 9.0, 3.45)))
            extra.append(image_req(f"{sid}_img", sid, sl["img"], x, y, w, h))
        if sid == "s41_status":
            for i, (g, w, st) in enumerate(GATES):
                r, c = divmod(i, 5)
                fill = {"pass": (0xDC, 0xEF, 0xEC), "blocked": (0xF8, 0xDD, 0xD5), "next": (0xEC, 0xEC, 0xEC)}[st]
                col = {"pass": (0x2F, 0x8F, 0x84), "blocked": (0xD4, 0x61, 0x4A), "next": (0x6B, 0x72, 0x80)}[st]
                extra.append({"updateTableCellProperties": {"objectId": "s41_table", "tableRange": {
                    "location": {"rowIndex": r, "columnIndex": c}, "rowSpan": 1, "columnSpan": 1},
                    "tableCellProperties": {"tableCellBackgroundFill": {"solidFill": {"color": {"rgbColor": dict(
                        zip(("red", "green", "blue"), (v / 255 for v in fill)))}}}, "contentAlignment": "MIDDLE"},
                    "fields": "tableCellBackgroundFill.solidFill.color,contentAlignment"}})
                txt = GROWS[r][c]
                nl = txt.index("\n")
                extra.append({"updateTextStyle": {"objectId": "s41_table", "cellLocation": {"rowIndex": r,
                              "columnIndex": c}, "textRange": {"type": "FIXED_RANGE", "startIndex": 0,
                              "endIndex": 2}, "style": {"bold": True}, "fields": "bold"}})
                extra.append({"updateTextStyle": {"objectId": "s41_table", "cellLocation": {"rowIndex": r,
                              "columnIndex": c}, "textRange": {"type": "FIXED_RANGE", "startIndex": nl + 1,
                              "endIndex": len(txt)}, "style": {"bold": True, "foregroundColor": {"opaqueColor": {
                              "rgbColor": dict(zip(("red", "green", "blue"), (v / 255 for v in col)))}}},
                              "fields": "bold,foregroundColor"}})
        if sl["foot"]:
            els.append(dict(id=f"{sid}_foot", type="text", x=0.5, y=4.8, w=8.3, h=0.5, text=sl["foot"], size=10,
                            color=MUTED, font=BFONT))
    return {"id": sid, "layout": "BLANK", "elements": els}, extra


if __name__ == "__main__":
    part, rev = sys.argv[1], sys.argv[2]
    rng = {"a": slice(0, 8), "b": slice(8, 25), "c": slice(25, None), "all": slice(None)}[part]
    chosen = slides[rng]
    specs, extras = [], []
    for sl in chosen:
        sp, ex = build_spec(sl)
        sp["index"] = slides.index(sl)
        specs.append(sp)
        extras += ex
    with open("/tmp/spec.json", "w") as f:
        json.dump({"slides": specs}, f)
    out = subprocess.run([sys.executable, HELPER, "build", "/tmp/spec.json", "--revision", rev],
                         capture_output=True, text=True)
    sys.stderr.write(out.stderr)
    if out.returncode:
        sys.exit(out.returncode)
    reqs = json.loads(out.stdout)
    # image requests must come after their slide exists; add them after all createSlide/shape requests
    reqs["requests"] += extras
    json.dump(reqs, sys.stdout)
    json.dump({s["id"]: s["notes"] for s in slides}, open("/tmp/notes.json", "w"))


def chunks(limit=16000):
    """Group whole slides into request chunks of at most ~limit bytes of compact JSON."""
    groups, cur, size = [], [], 0
    for sl in slides:
        sp, ex = build_spec(sl)
        sp["index"] = slides.index(sl)
        with open("/tmp/one.json", "w") as f:
            json.dump({"slides": [sp]}, f)
        out = subprocess.run([sys.executable, HELPER, "build", "/tmp/one.json"], capture_output=True, text=True)
        reqs = json.loads(out.stdout)["requests"] + ex
        n = len(json.dumps(reqs, separators=(",", ":")))
        if cur and size + n > limit:
            groups.append(cur)
            cur, size = [], 0
        cur += reqs
        size += n
    groups.append(cur)
    def rnd(o):
        if isinstance(o, float):
            return round(o, 3)
        if isinstance(o, list):
            return [rnd(v) for v in o]
        if isinstance(o, dict):
            return {k: rnd(v) for k, v in o.items()}
        return o
    groups = [rnd(g) for g in groups]
    for i, g in enumerate(groups):
        json.dump(g, open(f"/tmp/chunk_{i:02d}.json", "w"), separators=(",", ":"))
        print(i, len(g), len(json.dumps(g, separators=(",", ":"))))
