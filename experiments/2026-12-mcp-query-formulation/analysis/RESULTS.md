# Results

Pool: 99 works after deduplication; 28 judged directly relevant (grade 2), 80 at grade 1 or 2. Judgements are provisional LLM judgements (see judgements/README.md).

Strict measures count grade 2 only. P = precision, R = recall against the pool's grade-2 works, nDCG uses gains 3/1/0. Positions past the end of a list count as non-relevant, which penalises short lists.

## Basic searches and deep research at k = 10 and 20

| Run | Condition | P@10 | P@20 | R@10 | R@20 | nDCG@10 | nDCG@20 | Lenient P@20 |
|---|---|---|---|---|---|---|---|---|
| B1 | Scite, Boolean | 0.40 | 0.20 | 0.14 | 0.14 | 0.642 | 0.448 | 0.60 |
| B2 | Scite, keywords | 0.50 | 0.35 | 0.18 | 0.25 | 0.658 | 0.560 | 0.75 |
| B3 | Scite, natural language | 0.40 | 0.35 | 0.14 | 0.25 | 0.606 | 0.511 | 0.60 |
| B4 | Consensus, Boolean | 0.50 | 0.40 | 0.18 | 0.29 | 0.671 | 0.602 | 0.90 |
| B5 | Consensus, keywords | 0.60 | 0.40 | 0.21 | 0.29 | 0.681 | 0.604 | 1.00 |
| B6 | Consensus, natural language | 0.70 | 0.55 | 0.25 | 0.39 | 0.827 | 0.749 | 0.95 |
| B7 | Undermind, hypothetical abstract | 1.00 | 0.65 | 0.36 | 0.46 | 1.000 | 0.822 | 0.95 |
| D1 | Undermind deep search | 1.00 | 0.80 | 0.36 | 0.57 | 1.000 | 0.899 | 0.95 |
| D2 | Consensus deep research | 0.90 | 0.80 | 0.32 | 0.57 | 0.951 | 0.893 | 1.00 |

## Deep research beyond rank 20

| Run | List length | k | P@k | R@k | nDCG@k | Grade-2 works in top k |
|---|---|---|---|---|---|---|
| D1 | 45 | 30 | 0.83 | 0.89 | 0.935 | 25 |
| D1 | 45 | 40 | 0.65 | 0.93 | 0.947 | 26 |
| D1 | 45 | 45 | 0.58 | 0.93 | 0.949 | 26 |
| D1 | 45 | 50 | 0.52 | 0.93 | 0.921 | 26 |
| D2 | 25 | 25 | 0.76 | 0.68 | 0.871 | 19 |
| D2 | 25 | 30 | 0.63 | 0.68 | 0.797 | 19 |
| D2 | 25 | 40 | 0.47 | 0.68 | 0.743 | 19 |
| D2 | 25 | 50 | 0.38 | 0.68 | 0.699 | 19 |

## Grade-2 works found by only one run

Basic runs at depth 20, deep runs at full length.

- **B1** (0): none
- **B2** (0): none
- **B3** (1): W037 Assessing the Efficacy of ChatGPT Versus Human Researchers in Identify
- **B4** (0): none
- **B5** (0): none
- **B6** (0): none
- **B7** (0): none
- **D1** (4): W074 Development and Evaluation of a Generative AI Chatbot for Database Sea; W076 Assessing the Quality of Biomedical Boolean Search Strings Generated b; W083 GEAR-Up: Generative AI and External Knowledge-based Retrieval Upgradin; W085 NeuroLit Navigator: A Neurosymbolic Approach to Scholarly Article Sear
- **D2** (0): none

## Overlap of top-20 work sets (Jaccard)

| | B1 | B2 | B3 | B4 | B5 | B6 | B7 | D1 | D2 |
|---|---|---|---|---|---|---|---|---|---|
| B1 | 1.00 | 0.19 | 0.09 | 0.12 | 0.09 | 0.09 | 0.09 | 0.12 | 0.09 |
| B2 | 0.19 | 1.00 | 0.21 | 0.15 | 0.11 | 0.15 | 0.15 | 0.22 | 0.14 |
| B3 | 0.09 | 0.21 | 1.00 | 0.15 | 0.14 | 0.15 | 0.11 | 0.11 | 0.14 |
| B4 | 0.12 | 0.15 | 0.15 | 1.00 | 0.62 | 0.41 | 0.23 | 0.23 | 0.26 |
| B5 | 0.09 | 0.11 | 0.14 | 0.62 | 1.00 | 0.39 | 0.22 | 0.18 | 0.25 |
| B6 | 0.09 | 0.15 | 0.15 | 0.41 | 0.39 | 1.00 | 0.41 | 0.36 | 0.44 |
| B7 | 0.09 | 0.15 | 0.11 | 0.23 | 0.22 | 0.41 | 1.00 | 0.46 | 0.34 |
| D1 | 0.12 | 0.22 | 0.11 | 0.23 | 0.18 | 0.36 | 0.46 | 1.00 | 0.44 |
| D2 | 0.09 | 0.14 | 0.14 | 0.26 | 0.25 | 0.44 | 0.34 | 0.44 | 1.00 |

## Exploratory (not in the protocol): combining query types within one service

Grade-2 works in the union of a service's top-20 lists, against the best single query type.

| Service | Best single run (grade-2 in top 20) | Union of its query types | Union recall |
|---|---|---|---|
| Scite | B2: 7 | 9 | 0.32 |
| Consensus | B6: 11 | 12 | 0.43 |

All seven basic runs together (top 20 each): 18 of 28 grade-2 works. Both deep runs together (full lists): 27 of 28. Grade-2 works found by basic runs but by neither deep run: 1; found by a deep run but by no basic run: 10.

## Sensitivity (exploratory, not in the protocol)

**S1. Rule R1 reversed:** the 10 multi-stage studies graded 1 under rule R1 are regraded 2 (grade-2 works rise from 28 to 38).

| Run | P@20 | R@20 | nDCG@20 | P@20 (R1 reversed) | R@20 (R1 reversed) | nDCG@20 (R1 reversed) |
|---|---|---|---|---|---|---|
| B1 | 0.20 | 0.14 | 0.448 | 0.25 | 0.13 | 0.482 |
| B2 | 0.35 | 0.25 | 0.560 | 0.40 | 0.21 | 0.590 |
| B3 | 0.35 | 0.25 | 0.511 | 0.35 | 0.18 | 0.511 |
| B4 | 0.40 | 0.29 | 0.602 | 0.45 | 0.24 | 0.628 |
| B5 | 0.40 | 0.29 | 0.604 | 0.50 | 0.26 | 0.653 |
| B6 | 0.55 | 0.39 | 0.749 | 0.75 | 0.39 | 0.841 |
| B7 | 0.65 | 0.46 | 0.822 | 0.65 | 0.34 | 0.822 |
| D1 | 0.80 | 0.57 | 0.899 | 0.90 | 0.47 | 0.945 |
| D2 | 0.80 | 0.57 | 0.893 | 1.00 | 0.53 | 1.000 |

**S2. D1 scored on the 20-paper ranked list in Undermind's written summary** instead of its score-ordered list of 45 (protocol section 5 fixes the latter as primary): P@10 1.00, P@20 0.95, R@20 0.68, nDCG@10 1.000, nDCG@20 0.977.
