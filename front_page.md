# Reading the Biology, or Reading the Label?

_When do biological reasoning models use their biological input, and how would we know? Front page. The full post is [index.html](index.html)._

**The question.** Biological reasoning models pair a language model with an encoder that turns DNA, proteins or cells into vectors placed beside a text question. Their benchmark scores are read as evidence that they reason over that biology. We asked whether they actually use their biological input, and how an evaluation could tell.

![Three bar charts. (a) BioReason scores 0.55 with real DNA, 0.57 with shuffled DNA and 0.38 with none. (b) Biological models average 0.53 at chance 0.5 while a text LLM handed the facts scores 0.99. (c) Claude Opus 5.5 is correct 0.80 with the drug name hidden, 0.06 with scrambled genes, and follows a false name 0.95 of the time.](figures/front_summary.png)

**Part 0. The problem.** Changing the DNA while keeping the question fixed does not move BioReason's answers (a), confirming [Fang et al. (2026)](https://arxiv.org/abs/2610.00898).

**Part 1. Three attempted methods.** We changed how the model is called (a recursive harness), edited its weights by hand, and post-trained it with SFT and RL. None made BioReason use its DNA.

**Part 2. Why the evaluations could not show a gain.** Undoing the mutation a question asks about leaves accuracy unchanged, so the input does not determine the answer. On seven benchmarks we built to require reading and composing facts, every biological model collapsed to answering yes, while a text model handed the same facts composed them almost perfectly (b).

**Parts 3 and 4. The same shortcut in perturbation biology.** A PerturbQA rule that ignores the perturbation scores 0.937 accuracy. On our benchmark, where a label-free vote proves every question answerable from the gene signature, frontier LLMs read signatures well and still follow a false drug name 88 to 95% of the time (c). They often notice the conflict and defer anyway. Stronger models read more and discard more, so the gap grows with capability.

**Part 5. Next steps.** An evaluation of biological reasoning should show that the input alone suffices, cross labels with evidence, and check that the answer can change. These rules stay valid however strong models become. We built Perturb-Eval on them, with held-out genes, cell lines and combinations, and synthetic circuits where composition is exactly checkable. Its pipeline passed its gates at pilot scale. With more compute, we would run its preregistered grid (about 6,800 GPU-hours) across cell-based and text models.
