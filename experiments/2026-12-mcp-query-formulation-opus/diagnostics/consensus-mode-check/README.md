# Diagnostic: did the Consensus "deep" runs use deep mode? (POST HOC)

**Post hoc and outside the pre-registered protocol.** This was run on 2026-12-06, two days
after the experiment, after the replication's results and comparison were committed. It is not
part of any run, pool or metric.

## Question

In both D2 runs (original and replication), every Consensus response carried `mode: "deep"`
but also `search_mode: "PRO_RESEARCH"`. The second field raised the possibility that the runs
had silently used pro mode. The tool's own description says pro uses about 20 papers and
finishes in under a minute, and deep about 50 to 100 papers in 2 to 4 minutes. The D2 reports
cited only 25 and 21 papers.

## Method

One new Consensus thread with the identical D2 brief (`PROTOCOL.md` section 4), but
`mode="pro"`, no filters, no skill and no attachments. Then one `get_thread` read and one read
with `include_trace=true`. Window: 2026-12-06T08:52:07Z to 08:53:01Z. The calls were
extracted with `tools/extract_mcp_log.py`, with the same redactions, into `raw/` and `LOG.md`
in this folder. Thread `ivpkYxRVSauG33ojaEMLJw`, interaction `WVqAX-HGS_a-mJ-ihxIocQ`.

## Result

| Run | `mode` | `search_mode` | Agent steps | Funnel (retrieved / eligible / included) | Papers cited | Ranked rows | Report length (chars) | Duration |
|---|---|---|---|---|---|---|---|---|
| D2 deep, original | deep | `PRO_RESEARCH` | 38 | 1,882,327 / 226 / 25 | 25 | 25 | 43,148 | about 4 min |
| D2 deep, replication | deep | `PRO_RESEARCH` | 37 | 1,897,644 / 221 / 100 | 21 | 22 | 31,228 | about 4 min |
| Pro, this diagnostic | pro | **`PRO_ANALYSIS`** | 4 | 58,064 / 42 / 20 | 14 | 20 | 13,123 | under 40 s |

The pro dispatch also came back with a 5-second poll interval and a 180-second maximum wait,
against 20 seconds and 600 seconds for the deep dispatches. Its trace shows three searches and
one reading step, with no citation chasing. The deep traces show 37 to 38 steps, including
forward and backward citation searches.

## Conclusion

`search_mode` distinguishes the two modes: pro runs as `PRO_ANALYSIS` and deep as
`PRO_RESEARCH`. Both D2 runs therefore used **deep mode**; there was no silent downgrade, and
safeguard C2 held in substance as well as in label. The deep agent's small number of cited
papers (21 to 25) reflects how many it chose to cite in the report, not a pro-mode run. Its
search was about 30 times broader in retrieval and nine times longer in steps than pro mode's.

One caveat remains. This is one pro run on a different day (2026-12-06), so the comparison
shows the field's meaning and the scale difference, not exact pro-mode behaviour on the
experiment day.
