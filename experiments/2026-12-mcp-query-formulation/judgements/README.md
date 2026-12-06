# Relevance judgements

`judgements.csv` holds one grade per pooled work (99 works): 28 at grade 2, 52 at grade 1,
19 at grade 0. Grades follow protocol section 8. They were committed before any metric was
computed.

## Who judged, and how

- Judge: Claude, in the session that ran the searches. Works were read from
  `pool/blind_pool.csv`, which has no run labels and is shuffled with a fixed seed.
  **Blinding is partial:** the judge had seen the result lists while running and parsing the
  searches, so it could recognise which service returned a paper.
- Evidence: title and abstract. Three works had no abstract and were judged on quoted
  passages from the Consensus report or a Scite abstract lookup (`pool/supplementary_evidence.json`).
  Five works were judged on title alone (marked `title only` in the `evidence` column).
- No grade has been checked by a human. **These are provisional LLM judgements.** To audit
  them, change the `grade` column and run `python tools/compute_metrics.py`; every metric is
  recomputed from this file.

## Decision rules added while judging

The protocol's grade definitions left five recurring cases open. These rules were written
while judging, before any metric was computed, and applied to every work they cover.

- **R1. Multi-stage studies.** If search-strategy generation is one of several systematic
  review stages evaluated together (for example search plus screening plus extraction), the
  work is grade 1, because its primary focus is the pipeline, not the search strategy.
  This is the most consequential rule: it puts some works that deep research agents ranked
  highly (for example MedRAGent, TrialMind, LEADS, and the orthopaedic ChatGPT study) at grade 1.
  A reader who wants these at grade 2 should change them and recompute.
- **R2. What counts as an LLM.** Generative large language models (GPT-class, LLaMA- or
  Mistral-class, and fine-tuned generative models such as BioGPT). BERT-style or other
  pre-trained encoders used for query formulation count as non-LLM methods (grade 1).
- **R3. Not literature searching.** LLM query generation for web search, retrieval-augmented
  generation or general IR benchmarks is grade 0 unless the work concerns searching the
  scholarly literature.
- **R4. Literature searching, but not for systematic reviews.** LLM-generated database
  search queries without a systematic review or evidence synthesis aim are grade 1.
- **R5. Commentaries and evidence summaries.** A short communication or evidence summary
  whose main subject is LLMs for systematic review search strategies is grade 2.
