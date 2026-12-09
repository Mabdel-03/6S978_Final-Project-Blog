# Reading the Biology, or Reading the Label?

_Hara Moraitaki, Lester Heredia, Mahmoud Abdelmoneum. Front page. The full post is [index.html](index.html)._

**Starting question.** Biological reasoning models pass biological data (DNA, protein or cells) through a biological encoder into a language model, to answer biological questions by reasoning about that data. We ask whether these systems use their biological inputs, and if not, how can we engineer systems that do so better?

![Animation: DNA letters pass through a biology encoder into embedding tokens, which join the word tokens of a question inside a language model that writes an answer.](figures/primer_brm.gif)

**Part 0. The problem.** Matching [Fang et al. (2026)](https://arxiv.org/abs/2610.00898), we find that biological reasoning models appear not to use their biological input on standard DNA and protein evaluations. On KEGG, BioReason names a DNA variant's disease at 0.55 accuracy with real DNA and 0.57 with shuffled letters. Without their data, the models fail where it matters most, on unseen variants, drugs or cells.

![Animation: the DNA is shuffled and removed. BioReason's KEGG accuracy is 0.55 with intact DNA, 0.57 with shuffled DNA and 0.38 with no DNA.](figures/mirage.gif)

**Part 1. Three methods to make the models use their input.** We tried a recursive language model (RLM) harness, weight-space programming and post-training (fine-tuning and RL). None raised accuracy while increasing reliance on DNA.

![Animation: a biological reasoning model diagram with three interventions highlighted in turn. 1, a recursive harness around the whole call: accuracy fell from 0.55 to 0.13. 2, hand edits to the projector and language model weights: 0 of 5 edits passed the rule. 3, fine-tuning and RL with a reward loop: the benefit from DNA was erased.](figures/methods.gif)

**Part 2. Why the benchmark could not show a gain.** Rewarding reading needs two properties that these tasks lack. First, the input must carry useful signal, yet restoring the original DNA letter leaves ClinVar accuracy unchanged and KEGG embeddings barely beat a text-only rule (0.73 versus 0.69). Second, answers must require composing facts, yet each KEGG answer is one memorized label, so multi-step reasoning cannot help. We built seven new benchmarks with both. Biological reasoning models mostly answered "yes", while a text-only LLM given the facts scored 0.99 (a). Reading, not reasoning, is the bottleneck.

**Parts 3 and 4. The same shortcut in perturbation biology.** On PerturbQA, a rule that ignores the perturbation scores 0.937. So we built a benchmark designed to isolate the data: an LLM sees which genes rose and fell after a drug or gene knockdown and names the mechanism, told the true name, a false one, or none. Matching signatures to references, without names, recovers a knockdown's class at 0.83; its name alone, 0.60. Yet frontier LLMs follow false gene names 95% of the time, false drug names 88 to 95% (b).

![Two bar charts. (a) The best biological model per benchmark averages 0.53, at chance 0.5, on the six benchmarks with a text-only run, while a text-only LLM handed the facts scores 0.99. (b) Claude Opus 5.5 is correct 0.80 with the drug name hidden, 0.04 with scrambled genes, and follows a false name 0.95 of the time.](figures/front_findings.png)

_(a) Six benchmarks with text-only runs, one dot each. (b) Claude Opus 5.5, LINCS drugs._

**Part 5. Next steps.** A convincing evaluation must prove the input alone suffices, cross true and false labels with real and altered evidence, and check that the answer can change. Perturb-Eval follows these rules; with more compute we would run its preregistered grid (about 6,800 GPU-hours) and retest our three methods.
