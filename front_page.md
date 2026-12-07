# Reading the Biology, or Reading the Label?

_Front page. The full post is [index.html](index.html)._

**The question.** Biological reasoning models pair a language model with an encoder that turns DNA, proteins, or cells into tokens, and their benchmark scores are usually read as evidence that they reason over that biology. [Fang et al. (2026)](https://arxiv.org/abs/2610.00898) showed that this is often a mirage: BioReason barely changes its answers when its DNA is shuffled. We asked how to make models draw conclusions from the biology they are given, a question that grows as stronger models answer more from prior knowledge alone.

![BioReason's accuracy is the same with intact and shuffled DNA, and lower with no DNA](figures/mirage.gif)

_Shuffling BioReason's DNA leaves its accuracy unchanged. Removing it lowers accuracy._

**Three attempts, one wall.** We tried a recursive language model (RLM) harness that queried text and biology separately, weight-space programming that pushed the biological representation deeper into reasoning, and SFT and RL post-training that rewarded input-dependent answers. None worked. The harness cut BioReason's accuracy from 0.55 to 0.13, and post-training erased its small benefit from having DNA at all.

**The evaluations could not reward success.** Auditing the tasks explained why. Undoing the DNA mutation a question asked about left accuracy unchanged, so the input only identified a location in the genome. The questions also never required composing simple facts into general rules. When we built tasks that did, a text-only model handed the facts solved them almost perfectly, while biological models stayed at chance.

**A new testing ground.** CellGemma then brought language models to perturbation prediction: how cells respond when a drug or a gene knockout disturbs them. Surprisingly, text-only frontier models inferred a drug's mechanism from the genes it switched on and off, yet followed a false drug name 88 to 95% of the time. The evidence they discard grows with capability.

![Frontier models read drug signatures well with the name hidden but follow a false name](figures/capability_vs_use.png)

These tasks still used gene lists rather than cells, and perturbation models tend to overfit to the cells they were trained on. We therefore built a benchmark that tests input use and mechanism under held-out genes, cell types, and combinations.

**Takeaway.** Evaluating biological reasoning is hard, not because data is scarce, but because the low-level rules of biology are poorly understood. We can collect measurements, questions, and answers, yet without the mapping between them we cannot check how a model reasons from its input, especially when answers barely depend on it. With more compute, we would run our preregistered benchmark across cell-based models and build tasks from systems whose mechanisms are known.

![Inputs and answers are known, the rules connecting them are not, and answers can often be reached without the input](figures/takeaway.gif)
