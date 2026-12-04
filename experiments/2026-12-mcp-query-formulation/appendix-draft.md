# Appendix A: Does query formulation matter? Boolean, keywords, questions, hypothetical abstracts and two deep research agents

Would I have got better results if I had not used strict Boolean in Scite? Would Boolean have helped or hurt in Consensus? And how do the two deep research agents compare once you look past the first 20 results? To find out, I ran a separate experiment on the same research question, designed in advance and logged end to end.

The searches were run by Claude Code connected to the three MCP servers. Everything (the protocol, every tool call and its verbatim response, the pool, the relevance judgements and the scripts that compute the metrics) is on GitHub: [experiment folder](https://github.com/aarontaycheehsien/Information-retrieval-crashcourse/tree/ccr-049bc709-cmntmo/experiments/2026-12-mcp-query-formulation).

## Design

**One topic, nine runs, one pool.** The research question is the same as in the main text:

> Can large language models generate Boolean search strategies for systematic reviews as effectively as expert human searchers?

| Run | Service and tool | Query type | Depth scored |
|---|---|---|---|
| B1 | Scite basic search | Boolean | 20 |
| B2 | Scite basic search | Keywords | 20 |
| B3 | Scite basic search | Natural-language question | 20 |
| B4 | Consensus basic search | Boolean | 20 |
| B5 | Consensus basic search | Keywords | 20 |
| B6 | Consensus basic search | Natural-language question | 20 |
| B7 | Undermind semantic search | Hypothetical abstract | 20 |
| D1 | Undermind Deep Search | Research brief | Full list (45 papers) |
| D2 | Consensus Deep Research | Research brief | Full ranked table (25 papers) |

I tested the hypothetical abstract only on Undermind, because that is the query form its basic search tool asks for. The deep research brief is the one quoted in section 5, word for word.

**Pre-registration.** The queries, tool parameters, pooling rule, relevance grades and metrics were written down and committed to Git before the first search was run. The judgements were committed before any metric was computed. The Git history shows that order.

**Queries.** I built the Boolean query from a concept table of the three concepts in the question, with singular and plural forms:

```
("large language model" OR "large language models" OR LLM OR LLMs OR ChatGPT OR "GPT-4")
AND ("Boolean query" OR "Boolean queries" OR "Boolean search" OR "search strategy"
OR "search strategies" OR "search query" OR "search queries")
AND ("systematic review" OR "systematic reviews")
```

The keyword query is the same terms with the operators, brackets and quotation marks removed. The natural-language query is the research question itself. The hypothetical abstract is the one in section 2.

**A pool of works, not records.** The pool is the top 20 of every basic run plus the full ranked list of each deep research run. That gave 210 records. After merging duplicates by DOI, by identical title, and four manual merges of preprints with their published versions, there were 99 distinct works. When a run returned two versions of the same work, the second scored nothing.

**Relevance grades.** These are the same grades as in the main text. Grade 2 means directly about LLM generation, evaluation or improvement of systematic review search strategies. Grade 1 means related (LLM-assisted searching, or LLMs for other systematic review stages). Grade 0 means not substantively relevant. Of the 99 works, 28 were graded 2, 52 graded 1 and 19 graded 0.

**Metrics.** Precision and recall count grade 2 only. nDCG uses exponential gains of 3, 1 and 0 (Järvelin & Kekäläinen, 2002), with the ideal ranking taken from the whole pool. Basic runs are scored at 10 and 20. Deep research runs are also scored at 30, 40, 50 and their full length. Positions beyond the end of a list count as non-relevant, which penalises short lists.

## Results

| Run | P@10 | P@20 | R@20 | nDCG@10 | nDCG@20 |
|---|---|---|---|---|---|
| Scite, Boolean | 0.40 | 0.20 | 0.14 | 0.642 | 0.448 |
| Scite, keywords | 0.50 | 0.35 | 0.25 | 0.658 | 0.560 |
| Scite, question | 0.40 | 0.35 | 0.25 | 0.606 | 0.511 |
| Consensus, Boolean | 0.50 | 0.40 | 0.29 | 0.671 | 0.602 |
| Consensus, keywords | 0.60 | 0.40 | 0.29 | 0.681 | 0.604 |
| Consensus, question | 0.70 | 0.55 | 0.39 | 0.827 | 0.749 |
| Undermind, hypothetical abstract | 1.00 | 0.65 | 0.46 | 1.000 | 0.822 |
| Undermind Deep Search | 1.00 | 0.80 | 0.57 | 1.000 | 0.899 |
| Consensus Deep Research | 0.90 | 0.80 | 0.57 | 0.951 | 0.893 |

### 1. Boolean was Scite's weakest query type

With Boolean, Scite placed 4 directly relevant works in its top 20. With keywords or the plain question it placed 7. For example, Wang et al. (2023), one of the foundational studies on this question, was missing from Scite's Boolean top 20 but ranked second with keywords.

Ironically, an LLM that knows how to construct sophisticated Boolean queries may not be the most effective user of a search system that supports them. One plausible explanation is that the Boolean query imposes strict eligibility constraints, whereas relaxed keyword matching lets more candidate papers compete in Scite's relevance ranking.

### 2. Consensus was not robust to query formulation either

Boolean and keywords gave Consensus almost the same results (P@20 0.40 for both, and a top-20 overlap of 0.62 Jaccard), so Boolean did not hurt it relative to keywords. But the natural-language question was clearly better than both (P@20 0.55, nDCG@20 0.749 against about 0.60). The spread across query types in Consensus was no smaller than in Scite.

The practical message is the same for both services: give them a question or plain keywords, not a Boolean string.

### 3. The hypothetical abstract was the best basic search

Undermind's semantic search with a hypothetical abstract had all 10 of its first 10 results graded 2, and the best nDCG@20 of any basic run. This is in the spirit of HyDE, where a generated document stands in for the query (Gao et al., 2023). But the comparison is confounded: the service and the query type both differ from the other runs, and I did not test a hypothetical abstract on Scite or Consensus.

### 4. Combining query types within one service helped, but only a little

This analysis was not in the protocol, so treat it as exploratory. Scite's best single query type found 7 directly relevant works in its top 20, and the three query types together found 9. For Consensus the figures were 11 and 12. Only one directly relevant work was found by a single basic run and by nothing else: Ruksakulpiwat et al. (2024), from the Scite natural-language question. So varying the type of query (Boolean, keywords, question) adds something, but on this question the gain was small.

### 5. Deep research found what basic search missed

The seven basic runs together found 18 of the 28 directly relevant works. The two deep research runs together found 27. Ten directly relevant works were found only by deep research.

### 6. Beyond rank 20, Undermind kept going

| Run | List length | k | P@k | R@k | nDCG@k |
|---|---|---|---|---|---|
| Undermind Deep Search | 45 | 30 | 0.83 | 0.89 | 0.935 |
| Undermind Deep Search | 45 | 45 | 0.58 | 0.93 | 0.949 |
| Undermind Deep Search | 45 | 50 | 0.52 | 0.93 | 0.921 |
| Consensus Deep Research | 25 | 25 | 0.76 | 0.68 | 0.871 |
| Consensus Deep Research | 25 | 30 | 0.63 | 0.68 | 0.797 |
| Consensus Deep Research | 25 | 50 | 0.38 | 0.68 | 0.699 |

By rank 30 Undermind had found 25 of the 28 directly relevant works, and 26 by the end of its list. Consensus's ranked table stops at 25, with 19. Consensus's agent reported retrieving 1,882,327 candidates, judging 226 eligible and including 25, over 38 steps, so it saw far more than it ranked. As in the main text, this measures the ranked output each agent exposes through MCP, not everything it examined.

### 7. The two agents still did not converge

Their top-20 lists overlapped with a Jaccard index of 0.44. Undermind found four directly relevant works that no other run found (Reed & Barnett, 2024; Tam et al., 2026; and two systems papers, GEAR-Up and NeuroLit Navigator). Consensus Deep Research found none that no other run found.

### 8. Two things that could change the verdict between the deep research agents

First, the relevance judgements. One judging rule matters a lot. I graded studies that evaluate search strategy generation as one of several systematic review stages (search plus screening plus extraction, for example) as grade 1, because search is not their main focus. Ten works fall under this rule, among them MedRAGent, TrialMind and LEADS. If they are graded 2 instead, Consensus Deep Research moves ahead at rank 20 (P@20 1.00 against Undermind's 0.90).

Second, which Undermind ranking you score. Undermind exposes a score-ordered list of 45 papers, which I fixed in advance as the one to score, and a ranked list of 20 papers in its written summary. Scored on the summary list, Undermind's P@20 rises from 0.80 to 0.95.

So at rank 20 the two agents are too close to call. The clearer difference is depth: Undermind gives you far more relevant papers past rank 20.

## Limitations

- **The judge is an LLM, and the judgements are provisional.** Claude graded every work from titles and abstracts. The judging file was shuffled and had no run labels, but the judge had seen the result lists while running the searches, so blinding was only partial. LLM relevance labels can agree well with human judges in some settings (Thomas et al., 2024), but that is no guarantee for a specialist topic, and no human has yet checked these grades. Five works were judged on title alone, because no service returned an abstract.
- **Pool bias.** The deep research runs contribute papers beyond rank 20 and the basic runs do not, so the pool favours deep research and understates basic-search recall. This is a known limitation of pooled evaluation (Buckley et al., 2007).
- **One topic and one run per condition.** The results describe this question on this day and support no general claim. This topic has many relevant papers, and a question with a few hard-to-find papers could behave very differently.
- **A partial duplicate check.** OpenAlex rate limits meant I checked only part of the pool against OpenAlex. The rest was deduplicated on DOI and title.
- **Vendor instructions.** Consensus's responses instructed the calling agent how to present its results: show its link first, reproduce its report word for word, and keep the chat reply to two or three sentences. I logged these instructions but did not follow them. This is the behaviour discussed in section 11.

## References

- Buckley, C., Dimmick, D., Soboroff, I., & Voorhees, E. (2007). Bias and the limits of pooling for large collections. *Information Retrieval*, 10, 491–508. https://doi.org/10.1007/s10791-007-9032-x
- Gao, L., Ma, X., Lin, J., & Callan, J. (2023). Precise zero-shot dense retrieval without relevance labels. In *Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics*. https://doi.org/10.18653/v1/2023.acl-long.99
- Järvelin, K., & Kekäläinen, J. (2002). Cumulated gain-based evaluation of IR techniques. *ACM Transactions on Information Systems*, 20(4), 422–446. https://doi.org/10.1145/582415.582418
- Reed, R., & Barnett, D. J. (2024). Assessing the quality of biomedical Boolean search strings generated by prompted and unprompted models using ChatGPT: A pilot study. *Medical Reference Services Quarterly*. https://doi.org/10.1080/02763869.2024.2440848
- Ruksakulpiwat, S., Phianhasin, L., Benjasirisan, C., Ding, K., Ajibade, A., et al. (2024). Assessing the efficacy of ChatGPT versus human researchers in identifying relevant studies on mHealth interventions for improving medication adherence in patients with ischemic stroke when conducting systematic reviews: Comparative analysis. *JMIR mHealth and uHealth*. https://doi.org/10.2196/51526
- Tam, W. S. W., Tung, N., Lee, S. H., Štiglic, G., Huynh, T., et al. (2026). Development and evaluation of a generative AI chatbot for database searching in systematic review. *Journal of Nursing Scholarship*. https://doi.org/10.1111/jnu.70076
- Thomas, P., Spielman, S., Craswell, N., & Mitra, B. (2024). Large language models can accurately predict searcher preferences. In *Proceedings of the 47th International ACM SIGIR Conference on Research and Development in Information Retrieval*. https://doi.org/10.1145/3626772.3657707
- Wang, S., Scells, H., Koopman, B., & Zuccon, G. (2023). Can ChatGPT write a good Boolean query for systematic review literature search? In *Proceedings of the 46th International ACM SIGIR Conference on Research and Development in Information Retrieval*. https://doi.org/10.1145/3539618.3591703
