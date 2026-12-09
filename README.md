# Reading the Biology, or Reading the Label?

Final project blog post for MIT 6.S978 (Fall 2026) by Hara Moraitaki, Lester Heredia, and Mahmoud Abdelmoneum.

- **Full post:** [index.html](index.html), a single self-contained page (no build step, no external scripts).
- **Front page only:** [front_page.md](front_page.md), the same 400-word front page in Markdown.
- **Code and results:** [Mabdel-03/6S978-Project](https://github.com/Mabdel-03/6S978-Project).

## Viewing

The post is served by GitHub Pages from `main`: https://mabdel-03.github.io/6S978_Final-Project-Blog/

## Structure

The post follows the talk's six parts:

- Part 0. The problem: biological reasoning models ignore their biological input
- Part 1. Three attempted methods to make the models use their input
- Part 2. Understanding why the evaluations could not show a gain
- Part 3. Finding the same shortcut in perturbation prediction
- Part 4. Benchmarking frontier LLMs on perturbation data
- Part 5. Next: building an evaluation that requires composing facts

## Figures

Figures use the MIT CSAIL palette of the talk: dark grey for evidence, orange for labels and names.

```bash
pip install matplotlib numpy pillow
python3 scripts/front_figure.py figures                         # front-page findings figure
FIG_PALETTE=csail python3 scripts/blog_figs.py figures          # primers, mirage, three-methods GIF, dose and others
FIG_PALETTE=csail python3 scripts/slide_figs.py figures         # task examples, weight edits, knockdowns, Perturb-Eval
python3 scripts/recolor.py <in.png> <out.png>                   # recolour a figure made in the old palette
```

`capability_vs_use.png` is `benchmark/figures/fig_capability_vs_use.png` from the project repository, recoloured
with `scripts/recolor.py`. Panels marked "illustration" show a concept, not data.
