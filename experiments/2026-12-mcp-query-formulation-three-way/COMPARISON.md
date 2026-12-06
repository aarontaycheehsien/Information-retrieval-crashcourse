# Three-way comparison: the MCP query formulation experiment and its two replications

**Post hoc and exploratory.** Written on 6 December 2026, after all three runs, their
judgements and both two-way comparisons were committed. Nothing here was pre-registered.
Every figure comes from [`tools/three_way_compare.py`](tools/three_way_compare.py); its full
output is in [`analysis/comparison_output.txt`](analysis/comparison_output.txt).

## The three runs

All three used the same frozen protocol: one topic, seven basic searches (B1 to B7) and two deep
research runs (D1 Undermind, D2 Consensus), on 4 December 2026.

| Run | Agent and model | MCP calls (UTC) | Folder, branch and commit |
|---|---|---|---|
| Original | Claude Code, Claude Opus 5.5, high effort | 12:05 to 12:10 | [`2026-12-mcp-query-formulation/`][orig] on `ccr-049bc709-cmntmo` and `codex-mcp-replication` |
| Codex | OpenAI Codex, GPT-6 (serving variant and effort not exposed) | 14:49 to 14:55 | [`2026-12-mcp-query-formulation-codex/`][codex] on `codex-mcp-replication` at `cab6f76` |
| Opus | Claude Code, Claude Opus 5.5 (`claude-opus-5-5`), high effort | 14:39 to 14:44 | [`2026-12-mcp-query-formulation-opus/`][opus] on `ccr-049bc709-cmntmo` at `9f9ec97` |

The model and effort for the two Claude runs are stated by the experimenter. The Opus folder
records the model but not the effort, and the original folder records neither. In each run, the
agent that ran the searches also judged relevance.

[orig]: https://github.com/aarontaycheehsien/Information-retrieval-crashcourse/tree/9f9ec9796cf6e9ca17d3fb879431158647d18fc7/experiments/2026-12-mcp-query-formulation
[codex]: https://github.com/aarontaycheehsien/Information-retrieval-crashcourse/tree/cab6f76c1de345570b6c098bd8d4aaa25f609593/experiments/2026-12-mcp-query-formulation-codex
[opus]: https://github.com/aarontaycheehsien/Information-retrieval-crashcourse/tree/9f9ec9796cf6e9ca17d3fb879431158647d18fc7/experiments/2026-12-mcp-query-formulation-opus

## Method

- **Matching.** Works from the three pools are joined when any member record shares a
  normalised DOI or normalised title. No joined group holds two works from one pool. This rule
  reproduces both earlier two-way counts: 91 works shared by Original and Codex, 89 by Original
  and Opus.
- **Scoring.** The scoring code is copied from the original `compute_metrics.py`. Recomputed
  metrics match all three committed `metrics.csv` files exactly (0 differing cells).
- **Two views of the metrics.** Section 4 gives each run against its own pool and judge, as the
  three folders report them. Section 5 scores all 27 lists against one **common relevance set**
  over the union of the pools. Each work gets the median grade of the judges who saw it. Where
  two judges disagree, the work gets the lower grade. Holding the grades fixed means that
  differences in Section 5 come from the lists alone.
- **Agreement statistics.** Cohen's κ (Cohen, 1960), linearly weighted κ (Cohen, 1968) and
  Fleiss' κ for three raters (Fleiss, 1971). nDCG follows Järvelin and Kekäläinen (2002),
  with gains 3, 1 and 0.

## 1. Pools

| | Original | Codex | Opus |
|---|---|---|---|
| Works in pool | 99 | 96 | 105 |
| Grade 2 / 1 / 0 (own judge) | 28 / 52 / 19 | 27 / 47 / 22 | 28 / 55 / 22 |
| D1 list length | 45 | 41 | 47 |
| D2 list length | 25 | 22 | 22 |

The union holds **118 works**; **89** are in all three pools. Every one of the other 29 works
came from a deep run (22 from D1 only, 5 from D2 only, 2 from both). Pairwise pool Jaccard:
Original–Codex 0.875, Original–Opus 0.774, Codex–Opus 0.827.

## 2. Judge agreement

| Pair | Works | Exact agreement | κ | Weighted κ | Two-grade gaps |
|---|---|---|---|---|---|
| Original vs Codex | 91 | 85 (93.4%) | 0.896 | 0.914 | 0 |
| Original vs Opus | 89 | 88 (98.9%) | 0.982 | 0.985 | 0 |
| Codex vs Opus | 91 | 86 (94.5%) | 0.913 | 0.928 | 0 |
| All three (Fleiss) | 89 | 83 unanimous (93.3%) | 0.929 | | |

Six works received different grades (Original / Codex / Opus):

- 1 / 0 / 1: *Can generative AI facilitate the research process? It's complicated*; *Future of
  Evidence Synthesis: Automated, Living, and Interactive Systematic Reviews and Meta-analyses*;
  *Search strategy formulation for systematic reviews: Issues, challenges and opportunities*
- 2 / 1 / 2: *Assessing the Efficacy of ChatGPT Versus Human Researchers in Identifying
  Relevant Studies*; *AI-assisted search strategy construction with step-by-step instructions*
- 1 / 2 / 2: *A Collection of Systematic Reviews in Computer Science* (SR4CS)

Codex disagreed in five of the six cases. The two Claude Opus 5.5 judges disagreed only on
SR4CS. This is not independent inter-rater reliability. All three judges were language models.
Both replications were allowed to read the original `judgements/README.md`, which states rules
R1 to R5 and the original grade counts. Two of the three judges were the same model at the same
effort. High agreement shows the rules are applied consistently. It does not show the grades are
correct, and no person has checked them.

The common relevance set has **30 grade-2 works**, 66 at grade 1 and 22 at grade 0.

## 3. Ranking stability

| Run | Top-20 Jaccard O–C | O–Op | C–Op | Works in all three top 20s | Positions identical in all three |
|---|---|---|---|---|---|
| B1 Scite, Boolean | 1.00 | 1.00 | 1.00 | 17 of 17 | 16/20 |
| B2 to B7 | 1.00 | 1.00 | 1.00 | all | 20/20 each |
| D1 Undermind deep search | 0.86 | 0.77 | 0.82 | 17 | 0/20 |
| D2 Consensus deep research | 0.60 | 0.44 | 0.34 | 9 | 2/20 |

Over full lists, D1 shared 32 of 63 works (0.51) across all three runs. D2 shared 10 of 37
(0.27).

- **The basic searches gave the same results in every run.** Over nearly three hours, all seven
  returned the same works in all three runs. Six of the seven returned them in the same order.
- **The deep research runs did not repeat.** The Codex and Opus runs were made about ten minutes
  apart, yet their D2 lists overlapped least (Jaccard 0.34). The variation is therefore not
  explained by index changes over the day.

## 4. Metrics at rank 20, own pool and judge

| Run | P@20 O / C / Op | R@20 O / C / Op | nDCG@20 O / C / Op |
|---|---|---|---|
| B1 Scite, Boolean | 0.20 / 0.20 / 0.20 | 0.14 / 0.15 / 0.14 | 0.448 / 0.449 / 0.449 |
| B2 Scite, keywords | 0.35 / 0.35 / 0.35 | 0.25 / 0.26 / 0.25 | 0.560 / 0.535 / 0.560 |
| B3 Scite, question | 0.35 / 0.30 / 0.35 | 0.25 / 0.22 / 0.25 | 0.511 / 0.451 / 0.511 |
| B4 Consensus, Boolean | 0.40 / 0.40 / 0.40 | 0.29 / 0.30 / 0.29 | 0.602 / 0.602 / 0.602 |
| B5 Consensus, keywords | 0.40 / 0.40 / 0.40 | 0.29 / 0.30 / 0.29 | 0.604 / 0.604 / 0.604 |
| B6 Consensus, question | 0.55 / 0.55 / 0.55 | 0.39 / 0.41 / 0.39 | 0.749 / 0.749 / 0.749 |
| B7 Undermind, hypothetical abstract | 0.65 / 0.65 / 0.65 | 0.46 / 0.48 / 0.46 | 0.822 / 0.822 / 0.822 |
| D1 Undermind deep search | **0.80 / 0.95 / 0.90** | 0.57 / 0.70 / 0.64 | 0.899 / 0.978 / 0.957 |
| D2 Consensus deep research | **0.80 / 0.90 / 0.70** | 0.57 / 0.67 / 0.50 | 0.893 / 0.946 / 0.818 |

Recall is measured against each run's own pool, so these recall figures are not strictly
comparable across runs.

## 5. All lists against the common relevance set

The basic runs score the same in all three replicates, because their lists are identical. The
deep runs (strict, grade 2 only; recall out of 30):

| Run | k | P@k O / C / Op | Range | R@k O / C / Op | nDCG@k O / C / Op | Grade-2 in top k |
|---|---|---|---|---|---|---|
| D1 | 10 | 1.00 / 1.00 / 1.00 | 0.00 | 0.33 / 0.33 / 0.33 | 1.000 / 1.000 / 1.000 | 10 / 10 / 10 |
| D1 | 20 | 0.85 / 0.95 / 0.90 | 0.10 | 0.57 / 0.63 / 0.60 | 0.921 / 0.978 / 0.957 | 17 / 19 / 18 |
| D1 | 30 | 0.87 / 0.87 / 0.87 | 0.00 | 0.87 / 0.87 / 0.87 | 0.925 / 0.937 / 0.936 | 26 / 26 / 26 |
| D1 | full | 0.60 / 0.63 / 0.55 | | 0.90 / 0.87 / 0.87 | 0.939 / 0.942 / 0.936 | 27 / 26 / 26 |
| D2 | 10 | 0.90 / 0.90 / 1.00 | 0.10 | 0.30 / 0.30 / 0.33 | 0.951 / 0.958 / 1.000 | 9 / 9 / 10 |
| D2 | 20 | 0.80 / 0.90 / 0.70 | 0.20 | 0.53 / 0.60 / 0.47 | 0.893 / 0.946 / 0.818 | 16 / 18 / 14 |
| D2 | full | 0.76 / 0.91 / 0.73 | | 0.63 / 0.67 / 0.53 | 0.871 / 0.949 / 0.829 | 19 / 20 / 16 |

All cut-offs, including 40 and 50, are in
[`analysis/common_qrels_metrics.csv`](analysis/common_qrels_metrics.csv).

**D1 minus D2 at P@20:** +0.05 (Original), +0.05 (Codex), +0.20 (Opus). Against its own judge,
the Original run was a tie (0.80 each).

With the grades fixed, no deep run's P@20 moves by more than 0.05 from its own-judge figure,
and only the Original run's moves at all. The variation in the deep runs therefore comes from
the lists, not the judges.

## 6. Basic searches versus deep research (common relevance set)

| | Original | Codex | Opus |
|---|---|---|---|
| Grade-2 works in the union of the seven basic top 20s | 18 | 18 | 18 |
| Grade-2 works in the union of the two deep lists | 28 | 27 | 26 |
| Found by a deep run but no basic run | 11 | 11 | 10 |

Across the three runs, D1 found 29 of the 30 grade-2 works at least once, and 25 in every run.
D2 found 26 at least once, but only 10 in every run. One grade-2 work was never found by a deep
run: *Assessing the Efficacy of ChatGPT Versus Human Researchers in Identifying Relevant
Studies*, which only Scite's natural-language search returned.

## 7. Which conclusions held in all three runs

| Original conclusion | Result over three runs |
|---|---|
| Scite's Boolean query is its weakest | **Held in all three.** P@20 0.20 each time, against 0.30 to 0.35 for keywords and the question. Under the Codex judge, its nDCG@20 (0.449) almost equals the question's (0.451) |
| The Consensus question beats its Boolean and keyword queries | **Held in all three.** P@20 0.55 against 0.40; nDCG@20 0.749 against 0.602 and 0.604 |
| Undermind's hypothetical abstract is the best basic search | **Held in all three** under the primary grading (P@20 0.65, nDCG@20 0.822). The R1-reversed sensitivity cannot be repeated for Codex, whose judgement file does not record which rule applied |
| Deep research finds works the basic searches miss | **Held in all three.** 10 or 11 grade-2 works per run came only from deep research |
| Undermind keeps finding relevant works beyond rank 20 | **Held in all three.** 17 to 19 grade-2 works at rank 20, then 26 at rank 30 in every run |
| At rank 20, D1 against D2 depends on rule R1 | **Not supported.** It depended on which list each deep run happened to return. D1 was never below D2 under the common grades, but the gap was 0.05, 0.05 and 0.20, from three runs |

## 8. What this means for the post

1. **Claims about query formulation in the basic searches are safe to make.** The basic
   searches returned the same lists in all three runs and the judges agreed, so these results
   were the same three times. They still rest on one topic.
2. **Claims comparing Undermind and Consensus deep research need care.** One run per service
   cannot separate the difference between services from the difference between runs of the
   same service. Across three runs:
   - D1 was the more stable service: 51% of its works appeared in all three lists, against
     27% for D2.
   - D1 had the higher recall at full length: 0.87 to 0.90, against 0.53 to 0.67.
   - Part of D1's recall advantage comes from its longer lists (41 to 47 papers, against 22
     to 25).
   - At rank 20, D1 matched or beat D2 every time, by a margin that varied fourfold.
   Say that D1 matched or beat D2 in three runs. Do not report a single P@20 difference.
3. **The model running the search did not matter for the basic searches.** Codex and Claude
   called the same tools with the same frozen arguments and received the same basic lists. In
   the deep runs, the two Claude Opus 5.5 runs differed from each other (D2 Jaccard 0.44) about
   as much as either differed from Codex (0.60 and 0.34). Read this as variation from the
   services, not the agents.
4. **The grades still need a person to check them.** An audit of the 30 common grade-2 works
   and the six disputed works would cover every grade that changes a conclusion here.

## Limitations

- One topic, three runs, all on one day; no statistical test is meaningful at n = 3.
- The pools are defined by the runs themselves. Recall is relative to the union and is a lower
  bound for the basic runs, which contribute only to rank 20.
- The common relevance set's tie rule (lower grade wins) changed nothing: all six disputed
  works were graded by three judges, so the median applies. The 25 works in only one pool carry
  that one judge's grade.
- Account state at Scite, Consensus and Undermind was not controlled in any run.

## Files

- `tools/three_way_compare.py`: reads all three folders from git at the pinned commits. Run
  `git fetch origin codex-mcp-replication ccr-049bc709-cmntmo` first, then
  `python experiments/2026-12-mcp-query-formulation-three-way/tools/three_way_compare.py`.
- `analysis/comparison_output.txt`: the script's full printed output.
- `analysis/common_qrels_metrics.csv`: every run, in every replicate, against the common
  relevance set.

## References

Cohen, J. (1960). A coefficient of agreement for nominal scales. *Educational and Psychological
Measurement*, 20(1), 37–46. https://doi.org/10.1177/001316446002000104

Cohen, J. (1968). Weighted kappa: Nominal scale agreement provision for scaled disagreement or
partial credit. *Psychological Bulletin*, 70(4), 213–220. https://doi.org/10.1037/h0026256

Fleiss, J. L. (1971). Measuring nominal scale agreement among many raters. *Psychological
Bulletin*, 76(5), 378–382. https://doi.org/10.1037/h0031619

Järvelin, K., & Kekäläinen, J. (2002). Cumulated gain-based evaluation of IR techniques. *ACM
Transactions on Information Systems*, 20(4), 422–446. https://doi.org/10.1145/582415.582418
