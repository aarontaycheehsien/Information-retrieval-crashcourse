# Post-hoc comparison with the original MCP experiment

This comparison was prepared after the Codex relevance judgements and metrics were committed.
The original run used Claude Code and the replication used OpenAI Codex. Both experiments
used the same four frozen search strings and deep research brief for one topic.
[Original protocol](../../2026-12-mcp-query-formulation/PROTOCOL.md) ·
[Replication protocol and deviations](../README.md)

## Pool overlap and judge agreement

The original pool contained 99 works and the replication contained 96. The pools shared
**91 works**, with 8 unique to the original and 5 unique to the replication. The union
contained 104 works and the pool Jaccard similarity was 0.875.

Works were matched one-to-one on any shared normalized DOI across their member records.
Among the remaining works, titles were matched across all member records after case folding,
Unicode decomposition, and removal of punctuation and spacing. DOI matches accounted for
89 pairs and title matches accounted for 2. No ambiguous matches remained.
[Original pool](../../2026-12-mcp-query-formulation/pool/works.json) ·
[Replication pool](../pool/works.json)

| Original grade ↓ / Codex grade → | 0 | 1 | 2 | Total |
|---|---:|---:|---:|---:|
| 0 | 19 | 0 | 0 | 19 |
| 1 | 3 | 41 | 1 | 45 |
| 2 | 0 | 2 | 25 | 27 |
| Total | 22 | 43 | 26 | 91 |

The judges agreed exactly on **85 of 91** matched works (**93.4%**).
Unweighted Cohen's κ was **0.896**, and linearly weighted κ was **0.914**.
Six works differed by one grade. There were no two-grade disagreements.
[Original judgements](../../2026-12-mcp-query-formulation/judgements/judgements.csv) ·
[Codex judgements](../judgements/judgements.csv)

## Ranking stability

Jaccard uses unique matched work sets. The results are shown as intersection divided by
union. Within-run duplicate versions count once in the sets. Exact-position agreement
uses the work at each of the first 20 returned ranks.

| Run | Original top-20 works | Codex top-20 works | Top-20 Jaccard | Matching rank positions | Full-list Jaccard |
|---|---:|---:|---:|---:|---:|
| B1 | 17 | 17 | 17/17 (1.000) | 16/20 | — |
| B2 | 20 | 20 | 20/20 (1.000) | 20/20 | — |
| B3 | 20 | 20 | 20/20 (1.000) | 20/20 | — |
| B4 | 19 | 19 | 19/19 (1.000) | 20/20 | — |
| B5 | 20 | 20 | 20/20 (1.000) | 20/20 | — |
| B6 | 19 | 19 | 19/19 (1.000) | 20/20 | — |
| B7 | 19 | 19 | 19/19 (1.000) | 20/20 | — |
| D1 | 19 | 20 | 18/21 (0.857) | 1/20 | 32/52 (0.615) |
| D2 | 20 | 20 | 15/25 (0.600) | 5/20 | 17/30 (0.567) |

All seven basic searches returned the same work set at rank 20 across both runs. Six also
agreed at all 20 rank positions. The deep rankings changed more, with D1 matching at
one top-20 position and D2 matching at five. The original deep lists had 45 D1 records
and 25 D2 records. The replication had 41 and 22.
[Original runs](../../2026-12-mcp-query-formulation/runs/) · [Replication runs](../runs/)

## Metrics at rank 20

Each run is scored against its own judged pool. The original had 28 grade-2 works and
the replication had 27, so recall can differ even when the same number of grade-2 works
is retrieved.

| Run | Condition | Original P@20 | Original R@20 | Original nDCG@20 | Codex P@20 | Codex R@20 | Codex nDCG@20 |
|---|---|---:|---:|---:|---:|---:|---:|
| B1 | Scite Boolean | 0.20 | 0.143 | 0.448 | 0.20 | 0.148 | 0.449 |
| B2 | Scite keywords | 0.35 | 0.250 | 0.560 | 0.35 | 0.259 | 0.535 |
| B3 | Scite natural language | 0.35 | 0.250 | 0.511 | 0.30 | 0.222 | 0.451 |
| B4 | Consensus Boolean | 0.40 | 0.286 | 0.602 | 0.40 | 0.296 | 0.602 |
| B5 | Consensus keywords | 0.40 | 0.286 | 0.604 | 0.40 | 0.296 | 0.604 |
| B6 | Consensus natural language | 0.55 | 0.393 | 0.749 | 0.55 | 0.407 | 0.749 |
| B7 | Undermind hypothetical abstract | 0.65 | 0.464 | 0.822 | 0.65 | 0.481 | 0.822 |
| D1 | Undermind deep search | 0.80 | 0.571 | 0.899 | 0.95 | 0.704 | 0.978 |
| D2 | Consensus deep research | 0.80 | 0.571 | 0.893 | 0.90 | 0.667 | 0.946 |

[Original metrics](../../2026-12-mcp-query-formulation/analysis/metrics.csv) ·
[Replication metrics](metrics.csv)

## Which conclusions held

- **Scite Boolean was its weakest formulation at rank 20 in both experiments.** It had
  four directly relevant works in each. Keywords had seven in both, and the question had
  seven in the original and six in the replication.
- **The natural-language question was the strongest Consensus basic query.** It found 11
  directly relevant works at rank 20 in each experiment. Boolean and keywords each found
  eight in both.
- **Undermind's hypothetical abstract was the strongest basic condition.** It found 13
  directly relevant works at rank 20 in both runs, with P@20 of 0.65 and nDCG@20 of 0.822.
- **Deep research contributed directly relevant works missed by the basic runs.** The
  deep lists added 10 such works in each experiment. The original basic and deep unions
  found 18 and 27 grade-2 works, respectively. The replication unions found 17 and 26.
  One grade-2 work was found exclusively by a basic run in each experiment.
- **D1 continued finding directly relevant work after rank 20.** The original went from
  16 at rank 20 to 25 at rank 30 and 26 at rank 31. The replication went from 19 to
  25 by rank 27, which was its final directly relevant hit.

The two deep runs went from equal P@20 (0.80 each) in the original to 0.95 for D1 and
0.90 for D2 in the replication. Promoting multi-stage studies to grade 2 under the R1
sensitivity put D2 ahead in the original (1.00 versus 0.90) and produced a tie at 1.00 in
the replication. The D1 written summary still scored higher than the native list at
rank 20. Its P@20 advantage narrowed from 0.15 to 0.05.
[Original results](../../2026-12-mcp-query-formulation/analysis/RESULTS.md) ·
[Replication results](RESULTS.md)

Both sets of grades are provisional LLM judgements with partial blinding. The small
number of runs, single topic, and differences in the deep result sets limit
generalization.
