# Results

The pool has 96 deduplicated works, with 27 judged directly relevant (grade 2) and 74 at grade 1 or 2. Judgements are provisional LLM judgements (see judgements/README.md).

Strict measures count grade 2 only. P = precision, R = recall against the pool's grade-2 works, nDCG uses gains 3/1/0. Positions past the end of a list count as non-relevant, which penalises short lists.

## Basic searches and deep research at k = 10 and 20

| Run | Condition | P@10 | P@20 | R@10 | R@20 | nDCG@10 | nDCG@20 | Lenient P@20 |
|---|---|---|---|---|---|---|---|---|
| B1 | Scite, Boolean | 0.40 | 0.20 | 0.15 | 0.15 | 0.642 | 0.449 | 0.60 |
| B2 | Scite, keywords | 0.50 | 0.35 | 0.18 | 0.26 | 0.637 | 0.535 | 0.65 |
| B3 | Scite, natural language | 0.40 | 0.30 | 0.15 | 0.22 | 0.552 | 0.451 | 0.50 |
| B4 | Consensus, Boolean | 0.50 | 0.40 | 0.18 | 0.30 | 0.671 | 0.602 | 0.90 |
| B5 | Consensus, keywords | 0.60 | 0.40 | 0.22 | 0.30 | 0.681 | 0.604 | 1.00 |
| B6 | Consensus, natural language | 0.70 | 0.55 | 0.26 | 0.41 | 0.827 | 0.749 | 0.95 |
| B7 | Undermind, hypothetical abstract | 1.00 | 0.65 | 0.37 | 0.48 | 1.000 | 0.822 | 0.95 |
| D1 | Undermind deep search | 1.00 | 0.95 | 0.37 | 0.70 | 1.000 | 0.978 | 1.00 |
| D2 | Consensus deep research | 0.90 | 0.90 | 0.33 | 0.67 | 0.958 | 0.946 | 1.00 |

## Deep research beyond rank 20

| Run | List length | k | P@k | R@k | nDCG@k | Grade-2 works in top k |
|---|---|---|---|---|---|---|
| D1 | 41 | 30 | 0.83 | 0.93 | 0.965 | 25 |
| D1 | 41 | 40 | 0.62 | 0.93 | 0.968 | 25 |
| D1 | 41 | 41 | 0.61 | 0.93 | 0.968 | 25 |
| D1 | 41 | 50 | 0.50 | 0.93 | 0.916 | 25 |
| D2 | 22 | 22 | 0.86 | 0.70 | 0.929 | 19 |
| D2 | 22 | 30 | 0.63 | 0.70 | 0.795 | 19 |
| D2 | 22 | 40 | 0.47 | 0.70 | 0.740 | 19 |
| D2 | 22 | 50 | 0.38 | 0.70 | 0.696 | 19 |

## Grade-2 works found by only one run

Basic runs at depth 20, deep runs at full length.

- **B1** (0): none
- **B2** (0): none
- **B3** (0): none
- **B4** (0): none
- **B5** (0): none
- **B6** (0): none
- **B7** (0): none
- **D1** (5): W076 Development and Evaluation of a Generative AI Chatbot for Database Sea; W077 A Collection of Systematic Reviews in Computer Science; W080 The role of ChatGPT in developing systematic literature searches: an e; W082 GEAR-Up: Generative AI and External Knowledge-based Retrieval Upgradin; W083 The Utility of Artificial Intelligence for Systematic Reviews and Bool
- **D2** (0): none

## Overlap of top-20 work sets (Jaccard)

| | B1 | B2 | B3 | B4 | B5 | B6 | B7 | D1 | D2 |
|---|---|---|---|---|---|---|---|---|---|
| B1 | 1.00 | 0.19 | 0.09 | 0.12 | 0.09 | 0.09 | 0.09 | 0.12 | 0.09 |
| B2 | 0.19 | 1.00 | 0.21 | 0.15 | 0.11 | 0.15 | 0.15 | 0.21 | 0.18 |
| B3 | 0.09 | 0.21 | 1.00 | 0.15 | 0.14 | 0.15 | 0.11 | 0.11 | 0.14 |
| B4 | 0.12 | 0.15 | 0.15 | 1.00 | 0.62 | 0.41 | 0.23 | 0.22 | 0.26 |
| B5 | 0.09 | 0.11 | 0.14 | 0.62 | 1.00 | 0.39 | 0.22 | 0.18 | 0.21 |
| B6 | 0.09 | 0.15 | 0.15 | 0.41 | 0.39 | 1.00 | 0.41 | 0.39 | 0.30 |
| B7 | 0.09 | 0.15 | 0.11 | 0.23 | 0.22 | 0.41 | 1.00 | 0.50 | 0.39 |
| D1 | 0.12 | 0.21 | 0.11 | 0.22 | 0.18 | 0.39 | 0.50 | 1.00 | 0.60 |
| D2 | 0.09 | 0.18 | 0.14 | 0.26 | 0.21 | 0.30 | 0.39 | 0.60 | 1.00 |

## Exploratory (not in the protocol): combining query types within one service

Grade-2 works in the union of a service's top-20 lists, against the best single query type.

| Service | Best single run (grade-2 in top 20) | Union of its query types | Union recall |
|---|---|---|---|
| Scite | B2: 7 | 8 | 0.30 |
| Consensus | B6: 11 | 12 | 0.44 |

All seven basic runs together (top 20 each): 17 of 27 grade-2 works. Both deep runs together (full lists): 26 of 27. Grade-2 works found by basic runs but by neither deep run: 1; found by a deep run but by no basic run: 10.

## Sensitivity (exploratory, not in the protocol)

**S1. Rule R1 reversed.** The 7 multi-stage studies graded 1 under rule R1 are regraded 2 (grade-2 works rise from 27 to 34).

| Run | P@20 | R@20 | nDCG@20 | P@20 (R1 reversed) | R@20 (R1 reversed) | nDCG@20 (R1 reversed) |
|---|---|---|---|---|---|---|
| B1 | 0.20 | 0.15 | 0.449 | 0.25 | 0.15 | 0.482 |
| B2 | 0.35 | 0.26 | 0.535 | 0.40 | 0.24 | 0.565 |
| B3 | 0.30 | 0.22 | 0.451 | 0.30 | 0.18 | 0.451 |
| B4 | 0.40 | 0.30 | 0.602 | 0.45 | 0.26 | 0.628 |
| B5 | 0.40 | 0.30 | 0.604 | 0.45 | 0.26 | 0.629 |
| B6 | 0.55 | 0.41 | 0.749 | 0.75 | 0.44 | 0.841 |
| B7 | 0.65 | 0.48 | 0.822 | 0.65 | 0.38 | 0.822 |
| D1 | 0.95 | 0.70 | 0.978 | 1.00 | 0.59 | 1.000 |
| D2 | 0.90 | 0.67 | 0.946 | 1.00 | 0.59 | 1.000 |

**S2. D1 sensitivity using the 20-paper ranking in Undermind's written summary.** The primary analysis uses the 41-paper native score-ordered list. P@10 1.00, P@20 1.00, R@20 0.74, nDCG@10 1.000, nDCG@20 1.000.
