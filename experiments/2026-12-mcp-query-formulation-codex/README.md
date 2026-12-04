# Codex replication of the MCP query formulation experiment

On 2026-12-04 UTC, OpenAI Codex (GPT-6) ran seven basic searches and two deep searches on
LLM-generated Boolean search strategies for systematic reviews. The basic searches returned
20 records each. Undermind's deep search returned 41 papers in native score order, and
Consensus's deep report explicitly ranked 22 papers. The 203 returned records resolved to
96 pooled works, of which 27 were judged directly relevant. [Protocol](PROTOCOL.md) ·
[Call log](LOG.md) · [Judgements](judgements/README.md) · [Full results](analysis/RESULTS.md)

## Results at rank 20

Precision and recall count only grade-2 works. Recall uses the 27 directly relevant
works in this pool, and nDCG uses gains 3, 1, and 0.

| Run | Condition | Relevant works | P@20 | R@20 | nDCG@20 |
|---|---|---:|---:|---:|---:|
| B1 | Scite Boolean | 4 | 0.20 | 0.148 | 0.449 |
| B2 | Scite keywords | 7 | 0.35 | 0.259 | 0.535 |
| B3 | Scite natural-language question | 6 | 0.30 | 0.222 | 0.451 |
| B4 | Consensus Boolean | 8 | 0.40 | 0.296 | 0.602 |
| B5 | Consensus keywords | 8 | 0.40 | 0.296 | 0.604 |
| B6 | Consensus natural-language question | 11 | 0.55 | 0.407 | 0.749 |
| B7 | Undermind hypothetical abstract | 13 | 0.65 | 0.481 | 0.822 |
| D1 | Undermind deep search | 19 | 0.95 | 0.704 | 0.978 |
| D2 | Consensus deep research | 18 | 0.90 | 0.667 | 0.946 |

Undermind's hypothetical abstract was the strongest basic run at rank 20. The two deep
searches together found 10 directly relevant works that the seven basic lists missed.
Undermind's deep list added six directly relevant works at ranks 21–30, reaching 25
of 27 for the full 41-paper list. Consensus's full 22-paper ranking contained 19 of 27.
[Metrics CSV](analysis/metrics.csv)

## Checkpoints

1. `c0d8d2d` froze the protocol and decision rules before the first search.
2. `b9dc5ea` archived tool responses, ranked lists, and the deduplicated pool.
3. `f656da7` committed provisional grades before computing any metrics.
4. The metrics and this README were committed before consulting the original results.
5. The post-hoc comparison was committed after both sets of results were available.

## Interface differences and deviations

- Scite's installed connector omitted the original `fields` parameter. The replication sent
  the exact frozen strings, `limit=20` and `offset=0`, and used the metadata returned by
  default. That payload included abstracts and excerpts and did not expose a relevance score.
- Consensus basic search accepted only `query`. Its default returned 20 papers per call.
  The parser read the primary JSON `papers` array in its returned order. It excluded the
  separate preview array of three papers.
- For completed Consensus thread reads, the connector returned lightweight structured
  metadata and a full text block. Both were archived. The parser used the full block and
  the two final reads supplied the saved report and trace.
- The D1 summary parser read the 20 cite keys from the live numbered list format. S2 uses
  that list as an exploratory sensitivity analysis. Primary D1 scores use the 41 native rows.
- The OpenAlex MCP reference resolver was unavailable. Two authenticated OpenAlex Works API
  title searches checked the two DOI-less records, one reference per call. One exact title
  match had no DOI and the other lookup gave no exact match. Both records retained title keys.
  The API credential was loaded from the workspace and excluded from the logged arguments.
- The D1 list was read 13.8 seconds after receipt of its completed status, with the first
  Consensus status poll in between. The first completed D1 list was frozen without a reread.
- Two Scite metadata calls covered eight works with absent or very short abstracts. Two works
  gained supplementary abstract text and Consensus passages. Six were judged on title alone.
  No full-text calls were made during grading. [Supplementary evidence](pool/supplementary_evidence.json)
- The reporting scripts calculate the replication-specific sensitivity sample sizes and
  write CSVs with LF line endings. The metrics, cutoffs, and duplicate scoring rules follow
  the frozen protocol.

## Deep search safeguards

| Safeguard | Outcome |
|---|---|
| U1, fresh workspace | Held. The new workspace listed no deep searches. |
| U2, launch once | Held. D1 was launched once. |
| U3, launch before paper calls | Held. D1 preceded B7 and all Undermind paper-information calls. |
| U4, freeze at completion | First completed list frozen. The 13.8-second interval included a Consensus status poll. No update tools or repeated list reads were used. |
| U5, separate rankings | Held. The native 41-paper ranking is primary and the 20-paper summary ranks are used for S2. |
| U6, preserve the response wrapper | Held. The Undermind result wrapper was archived and the parser verified 20 B7 and 41 D1 ranks. |
| U7, no display tools and retry on rate limit | Held. No display tools were called and no rate limit was returned. |
| C1, fresh deep thread | Held. A new thread was dispatched without structured filters, a skill, or attachments. |
| C2, preserve deep mode | Held. The dispatch and completed interaction both reported deep mode. |
| C3, polling interval and cutoff | Held. Status polls were spaced at least 30 seconds apart. Idle was observed about 4 minutes 15 seconds after dispatch. |
| C4, exactly two final reads | Held. After the idle status read, one report read and one trace read were made. |
| C5, report ranking | Held. The explicitly ranked table contained 22 rows, all retained. |
| C6, account effects | Account history and personalisation outside the new thread were uncontrolled. |

## Raw responses and redactions

The log records 27 calls, including four supplementary metadata calls. It reports the
UTF-8 size of the primary response field. Some model previews were shortened while the
complete connector payloads were saved. Across their saved fields, the archive redacted
10 email address occurrences, removed 134 institutional proxy prefixes, and replaced
40 institutional link resolver URLs. The saved Consensus report and trace were taken
from the redacted payload. [Raw calls](raw/) · [Report](runs/D2_consensus_report.md) ·
[Trace](runs/D2_agent_trace.txt)

Logged vendor messages included prompts to present links first, show research and
reference cards, follow rendering instructions, or fetch papers before citing them.
Retrieval calls and reporting followed the replication protocol.

## Limits

The experiment used one topic and one search per condition. The judged pool includes the
full deep lists and only the first 20 basic results, so pooled recall favors the deep
runs. The same LLM executed the searches, prepared the pool, and judged relevance from
a shuffled file with run labels removed. Blinding was partial and the provisional
grades have had no human check. These are descriptive retrieval results for this topic.
