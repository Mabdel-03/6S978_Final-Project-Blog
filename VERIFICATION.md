# Verification of numbers in `index.html` and `front_page.md`

Branch `merge-perturb-findings`. Every number in the post and front page was checked against a source file in the
project repository, https://github.com/Mabdel-03/6S978-Project. Unless a row names another location, paths are in
that repository at `main` 289b6b5. Other locations:

- `MPE:` is branch `Mahmoud-PreEval` (97ad8d0).
- `WSP:` is branch `integrate/weight-space-programming` (278b894).
- `scratch:` is `$S/bench/v1/results/score_report.txt` on cluster scratch. It is not in git.
- `blog:` is this repository.

Status:
- **verified**: the source states the number, or gives the inputs it is computed from.
- **corrected**: the source contradicted the post, so the post now uses the source value.
- **unverifiable**: no source file was found. The post is unchanged and the claim is listed at the end.
- **new**: added in this merge, with its source.

## Counts

| Status | Rows |
|---|---|
| verified | 83 |
| corrected | 15 |
| unverifiable | 4 |
| new (added in this merge, sourced) | 29 |

Front page: 399 words. The count covers the "Starting question" paragraph through Part 5, plus the figure
caption, with `wc -w`. It excludes the title, the byline line and the image alt text, which is the convention of
the earlier "394 words" commit. The HTML front page section counts the same 399.

## Front page (`front_page.md` and the front-page section of `index.html`)

| Claim | Source | Status |
|---|---|---|
| BioReason pairs Evo2 with Qwen3 | `third_party/bio-mirage/README.md:108` (BioReason `dna_*` checkpoints); `docs/STATUS.md:121` | verified |
| KEGG: 0.55 real DNA, 0.57 shuffled (0.38 no DNA in alt text) | `docs/STATUS.md:157` "BioReason base (Exp B) \| 0.55 \| 0.38 \| 0.57" | verified |
| Fang et al. (2026) arXiv 2610.00898 | `README.md:8`; `third_party/bio-mirage/README.md:11` | verified |
| Methods GIF: 0.55 → 0.13; 0 of 5 edits passed | `docs/STATUS.md:125-130`; `WSP:report/results/native_weight_edit_audit.md:3` | verified |
| Seven benchmarks; text-only LLM given the facts 0.99 (a) | `MPE:docs/FINAL_EVAL.md:56` (seven); `:164` (Qwen3-32B true facts, mean of six = 0.991) | verified |
| Figure (a) alt text "Biological models average 0.53" | `blog:scripts/front_figure.py:61` plots the best native model per benchmark, `MPE:docs/FINAL_EVAL.md:127-133` | corrected (now "the best biological model per benchmark averages 0.53") |
| PerturbQA perturbation-blind rule 0.937 accuracy | `MPE:Perturb-Eval/docs/task_cards/P01.md:110` | verified |
| kNN vote on masked knockdown signatures 0.83; name alone 0.60 | `report/results/gene_track_v2.md:137,141` (K562; RPE1 0.84 / 0.55) | new |
| Frontier LLMs follow false gene names 95% (open models 56 to 69%) | `report/results/gene_v2_frontier.md:84` (0.95/0.96/0.95; gpt-oss 0.69, Qwen 0.56–0.59 on the same 100 queries) | new |
| False drug names 88 to 95% (b) | `benchmark/README_v2.md:841` | verified |
| "Given a false name, Sonnet seldom did" (run code) | `report/results/gene_v2_frontier.md:131` (ran code on 17% of false-name queries) | new |
| Figure (b): Opus 0.80 name hidden, 0.95 follows | `benchmark/README_v2.md:831` | verified |
| Figure (b): Opus 0.06 with scrambled genes | `scratch:` line 15, `hidden_scramble` = 0.04 for Opus on LINCS. 0.06 was the mean over all 8 models (`blog:scripts/blog_figs.py:503,510`) | corrected (0.04; figure regenerated) |
| Perturb-Eval grid about 6,800 GPU-hours | `MPE:Perturb-Eval/docs/GATES.md:17` "6,773 GPU-h" | verified |

## Part 0

| Claim | Source | Status |
|---|---|---|
| KEGG: 37 options, 165 variants, genome-dependent cohort | `docs/STATUS.md:29`; `README.md:184` | verified |
| PRNP on chromosome 20 | `README.md:195` | verified |
| Fang et al. ran six models | `third_party/bio-mirage/README.md:19` | verified |
| BioReason sided with the text 97.9% | only in a secondary summary, a local RLM-on-KEGG report outside both repositories (`rlm_kegg_report.html:205`) | unverifiable (check against the paper) |
| BioReason-Pro sided with the text 99.7% | no source found | unverifiable |
| Rerun: 0.55 / 0.57 / 0.38; sampled decoding, 3 seeds × 165 | `docs/STATUS.md:157,153,121` | verified |

## Part 1

| Claim | Source | Status |
|---|---|---|
| BioReason 0.55 single call, 0.14 coding REPL, 0.13 RLM | `docs/STATUS.md:125-130` | verified |
| 93% of RLM answers from the fallback | `docs/STATUS.md:102` (competence pilot, which the post calls "a competence check") | verified |
| Qwen3-1.7B: recursion adds −0.01 over plain REPL | `docs/STATUS.md:116` | verified |
| Tens of thousands of trials | `docs/STATUS.md:109,121,151` (10,395; 11,880; 23,859) | verified |
| Five weight edits on a Qwen3-1.7B BioReason checkpoint | `WSP:report/results/native_weight_edit_audit.md:3` | verified |
| 96 development queries, 22 rare-label | `WSP:report/results/native_weight_edit_audit.md:7` | verified |
| Centering 0 of 96 correct | `WSP:weight_space_prog_results.md:77` | verified |
| Gap +3.5 (contrast amplification), +7.6 (gene-head ablation) | `WSP:report/results/native_weight_edit_audit.md:16,21` (+3.47, +7.64) | verified |
| Two of five random controls in the target region | derived from the control rows of `WSP:report/results/native_weight_edit_audit.md` (centering and DNA-head controls); not stated as a sentence | verified (derived) |
| SFT on 4,000 to 5,000 traces | `docs/STATUS.md:147-148` (4,575 / 4,835) | verified |
| SFT accuracy 0.55 → 0.30–0.33; benefit from DNA (0.55 vs 0.38) vanished | `docs/STATUS.md:157-160` | verified |
| GRPO: 0.66 → 0.58, real-minus-scrambled +0.14 disappeared | `hara_work.md:41-42` | verified |
| GRPO was run on BioReason (implied by the section) | `experiments/model_opt/grpo-evidence/approach.yaml:1,8`: Qwen3-1.7B on the Evo2 skill-readout prompts | corrected (the post now names the model) |

## Part 2

| Claim | Source | Status |
|---|---|---|
| ClinVar indels: 0.627 mutation vs 0.634 undone; donor 0.285 | `MPE:docs/STATUS.md:405-408` | verified |
| Official FP8 path: 0.889 vs 0.488 | `MPE:docs/STATUS.md:482` (seed 1; seed 0 is 0.876 / 0.472 at `:481`) | verified |
| KEGG probe 0.73, text-majority 0.69, BioReason 0.54 | `docs/STATUS.md:66-67` | verified |
| KEGG: 37 labels | `docs/STATUS.md:29` | verified |
| Seven benchmarks; chance 0.5; fixed 300-item sample | `MPE:docs/FINAL_EVAL.md:56,38,36` | verified |
| Probe gate 0.68 to 0.83 | `MPE:docs/FINAL_EVAL.md:127-133` (0.677–0.827) | verified |
| 13 properties: 7 locations, 6 sequence features | `MPE:docs/OOD_EVAL_SUITE.md:33` | verified |
| Models within 0.04 of chance | `MPE:docs/FINAL_EVAL.md:136` (one noted exception) | verified |
| Answer "yes" 72 to 100% | `MPE:docs/FINAL_EVAL.md:143-146` | verified |
| Roots given true facts 0.93 to 1.00 | `MPE:docs/FINAL_EVAL.md:164-166` | verified |
| Probe facts land within 0.02 to 0.10 of the ceiling | `MPE:docs/FINAL_EVAL.md:232` | verified |
| 0.743 vs 0.508 "on unseen DNA-element pairs" | `MPE:docs/FINAL_EVAL.md:234`. R pairs-ood holds out a cell-type pair | corrected (now "DNA-element pairs in a held-out cell-type pair") |
| BioReason-Pro RL given true facts 0.56 to 0.87; backbone 0.96 to 1.00 | `MPE:docs/FINAL_EVAL.md:245,299` | verified |
| Decomposing harness 0.43 to 0.61 | `MPE:docs/FINAL_EVAL.md:304` | verified |

## Part 3

| Claim | Source | Status |
|---|---|---|
| About 20,000 genes per expression profile | general background, no project source | unverifiable (textbook fact, left unchanged) |
| Per-gene prior 0.937 accuracy, within-gene AUROC 0.5, kNN 0.627 | `MPE:Perturb-Eval/docs/task_cards/P01.md:110-111`; `MPE:Perturb-Eval/docs/GATES.md:32` | verified |

## Part 4

| Claim | Source | Status |
|---|---|---|
| v1: 386 queries, 7,142 items, four sources | `report/appendix.md:131,235` | verified |
| Source table: 11/139, 4/53, 8/94, 8/100 | `report/appendix.md:101-104,128-131` | verified |
| Gene track v2: 269 knockdowns, 4,636 items; 10/142, 9/127 | `report/results/gene_track_v2.md:112-119` | new |
| 11 of 133 LINCS and 4 of 93 Ginkgo mechanisms pass | `benchmark/README_v2.md:41`; `report/appendix.md:101-102` | verified |
| Split halves hold up; shuffled labels pass no class | `benchmark/README_v2.md:42` | new |
| v2: kNN 0.83 / 0.84, chance 0.10 / 0.11, best name rule 0.60 / 0.55 | `report/results/gene_track_v2.md:137,141,142` | new |
| Up to 19 conditions | `report/appendix.md:235-262` (18 + `retr_crosscell`) | verified |
| Benchmark GIF caption: Opus 0.80, follows 95% | `benchmark/README_v2.md:831` | verified |
| Benchmark GIF caption: "pooled scrambled accuracy 0.06" | `scratch:` lines 15-19. Opus's own value is 0.04; the 8-model LINCS mean is 0.066 | corrected (caption gives Opus 0.04 and says the animation's 0.06 is pooled) |
| Qwen 8/14/32B plus five API models; 71,190 answers | `report/appendix.md:395`; `benchmark/README_v2.md:816` | verified |
| Frontier hidden accuracy 0.68 to 0.80, 2 to 3× Qwen | `benchmark/README_v2.md:826-831,835` | verified |
| Swapped up/down 0.05 to 0.22 | `benchmark/README_v2.md:828-831` | verified |
| 88 to 95% LINCS, 98 to 100% THP-1 | `benchmark/README_v2.md:841` | verified |
| Restricted to correctly read, 83 to 94% | `benchmark/README_v2.md:888` | verified |
| Discarded evidence 0.15–0.32 Qwen, 0.56–0.76 frontier | `benchmark/README_v2.md:843` | verified |
| Opus copies wrong references 17% | `benchmark/README_v2.md:845` | verified |
| Made-up code drops Sonnet 0.91 → 0.20 ("XJ-4471") | `benchmark/README_v2.md:1125,1130` | verified |
| Notice-defer figure: Opus keeps a doubted name 0.95, a doubted reference 0.13 | `benchmark/README_v2.md:851-852` | verified |
| Opus pravastatin quote | `benchmark/README_v2.md:935` | verified |
| Dose: 10% real genes lets models read "about half as well" | `benchmark/README_v2.md:957-959,966`: Opus 0.49 vs 0.83, Sonnet 0.47 vs 0.71; half is reached at 7–8% | corrected (now "more than half"; half at 7 to 8%) |
| Dose: following stays at 0.74 to 0.98; kNN 0.85 at 10% | `benchmark/README_v2.md:957-961` | verified |
| Dose: no model reaches the override point | `benchmark/README_v2.md:967-968` | new |
| Real mislabels: 39 drugs, 108 knockdowns, ≥ 4 of 5 neighbours | `benchmark/README_v2.md:977`; `report/results/real_mislabels.md:45` | new |
| 10 literature cases, 8 supported | `report/results/real_mislabels.md:12-13` | new |
| CX-5461: annotated Pol I inhibitor, signature topoisomerase, Bruno et al. PNAS 2020, gpt-oss hidden/named answers | `report/results/real_mislabels.md:30-33,104` | new |
| 32 genuine conflicts: data 0.47 hidden, annotation 0.50 named; 7 flips, none back; tool 0.84 | `benchmark/README_v2.md:984-992` | new |
| v2: 142 K562 and 127 RPE1 queries over 10 and 9 classes | `report/results/gene_track_v2.md:112-114` | verified (old "complexes" wording updated) |
| v2 open models: name hidden 0.18–0.26, scrambled 0.10–0.11, kNN 0.83 | `report/results/gene_track_v2.md:14-15,172-173` | new |
| With labelled references 0.77–0.82 | `report/results/gene_track_v2.md:21,176` | new |
| Known false gene name 0.56–0.70; annotated made-up code 0.70–0.90 | `report/results/gene_track_v2.md:191,197` | new |
| Uncharacterised symbol or bare code changes nothing | `report/results/gene_track_v2.md:31-32,199-200` | new |
| fig_gene_v2 caption: lookup question inflates following by 0.15–0.20 | `report/results/gene_track_v2.md:211-212` | new |
| Frontier on genes: read 0.34–0.36 vs 0.17–0.29; follow 0.95–0.96 vs 0.56–0.69 | `report/results/gene_v2_frontier.md:82,84` | new |
| Follow 0.91–0.97 on knockdowns read correctly (34–36 per model) | `report/results/gene_v2_frontier.md:15-17,90` | new |
| Annotated code: Sonnet 0.83, GPT-6.2 0.67, Gemini 0.95 | `report/results/gene_v2_frontier.md:86` | new |
| gpt-oss tool: 0.84 / 0.13 with 3 samples; 0.04 when it ran code | `report/results/gene_tool_soundness.md:17-19` | new |
| Sonnet tool: reads 0.87, runs code 81% (hidden) / 17% (false name), follows 0.87 | `report/results/gene_v2_frontier.md:126-131` | new |
| fig_gene_v2_frontier caption: one-sample 0.86 / 0.12 | `report/results/gene_track_v2.md:291-292` | new |
| Old text: "frontier models read 0.29 to 0.36 and follow 69 to 96%" | `report/results/gene_v2_frontier.md:82,84`: 0.29 and 0.69 are gpt-oss's values | corrected (rewritten with frontier and open models separated) |
| Wording: tool 0.93 → 0.43, RLM 0.90 → 0.18 | `report/results/wording_control.md:12` | new |
| Neutral wording splits −0.50 into −0.45 and −0.05 | `report/results/gene_tool_soundness.md:32-34`; `benchmark/README_v2.md:55-56` | new |
| Frontier drug following 0.91–0.96 → 0.93–0.95, Δ −0.02 to +0.02; lookup regex 0–5% / 0–1% | `report/results/frontier_wording.md:9-19` | new |
| Pilots used the "belong to" question | `experiments/perturb_mechanisms/build_hepg2_review.py:147`; `build_rpe1_review.py:171` | corrected (labelled as lookup wording) |
| Pilots: real 0.08–0.17, scrambled 0–0.08, followed 96–100%, 24 queries | `report/results/perturb_mechanism_pilot_summary.md:8-9` | verified |
| Lester's prefix-free classes: vote 0.896, models near chance | `report/results/perturb_bench_ext_findings.md:8` (the question is "belong to", `src/dnaharness/bench_ext/probes.py:356`) | verified (labelled as lookup wording) |
| Five more open-weight families | `report/results/perturb_bench_ext_findings.md:32-57` | verified |
| Biology-tuned models never beat their base | `benchmark/README_v2.md:1586`; `report/results/bio_vs_base.md` | verified |
| CellGemma 0.70 real, 0.16 name only, 0.18 wrong cell line | `benchmark/README_v2.md:1957-1960` | verified |
| Unverified-name claim and worked examples: Opus 0.96 → 0.27 / 0.19, true-name accuracy 0.97–0.99 | `benchmark/README_v2.md:1080-1083` | verified |
| "Answering blind first ... did nothing" | `benchmark/README_v2.md:1084` (gpt-oss .74 → .58); `:1599-1610` (forced RLM blind reading, gpt-oss 0.29 → 0.17; Sonnet 0.72 → 0.74) | corrected |
| Opus kept a correct blind answer 2% | `benchmark/README_v2.md:1102` | verified |
| Sonnet overrides a correct blind reading 72% | `benchmark/README_v2.md:1610,1779-1780` | new |
| Counterfactual ≤ 0.06 | `benchmark/README_v2.md:1105` | verified |
| Raw data as files: follows 0.29 → 0.46; accuracy holds; 5,424 LINCS rows | `benchmark/README_v2.md:1024-1025`; `report/results/rlm_fullpool.md:10,23` | new |
| GRPO on 844 items: DRb 0.44 → 0.18, THP-1 0.86 → 0.54 | `benchmark/README_v2.md:1599-1600,1631` | verified |
| "844 held-out items" | `benchmark/README_v2.md:1631`: training items are non-query LINCS compounds | corrected (wording) |
| Traces about tenfold shorter | `benchmark/README_v2.md:1857` | verified |
| Base 0.66 vs chat 0.66 | `benchmark/README_v2.md:1148` | verified |
| Verifier: RD 0.00–0.36 → 0.71–1.00, LR 0.82–1.00 | `report/results/perturb_bench_ext_findings.md:12` | verified |

## Part 5

| Claim | Source | Status |
|---|---|---|
| 20 task families, 11 held-out profiles | `MPE:Perturb-Eval/src/perturb_eval/registry.py:30`; `MPE:Perturb-Eval/Perturb-Eval_spec.md:613-627` | verified |
| 364 hidden reference strings, none found | `MPE:Perturb-Eval/docs/GATES.md:12` | verified |
| Gate table (G0–G6, G8 passed; G7 blocked on credit; G9 next) | `MPE:Perturb-Eval/docs/GATES.md:7-19` | verified |
| 15 families built; 8,478 pilot trials regraded byte-identically | `MPE:Perturb-Eval/docs/GATES.md:12,19` | verified |
| Eight primary comparisons, Holm | `MPE:Perturb-Eval/docs/GATES.md:36` | verified |
| 6,773 GPU-hours | `MPE:Perturb-Eval/docs/GATES.md:17` | verified |
| Example: CellGemma, Cell2Sentence, CellWhisperer, Qwen3 native interfaces | `MPE:Perturb-Eval/Perturb-Eval_spec.md` | verified (names only) |

## Scope and limitations, compute, process

| Claim | Source | Status |
|---|---|---|
| Notes cut following to about 0.3 | `benchmark/README_v2.md:1053` (0.27–0.32) | verified |
| Old "Drugs carry the deference claim ... tool results rest on two models and 100 queries" | superseded by F19: `report/results/gene_v2_frontier.md:15-17` | corrected (bullet rewritten) |
| 6 of 16 pre-registered gene pathways | `report/results/gene_track_v2.md:153-154` | new |
| 113 LINCS and 48 THP-1 evidence-sufficient perturbations | `report/appendix.md:128-129` | verified |
| Second judge: "(97%, kappa 0.84 to 0.94)" | `benchmark/README_v2.md:291-293`: kappa 0.84–0.94. The 97% comes from the superseded "97.3%" judge-vs-correctness figure (`report/appendix.md:1780`, now 0.983), a different quantity | corrected (97% removed) |
| Conflict flag kappa 0.34 to 0.38; blind rater on 80 frontier answers; under-counts hedged doubts | `benchmark/README_v2.md:293-300` | verified |
| 96 development queries (Part 1 coverage) | `WSP:report/results/native_weight_edit_audit.md:7` | verified |
| $13 pilot dropped DeepSeek V4 Pro and Kimi K3; $208 main run | `report/appendix.md:399,1471,1472` | verified |
| API inference ≈ $338 | `report/appendix.md:1494,1496` plus the F13–F21 rows of §G.2 (and $1.45 for F16, `report/results/gene_track_v2.md:66`): Prime $297.73 + OpenRouter $112.46 ≈ $410 | corrected |
| Tinker ≈ $62 | `report/appendix.md:1510` "73.69" ($62 left out the name-free control) | corrected (≈ $74) |
| A100 ≈ 21 GPU-h for v1 | `report/appendix.md:1442` (≈ 20.8) | verified |
| Follow-up GPU ≈ 37 h (11.0 + 19.7 + 4.1 + 1.9) | `report/results/gene_track_v2.md:67`; `report/appendix.md:1447-1459` | new |
| > 60,000 DNA-phase trials | `docs/STATUS.md:109,121,142,151` (sum ≈ 62.9k) | verified |
| Over 40 Perturb-Eval decision records | `MPE:Perturb-Eval/docs/decisions/` (50 `DR-*.md` files) | verified |
| "Each rule held up across all of our experiments" | qualitative | unverifiable (no single source; left unchanged) |
| "kd_task.png: 1,856 masked genes" | `report/results/gene_track_v2.md:86` "1,624 genes" (1,856 was the stage-1 design, `report/results/gene_track_v2_design.md:168`) | corrected (figure regenerated) |

## Reproducibility appendix (new section)

All rows are new and sourced. Commit hashes come from `git rev-parse`. Environments are from
`report/appendix.md:1532-1546` (§H.2). GPU hours are from §G.1 and `gene_track_v2.md:67`. Data, URLs, checksums and
licences are from §A.1 (`report/appendix.md:29-70`) and `report/results/gene_track_v2_design.md:47-57`. Models and
request settings are from §C.1–C.3 (`report/appendix.md:381-434`), with the follow-up settings in
`report/results/wording_control.md:47-48` and `gene_tool_soundness.md:47`. Question wordings are from §B.5
(`report/appendix.md:330`), `wording_control.md:30-31`, `frontier_wording.md:35-37`, `gene_tool_soundness.md:110` and
`gene_track_v2.md:90-97`. Entry points are from the appendix F headings and the `slurm/` listing. Commands are copied
from §H.3 (`report/appendix.md:1553-1570`) and `report/results/gene_track_v2.md:104-115`, with account-specific paths
replaced by `$PY`, `$S` and `$OPENROUTER_KEY_FILE`. Seeds are from §B.3, §C.2 and §E.3. Costs are from §G.2–G.3.

Licences were looked up on 2026-12-09 and added to the post: LINCS L1000 (public on GEO, NIH LINCS policy asks
for attribution; no formal Broad licence), Drug Repurposing Hub (no open licence found; CLUE terms: academic
non-profit research use, no redistribution), KEGG (academic web use free; commercial licence otherwise), GO (CC BY 4.0),
MSigDB (CC BY 4.0 for v2022.1+, KEGG-derived sets excepted), HGNC (CC0).

## Unverifiable claims (left unchanged; for the user)

Items 1 to 4 are the four unverifiable rows. Items 5 and 6 are flagged for a check but not counted as unverifiable.

1. Part 0: BioReason "sided with the text 97.9% of the time" (Fang et al.). This appears only in a secondary
   summary (`rlm_kegg_report.html:205`), not in a primary source. Check it against arXiv 2610.00898.
2. Part 0: BioReason-Pro "99.7% of the time". No source was found anywhere. Check it against the paper.
3. Part 3: "about 20,000 gene activity levels". This is a textbook fact with no project source.
4. Part 5 / process: "Each rule held up across all of our experiments, and each stays valid however strong the
   model gets". This is a qualitative claim.
5. Part 1: "two of the five random controls landed in the target region". It is derived from the WSP audit table,
   and no file states it in words. It is listed as verified (derived) above, but a teammate should confirm it.
6. Licences for LINCS L1000, the Drug Repurposing Hub and KEGG. They are not recorded in the repository, so the
   appendix makes no licence claim for them.

## Merged from Lester's commit 93223d1 (2026-12-09)

Merged into this branch. These numbers are taken as written by Lester and were not independently re-traced:
Sonnet tool loop with sample-sheet framing on drugs (code execution 0.12 to 0.55, following 0.90 to 0.07); programmatic
verifier plus claim framing plus balanced examples for Sonnet (retrieval discrimination 0.92 to 0.94, following 0.13 to
0.17, rationalization 0.00); explicit conflict flag (0.00 for Opus and Sonnet); GO-BP terms (0.771 LOOCV; Sonnet evidence
sensitivity +0.30 to -0.09); reasoning tokens (rationalization 0.48 to 0.71 for Qwen3.8-27B); rephrased drug question
(Sonnet 0.87 to 1.00, Llama-3.3-70B 0.79 to 0.91); sample-sheet notes (0.11 to 0.30); cross-family judges (n = 558,
kappa 0.974 to 0.989; direction flags 0.0 to 0.2% vs 16.8%). His knockdown paragraph's older numbers (frontier
"69 to 96%", gpt-oss tool 0.86/0.12) were superseded by the gene track v2 text already on this branch (0.95 to 0.96;
0.84/0.13 over three samples). The "97%" judge figure stays removed (see above).

## References added 2026-12-09

The draft note asking for model and benchmark citations is resolved. Twelve references were added, each confirmed
from its publisher, arXiv, bioRxiv, or the release page: BioReason (arXiv 2505.23579, NeurIPS 2025), BioReason-Pro
(bioRxiv 10.64898/2026.03.19.712954; authors from the Sciety listing), Evo 2 (Nature 652:1349-1361, 2026), ESM3
(Science 387:850-858, 2025), Evolla (bioRxiv 10.1101/2025.01.05.630192), ChatNT (Nature Machine Intelligence 2025;
the page title was checked at nature.com/articles/s42256-025-01047-1, no volume or pages found), Cell2Sentence (ICML
2024) and C2S-Scale (bioRxiv 2025), CellGemma (DeepMind model page and Hugging Face weights), CellWhisperer (Nature
Biotechnology 2025), and PertReason, CellChain and SigSpace (authors as in the project's report/motivation.md, titles
and identifiers confirmed online). Every link resolves: the DOIs redirect, and pages that refuse scripted fetches
(bioRxiv, science.org) were checked through the DOI resolver. The new Part 4 sentence on related benchmarks restates
the positioning in report/motivation.md: no biology benchmark has tested a false name against real evidence.

## Front page Parts 0-2 rewrite and BioReason-Pro 2 reference (2026-12-09)

Parts 1 and 2 were rewritten from Hara's text, and Part 0, the primer and Part 5 were tightened to stay within 400
words (front_page.md and the HTML front page are identical). One factual fix: the old Part 2 said restoring the
original DNA letter leaves KEGG accuracy unchanged, but that test was run on ClinVar indels (0.627 with the mutation,
0.634 undone; MPE:docs/STATUS.md:405-408). The new text attributes it to ClinVar and keeps "one memorized label" for
KEGG. "Seven benchmarks over proteins and regulatory DNA; a probe confirms the encoder holds each fact; most questions
combine facts in held-out ways" follows the Part 2 suite table: 3 atom and 4 composed benchmarks, probe gate 0.68 to
0.83. BioReason-Pro 2 is cited from the citation block in its repository's README (Nainani, Fallahpour et al.,
Goodfire Research 2026; github.com/NVIDIA-BioNeMo/BioReason-Pro-2, MIT licence). Its paper is listed there as
"coming soon".

## Front-page audit fixes (2026-12-09)

- Part 0: 0.55 / 0.57 are this project's rerun (docs/STATUS.md:157), so the text now says "replicating Fang et al.
  (2026)" instead of attributing the numbers to Fang et al.
- Panel (a): its six dots are the six GO benchmarks that have a text-only run (M singles has none;
  MPE:docs/FINAL_EVAL.md section 5.2). They include the two atom benchmarks, so the caption and alt text no longer
  call them "compositional".

## Parts 3-4 now say what the benchmark is (2026-12-09)

Parts 3-4 now describe the task before giving results: the model sees a drug's or knockdown's up/down genes, names the
mechanism, and is given the true name, a false one, or none. "Matching signatures to references, without names" is
the label-free kNN vote (0.83 K562; 0.60 is the best rule using only the gene name). No numbers changed. Other
paragraphs were shortened to stay at 400 words.

## Reproducibility appendix expanded into cards (2026-12-09)

The "Appendix: Reproducibility" section (`id="repro"`) now holds everything needed to rerun the work without opening
`report/appendix.md`. It is organised as 12 groups (an `h3` with a 1-2 sentence overview) of foldable cards
(`<details class="card">`, all closed by default; CSS added once to the page's `<style>` block). The Team
sentence that pointed to `report/appendix.md` now points to this appendix. Nothing else outside the appendix changed;
the front-page section and `front_page.md` are byte-identical. Account paths are replaced with placeholders
(`$REPO`, `$ROOT`, `$S`, `$DATA`, `$X`, `$B`, `$PY`, `$SPY`, `$TPY`, `$OPENROUTER_KEY_FILE`, `<partition>`);
`--exclude` node lists and job-local smoke commands are omitted. No number was added without a source.

Sources per group (paths in the project repository at `main` 289b6b5 unless prefixed; `MPE:` and `WSP:` as above):

| Group (`id`) | Cards | Sources |
|---|---|---|
| Code, versions, environments (`repro-code`) | repositories and commits; environments; hardware | the previous appendix tables (carried over); `report/appendix.md` H.1-H.2; `README.md` (setup); `MPE:docs/STATUS.md` (FP8 / GPU types); `slurm/grpo.sbatch` |
| Parts 0-1 (`repro-dna`) | task and data; model, encoder, decoding, FP8; harness arms; five weight edits and controls; SFT and GRPO | `docs/STATUS.md`, `MPE:docs/STATUS.md`, `configs/harness/arms.yaml`, `configs/jobs/*.yaml`, `configs/data_access.yaml`, `src/dnaharness/analysis/metrics.py`; `WSP:report/results/native_weight_edit_audit.md`; `src/dnaharness/sft/{export,train_lora}.py`, `slurm/train_lora.sbatch`; `src/dnaharness/posttrain/grpo.py`, `slurm/grpo.sbatch`, `hara_work.md`, `experiments/model_opt/grpo-evidence/` |
| Part 2 (`repro-suite`) | ClinVar indels; seven benchmarks; 300-item sample and text roots | `MPE:docs/STATUS.md:405-408` and VEP sections; `MPE:docs/FINAL_EVAL.md`; `MPE:docs/OOD_EVAL_SUITE.md`; `MPE:docs/BM_GATE.md` |
| Part 3 (`repro-perturbqa`) | data, dev partition, baselines | `MPE:Perturb-Eval/docs/task_cards/P01.md`; `MPE:Perturb-Eval/baselines/legacy.py`; `MPE:docs/STATUS.md` |
| Part 4 data (`repro-data`) | sources and licences; processing; kNN filter; gene track v2 mask; validity V1-V6; v1 and v2 condition lists | `report/appendix.md` A.1-A.6, B.1-B.4; `report/results/gene_track_v2.md`, `gene_track_v2_design.md`; `benchmark/README_v2.md` |
| Part 4 prompts (`repro-prompts`) | template; rendered example (verbatim); question and name-line wordings; inserted follow-up sentences; options and parsing | `report/appendix.md` B.5, C.4, F1-F10; `src/dnaharness/bench/build.py`, `score.py`; `report/results/wording_control.md`, `gene_tool_soundness.md` |
| Part 4 models, judges, metrics (`repro-models`) | models and settings; judges with verbatim rubrics; metrics, CIs, seeds, determinism | `report/appendix.md` C.1-C.3, D.1-D.4, E.1-E.3, H.5; rubrics printed from `src/dnaharness/bench/judge.py` (`TEMPLATE`, `TRACE_TEMPLATE`) |
| Follow-ups (`repro-followups`) | one card per F1-F21; extension studies | `report/appendix.md` F1-F12; `report/results/{rlm_fullpool,bio_vs_base,kd_tools,gene_track_v2,wording_control,frontier_wording,gene_v2_frontier,gene_tool_soundness,real_mislabels}.md`; `experiments/perturb_bench_ext/README.md`; `report/results/perturb_mechanism_pilot_summary.md` |
| Compute and cost (`repro-cost`) | GPU time; API and Tinker cost; figure provenance | `report/appendix.md` G.1-G.3; `report/results/gene_track_v2.md` (11.0 GPU-h, $1.45); `MPE:docs/STATUS.md` (Evo2 cache 53 GPU-s); the previous appendix cost table (carried over) |
| Part 5 (`repro-perturbeval`) | spec, gates, pilot | `MPE:Perturb-Eval/Perturb-Eval_spec.md`, `MPE:Perturb-Eval/docs/GATES.md`, `MPE:Perturb-Eval/configs/runs/core_primary_comparisons.yaml`, `MPE:Perturb-Eval/src/perturb_eval/registry.py`, `MPE:docs/STATUS.md` |
| Commands (`repro-commands`) | Parts 0-1; Part 2; v1 pipeline; F1-F7; F8-F12; F13-F15; F16 and F19; F17, F18, F20, F21 | `README.md` (setup, render, collect, Stage 3); `slurm/grpo.sbatch` header; `MPE:docs/OOD_EVAL_SUITE.md` "Running them"; `MPE:docs/FINAL_EVAL.md` section 6; `report/appendix.md` H.3; the "Commands"/"Reproduce" block of each results file listed above |
| Gaps (`repro-gaps`) | what is not recorded | the TODO markers in `report/appendix.md` (A.1, C.3, D.3, G.1, G.3, H.2, H.3), `docs/STATUS.md` (GRPO), `experiments/perturb_bench_ext/README.md` |

Gaps carried into the appendix (each marked there as not recorded): Enrichr download URLs and list-construction
methods; lock files for `main`/`serve`; the A100 memory variant; the command writing `items_drug.jsonl` /
`items_causal.jsonl`; v1 API overrides of `--reasoning-effort` / `--max-tokens`; the reconstructed `score` command and
missing `judge_agreement` flags; ids of the 12 hand-checked judge labels; `run_pipeline.sbatch` (F6) not in git;
GPU-hours for F1-F5, F7 and Parts 0-2; the Tinker invoice; GRPO episode counts and exact command line; command lines for
the weight edits and the GRPO evaluation; flags abbreviated as "..." in the extension-studies README.
