# Reading the Biology, or Reading the Label?

_Hara Moraitaki, Lester Heredia, Mahmoud Abdelmoneum. Front page. The full post is [index.html](index.html)._

**Starting question.** Can we engineer biological reasoning models, at either the harness or the model weights, to better use their biological input when answering questions?

**What a biological reasoning model is.** A biology encoder, a network trained only on DNA, protein or cell data, turns the input into vectors. A language model reads these vectors beside the words of a question and writes the answer. BioReason pairs the Evo2 DNA encoder with the Qwen3 language model.

![Animation: DNA letters pass through a biology encoder into embedding tokens, which join the word tokens of a question inside a language model that writes an answer.](figures/primer_brm.gif)

**Part 0. The problem.** If a model uses its input, corrupting the input should change its answers. On KEGG, where BioReason names the disease a DNA variant contributes to, it scores 0.55 with real DNA and 0.57 with the letters shuffled, as [Fang et al. (2026)](https://arxiv.org/abs/2610.00898) found.

![Animation: the DNA is shuffled and removed. BioReason's KEGG accuracy is 0.55 with intact DNA, 0.57 with shuffled DNA and 0.38 with no DNA.](figures/mirage.gif)

**Part 1. Three engineering methods.** We intervened on the harness (the code that calls the model), the weights, and the training objective. Success required higher accuracy and a larger drop when the DNA is shuffled. None succeeded.

![Animation: a biological reasoning model diagram with three interventions highlighted in turn. 1, a recursive harness around the whole call: accuracy fell from 0.55 to 0.13. 2, hand edits to the projector and language model weights: 0 of 5 edits passed the rule. 3, fine-tuning and RL with a reward loop: the benefit from DNA was erased.](figures/methods.gif)

**Part 2. Why the benchmark could not show a gain.** A benchmark rewards reading only if the input determines the answer and the question requires composing facts. KEGG has neither: restoring the original DNA letter leaves accuracy unchanged, and each answer is one memorized label. On seven benchmarks we built with both properties, biological reasoning models answered "yes" to almost everything, while a text-only LLM given the facts scored 0.99 (a). Reading, not reasoning, is the bottleneck.

**Parts 3 and 4. The same shortcut in perturbation biology.** On PerturbQA, a perturbation-blind rule scores 0.937 accuracy. In our benchmark the data decide: a label-free vote recovers a knockdown's class from its masked signature (0.83) better than its name (0.60). Capable models defer more: frontier LLMs follow false gene names 95% of the time (open models 56 to 69%), false drug names 88 to 95% (b). Tools help only if used; given a false name, Sonnet seldom did.

![Two bar charts. (a) The best biological model per benchmark averages 0.53, at chance 0.5, on six compositional benchmarks, while a text-only LLM handed the facts scores 0.99. (b) Claude Opus 5.5 is correct 0.80 with the drug name hidden, 0.04 with scrambled genes, and follows a false name 0.95 of the time.](figures/front_findings.png)

_(a) Six compositional benchmarks, one dot each. (b) Claude Opus 5.5, LINCS drugs._

**Part 5. Next steps.** To show a method works, an evaluation must prove the input alone suffices, cross true and false labels with real and altered evidence, and check that the answer can change. We built Perturb-Eval on these rules, with held-out splits and synthetic circuits where composition is exactly checkable. With more compute, we would run its preregistered grid (about 6,800 GPU-hours) and retest our three methods on it.
