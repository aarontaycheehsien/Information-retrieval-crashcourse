# Main-text revisions so the post matches Appendix A

These revisions replace the experimental passages in sections 3, 5, 7 and 8 so that every figure in the post comes from the same logged experiment as Appendix A. Sections 1, 2, 4, 6 and 9 to 14, the introduction and the conclusion need no changes. Each block below says which passage it replaces. Text outside these passages stays as it is.

All figures are scored against the full relevance pool described in Appendix A: 99 works, 28 of them directly relevant.

---

## Section 3: replace from "I asked ChatGPT to formulate a query" to the end of the section (just before section 4)

I fixed one query for each MCP server's basic search interface before running anything, written in the form each interface invites. I did not allow any iterative refinement, citation following or native deep research.

For Undermind, the query was a hypothetical abstract:

`We evaluate large language models for generating Boolean database search strategies for systematic reviews. We compare LLM-generated search queries with strategies developed by expert information specialists or librarians, measuring retrieval recall, precision and search quality.`

For Consensus, the query was a natural-language question:

`Can large language models generate Boolean search strategies for systematic reviews as effectively as expert human searchers?`

For Scite, I used a pure Boolean query[3], built from the three concepts in the question:

```
("large language model" OR "large language models" OR LLM OR LLMs OR ChatGPT OR "GPT-4")
AND ("Boolean query" OR "Boolean queries" OR "Boolean search" OR "search strategy"
OR "search strategies" OR "search query" OR "search queries")
AND ("systematic review" OR "systematic reviews")
```

I examined the first 20 results returned by each system.

How much overlap was there?

The three systems returned substantially different sets of papers.

Only two papers appeared in all three result sets: Adam et al. (2024), *Literature search sandbox: a large language model that generates search queries for systematic reviews*, and Staudinger et al. (2024), *A Reproducibility and Generalizability Study of Large Language Models for Query Generation*.

Across the three searches there were 40 distinct works, after merging preprints with their published versions. Undermind and Consensus shared 11 papers; Scite shared only 3 with each of them.

The differences in what was retrieved aren't surprising if you are familiar with such tools or have read the literature comparing them.

As I have mentioned often, even with the same coverage, these tools differ greatly in their retrieval methods. We live in the wild west era of retrieval, with no single standard way of doing it. Different query formulations, candidate-generation mechanisms and relevance-ranking algorithms all contribute to the low overlap, particularly when there are many equally relevant papers to show.

Which systems returned the most relevant papers?

Undermind and Consensus were considerably better than Scite with Boolean at retrieving papers specifically about LLM-generated Boolean search strategies.

Scite retrieved a broader range of papers about LLMs in systematic reviews, including papers about screening, medical applications of LLMs and electronic health records.

However, it still contributed a directly relevant study that neither Undermind's nor Consensus's basic search had in its top 20: Lookingbill et al. (2025), *AI-Augmented Search for Systematic Reviews: A Comparative Analysis*.

This is a reminder that even a system with weaker overall ranking can contribute valuable unique results. See also the appendix, where I test different query types within the same MCP server.

But how did I do the test?

Measuring retrieval effectiveness

I connected Claude Code to the three MCP servers and had it run the searches, log every request and the full response, and grade relevance into the following categories:

Grade 2: Directly relevant to LLM generation, evaluation or improvement of systematic review search strategies.

Grade 1: Related to LLM-assisted literature searching or broader systematic review automation.

Grade 0: Not substantively relevant to the specific research question.

Preprints and published versions of the same study were merged into one work, so a study found twice counts once.

The queries, the grades and the metrics were written down before any search was run, and the judgements were recorded before any metric was calculated. Ideally I would have run each MCP server several times, but this is a small test, not a benchmark.

The relevance pool combines these searches with the other query types in Appendix A and the two deep research runs in section 5. It contains 99 works, 28 of them judged directly relevant.

I calculated strict recall (only results graded 2 count as relevant), precision and normalised discounted cumulative gain (nDCG) at depths 10 and 20.

For readers unfamiliar with these metrics: recall measures how many of the known relevant papers are retrieved, while precision measures what proportion of the retrieved papers are relevant.

nDCG also accounts for the positions of relevant papers in the ranking, and lets different grades of relevance contribute different amounts of gain.

I used exponential gain, where a paper with relevance grade 2 contributes a gain of 3, a paper with grade 1 contributes a gain of 1, and a paper with grade 0 contributes nothing. These gains are discounted logarithmically by rank and normalised against an ideal ranking.

| Run | P@10 | P@20 | R@20 | nDCG@10 | nDCG@20 |
|---|---|---|---|---|---|
| Undermind, hypothetical abstract | 1.00 | 0.65 | 0.46 | 1.000 | 0.822 |
| Consensus, natural-language question | 0.70 | 0.55 | 0.39 | 0.827 | 0.749 |
| Scite, Boolean | 0.40 | 0.20 | 0.14 | 0.642 | 0.448 |

Undermind achieved particularly strong early precision: all its first 10 papers were judged directly relevant. It also had the best nDCG at depth 20.

Consensus came second on every measure.

Scite with strict Boolean did worst and showed considerably more topic drift, as expected.

There are obvious limitations to this experiment. In particular, the Boolean query used for Scite could almost certainly be improved.

An experienced searcher, or an intelligent AI agent, might recognise that the initial results were too broad and introduce field restrictions, proximity operators or more discriminating terminology.

Nevertheless, this is precisely one of the interesting differences between the three MCP servers.

Some retrieval interfaces appear capable of producing strong initial results with relatively little query engineering. Others expose more control, but may require the calling agent to exercise that control effectively.

---

## Section 5: replace from "Neither agent was supplied with the papers" to the end of the section (just before section 7)

Neither agent was given the papers found by the basic searches. I also did not impose any structured filters on Consensus's research agent, so both agents interpreted the same research brief on their own.

Both completed successfully.

- Undermind Deep Search results
- Consensus Deep Research results

Undermind returned 45 papers in its native relevance-ranked list.

Consensus explicitly ranked 25 papers in its research report. It reported retrieving 1,882,327 papers, judging 226 eligible and including 25 in its analysis.

How do we deal with one agent returning more results than the other? For now, let's take the top 20 of both.

Comparing deep research with the basic searches

The top 20 of the three basic searches in section 3 contained 15 directly relevant works.

Adding the top 20 of both deep research agents raised that to 23. That is 8 more, an increase of just over 50%.

Basic here refers to the three searches in section 3: Undermind semantic search, Consensus natural language and Scite Boolean.

| Run | P@10 | P@20 | R@20 | nDCG@10 | nDCG@20 |
|---|---|---|---|---|---|
| Undermind, basic (hypothetical abstract) | 1.00 | 0.65 | 0.46 | 1.000 | 0.822 |
| Consensus, basic (question) | 0.70 | 0.55 | 0.39 | 0.827 | 0.749 |
| Scite, basic (Boolean) | 0.40 | 0.20 | 0.14 | 0.642 | 0.448 |
| Undermind Deep Search | 1.00 | 0.80 | 0.57 | 1.000 | 0.899 |
| Consensus Deep Research | 0.90 | 0.80 | 0.57 | 0.951 | 0.893 |

Both deep research agents had 16 directly relevant works in their top 20. Undermind's first 10 were all directly relevant. Consensus's first 10 included one paper graded partially relevant, and every paper in its list was at least partially relevant.

This is why I have believed since 2015 that academic deep search will win.

The results also illustrate something interesting.

Undermind's basic semantic retrieval was already extremely effective at depth 10. Deep research did not improve its early precision.

The benefits of deep research became more apparent further down the ranking, where it gave higher recall at greater depth.

Both agents sustained high relevance at depth 20 and found papers that the basic searches had missed.

Do the two deep research agents converge?

I had a theory that deep search tools, if they searched long enough, would converge on the same set of relevant papers. That does not seem to be so for this search, at least not in the top 20. The two agents had 12 works in common in their top 20, but their result sets were far from identical.

Both contributed papers absent from the other's top 20. Across their full lists, Undermind found four directly relevant works that no other search in the whole experiment found. Consensus found none of its own.

This suggests that even sophisticated deep research agents may not be interchangeable, and that there may still be value in federating across several specialist research agents.

---

## Section 7: replace from the start of the section to "Academic search MCP servers do not necessarily return equivalent objects" (keep that sentence and everything after it)

7. What happens beyond the first 20 results?

Since both deep research agents sustained high precision at depth 20, I extended the analysis to their complete explicitly ranked outputs.

Undermind returned 45 ranked papers, while Consensus returned 25.

At cut-offs beyond 25, I assigned zero gain to positions for which Consensus did not supply a ranked result.

This penalises shorter output lists, so these figures should be read as measures of the usefulness of the exposed ranked output, not necessarily of the quality of the underlying retrieval system.

| Run | k | P@k | R@k | nDCG@k |
|---|---|---|---|---|
| Undermind Deep Search | 25 | 0.84 | 0.75 | 0.913 |
| Undermind Deep Search | 30 | 0.83 | 0.89 | 0.935 |
| Undermind Deep Search | 45 | 0.58 | 0.93 | 0.949 |
| Consensus Deep Research | 25 | 0.76 | 0.68 | 0.871 |
| Consensus Deep Research | 30 | 0.63 | 0.68 | 0.797 |

Across their complete ranked lists:

Consensus appears more selective, while Undermind appears more comprehensive. Every paper in Consensus's list was at least partially relevant. Undermind's list runs longer and is mostly partially relevant papers after rank 30, but it found 26 of the 28 directly relevant works against Consensus's 19.

At the deepest common cut-off, 25, Undermind is ahead on every measure under this assessment. At greater depths it continues to supply useful papers: by rank 30 it had found 25 of the 28 directly relevant works.

At depth 20 the two are effectively tied, and one judging rule could reverse the order. I graded studies that test search strategy generation as one of several systematic review stages (search plus screening plus extraction, for example) as partially relevant. If those studies are graded directly relevant instead, Consensus moves ahead at depth 20. Appendix A gives the details.

This has been a moderately easy query with many relevant papers. The results would differ for a query with different characteristics (for example, a few hard-to-find relevant papers), but they still match my sense of things.

Undermind is probably still the best, particularly if you care much more about recall, but Consensus is close and useful if you prefer a short, tightly selected list. This also explains why I have seen noted evidence synthesis experts recommend Undermind as an exploratory tool, while Consensus, with its beautiful interface, variety of filters and high precision, is popular with undergraduates.

But there is a fundamental complication.

Consensus reported retrieving almost 1.9 million papers and judging 226 eligible, but explicitly ranked only 25.

Undermind exposed a native ranked list of 45 papers.

We are therefore not necessarily comparing the complete sets of papers identified by the two research agents. We are comparing the subsets they chose to expose through their respective MCP interfaces.

This brings us back to the central argument of this post.

---

## Section 8: four replacements

1. Replace "For the Boolean query in my experiment, it reported a total match count of 5,700, alongside pagination information and fields indicating whether the search was partial or the count approximate." with:

   For the Boolean query in my experiment, it reported a total match count of 6,591, alongside pagination information and a field confirming that the count was exact, not approximate.

2. Replace "Of the 41 returned papers, 24 scored at least 1.0." with:

   Of the 45 returned papers, 22 scored at least 1.0.

3. Replace "However, it returned a detailed agent trace consisting of 45 steps." and the bullet list that follows it with:

   However, it returned a detailed agent trace consisting of 38 steps.

   The trace included:

   - Initial searches for direct performance comparisons and methodological evaluations.
   - Forward and backward citation searching.
   - Searching for papers sharing references.
   - Targeted searches for librarian-led assessments of search quality, including PRESS peer review.
   - Additional searches for software engineering studies and for search strategy translation between databases.
   - Reading abstracts and full texts, including checking ambiguous headline results.
   - Recovering DOIs and publication details.
   - Evidence synthesis and construction of a ranked bibliography.

4. Under "It also reported the following search funnel:", give the funnel as 1,882,327 retrieved, 226 eligible and 25 included. Then replace "The fact that the system reports retrieving approximately 2.85 million papers does not establish that the agent individually examined or assessed 2.85 million papers." with:

   The fact that the system reports retrieving almost 1.9 million papers does not establish that the agent individually examined or assessed 1.9 million papers.

---

## References to add to the post

- Adam, G. P., DeYoung, J., Paul, A., Saldanha, I. J., Balk, E. M., et al. (2024). Literature search sandbox: A large language model that generates search queries for systematic reviews. *JAMIA Open*, 7(3), ooae098. https://doi.org/10.1093/jamiaopen/ooae098
- Lookingbill, V., Khandelwal, V., Roy, K., Garimella, R., Surana, H., et al. (2025). AI-augmented search for systematic reviews: A comparative analysis. *Proceedings of the Association for Information Science and Technology*. https://doi.org/10.1002/pra2.1290
- Staudinger, M., Kusa, W., Piroi, F., Lipani, A., & Hanbury, A. (2024). A reproducibility and generalizability study of large language models for query generation. In *Proceedings of the 2024 Annual International ACM SIGIR Conference on Research and Development in Information Retrieval in the Asia Pacific Region*. https://doi.org/10.1145/3673791.3698432
