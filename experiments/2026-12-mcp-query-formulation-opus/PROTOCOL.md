# Protocol: query formulation and deep research across three academic search MCP servers

Status: **frozen before any search was run** (see the git history of this file).
Date written: 2026-12-04.
Host: Claude Code cloud session (not ChatGPT). Tools are called directly with the exact
parameters below; no chat model rewrites the queries between this file and the call.

## 1. Purpose

Redo the appendix experiment of the draft post "Not all academic search MCP servers are
created equal" with an explicit, auditable design: a defined pool, deduplication, frozen
queries and judgements, and full logs.

## 2. Topic (one topic only)

> Can large language models generate Boolean search strategies for systematic reviews as
> effectively as expert human searchers?

With one topic, results are descriptive. No claims of statistical significance or of
generality beyond this topic will be made.

## 3. Runs

| Run ID | Service | Tool | Query type | Depth scored |
|---|---|---|---|---|
| B1 | Scite | `search_literature` | Boolean | 20 |
| B2 | Scite | `search_literature` | Keywords | 20 |
| B3 | Scite | `search_literature` | Natural-language question | 20 |
| B4 | Consensus | `search` | Boolean | 20 |
| B5 | Consensus | `search` | Keywords | 20 |
| B6 | Consensus | `search` | Natural-language question | 20 |
| B7 | Undermind | `search_papers` (semantic) | Hypothetical abstract | 20 |
| D1 | Undermind | `launch_deep_search` | Research brief | full ranked output |
| D2 | Consensus | `create_thread` (mode `deep`) | Research brief | full ranked output |

The hypothetical abstract is tested on Undermind only, because its search tool requires one.
Each run is executed once. No filters are applied in any run.

## 4. Frozen queries

All query types are derived from one concept table, so that the query type, not the
vocabulary, is what varies between B1 to B6.

| Concept | Terms |
|---|---|
| LLM | large language model, large language models, LLM, LLMs, ChatGPT, GPT-4 |
| Search strategy | Boolean query, Boolean queries, Boolean search, search strategy, search strategies, search query, search queries |
| Systematic review | systematic review, systematic reviews |

**Boolean (B1, B4), identical text:**

```
("large language model" OR "large language models" OR LLM OR LLMs OR ChatGPT OR "GPT-4") AND ("Boolean query" OR "Boolean queries" OR "Boolean search" OR "search strategy" OR "search strategies" OR "search query" OR "search queries") AND ("systematic review" OR "systematic reviews")
```

This differs from the Boolean query in the draft post, which used only the plural phrase
"systematic reviews" and fewer LLM and search-strategy terms.

**Keywords (B2, B5), the Boolean terms with operators, brackets and quotation marks removed:**

```
large language model large language models LLM LLMs ChatGPT GPT-4 Boolean query Boolean queries Boolean search search strategy search strategies search query search queries systematic review systematic reviews
```

**Natural-language question (B3, B6):**

```
Can large language models generate Boolean search strategies for systematic reviews as effectively as expert human searchers?
```

**Hypothetical abstract (B7), as in the draft post:**

```
We evaluate large language models for generating Boolean database search strategies for systematic reviews. We compare LLM-generated search queries with strategies developed by expert information specialists or librarians, measuring retrieval recall, precision and search quality.
```

**Deep research brief (D1, D2), identical text, as in the draft post:**

```
Can large language models generate Boolean search strategies for systematic reviews as effectively as expert human searchers? Identify empirical evaluations and methodological studies of LLM-generated Boolean database search strategies for systematic reviews, including comparisons with expert or published human strategies and measurements of recall, precision and search quality. Include relevant studies regardless of whether results favour LLMs or humans. Provide a ranked list of relevant papers, most relevant first, with titles and DOIs where available, and summarise the evidence. Aim for at least 20 relevant papers if available; do not pad with irrelevant papers.
```

D2 sets no structured filters and no `skill`.

## 5. Fixed call parameters

- B1 to B3: `limit` 20, `offset` 0.
- B4 to B6: `page_size` 20.
- B7: `search_type` `semantic`, `limit` 20, `offset` 0, in a new workspace created for this
  experiment.
- D1: in the same new workspace. Ranked list = Undermind's native relevant-paper list, in
  its native order, all papers returned.
- D2: ranked list = the explicitly ranked list in the Consensus report. If the report has
  no explicit ranked list, the papers in order of first citation in the report.

## 6. Pool

Pool = union of the top 20 of B1 to B7 plus the complete ranked output of D1 and D2.

Known bias, stated in advance: deep runs contribute below rank 20 and basic runs do not, so
basic runs cannot score recall on papers found only deeper in the deep runs. Recall for
basic runs is therefore a lower bound relative to the deep runs.

## 7. Deduplication

1. Normalise DOIs (lower case, strip `https://doi.org/`).
2. Resolve records to works using DOI, or, where there is no DOI, the OpenAlex connector's
   reference resolver on title.
3. Merge versions of the same study (preprint and published version, conference and journal
   version with the same title and authors) into one **work**.
4. If a run returns two records of the same work, the first occurrence is scored and later
   occurrences receive gain 0 and count as non-relevant.

All merges are listed in `pool/merges.md`.

## 8. Relevance judgements

Unit: the deduplicated work. Evidence: title and abstract; full text only if needed to
decide between grades.

- **Grade 2, directly relevant.** The work's primary focus is LLMs generating, refining,
  evaluating or comparing search strategies or their components (Boolean queries, MeSH or
  other controlled-vocabulary terms) for systematic reviews or other evidence syntheses.
  Empirical studies, methodological studies, and reviews whose main subject is this topic.
- **Grade 1, partially relevant.** LLMs for other systematic review stages (screening,
  extraction, risk of bias); broad reviews of LLMs in evidence synthesis that cover search
  as one stage among others; LLM-assisted literature searching not aimed at systematic review
  strategies; non-LLM automatic query formulation for systematic reviews.
- **Grade 0, not relevant.** Everything else.

Judge: Claude, in this session. Judgements are made from a pool file with run labels removed
and works in shuffled order (fixed random seed). **Disclosure: the judge also executed the
searches, so blinding is partial.** The human author is invited to audit and override any
grade in `judgements/judgements.csv`; the metric script recomputes from that file.

Judgements are committed before any metric is computed. Any later change to a grade is a
new commit, and all metrics are recomputed.

## 9. Metrics

Relevant set for strict measures: grade-2 works in the pool (R). Lenient measures use grade
1 or 2.

- Precision@k: relevant works in the top k divided by k. Positions beyond the end of a
  shorter list count as non-relevant.
- Recall@k: relevant works in the top k divided by R.
- nDCG@k: gain 3 for grade 2, 1 for grade 1, 0 for grade 0; discount 1/log2(rank + 1);
  normalised by the ideal ranking of all judged pool works, truncated at k.
- Cut-offs: k = 10 and 20 for all runs; for D1 and D2 also k = 30, 40, 50 and the full
  length of each list. Positions beyond a list's end contribute zero gain; this penalises
  shorter lists and is reported as such.
- Unique contribution: grade-2 works that only one run found.
- Overlap: Jaccard similarity of each pair of runs' top-20 work sets.

## 10. Records

- `LOG.md`: every tool call in order, with time, tool, exact arguments and outcome.
- `runs/`: one JSON file per run with the ranked list as returned (rank, title, DOI or
  vendor ID, year).
- `raw/`: the raw tool responses where the host saved them to disk; otherwise the run file is
  a transcription, which the log states.
- `pool/`, `judgements/`, `analysis/`: pool, merges, grades, metric script and results.

## 11. Replication

This section was appended before any replication search was run. Sections 1 to 10 above are
the original protocol, copied unchanged.

- **Model and session.** Claude Code cloud session `session_018kVMo9Mf1heoNyS1LWDe63`,
  configured model `opus`; `get_session` reported `last_served_model` `claude-opus-5-5` at the
  start. This is a fresh session that did not run the original experiment.
- **Date.** 2026-12-04.
- **Judge.** Claude, in this session (Opus). Section 8 applies with "this session" meaning
  the replication session. Blinding is again partial: the judge runs the searches.
- **Decision rules.** Rules R1 to R5 from the original `judgements/README.md` apply from the
  start of judging, not as rules added while judging:
  - R1: multi-stage studies in which search-strategy generation is one of several systematic
    review stages evaluated together are grade 1;
  - R2: generative LLMs count as LLMs; BERT-style encoders count as non-LLM methods (grade 1);
  - R3: LLM query generation for web search, RAG or general IR benchmarks is grade 0 unless it
    concerns searching the scholarly literature;
  - R4: LLM-generated database queries without a systematic review or evidence synthesis aim
    are grade 1;
  - R5: a short communication or evidence summary whose main subject is LLMs for systematic
    review search strategies is grade 2.
- **Deep search safeguards.** This run follows safeguards U1 to U7 (Undermind) and C1 to C6
  (Consensus) in `experiments/2026-12-mcp-query-formulation/OPUS_REPLICATION.md`, step 3, and
  the exact call parameters and call order given there.
- **Blinding of the original results.** Until the replication judgements are committed, only
  the original `PROTOCOL.md`, `judgements/README.md`, `tools/*.py` and `OPUS_REPLICATION.md`
  were read. Note: the original `judgements/README.md` states the original grade counts
  (28 / 52 / 19 of 99) and names four works graded 1 under R1 (MedRAGent, TrialMind, LEADS,
  an orthopaedic ChatGPT study). The judge has therefore seen these facts.
- **Tool changes made before the run.** `tools/build_pool.py` has an empty `MANUAL_MERGES`.
  `tools/extract_mcp_log.py` maps this session's connector server IDs to the service names
  Scite, Consensus, Undermind and OpenAlex, because the tools are exposed here under IDs, not
  names. Its filtering and redactions are unchanged.
