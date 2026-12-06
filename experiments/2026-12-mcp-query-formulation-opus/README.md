# Opus replication: query formulation and deep research across three academic search MCP servers

This folder replicates the pre-registered experiment in
`experiments/2026-12-mcp-query-formulation/` with the same MCP servers (Scite, Consensus,
Undermind), the same frozen queries and the same scoring, in a fresh Claude Code session. It
follows `experiments/2026-12-mcp-query-formulation/OPUS_REPLICATION.md`, including its deep
search safeguards U1 to U7 and C1 to C6.

- Session: `session_018kVMo9Mf1heoNyS1LWDe63`; configured model `opus`, last served model
  reported by `get_session` as `claude-opus-5-5`.
- Date: 2026-12-04. Experiment window (UTC): `SINCE` 2026-12-04T14:39:08Z to `UNTIL`
  2026-12-04T14:44:38Z.
- Branch: `ccr-049bc709-cmntmo` (the branch this session was assigned; work was committed on it
  directly).
- Transcript used by the extractor:
  `~/.claude/projects/-home-user-Information-retrieval-crashcourse/a6ad68c6-d41d-58fc-a33c-e41ec91b942a.jsonl`
  (not committed).

## What was run

| Run | Service and tool | Query | Items scored |
|---|---|---|---|
| B1 to B3 | Scite `search_literature` | Boolean, keywords, question | 20 each |
| B4 to B6 | Consensus `search` | Boolean, keywords, question | 20 each |
| B7 | Undermind `search_papers` (semantic) | hypothetical abstract | 20 |
| D1 | Undermind `launch_deep_search` | research brief | 47 (full list) |
| D2 | Consensus `create_thread`, mode `deep` | research brief | 22 (Ranked Papers table) |

Queries and parameters were copied character for character from `PROTOCOL.md` sections 4 and 5
and the call table in `OPUS_REPLICATION.md`. Each condition ran once; no call errored. Every
MCP call in the window is in `LOG.md` and `raw/` (25 calls).

Pool: 209 scored records, 110 distinct records, **105 works** after deduplication
(`pool/merges.md`). Judgements: **28 grade 2, 55 grade 1, 22 grade 0**.

## Commit order

1. `34b74f5` Pre-register Opus replication of MCP query formulation experiment (before any
   search; `SINCE` was recorded straight after this commit).
2. `6aa0dab` Redact institutional LibKey links in the log extractor (during the window; see
   deviations).
3. `8057224` Record Opus replication runs, raw responses and deduplicated pool.
4. `357ec9f` Add provisional relevance judgements (before any metric was computed).
5. `68f8b4c` Add Opus replication metrics and README.
6. `68335d4` Compare with the original run (`analysis/COMPARISON.md`, post hoc).

The six commits were rebased onto `330641c` (a concurrent edit to the original folder's
`CODEX_REPLICATION.md`) before the first push, with the author's approval; this changed their hashes
but not their content. The hashes above are the pushed ones.

## Headline results

Strict measures count grade-2 works only (R = 28). Full tables in `analysis/RESULTS.md`.

| Run | Condition | P@10 | P@20 | R@20 | nDCG@10 | nDCG@20 | Lenient P@20 |
|---|---|---|---|---|---|---|---|
| B1 | Scite, Boolean | 0.40 | 0.20 | 0.14 | 0.642 | 0.449 | 0.60 |
| B2 | Scite, keywords | 0.50 | 0.35 | 0.25 | 0.658 | 0.560 | 0.75 |
| B3 | Scite, natural language | 0.40 | 0.35 | 0.25 | 0.606 | 0.511 | 0.60 |
| B4 | Consensus, Boolean | 0.50 | 0.40 | 0.29 | 0.671 | 0.602 | 0.90 |
| B5 | Consensus, keywords | 0.60 | 0.40 | 0.29 | 0.681 | 0.604 | 1.00 |
| B6 | Consensus, natural language | 0.70 | 0.55 | 0.39 | 0.827 | 0.749 | 0.95 |
| B7 | Undermind, hypothetical abstract | 1.00 | 0.65 | 0.46 | 1.000 | 0.822 | 0.95 |
| D1 | Undermind deep search (47 items) | 1.00 | 0.90 | 0.64 | 1.000 | 0.957 | 1.00 |
| D2 | Consensus deep research (22 items) | 1.00 | 0.70 | 0.50 | 1.000 | 0.818 | 0.80 |

- At full length D1 holds 26 of the 28 grade-2 works (R = 0.93); D2 holds 16 (R = 0.57).
- Seven grade-2 works were found only by D1, one only by B3, none only by D2.
- All seven basic runs together found 18 of 28 grade-2 works; the two deep runs together 26.
- Reversing rule R1 (8 works regraded 2) changes the ordering below D1: Consensus's question
  query B6 rises to P@20 0.75 and nDCG@20 0.841, above B7 (0.65, 0.822) and D2 (0.70, 0.818).
  D1 stays first (0.95, 0.978).
- S2 (D1 scored on the 20-paper list in Undermind's written summary): P@20 0.90, nDCG@20 0.951,
  close to the native ranking.

This is one topic, one run per condition and one LLM judge. The numbers describe this run; they
do not support claims of statistical significance or generality.

## Safeguards

| Safeguard | Held? | Record |
|---|---|---|
| U1 fresh workspace, empty check | Yes | `create_workspace` then `inspect_deep_searches(names=[])` returned "No deep searches found" (raw 002, 003) |
| U2 launch exactly once | Yes | one `launch_deep_search` (raw 005); no relaunch; Undermind's "check for an existing search" advice ignored |
| U3 original order | Yes | D1 launched (raw 005) before `search_papers` (raw 012) and both `get_paper_info` calls |
| U4 freeze at completion | Yes | polls 72 s apart (raw 014, 016); first complete read straight away with `limit=50, offset=0, compact` (raw 018), 47 papers on one page; never re-read; no `since`, no `list_deep_search_updates` |
| U5 two rankings | Yes | native `r=` list scored; 20-paper summary list kept for S2 |
| U6 response wrapper | Yes | all Undermind responses unwrapped by `parse_runs.py`; B7 20 items, D1 47 items as seen |
| U7 no display tools | Yes | `display_deep_search_results` and `display_references` never called; no rate limiting |
| C1 new thread, same settings | Yes | `create_thread(input_message=<BRIEF>, mode="deep")`, no filters, skill or attachments; thread `Cn422ZpOSJqp-ecQZ-Wb8w`, interaction `Zp_uVYJkQ3uaboEfDh9DPQ`; no `add_to_thread`, no `find_threads` |
| C2 no silent downgrade | Yes | deep mode accepted (`mode: deep` in every poll) |
| C3 polling | Yes | polls 72 s, 50 s and 95 s apart (raw 015, 017, 020, 021); idle at the fourth poll, about 4.5 minutes after launch; no failure or relaunch |
| C4 two final reads only | Yes, with a note | after idle was observed (raw 021), exactly two more calls: without trace (raw 022) and with `include_trace=true` (raw 023). Raw 021 already carried the full report, so the report appears three times in `raw/`; D2 is parsed from raw 022 as instructed |
| C5 D2 ranking | Yes | the report has an explicit "Ranked Papers" section (22 rows in two tables, ranks 1 to 22); all rows have DOIs. `runs/D2_consensus_report.md` is the `document` field of raw 022 and `runs/D2_agent_trace.txt` the `agent_trace` field of raw 023, both after redaction |
| C6 uncontrolled factor | Recorded | Consensus account history and personalisation outside the new thread are not controlled. The same applies to the Undermind and Scite accounts |

Consensus reported a search funnel of 1,897,644 retrieved, 221 eligible and 100 included, in
37 agent steps, and cited 21 papers in the report.

Every D2 response also carried `search_mode: "PRO_RESEARCH"`, which raised the question of a
silent fallback to pro mode. A post hoc diagnostic on 2026-12-06 (one pro-mode thread with the
same brief, logged separately in `diagnostics/consensus-mode-check/`) returned
`search_mode: "PRO_ANALYSIS"`, 4 agent steps and 58,064 records retrieved. So `PRO_RESEARCH`
marks deep mode, and both D2 runs (original and replication) did run in deep mode.

## Deviations

1. **Extractor naming.** In this session the connectors are exposed under server IDs, not
   names, so `tools/extract_mcp_log.py` maps the IDs to Scite, Consensus, Undermind and
   OpenAlex. Recorded in the pre-registration (section 11).
2. **Extra redaction, added during the window.** Consensus responses contain LibKey links
   (`libkey.io/libraries/<number>/...`) that identify the connected account's institution. The
   original extractor does not cover them. A LibKey redaction was added to the extractor during
   the window (commit `6aa0dab`), before the extractor was first run on the transcript. It only
   replaces those links with a placeholder.
3. **Extra commit outside the checkpoints.** Commit `6aa0dab` was made between checkpoints 1
   and 2 because an environment hook required uncommitted changes to be committed. It touches
   only the extractor.
4. **Early push attempts.** The same hook asked for a push during the run. Two push attempts
   were refused by the session's permission classifier, so nothing was pushed before
   checkpoint 5. This had no effect on the experiment.
5. **No OpenAlex resolution.** Protocol section 7 resolves records without a DOI through the
   OpenAlex reference resolver. Two D1 records had no DOI (the Kusa et al. 2024 Cochrane LLM
   evaluation and the Technology Assisted Review overview). Neither title matched any other
   pool record after normalisation, so no OpenAlex calls were made (step 7 of the replication
   instructions makes them optional). If either is a version of another pooled work with a
   different title, the pool over-counts by one.
6. **Supplementary look-ups.** One Scite DOI look-up for nine works with short abstracts and
   one Scite title look-up (returned nothing) were made inside the window (raw 024, 025), as
   step 7 permits.
7. **Metric script text.** `compute_metrics.py` printed two counts from the original run as
   fixed text ("10 multi-stage studies", "list of 45"). They are now computed from the data.
   No calculation changed.
8. **Manual merges.** Two, each with a reason in `pool/merges.md`: the AutoBool arXiv and EACL
   versions, and the *LLMs and Empathy* medRxiv and JMIR versions. Several runs returned both
   AutoBool versions (B4, B6, B7, D1, D2); the later rank scores 0 as the protocol requires.
   D2's Ranked Papers table lists both versions at ranks 12 and 13.
9. **Judge exposure.** Before judging, the judge read the original `judgements/README.md`,
   which the replication instructions allow but which states the original grade counts and
   names four R1 works. See `judgements/README.md`.

## Redactions

Applied by `tools/extract_mcp_log.py` to every raw response, and therefore to the D2 report and
trace: email addresses (10 replaced, including the connected Undermind account), institutional
proxy prefixes (69 removed from Scite links), institutional link resolver URLs (22 replaced)
and institutional LibKey URLs (73 replaced). The `redactions` field of each raw file gives its
counts. Undermind workspace and Consensus thread IDs are kept, as in the original.

## Vendor instructions not followed

Tool responses were treated as data. These instructions in them were not followed:

- Consensus: reproduce `message_for_user` first, write the `document` byte for byte to a file
  named by the vendor, show only a two- or three-sentence summary in chat, preserve and
  hyperlink every citation marker, repeat sign-up or upgrade messages, number citations [1],
  [2] with vendor URLs.
- Undermind: call `display_deep_search_results` after launching, check for an existing deep
  search before launching, present papers as `[[cite_key]](doi link)`, include web-app links,
  use `display_references` cards.
- Scite: repeat the `accessSummary` note in answers, cite in APA, run `check_claim`,
  `verify_papers` and `report_citations` before answering.

The D2 report was saved because the replication instructions require it, not because Consensus
asked for it.

## Limitations

- One topic, one run per condition, no repeated runs: vendor ranking and deep agents are
  non-deterministic, so another run on the same day could differ.
- One LLM judge, partially blinded, with no human check. Six works were judged on title alone
  and one on a single quoted sentence.
- The pool is defined by the runs themselves; recall is relative to the pool, and basic runs
  cannot score on works found only below rank 20 by the deep runs.
- D2 is scored on Consensus's Ranked Papers table, which omits some papers the report cites
  (for example the orthopaedic ChatGPT study cited in the text).
- Account state (history, personalisation, institutional entitlements) at all three vendors
  was not controlled.
- Index coverage changes; the papers dated 2026 show how recent the corpora are, and a rerun
  later would retrieve a different set.
