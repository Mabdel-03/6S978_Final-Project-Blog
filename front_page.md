# Reading the Biology, or Reading the Label?

## The question

Biological reasoning models pair a language model with an encoder for DNA, proteins, or cells, and their benchmark scores are usually read as evidence that they reason over those inputs. [Fang et al. (2026)](https://arxiv.org/abs/2610.00898) showed that this is often a mirage: BioReason barely changes its answers when its DNA is shuffled. We asked how to make models draw conclusions from the biology they are given, a question that grows as stronger models answer more from prior knowledge.

![BioReason's accuracy is unchanged when its DNA is shuffled](figures/fig1_mirage.gif)

*BioReason on KEGG responds to whether DNA is present, not to what it says.*

## Three attempts, one wall

We tried a recursive language model (RLM) harness that queried text and biology separately, weight-space programming that pushed the biological representation deeper into reasoning, and SFT and RL post-training that rewarded input-dependent answers. None worked. The harness cut BioReason's accuracy from 0.55 to 0.13, and post-training erased its small benefit from having DNA at all.

## The evaluations could not reward success

Auditing the tasks explained why. Replacing a variant with the reference allele left accuracy unchanged, so the input identified a locus rather than carrying the signal the question asked about. The questions also never required composing atomic rules into general ones. When we built tasks that did, a text-only model handed the atomic facts solved them almost perfectly, while native models stayed at chance.

![What the evaluations measured](figures/fig2_evals.png)

## A new testing ground

CellGemma then brought language models to perturbation prediction, so we tested text-only frontier models alongside cell-conditioned ones. Surprisingly, frontier models inferred a drug's mechanism from its expression signature alone, yet followed a false drug name 88 to 95% of the time. The evidence they discard grows with capability.

![Frontier models can read the signature but follow a false name](figures/fig3_capability_vs_use.png)

These tasks still used gene lists rather than cells, and perturbation models tend to overfit to training cell states. We therefore built a benchmark that pairs input ablations and mechanism questions with held-out targets, contexts, and combinations.

## Takeaway and next steps

Evaluating biological reasoning is hard, not because data is scarce, but because the low-level rules of biology are poorly understood. We can collect measurements, questions, and answers, yet without the mapping between them we cannot check how a model decomposes its input, especially when answers barely depend on it. With more compute, we would run our preregistered benchmark across cell-conditioned models and build tasks from systems whose mechanisms are known.

![The missing mapping between biological inputs and answers](figures/fig4_takeaway.gif)
