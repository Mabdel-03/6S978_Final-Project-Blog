# Reading the Biology, or Reading the Label?

_Hara Moraitaki, Lester Heredia, Mahmoud Abdelmoneum. Front page. The full post is [index.html](index.html)._

**Starting question.** Can we engineer biological reasoning models, at either the harness or the model weights, to better use their biological input when answering questions?

**What a biological reasoning model is.** A biology encoder, trained only on DNA, protein or cell data, turns the input into vectors that a language model reads beside the question, as in BioReason (Evo2 DNA encoder, Qwen3 language model).

![Animation: DNA letters pass through a biology encoder into embedding tokens, which join the word tokens of a question inside a language model that writes an answer.](figures/primer_brm.gif)

**Part 0. The problem.** A model that uses its input should answer differently when the input is corrupted. On KEGG, BioReason names a DNA variant's disease at 0.55 accuracy with real DNA and 0.57 with shuffled letters, replicating [Fang et al. (2026)](https://arxiv.org/abs/2610.00898).

![Animation: the DNA is shuffled and removed. BioReason's KEGG accuracy is 0.55 with intact DNA, 0.57 with shuffled DNA and 0.38 with no DNA.](figures/mirage.gif)

**Part 1. Three engineering methods.** Models that ignore their input cannot aid biological prediction, so we intervened on BioReason's harness (code that calls the model), weights and training objective. Success required higher accuracy and a larger drop when DNA is shuffled. None succeeded.

![Animation: a biological reasoning model diagram with three interventions highlighted in turn. 1, a recursive harness around the whole call: accuracy fell from 0.55 to 0.13. 2, hand edits to the projector and language model weights: 0 of 5 edits passed the rule. 3, fine-tuning and RL with a reward loop: the benefit from DNA was erased.](figures/methods.gif)

**Part 2. Why the benchmark could not show a gain.** When all three failed, we asked whether KEGG could reward reading at all. That needs inputs that determine answers and questions that compose facts. Existing tasks have neither: restoring the original DNA letter leaves ClinVar accuracy unchanged, and each KEGG answer is one memorized label. We built seven protein and regulatory-DNA benchmarks where a probe confirms the encoder holds each fact and most questions combine facts in held-out ways. Biological reasoning models answered "yes" to almost everything; a text-only LLM given the facts scored 0.99 (a). Reading, not reasoning, is the bottleneck.

**Parts 3 and 4. The same shortcut in perturbation biology.** On PerturbQA, a perturbation-blind rule scores 0.937 accuracy. In our benchmark the data decide: a label-free vote recovers a knockdown's class from its masked signature (0.83) better than its name (0.60). Capable models defer more: frontier LLMs follow false gene names 95% of the time (open models 56 to 69%), false drug names 88 to 95% (b). Tools help only if used; given a false name, Sonnet seldom did.

![Two bar charts. (a) The best biological model per benchmark averages 0.53, at chance 0.5, on the six benchmarks with a text-only run, while a text-only LLM handed the facts scores 0.99. (b) Claude Opus 5.5 is correct 0.80 with the drug name hidden, 0.04 with scrambled genes, and follows a false name 0.95 of the time.](figures/front_findings.png)

_(a) Six benchmarks with text-only runs, one dot each. (b) Claude Opus 5.5, LINCS drugs._

**Part 5. Next steps.** To show a method works, an evaluation must prove the input alone suffices, cross true and false labels with real and altered evidence, and check that the answer can change. Perturb-Eval follows these rules; with more compute we would run its preregistered grid (about 6,800 GPU-hours) and retest our three methods.
