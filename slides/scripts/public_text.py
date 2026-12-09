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
