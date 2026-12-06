# Query formulation and deep research across three academic search MCP servers

A redo of the appendix experiment in the draft post "Not all academic search MCP servers are
created equal", run on 4 December 2026 in a Claude Code cloud session, with every step recorded.

**Status: provisional.** Relevance judgements were made by an LLM (Claude) and have not been
checked by a human. One topic, one run per condition: results are descriptive only.

## What was run

Topic: *Can large language models generate Boolean search strategies for systematic reviews as
effectively as expert human searchers?*

| Run | Condition | Scored depth |
|---|---|---|
| B1 to B3 | Scite `search_literature`: Boolean, keywords, natural-language question | 20 |
| B4 to B6 | Consensus `search`: Boolean, keywords, natural-language question | 20 |
| B7 | Undermind `search_papers`: hypothetical abstract | 20 |
| D1 | Undermind `launch_deep_search` | all 45 papers returned |
| D2 | Consensus `create_thread`, deep mode | all 25 papers in its ranked table |

All queries, parameters, the pool rule, the grading scale and the metrics were fixed in
[PROTOCOL.md](PROTOCOL.md) and committed (e070eba) before the first search. The Boolean query
differs from the draft post's: it adds singular forms and more synonyms (protocol section 4).

## Order of work, as the git history shows it

1. `e070eba` protocol and frozen queries.
2. `2f20901` all nine runs, verbatim responses, parsed ranked lists, deduplicated pool.
3. `9dc3521` relevance judgements, before any metric was computed.
4. Metrics, sensitivity analyses and this README.

## Headline results (provisional)

Pool: 210 returned records, 105 distinct records, **99 works** after merging versions;
**28 judged directly relevant** (grade 2). Full tables in [analysis/RESULTS.md](analysis/RESULTS.md).

| Run | Condition | P@10 | P@20 | R@20 | nDCG@20 |
|---|---|---|---|---|---|
| B1 | Scite, Boolean | 0.40 | 0.20 | 0.14 | 0.448 |
| B2 | Scite, keywords | 0.50 | 0.35 | 0.25 | 0.560 |
| B3 | Scite, natural language | 0.40 | 0.35 | 0.25 | 0.511 |
| B4 | Consensus, Boolean | 0.50 | 0.40 | 0.29 | 0.602 |
| B5 | Consensus, keywords | 0.60 | 0.40 | 0.29 | 0.604 |
| B6 | Consensus, natural language | 0.70 | 0.55 | 0.39 | 0.749 |
| B7 | Undermind, hypothetical abstract | 1.00 | 0.65 | 0.46 | 0.822 |
| D1 | Undermind deep search | 1.00 | 0.80 | 0.57 | 0.899 |
| D2 | Consensus deep research | 0.90 | 0.80 | 0.57 | 0.893 |

- **Query type mattered in both services.** Scite's Boolean query was its weakest, and
  Consensus's natural-language question was clearly its best. The draft post's claim that
  Consensus is robust to query formulation is not supported here: its Boolean and keyword runs
  returned largely the same papers (Jaccard 0.62) but both were weaker than the question.
- **Beyond rank 20, D1 kept finding relevant work** (25 of 28 grade-2 works by rank 30, 26 by
  rank 45), while D2's list ends at 25 with 19.
- **Deep research found what basic search missed.** The seven basic runs together found 18 of 28
  grade-2 works; the two deep runs together found 27. One grade-2 work was found only by a basic
  run (Scite, natural language).
- **The D1 versus D2 comparison at rank 20 depends on a judgement rule.** If multi-stage studies
  are graded 2 rather than 1 (rule R1), D2 rises to P@20 1.00 against D1's 0.90.
- **Undermind's two orderings differ.** Its written summary ranks 20 papers with P@20 0.95,
  against 0.80 for the score-ordered list the protocol fixed as primary.

## Deviations from the protocol and other disclosures

- **Decision rules R1 to R5** were added while judging to settle recurring borderline cases
  ([judgements/README.md](judgements/README.md)). They were written before any metric was computed.
- **Evidence gaps:** three works were judged on quoted passages or a Scite abstract lookup, five
  on title alone, because no service returned an abstract.
- **Deduplication:** OpenAlex was used to check one batch of 25 DOIs and the two records without
  DOIs, not every record; versions were merged by identical DOI, identical normalised title, and
  four manual merges with stated reasons ([pool/merges.md](pool/merges.md)).
- **Pool bias:** deep runs contribute beyond rank 20 and basic runs do not, so basic-run recall is
  a lower bound relative to the deep runs (stated in advance, protocol section 6).
- **Exploratory analyses** not in the protocol: union of query types within a service, and the
  sensitivity analyses S1 and S2.
- **Redaction:** email addresses in raw responses (the connected Undermind account, and author
  emails in some Consensus excerpts) are replaced with `[email redacted]`. Links returned with the
  connected account's institutional settings are altered so the public log does not identify the
  institution: proxy prefixes (ending `/login?url=`) are removed, leaving the target link, and library link
  resolver (OpenURL) links are replaced with `[institutional link resolver URL removed]`. Each raw
  file's `redactions` field counts what was changed. Ranked lists, the pool and every metric are
  unaffected (rebuilt and checked).
- **Vendor instructions:** Consensus's responses instructed the calling agent to reproduce its
  link first with fixed anchor text, copy its report verbatim and limit chat output to two or
  three sentences. Undermind asked for its interactive cards and DOI-linked cite keys. These were
  not followed beyond saving the Consensus report to
  [runs/D2_consensus_report.md](runs/D2_consensus_report.md); the raw responses keep the instructions.

## Files

- [PROTOCOL.md](PROTOCOL.md): the frozen design.
- [LOG.md](LOG.md): every MCP call in order, with time, arguments and a link to the verbatim response in `raw/`.
- `runs/`: parsed ranked list per run, each naming the raw file(s) it came from; the Consensus
  report and its 38-step agent trace.
- `pool/`: deduplicated works, merges, the blind judging file and supplementary evidence.
- `judgements/`: grades and the decision rules.
- `analysis/`: `metrics.csv` and `RESULTS.md`.
- `tools/`: the scripts. To recompute after changing grades:
  `python tools/compute_metrics.py`. To rebuild from raw responses:
  `python tools/parse_runs.py && python tools/build_pool.py && python tools/compute_metrics.py`.
  To rebuild `raw/` and `LOG.md` from the session transcript (available only in the original
  session's container):
  `python tools/extract_mcp_log.py <transcript> . --since 2026-12-04T12:05:25Z --until 2026-12-04T12:15:00Z`.
- Replication instructions: [OPUS_REPLICATION.md](OPUS_REPLICATION.md) for a fresh Claude
  session, including safeguards for rerunning the deep searches, and
  [CODEX_REPLICATION.md](CODEX_REPLICATION.md) for Codex.
