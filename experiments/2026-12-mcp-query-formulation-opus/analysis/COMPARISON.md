# Comparison with the original run (POST HOC)

**This analysis is post hoc.** It was written after the replication's runs, pool, judgements
and metrics were committed (checkpoints 1 to 4), and it is the first point at which the
original run's results were opened. Nothing in it was pre-registered. No Codex replication
folder exists in the repository, so the comparison is with the original run only.

Figures come from `tools/compare_original.py`; its full output is in `comparison_output.txt`.
Works are matched across the two pools when any of their member records share a normalised DOI
or a normalised title.

Original run: `experiments/2026-12-mcp-query-formulation/` (same date, 2026-12-04, earlier
session). Replication: this folder.

## 1. Pool overlap

| | Original | Replication |
|---|---|---|
| Works in pool | 99 | 105 |
| Shared with the other pool | 89 | 89 |
| Only in this pool | 10 | 16 |
| Grade 2 / 1 / 0 | 28 / 52 / 19 | 28 / 55 / 22 |

Every work found only by one of the two runs comes from a deep run (D1 or D2). The seven basic
runs returned the same works in both runs.

- Replication only (16): 12 from D1 (all graded 1, for example the GPT-4 evidence synthesis
  case study, multi-agent SLR systems and broad scoping reviews) and 4 from D2 (PRESS 2015, the
  2019 search-error study, the relative-recall guide, all grade 0, and MeSH Suggester, grade 1).
- Original only (10): 9 from D1 and 1 from D2, including one grade-2 work (*NeuroLit Navigator:
  A Neurosymbolic Approach to Scholarly Article Searches for Systematic Reviews*) and the two
  multi-stage systems the original named under R1 (TrialMind and LEADS).

## 2. Judge agreement on the 89 shared works

Rows: original grade. Columns: replication grade.

| Original \ Replication | 2 | 1 | 0 | Total |
|---|---|---|---|---|
| 2 | 27 | 0 | 0 | 27 |
| 1 | 1 | 42 | 0 | 43 |
| 0 | 0 | 0 | 19 | 19 |
| Total | 28 | 42 | 19 | 89 |

- Percentage agreement: 98.9% (88 of 89).
- Cohen's kappa: 0.982 unweighted; 0.985 linearly weighted.
- Works whose grades differ by two levels: **none**.
- The single disagreement: *A Collection of Systematic Reviews in Computer Science* (SR4CS),
  original grade 1 ("SR automation resources"), replication grade 2. The replication judge had
  flagged it as borderline before unblinding (`judgements/README.md`).

This agreement should not be read as inter-rater reliability between independent judges. Both
judges were Claude models from the same family, applied the same written rules R1 to R5 to the
same abstracts, and the replication judge had read the original's rule descriptions and grade
counts. It shows that the grading scheme is applied consistently by this kind of judge, not
that the grades are correct. A human audit is still needed.

## 3. Ranking stability (Jaccard overlap with the original run)

| Run | Top-20 Jaccard | Note |
|---|---|---|
| B1 Scite, Boolean | 1.00 | same works; two adjacent pairs swapped (ranks 13/14 and 16/17) |
| B2 Scite, keywords | 1.00 | identical order |
| B3 Scite, question | 1.00 | identical order |
| B4 Consensus, Boolean | 1.00 | identical order |
| B5 Consensus, keywords | 1.00 | identical order |
| B6 Consensus, question | 1.00 | identical order |
| B7 Undermind, hypothetical abstract | 1.00 | identical order |
| D1 Undermind deep search | 0.77 (top 20); **0.56 (full lists)** | 32 works shared; 47 vs 45 items |
| D2 Consensus deep research | 0.44 (top 20); **0.39 (full lists)** | 13 works shared; 22 vs 25 items |

The basic searches were reproducible within the same day: six of seven returned the same top 20
in the same order, and the seventh differed only by two adjacent swaps. The deep research agents
were not: about half of D1's list and well over half of D2's list changed.

## 4. The deep runs

| | Original | Replication |
|---|---|---|
| D1 list length | 45 | 47 |
| D1 grade-2 works in top 20 / full list | 16 / 26 | 18 / 26 |
| D1 summary list length (S2) | 20 | 20 |
| D2 ranked list length | 25 | 22 |
| D2 grade-2 works in top 20 / full list | 16 / 19 | 14 / 16 (SR4CS, the one disputed grade, is at rank 21) |
| Consensus funnel: retrieved | 1,882,327 | 1,897,644 |
| Consensus funnel: eligible | 226 | 221 |
| Consensus funnel: included | 25 | 100 |
| Consensus agent steps | 38 | 37 |
| Papers cited in the Consensus report | 25 | 21 |

- D1 changed at the margin. It gained the anaesthesiology search-string study (grade 2) and
  lost NeuroLit Navigator and the ASIS&T comparison of AI-augmented search (both grade 2).
  Its full-length grade-2 count stayed at 26.
- D2 changed more. Its ranked list was shorter, and ranks 16 to 20 were background
  search-methodology papers (MacFarlane et al. 2022, PRESS 2015, Salvador-Oliván et al. 2019,
  MeSH Suggester, the relative-recall guide), none about LLMs. Six grade-2 works in the
  original D2 list were absent, including Staudinger et al.'s reproducibility study and the
  ChatGPT evidence summary. The funnel's "included" count rose from 25 to 100 while the report
  cited fewer papers, so the funnel figure is not the length of the list the report ranks.

## 5. Metrics side by side (k = 20, strict)

| Run | P@20 orig | P@20 rep | R@20 orig | R@20 rep | nDCG@20 orig | nDCG@20 rep |
|---|---|---|---|---|---|---|
| B1 | 0.20 | 0.20 | 0.14 | 0.14 | 0.448 | 0.449 |
| B2 | 0.35 | 0.35 | 0.25 | 0.25 | 0.560 | 0.560 |
| B3 | 0.35 | 0.35 | 0.25 | 0.25 | 0.511 | 0.511 |
| B4 | 0.40 | 0.40 | 0.29 | 0.29 | 0.602 | 0.602 |
| B5 | 0.40 | 0.40 | 0.29 | 0.29 | 0.604 | 0.604 |
| B6 | 0.55 | 0.55 | 0.39 | 0.39 | 0.749 | 0.749 |
| B7 | 0.65 | 0.65 | 0.46 | 0.46 | 0.822 | 0.822 |
| D1 | 0.80 | **0.90** | 0.57 | **0.64** | 0.899 | **0.957** |
| D2 | 0.80 | **0.70** | 0.57 | **0.50** | 0.893 | **0.818** |

The basic-run metrics are identical because the result lists and, for the shared works, the
grades are identical; recall matches because both pools happen to contain 28 grade-2 works.
All the change is in the two deep runs, and it runs in opposite directions.

### Deep research at every cut-off (original / replication)

Strict measures count grade 2 only; lenient P counts grade 1 or 2. "Full" is each run's own
list length. Taken from the two `analysis/metrics.csv` files.

| Run | k | P@k | R@k | nDCG@k | Lenient P@k | Grade-2 in top k |
|---|---|---|---|---|---|---|
| D1 Undermind deep search | 10 | 1.00 / 1.00 | 0.36 / 0.36 | 1.000 / 1.000 | 1.00 / 1.00 | 10 / 10 |
| | 20 | **0.80 / 0.90** | **0.57 / 0.64** | **0.899 / 0.957** | 0.95 / 1.00 | 16 / 18 |
| | 30 | 0.83 / 0.87 | 0.89 / 0.93 | 0.935 / 0.965 | 0.97 / 1.00 | 25 / 26 |
| | 40 | 0.65 / 0.65 | 0.93 / 0.93 | 0.947 / 0.960 | 0.95 / 0.98 | 26 / 26 |
| | full (45 / 47) | 0.58 / 0.55 | 0.93 / 0.93 | 0.949 / 0.962 | 0.96 / 0.98 | 26 / 26 |
| | 50 | 0.52 / 0.52 | 0.93 / 0.93 | 0.921 / 0.945 | 0.86 / 0.92 | 26 / 26 |
| D2 Consensus deep research | 10 | 0.90 / 1.00 | 0.32 / 0.36 | 0.951 / 1.000 | 1.00 / 1.00 | 9 / 10 |
| | 20 | **0.80 / 0.70** | **0.57 / 0.50** | **0.893 / 0.818** | 1.00 / 0.80 | 16 / 14 |
| | full (25 / 22) | 0.76 / 0.73 | 0.68 / 0.57 | 0.871 / 0.829 | 1.00 / 0.82 | 19 / 16 |
| | 30 | 0.63 / 0.53 | 0.68 / 0.57 | 0.797 / 0.698 | 0.83 / 0.60 | 19 / 16 |
| | 40 | 0.48 / 0.40 | 0.68 / 0.57 | 0.743 / 0.651 | 0.63 / 0.45 | 19 / 16 |
| | 50 | 0.38 / 0.32 | 0.68 / 0.57 | 0.699 / 0.612 | 0.50 / 0.36 | 19 / 16 |

- **D1 improved at depth 20 and below.** It placed two more grade-2 works in its top 20
  (P@20 up by 0.10). At full length it found the same 26 grade-2 works, with a list two items
  longer.
- **D2 declined beyond rank 10.** Its list was shorter (22 against 25) and held three fewer
  grade-2 works (16 against 19). Lenient P@20 fell from 1.00 to 0.80 because ranks 16 to 20
  were general search-methodology papers not about LLMs.
- **The head-to-head changed.** The deep runs were tied at P@20 0.80 in the original; in the
  replication D1 leads by 0.20.
- **Recall is only approximately comparable.** Both pools contain 28 grade-2 works, but the
  pools differ (89 works shared, 10 only in the original, 16 only in the replication), so the
  two recall figures are measured against slightly different relevant sets.

## 6. Did the original conclusions hold?

| Original conclusion | Held? | Evidence in the replication |
|---|---|---|
| Scite's Boolean query is its weakest | **Held** | B1 P@20 0.20 and nDCG@20 0.449, against 0.35 for B2 and B3 |
| The Consensus question beats its Boolean and keyword queries | **Held** | B6 P@20 0.55 against 0.40 for B4 and B5; nDCG@20 0.749 against 0.602 and 0.604 |
| The Undermind hypothetical abstract is the best basic search | **Held under the primary grading** | B7 P@20 0.65, nDCG@20 0.822, the best basic run. As in the original, it does not survive reversing R1: B6 then reaches P@20 0.75 and nDCG@20 0.841 |
| Deep research finds works the basic searches miss | **Held** | 10 grade-2 works were found by a deep run and by no basic run (original: 10); D1 alone found 7 grade-2 works no other run found |
| Undermind keeps finding relevant works beyond rank 20 | **Held** | D1 has 18 grade-2 works in its top 20 and 26 by rank 30 (R@30 0.93), with no further gain to rank 47 |
| The D1 versus D2 comparison at depth 20 depends on rule R1 | **Did not hold** | Original: tied at P@20 0.80 under R1, D2 ahead (1.00 vs 0.90) with R1 reversed. Replication: D1 ahead under both gradings (0.90 vs 0.70 under R1; 0.95 vs 0.70 reversed). The change comes from D2's different list, not from the grading: R1 cannot help D2 here because the two R1 works the original D2 listed (TrialMind, LEADS) are not in the replication's D2 list |

The SR4CS disagreement does not change any conclusion. Regrading it to 1, as the original did,
lowers D1 and D2 by at most one grade-2 work each.

## 7. What this means

- **Basic searches are reproducible; deep research is not.** Within one day, the same queries
  to the same basic search tools returned the same lists. The same research brief to the same
  deep research agents produced lists that shared only about half (Undermind) or under 40%
  (Consensus) of their works. A comparison between deep research services based on a single
  run per service, as in the original and in this replication, cannot separate service
  differences from run-to-run variation.
- **Undermind's deep search was the more stable and the stronger of the two in this
  replication**: its grade-2 count at full length was the same in both runs (26), while
  Consensus's dropped from 19 to 16 and its list filled its lower ranks with non-LLM
  search-methodology background.
- **The grading scheme transfers.** A second Claude judge applying R1 to R5 reproduced the
  original grades almost exactly. That supports the consistency of the rules, not their
  validity; a human audit remains the main open check.
- Conclusions about query formulation within the basic searches are unchanged; the conclusion
  about the head-to-head of the two deep research agents is the one that is fragile.
