# Relevance judgements (Opus replication)

`judgements.csv` holds one grade per pooled work (105 works): **28 at grade 2, 55 at grade 1,
22 at grade 0**. Grades follow `PROTOCOL.md` section 8, with decision rules R1 to R5 applied
from the start (section 11). They were committed before any metric was computed.

Columns: `work_id`, `grade`, `rule` (the decision rule that settled the grade, if any),
`note` (the reason in a few words), `evidence` (`abstract`, `supplementary` or `title only`),
`title`.

## Judge

- Claude Code session `session_018kVMo9Mf1heoNyS1LWDe63`, configured model `opus`,
  last served model reported as `claude-opus-5-5`. This session ran the searches, parsed the
  runs and built the pool, then judged.
- Works were read from `pool/blind_pool.csv` in its shuffled order (seed 20261204), which has
  no run labels.

## Blinding is partial

- The judge saw every result list while running, parsing and deduplicating the searches, so
  it could recognise which service returned many papers.
- Before judging, the judge had read the original run's `judgements/README.md` (allowed by the
  replication instructions). That file states the original grade counts (28 / 52 / 19 of 99)
  and names four works the original graded 1 under R1 (MedRAGent, TrialMind, LEADS, an
  orthopaedic ChatGPT study). The grade-2 count here (28) equals the original's; this may be
  coincidence, but it cannot be ruled out that knowing the original count influenced
  borderline calls.
- No other file of the original run's results was opened before this commit.

## Evidence and gaps

- 95 works were judged on the abstract returned by at least one service.
- 4 works were judged on supplementary evidence in `pool/supplementary_evidence.json`: Scite
  DOI look-up abstracts (PRESS 2015, Salvador-Oliván 2019, the relative-recall guide) and a
  passage quoted in the Consensus report (MeSH Suggester, one sentence only).
- 6 works were judged on title alone: *Future of Evidence Synthesis* (Mayo Clin Proc Digit
  Health 2024), *Search strategy formulation for systematic reviews: issues, challenges and
  opportunities* (2022), *Development of search strategies for systematic reviews in health
  using ChatGPT: a critical analysis* (2024), *A comparison of automatic Boolean query
  formulation for systematic reviews* (2020), *Large Language Models for Screening Search
  Results in Systematic Reviews: Are We There Yet?* (2025) and *Leveraging Cochrane
  Systematic Literature Reviews for Prospective Evaluation of Large Language Models* (2024).
  Grades on title alone are the least reliable.
- Full text was not read for any work.

## Rules applied

- R1 (multi-stage studies, grade 1): 8 works, including MedRAGent, the orthopaedic ChatGPT
  study, and several multi-agent or multi-task SR systems.
- R2 (what counts as an LLM): 4 works. Two MeSH or query-generation methods built on
  BERT-style or unspecified pre-trained language models were graded 1; BioGPT and BioT5
  (generative) were treated as LLMs (grade 2).
- R3 (not literature searching, grade 0): 5 works.
- R4 (literature searching without an SR aim, grade 1): 3 works.
- R5 (evidence summary, grade 2): 1 work.

## Borderline calls a reviewer may want to check

- W077 *A Collection of Systematic Reviews in Computer Science* (SR4CS): graded 2 because the
  collection is built for Boolean query generation and its baseline compares zero-shot LLM
  queries with expert queries; a stricter reading would make it grade 1 as a resource paper.
- W078 PICOT questions and search strategies (Nursing, 2024): graded 1 under R4; it compares
  LLM and expert database search strategies but for clinical questions, not stated as SR.
- W019 LLMs screening databases instead of the Cochrane RCT filter: graded 1, because the LLM
  screens records rather than generating a strategy.
- W091 *Can AI tools replace librarians in the systematic search process?*: graded 1, as it
  evaluates AI search tools rather than generated Boolean strategies.

These are **provisional LLM judgements** and no grade has been checked by a human. To audit
them, change the `grade` column and run `python tools/compute_metrics.py`.
