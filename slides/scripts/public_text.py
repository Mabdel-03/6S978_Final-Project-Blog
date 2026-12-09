"""Public-facing text pass (Mahmoud, 2026-12-08 21:21 ET): no on-slide text about the talk's structure,
no internal paths, branch names or team-internal attributions. (slide, element, old substring, new substring)."""
import json, sys

EDITS = [
    ("v2_contents", "v2_contents_t",
     "The talk in six parts, each prompted by the result of the one before", "Outline"),
    ("v2_0_over", "v2_0_over_foot",
     "Illustration. The next four slides take each piece in turn: the input, the model, the task, and the test.",
     "Illustration."),
    ("v2_0_input", "v2_0_input_foot", "real KEGG item, shown in full two slides ahead.", "real KEGG item."),
    ("v2_0_model", "v2_0_model_foot",
     "BioReason (Evo2 DNA encoder + Qwen3 language model) is our main subject. BioReason-Pro, Evolla, ChatNT and "
     "Cell2Sentence share this design; ESM3 is the protein counterpart of Evo2.",
     "BioReason pairs the Evo2 DNA encoder with the Qwen3 language model. BioReason-Pro, Evolla, ChatNT and "
     "Cell2Sentence share this design, and ESM3 is the protein counterpart of Evo2."),
    ("v2_1_over", "v2_1_over_foot", "the KEGG task from Part 0. Success meant", "the KEGG task. Success means"),
    ("v2_1_wsp", "v2_1_wsp_foot",
     "96 dev queries where the question text alone is ambiguous; 22 have a rare label. Each edit was paired with a "
     "random edit of matched size. Branch integrate/weight-space-programming.",
     "96 dev queries where the question text alone is ambiguous, 22 of them with a rare label. Each edit was paired "
     "with a random edit of matched size."),
    ("v2_1_verdict", "v2_1_verdict_title",
     "All three methods failed on KEGG, so we asked whether KEGG could reward reading at all",
     "All three methods failed to make BioReason use its DNA input on KEGG"),
    ("v2_1_verdict", "v2_1v_q", "Before trying a fourth method: could any method", "Could any method"),
    ("v2_2_reqs", "v2_2_reqs_foot",
     "We check property 1 on the old tasks first, then property 2, then build a suite that has both.",
     "Undoing the mutation restores the original DNA letters and keeps everything else fixed, so only the variant "
     "itself is removed."),
    ("v2_2_signal", "v2_2_signal_title", "The old tasks fail property 1", "Existing tasks fail property 1"),
    ("v2_2_suite", "v2_2_suite_title",
     "So we built seven benchmarks where a probe proves the encoder holds the facts",
     "In seven new benchmarks, a linear probe shows the encoder already holds the facts"),
    ("v2_2_suite", "v2_2_suite_foot",
     "Run intact, shuffled and removed on a fixed 300-item sample. Mahmoud-PreEval docs/FINAL_EVAL.md.",
     "Models run with the input intact, shuffled and removed on a fixed 300-item sample."),
    ("v2_2_items", "v2_2_items_foot",
     "Held out: whole protein families. Mahmoud-PreEval docs/OOD_EVAL_SUITE.md.", "Held out: whole protein families."),
    ("v2_3_over", "v2_3_over_foot",
     "Illustration. The forward direction is this part. The inverse, inferring the mechanism from the response, is "
     "our benchmark in Part 4.",
     "Illustration. The forward task predicts the response from the perturbation. The inverse task infers the "
     "mechanism from the response."),
    ("v2_3_short", "v2_3_short_foot",
     "Perturb-Eval legacy baselines on PerturbQA, dev split (Mahmoud-PreEval Perturb-Eval/docs/GATES.md). "
     "Perturb-Eval scores with the within-gene AUROC.",
     "Simple baselines on the PerturbQA dev split. Perturb-Eval scores with the within-gene AUROC instead."),
    ("v2_4_task", "v2_4_task_foot", "Hara's benchmark: 386 query", "386 query"),
    ("v2_4_cap", "v2_4_cap_foot", "perturbation biology. Figure by Hara.", "perturbation biology."),
    ("v2_4_kdtask", "v2_4_kdtask_foot", "Gene track v2 on Replogle 2022 Perturb-seq:", "Replogle 2022 Perturb-seq:"),
    ("v2_4_kd", "v2_4_kd_foot", "Lester's earlier Qwen3-8B pilots", "Earlier Qwen3-8B pilots"),
    ("v2_4_bio", "v2_4_bio_foot", "knockdown signatures. Source: report/results/bio_vs_base.md on main.",
     "knockdown signatures."),
    ("v2_5_gap", "v2_5_gap_title",
     "The lesson: we can grade inputs and answers, but the rules in between are unknown",
     "We can grade inputs and answers, but the rules that connect them are unknown"),
    ("v2_5_tracks", "v2_5_tracks_foot", "(CellGemma, Cell2Sentence, CellWhisperer, Qwen3). Mahmoud-PreEval Perturb-Eval/.",
     "(CellGemma, Cell2Sentence, CellWhisperer, Qwen3)."),
    ("v2_5_circuit", "v2_5_circuit_foot", "Task families S01 to S03: signed paths", "Three task families: signed paths"),
]

if __name__ == "__main__":
    reqs = [{"replaceAllText": {"containsText": {"text": old, "matchCase": True}, "replaceText": new,
                                "pageObjectIds": [sid]}} for sid, _, old, new in EDITS]
    json.dump(reqs, open(sys.argv[1] if len(sys.argv) > 1 else "/tmp/public_text.json", "w"), indent=1)
    for sid, eid, old, new in EDITS:
        assert "—" not in new, eid
    print(len(reqs), "requests")

# Declarative pass (Mahmoud, 2026-12-08 21:51 ET): action-oriented part names and titles. Part names follow
# Mahmoud's own wording on the contents slide (Parts 0 to 2); sid None means the whole deck (strips, dividers, notes).
# Mahmoud edited these titles himself in the deck: v2_0_over, v2_1_over, v2_1_rlm, v2_1_wsp, v2_1_post.
PART_RENAMES = [
    ("The problem: models that ignore their biological input",
     "The problem: biological reasoning models ignore their biological input"),
    ("Three methods to make the models use their input", "Three attempted methods to make the models use their input"),
    ("Why the evaluations could not show a gain", "Understanding why the evaluations could not show a gain"),
    ("The same shortcut in perturbation prediction", "Finding the same shortcut in perturbation prediction"),
    ("Next: an evaluation that requires composing facts", "Next: building an evaluation that requires composing facts"),
]
DECLARATIVE = [
    ("v2_0_over", "v2_0_over_title", "Biological reasoning model answer a text question",
     "Biological reasoning models answer a text question"),
    ("v2_0_input", "v2_0_input_title", "The input: a window of DNA letters around a single-letter variant",
     "The input: the model reads a window of DNA letters around a single-letter variant"),
    ("v2_0_task", "v2_0_task_title", "The task (KEGG): name the disease that a DNA variant contributes to",
     "The task (KEGG): the model names the disease that a DNA variant contributes to"),
    ("v2_0_test", "v2_0_test_title",
     "The test: change the DNA, keep the question fixed, and see whether the answer moves",
     "The test: we change the DNA, keep the question fixed, and check whether the answer moves"),
    ("v2_d0", "v2_d0_s", "Do biological reasoning models use the biological data they are given?",
     "We test whether biological reasoning models use the biological data they are given."),
    ("v2_d1", "v2_d1_s", "Can changing how a model is called, its weights, or its training make it read the DNA?",
     "We change how the model is called, its weights, and its training to make it read the DNA."),
    ("v2_1_verdict", "v2_1v_q", "Could any method, even a perfect one, have shown a gain on this benchmark?",
     "Even a perfect method may show no gain on this benchmark."),
    ("v2_d2", "v2_d2_s", "Could any method, even a perfect one, have registered a gain on these benchmarks?",
     "We show why these benchmarks could not register a gain, even from a perfect method."),
    ("v2_d3", "v2_d3_s", "Do models that predict how a cell responds to a perturbation use the perturbation?",
     "We test whether models that predict a cell's response to a perturbation use the perturbation."),
    ("v2_3_over", "v2_3_over_title", "Perturbation prediction: how does a cell respond when we disturb it?",
     "Perturbation prediction asks how a cell responds when we disturb it"),
    ("v2_3_sig", "v2_3_sig_title", "A perturbation's signature: the genes it pushes furthest up or down",
     "A perturbation's signature is the set of genes it pushes furthest up or down"),
    ("v2_3_task", "v2_3_task_title",
     "A standard task (PerturbQA): does knocking down gene P change gene G, and which way?",
     "PerturbQA, a standard task, asks whether knocking down gene P changes gene G, and which way"),
    ("v2_d4", "v2_d4_s", "When the data and the label disagree, which one do frontier LLMs follow?",
     "We give frontier LLMs data and labels that disagree, and measure which one they follow."),
    ("v2_4_task", "v2_4_task_title", "Our benchmark inverts the task: given a signature, name the drug's mechanism",
     "Our benchmark inverts the task: the model reads a signature and names the drug's mechanism"),
    ("v2_4_kdtask", "v2_4_kdtask_title", "The knockdown version: which complex's loss best explains the signature?",
     "The knockdown version asks which complex's loss best explains the signature"),
    ("v2_d5", "v2_d5_s", "What would an evaluation of real biological reasoning need?",
     "We define what an evaluation of real biological reasoning needs, and build one."),
    ("v2_5_rules", "v2_5_rules_title", "Three rules that any evaluation of biological reasoning should follow",
     "Any evaluation of biological reasoning should follow three rules"),
]


def declarative_requests():
    reqs = [{"replaceAllText": {"containsText": {"text": o, "matchCase": True}, "replaceText": n}}
            for o, n in PART_RENAMES]
    reqs += [{"replaceAllText": {"containsText": {"text": o, "matchCase": True}, "replaceText": n,
                                 "pageObjectIds": [sid]}} for sid, _, o, n in DECLARATIVE]
    return reqs

# Titles Mahmoud rewrote himself in the deck (2026-12-08 evening); kept verbatim, except the slide-4 plural fixed above.
MAHMOUD_TITLES = [
    ("v2_0_over", "v2_0_over_title", "A biological reasoning model answers a text question about a biological input",
     "Biological reasoning model answer a text question about a biological input"),
    ("v2_1_over", "v2_1_over_title",
     "If the DNA signal reaches the model but goes unused, three methods might make it count",
     "We tried three methods to get the models to utilize signal from the DNA/protein inputs"),
    ("v2_1_rlm", "v2_1_rlm_title", "Method 1, a harness that forces one call to read the DNA, cut accuracy",
     "Method 1: an RLM harness that forces one call to read the DNA, cut accuracy"),
    ("v2_1_wsp", "v2_1_wsp_title", "Method 2, editing the weights by hand, never raised accuracy",
     "Method 2: Using weight-space programming, which never raised accuracy"),
    ("v2_1_post", "v2_1_post_title",
     "Method 3, fine-tuning and reinforcement learning, erased BioReason's small benefit from DNA",
     "Method 3: SFT + RL, which erased BioReason's small benefit from DNA"),
]
