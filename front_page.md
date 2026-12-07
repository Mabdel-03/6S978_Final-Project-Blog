# Reading the Biology, or Reading the Label? Why Biological Reasoning Is So Hard to Evaluate

## The problem

Biological reasoning models pair a language model with an encoder for DNA, proteins, or cells, and their benchmark scores are usually read as evidence that they reason over those inputs. [Fang et al. (2026)](https://arxiv.org/abs/2610.00898) showed that this is often a mirage: BioReason barely changes its answers when its DNA is shuffled, and it follows the text over the biology in 97.9% of evidence conflicts. We set out to make models draw their conclusions from the biology they are given.

![BioReason's accuracy is unchanged when its DNA is shuffled](figures/fig1_mirage.gif)

*BioReason on KEGG disease prediction: the model responds to whether DNA is present, not to what it says.*

## Three attempts, one wall

We tried three routes: a recursive language model (RLM) harness that queried the text and the biological input separately, weight-space programming that pushed the biological representation deeper into the model's reasoning, and post-training (SFT and RL) that rewarded input-dependent answers. None of them worked. The harness cut BioReason's accuracy from 0.55 to 0.13, and post-training erased the small benefit the model drew from having DNA at all.

## The evaluations could not reward success

Auditing the tasks explained why. Replacing a variant with the reference allele left accuracy unchanged, so the input identified a locus rather than carrying the signal the question asked about. The questions also never required composing atomic rules into general ones. When we built tasks that did, a text-only model handed the atomic facts solved them almost perfectly, while native models stayed at chance.

![What the evaluations measured](figures/fig2_evals.png)

## A new testing ground

CellGemma then showed that language models could take on perturbation prediction, so we tested text-only frontier models alongside cell-conditioned ones. Surprisingly, the frontier models could infer a drug's mechanism from its expression signature alone, reaching 0.68 to 0.80 accuracy with the drug's identity hidden. Shown a false drug name, however, they followed it 88 to 95% of the time.

![Frontier models can read the signature but follow a false name](figures/fig3_capability_vs_use.png)

Yet these tasks presented gene lists rather than cells, and perturbation models are known to overfit to the cell states they were trained on. We therefore built a benchmark that pairs input ablations and mechanism questions with held-out targets, contexts, and combinations, so that only a model using the cell and its biology can succeed.

## What we take away

Evaluating biological reasoning is hard, not because biological data is scarce, but because the low-level rules of biology are poorly understood. We can collect measurements, ask questions about them, and record high-level answers, yet without the mapping between them we cannot check how a model decomposes its input, especially when the answer barely depends on that input.

![The missing mapping between biological inputs and answers](figures/fig4_takeaway.gif)
