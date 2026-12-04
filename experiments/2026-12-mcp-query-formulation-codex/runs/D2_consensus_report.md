# Can large language models generate Boolean search strategies for systematic…

**Question:** Can large language models generate Boolean search strategies for systematic reviews as effectively as expert human searchers? Identify empirical evaluations and methodological studies of LLM-generated Boolean database search strategies for systematic reviews, including comparisons with expert or published human strategies and measurements of recall, precision and search quality. Include relevant studies regardless of whether results favour LLMs or humans. Provide a ranked list of relevant papers, most relevant first, with titles and DOIs where available, and summarise the evidence. Aim for at least 20 relevant papers if available; do not pad with irrelevant papers.

# No, **LLMs do not yet match expert human searchers** for **systematic review Boolean strategies**, though some newer pipelines are narrowing the gap.


The literature is not evenly split: most direct comparisons still favor expert or published human strategies on recall, controlled vocabulary use, and methodological quality, while LLMs often improve precision or speed. A smaller newer set of pipeline and training-heavy studies reports human-comparable or near-human retrieval under restricted benchmarks or hybrid workflows rather than fully autonomous zero-shot generation.
**Figure 1:** Consensus on LLM effectiveness versus expert Boolean searchers

## Bottom Line

Across direct empirical evaluations, large language models usually generate executable or partly useful Boolean search strategies, but they do not yet match expert human searchers for the high-recall, reproducible retrieval expected in systematic reviews [[1.1]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[2.1]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) [[3.1]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/) [[4.1]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[5.1]](https://consensus.app/papers/clark-barton-generative-artificial-intelligence-use-in-evidence/w:182a3495-3275-4bc4-8fee-284218d3756b/). The clearest recurring pattern is higher precision or narrower retrieval from LLM-generated strategies, paired with lower recall than human or published review strategies [[1.2]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.3]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[6.1]](https://consensus.app/papers/xie-huang-evaluating-large-language-models-for-query/w:6b3c6878-cf92-41cd-b2ae-94d26045eaad/) [[6.2]](https://consensus.app/papers/xie-huang-evaluating-large-language-models-for-query/w:6b3c6878-cf92-41cd-b2ae-94d26045eaad/). That trade-off can be acceptable for scoping or rapid reviews, but it is a liability for conventional systematic reviews, where missing eligible studies threatens validity [[1.4]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.5]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[3.2]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/) [[7.1]](https://consensus.app/papers/chelli-descamps-hallucination-rates-and-reference-accuracy-of/w:61a17512-37af-4138-aa61-0a150073a656/).

Some of the strongest newer retrieval studies show that specialized pipelines, reinforcement learning, guided prompting, seed-study conditioning, or synthetic-query training can approach or sometimes exceed specific human baselines on selected datasets [[8.1]](https://consensus.app/papers/wang-scells-autobool-reinforcementlearned-llm-for-effective/w:871cff4a-7dd1-4e9b-a842-6b6832fb884c/) [[9.1]](https://consensus.app/papers/wang-cao-accelerating-clinical-evidence-synthesis-with/w:7ff94013-5606-4e8e-900a-0078c8c79135/) [[10.1]](https://consensus.app/papers/wang-cao-a-foundation-model-for-humanai-collaboration-in/w:86373679-a5ff-4d8c-a8f4-70c591ac5fb5/) [[11.1]](https://consensus.app/papers/budau-ensan-fully-automated-scholarly-search-for-biomedical/w:dd4cac0a-e722-4ad0-b81d-3611ef78628b/). But these are not evidence that generic LLM prompting has solved search strategy design; they are evidence that carefully engineered systems can become competitive under benchmark conditions [[12.1]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[13.1]](https://consensus.app/papers/autobool-an-reinforcementlearning-trained-llm-for/w:2551a88b-265c-4319-9eb4-ce19a9e6604a/) [[11.2]](https://consensus.app/papers/budau-ensan-fully-automated-scholarly-search-for-biomedical/w:dd4cac0a-e722-4ad0-b81d-3611ef78628b/).

## Comparative Findings

| Evidence Strength | Claim |
|---|---|
| Evidence strength: Strong (8/10) | **Direct comparison studies usually find lower recall than human or published searches**, even when LLM queries are syntactically valid or qualitatively useful [[1.1]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[2.2]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) [[3.3]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/) [[4.1]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[14.1]](https://consensus.app/papers/reed-barnett-assessing-the-quality-of-biomedical-boolean-search/w:71e4dd2b-8dd2-4d3c-b292-6a0d8c5d39b2/) |
| Evidence strength: Moderate (7/10) | **Prompting, seed selection, and model choice strongly affect performance**, with guided or example-based approaches often outperforming simple zero-shot prompting [[1.6]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.7]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[12.2]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[15.1]](https://consensus.app/papers/chen-liu-medragent-an-automatic-literature-retrieval-and/w:03b1676f-46a5-42f0-94ed-9971095aeb1f/) [[16.1]](https://consensus.app/papers/yu-kincaide-an-empirical-study-evaluating-chatgpt-s/w:c978ae0f-ab19-4d78-84aa-45a8b9bd5769/) |
| Evidence strength: Moderate (5/10) | **Specialized or trained systems can approach human retrieval performance** on benchmarked tasks, but these results come from hybrid pipelines, synthetic supervision, or reinforcement learning rather than general-purpose out-of-the-box LLMs [[8.1]](https://consensus.app/papers/wang-scells-autobool-reinforcementlearned-llm-for-effective/w:871cff4a-7dd1-4e9b-a842-6b6832fb884c/) [[9.1]](https://consensus.app/papers/wang-cao-accelerating-clinical-evidence-synthesis-with/w:7ff94013-5606-4e8e-900a-0078c8c79135/) [[10.2]](https://consensus.app/papers/wang-cao-a-foundation-model-for-humanai-collaboration-in/w:86373679-a5ff-4d8c-a8f4-70c591ac5fb5/) [[11.1]](https://consensus.app/papers/budau-ensan-fully-automated-scholarly-search-for-biomedical/w:dd4cac0a-e722-4ad0-b81d-3611ef78628b/) |

**Figure 2:** Strength of evidence for main comparative claims

The strongest early benchmark paper found ChatGPT-generated PubMed Boolean queries achieved much higher precision than prior automatic baselines, but recall was markedly lower than original human-authored review queries on both CLEF and Seed collections [[1.8]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.2]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.1]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/). Its own conclusion was explicit that ChatGPT was better suited to rapid reviews than high-recall systematic reviews [[1.4]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.5]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/).

A later reproduction argued that much of the apparent disagreement in follow-up results reflected overlooked methodological details such as query validation and seed selection, and showed that newer models improved recall substantially relative to the 2023 results, though still generally below manual queries [[12.3]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[12.4]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[12.5]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/). That study still concluded that effectiveness remained model- and prompt-dependent and inconsistent enough to require careful optimization rather than routine deployment [[12.2]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[12.6]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[12.1]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/).

A librarian-centered fine-tuning study reached a more favorable middle ground: a Mistral-Instruct model trained on over 10,000 curated PROSPERO search queries achieved median sensitivity of 85% to 86%, but human PubMed queries in the evaluation set still had median sensitivity of 100% and lower number-needed-to-read than the model outputs [[2.3]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) [[2.2]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) [[2.4]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/). The accompanying interviews with eight experienced medical librarians judged the tool useful as a starting point or teaching aid, not as an unsupervised replacement for expert search design [[2.1]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) [[2.5]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) [[2.6]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/).

## Ranked Papers

Most relevant papers are those that directly evaluate LLM-generated Boolean search strategies against expert, published, or manual strategies, or that materially shape how such evaluations should be interpreted.

| Rank | Paper | Why It Matters | DOI |
|---|---|---|---|
| 1 | Can ChatGPT Write a Good Boolean Query for Systematic Review Literature Search? | First large-scale benchmark of ChatGPT Boolean generation and refinement on systematic review datasets [[1.9]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.10]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) | 10.1145/3539618.3591703 |
| 2 | Reassessing Large Language Model Boolean Query Generation for Systematic Reviews | Reproduction and extension showing effects of validation, seed choice, prompt format, and newer models [[12.7]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[12.8]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) | 10.1145/3726302.3730329 |
| 3 | Literature search sandbox: a large language model that generates search queries for systematic reviews | Fine-tuned open model plus librarian interviews; strongest direct human-comparator study in a library context [[2.7]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) [[2.2]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) | 10.1093/jamiaopen/ooae098 |
| 4 | A Reproducibility and Generalizability Study of Large Language Models for Query Generation | Important negative-to-mixed replication across GPT and open models; exposed reproducibility concerns [[17.1]](https://consensus.app/papers/staudinger-kusa-a-reproducibility-and-generalizability-study-of/w:ed137fa1-310b-43a5-9c54-b82d39599189/) [[17.2]](https://consensus.app/papers/staudinger-kusa-a-reproducibility-and-generalizability-study-of/w:ed137fa1-310b-43a5-9c54-b82d39599189/) | 10.1145/3673791.3698432 |
| 5 | Evaluating the utility of large language models in generating search strings for systematic reviews in anesthesiology | Direct comparison with original published strategies across 85 SRs; humans clearly superior [[3.3]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/) [[3.4]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/) | 10.1136/rapm-2024-106231 |
| 6 | Quality Evaluation of Generative AI–Based Search Strategies in Systematic Reviews and Comparison of Search Performance with Human Expert (Medical Librarian) | Explicit human-medical-librarian comparison using PRESS plus recall/precision across three databases [[4.2]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[4.1]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) | 10.69528/jkmla.2025.52.1.28 |
| 7 | Fully Automated Scholarly Search for Biomedical Systematic Literature Reviews | Reports a ChatGPT-based generative model that beats manual queries on several ranked metrics but not high-end recall [[11.1]](https://consensus.app/papers/budau-ensan-fully-automated-scholarly-search-for-biomedical/w:dd4cac0a-e722-4ad0-b81d-3611ef78628b/) [[11.3]](https://consensus.app/papers/budau-ensan-fully-automated-scholarly-search-for-biomedical/w:dd4cac0a-e722-4ad0-b81d-3611ef78628b/) | 10.1109/access.2024.3405529 |
| 8 | AutoBool: Reinforcement-Learned LLM for Effective Automatic Systematic Reviews Boolean Query Generation | Best evidence that training directly on retrieval objectives can narrow the gap to experts [[8.2]](https://consensus.app/papers/wang-scells-autobool-reinforcementlearned-llm-for-effective/w:871cff4a-7dd1-4e9b-a842-6b6832fb884c/) [[8.3]](https://consensus.app/papers/wang-scells-autobool-reinforcementlearned-llm-for-effective/w:871cff4a-7dd1-4e9b-a842-6b6832fb884c/) | 10.18653/v1/2026.eacl-long.68 |
| 9 | Chained Prompting for Better Systematic Review Search Strategies | Strong positive result for guided multi-step prompting, with average recall up to 0.90 on LEADSInstruct subset [[18.1]](https://consensus.app/papers/nasser-trad-chained-prompting-for-better-systematic-review/w:2a607f54-74f4-4d0a-813a-87b0d63d8b61/) [[18.2]](https://consensus.app/papers/nasser-trad-chained-prompting-for-better-systematic-review/w:2a607f54-74f4-4d0a-813a-87b0d63d8b61/) | 10.1109/fllm67465.2025.11391048 |
| 10 | Accelerating clinical evidence synthesis with large language models | Pipeline-based study search benchmark using human and GPT baselines; strong positive retrieval results [[9.2]](https://consensus.app/papers/wang-cao-accelerating-clinical-evidence-synthesis-with/w:7ff94013-5606-4e8e-900a-0078c8c79135/) [[9.1]](https://consensus.app/papers/wang-cao-accelerating-clinical-evidence-synthesis-with/w:7ff94013-5606-4e8e-900a-0078c8c79135/) | 10.1038/s41746-025-01840-7 |
| 11 | A foundation model for human-AI collaboration in medical literature mining | Large-scale specialized model with >10,000 SR test tasks and synthetic-query generation validated by recall [[10.3]](https://consensus.app/papers/wang-cao-a-foundation-model-for-humanai-collaboration-in/w:86373679-a5ff-4d8c-a8f4-70c591ac5fb5/) [[10.2]](https://consensus.app/papers/wang-cao-a-foundation-model-for-humanai-collaboration-in/w:86373679-a5ff-4d8c-a8f4-70c591ac5fb5/) | 10.1038/s41467-025-62058-5 |
| 12 | Ability of ChatGPT to Generate Systematic Review Search Strategies Compared to a Published Search Strategy | Direct single-review comparison against published Medline Ovid strategy [[19.1]](https://consensus.app/papers/bourgeois-ellingson-ability-of-chatgpt-to-generate-systematic-review/w:be94d95a-9b5f-419f-ab5f-3efcbf21b700/) [[19.2]](https://consensus.app/papers/bourgeois-ellingson-ability-of-chatgpt-to-generate-systematic-review/w:be94d95a-9b5f-419f-ab5f-3efcbf21b700/) | 10.1080/02763869.2025.2537075 |
| 13 | Assessing the Quality of Biomedical Boolean Search Strings Generated by Prompted and Unprompted Models Using ChatGPT: A Pilot Study | PubMed overlap analysis showing low average agreement with published searches and high variability [[14.1]](https://consensus.app/papers/reed-barnett-assessing-the-quality-of-biomedical-boolean-search/w:71e4dd2b-8dd2-4d3c-b292-6a0d8c5d39b2/) [[14.2]](https://consensus.app/papers/reed-barnett-assessing-the-quality-of-biomedical-boolean-search/w:71e4dd2b-8dd2-4d3c-b292-6a0d8c5d39b2/) | 10.1080/02763869.2024.2440848 |
| 14 | Human vs. machine in medical search strategy development: a comparative evaluation of ChatGPT-4.1 | PRESS-based expert comparison showing correct syntax but weaker subject headings and text-word coverage [[20.1]](https://consensus.app/papers/walz-human-vs-machine-in-medical-search-strategy/w:9fdaa152-b478-4d7e-98c1-479ab322f674/) [[20.2]](https://consensus.app/papers/walz-human-vs-machine-in-medical-search-strategy/w:9fdaa152-b478-4d7e-98c1-479ab322f674/) | 10.32384/jeahil21697 |
| 15 | An Empirical Study Evaluating ChatGPT's Performance in Generating Search Strategies for Systematic Reviews | PRESS-based comparison of ChatGPT-3.5 versus 4 with librarian judgment [[16.2]](https://consensus.app/papers/yu-kincaide-an-empirical-study-evaluating-chatgpt-s/w:c978ae0f-ab19-4d78-84aa-45a8b9bd5769/) [[16.1]](https://consensus.app/papers/yu-kincaide-an-empirical-study-evaluating-chatgpt-s/w:c978ae0f-ab19-4d78-84aa-45a8b9bd5769/) | 10.1002/pra2.1039 |
| 16 | Exploring the use of generative artificial intelligence in systematic searching: A comparative case study of a human librarian, ChatGPT-4 and ChatGPT-4 Turbo | Human librarian versus general and customized ChatGPT approaches; useful on term expansion, not full replacement [[21.1]](https://consensus.app/papers/chen-feng-exploring-the-use-of-generative-artificial/w:45f60201-3c8c-49b8-a96a-310258b9016f/) [[21.2]](https://consensus.app/papers/chen-feng-exploring-the-use-of-generative-artificial/w:45f60201-3c8c-49b8-a96a-310258b9016f/) | 10.1177/03400352241263532 |
| 17 | Development of search strategies for systematic reviews in health using ChatGPT: a critical analysis | Early methodological critique frequently cited in later empirical work for controlled-vocabulary and reliability problems [[17.3]](https://consensus.app/papers/staudinger-kusa-a-reproducibility-and-generalizability-study-of/w:ed137fa1-310b-43a5-9c54-b82d39599189/) [[17.4]](https://consensus.app/papers/staudinger-kusa-a-reproducibility-and-generalizability-study-of/w:ed137fa1-310b-43a5-9c54-b82d39599189/) | 10.1186/s12967-023-04371-5 |
| 18 | Evaluating Large Language Models for Query Refinement in Systematic Review Retrieval of Traditional Chinese Medicine | Direct manual-query comparator for multilingual query refinement with recall/precision/F1 outcomes [[6.3]](https://consensus.app/papers/xie-huang-evaluating-large-language-models-for-query/w:6b3c6878-cf92-41cd-b2ae-94d26045eaad/) [[6.2]](https://consensus.app/papers/xie-huang-evaluating-large-language-models-for-query/w:6b3c6878-cf92-41cd-b2ae-94d26045eaad/) | 10.2174/0115748936492177260915061800 |
| 19 | Enhancing search strategies for systematic reviews on drug Harms: An evaluation of the utility of ChatGPT in error detection and keyword generation | Focused methodological study of omission detection and keyword recovery rather than full search replacement [[22.1]](https://consensus.app/papers/gitman-maxwell-enhancing-search-strategies-for-systematic-reviews/w:1c4ea8ff-63d8-45c1-b5f9-93a6d4f1087a/) [[22.2]](https://consensus.app/papers/gitman-maxwell-enhancing-search-strategies-for-systematic-reviews/w:1c4ea8ff-63d8-45c1-b5f9-93a6d4f1087a/) | 10.1016/j.compbiomed.2025.110464 |
| 20 | Evidence-based advanced prompt engineering in nursing research: quality analysis of ChatGPT-generated Boolean search query | Prompt/model comparison study emphasizing variability and limited accuracy assessment [[23.1]](https://consensus.app/papers/gotlib-cieślak-evidencebased-advanced-prompt-engineeringin/w:b662c4fe-3da5-4752-9f34-56012c192ab5/) [[23.2]](https://consensus.app/papers/gotlib-cieślak-evidencebased-advanced-prompt-engineeringin/w:b662c4fe-3da5-4752-9f34-56012c192ab5/) | 10.12923/pielxxiw-2025-0002 |
| 21 | AI-assisted search strategy construction with step-by-step instructions to execute and manage searches across major databases | Practical prompt-template paper showing syntax-feasible outputs, but only small pilot evaluation [[24.1]](https://consensus.app/papers/yadav-trushna-aiassisted-search-strategy-construction-with/w:3fc860fa-2c7a-4d3e-a9fe-cfa68d43fdcc/) [[24.2]](https://consensus.app/papers/yadav-trushna-aiassisted-search-strategy-construction-with/w:3fc860fa-2c7a-4d3e-a9fe-cfa68d43fdcc/) | 10.1080/02763869.2025.2595567 |
| 22 | Comparing LLMs and Proposing an ML-Based Approach for Search String Generation in Systematic Literature Reviews | Software-engineering domain methodological framework for evaluating search string generation quality and reproducibility [[25.1]](https://consensus.app/papers/marassi-pereira-comparing-llms-and-proposing-an-mlbased-approach/w:9c50a1fc-a968-40a3-b530-f8f569d02ebf/) [[25.2]](https://consensus.app/papers/marassi-pereira-comparing-llms-and-proposing-an-mlbased-approach/w:9c50a1fc-a968-40a3-b530-f8f569d02ebf/) | 10.5753/sbes.2025.11612 |

**Figure 3:** Ranked direct evaluations and methodological studies

## What the Metrics Show

The direct retrieval studies do not all use the same endpoint, and that matters. The strongest biomedical benchmark studies use recall, precision, F-measures, or sensitivity against included-study gold standards, which is the right frame for the user’s question [[1.11]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[12.9]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[15.2]](https://consensus.app/papers/chen-liu-medragent-an-automatic-literature-retrieval-and/w:03b1676f-46a5-42f0-94ed-9971095aeb1f/) [[6.4]](https://consensus.app/papers/xie-huang-evaluating-large-language-models-for-query/w:6b3c6878-cf92-41cd-b2ae-94d26045eaad/). Other studies use PRESS quality ratings, overlap with published results, or expert qualitative appraisal, which is still informative but not equivalent to a recall benchmark [[4.2]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[16.3]](https://consensus.app/papers/yu-kincaide-an-empirical-study-evaluating-chatgpt-s/w:c978ae0f-ab19-4d78-84aa-45a8b9bd5769/) [[20.1]](https://consensus.app/papers/walz-human-vs-machine-in-medical-search-strategy/w:9fdaa152-b478-4d7e-98c1-479ab322f674/) [[14.3]](https://consensus.app/papers/reed-barnett-assessing-the-quality-of-biomedical-boolean-search/w:71e4dd2b-8dd2-4d3c-b292-6a0d8c5d39b2/).

A compact summary of quantitative results from the most directly comparable studies:

| Study | Comparator | Main Retrieval Finding | Interpretation |
|---|---|---|---|
| Wang 2023 | Human original + automatic baselines | Higher precision, lower recall than human originals; q4 recall 0.5035 on CLEF vs original 0.8317 [[1.8]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.1]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) | Useful but recall-limited |
| Wang 2025 reassessment | Manual queries | Recall gap shrank to ~15% for best newer models on average, still below manual [[12.4]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) | Improved, not equivalent |
| Adam 2024 | Human PubMed searches | Model median sensitivity 85-86% vs human 100%; NNR worse than human [[2.3]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) [[2.2]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) | Good draft aid, not replacement |
| De Cassai 2025 | Original published search strings | Original retrieval 65%; best LLM 24%; ChatGPT 4o 6% [[3.3]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/) [[3.4]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/) | Humans clearly better |
| Park 2025 | Medical librarian | Human sensitivity 54.7%; Gemini 49.6%; ChatGPT-5 46.8%; all precision <1% [[4.1]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[4.3]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) | Nearer, but librarian still best |
| Xie 2026 | Manual TCM queries | Higher precision/F1 in many settings, but recall generally lower; recall 0.081-0.310 [[6.2]](https://consensus.app/papers/xie-huang-evaluating-large-language-models-for-query/w:6b3c6878-cf92-41cd-b2ae-94d26045eaad/) [[6.5]](https://consensus.app/papers/xie-huang-evaluating-large-language-models-for-query/w:6b3c6878-cf92-41cd-b2ae-94d26045eaad/) | Precision gains do not solve recall |
| Budau & Ensan 2024 | Manual queries | Generative model beat manual on ranked metrics at top cutoffs, but fell short on Recall@1000 [[11.1]](https://consensus.app/papers/budau-ensan-fully-automated-scholarly-search-for-biomedical/w:dd4cac0a-e722-4ad0-b81d-3611ef78628b/) | Competitive early ranking, weaker exhaustive recall |
| TrialMind 2025 | Human keyword baseline | Search recall 0.711-0.834 vs human baseline 0.138-0.232 [[9.1]](https://consensus.app/papers/wang-cao-accelerating-clinical-evidence-synthesis-with/w:7ff94013-5606-4e8e-900a-0078c8c79135/) | Strong pipeline result, but not a librarian head-to-head |

**Figure 4:** Quantitative findings from direct comparative retrieval studies

Across studies, recall is the central bottleneck. Even positive papers that favor LLMs usually do so on precision, workload, or early-ranked effectiveness rather than exhaustive retrieval of all known relevant studies [[1.2]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[6.6]](https://consensus.app/papers/xie-huang-evaluating-large-language-models-for-query/w:6b3c6878-cf92-41cd-b2ae-94d26045eaad/) [[11.1]](https://consensus.app/papers/budau-ensan-fully-automated-scholarly-search-for-biomedical/w:dd4cac0a-e722-4ad0-b81d-3611ef78628b/). This is consistent with broader reviews of GenAI in evidence synthesis, which report that search-stage tools still miss a large share of studies and perform best when humans remain in the loop [[26.1]](https://consensus.app/papers/fleurence-qureshı-the-use-of-generative-artificial-intelligence-in/w:d630e445-f0f5-4678-b435-cd3dd5b0ec1f/) [[27.1]](https://consensus.app/papers/fleurence-qureshı-generative-artificial-intelligence-for-systematic/w:40adae4c-85c8-45e4-9b75-57fc37fd7bf6/) [[5.1]](https://consensus.app/papers/clark-barton-generative-artificial-intelligence-use-in-evidence/w:182a3495-3275-4bc4-8fee-284218d3756b/) [[28.1]](https://consensus.app/papers/adam-davies-artificial-intelligence-tools-for-evidence/w:19ee07bd-1d91-4095-8d18-d64a51b2e6d6/).

## Why Performance Varies

Prompting strategy has large effects. Example-based prompts improved recall over simpler prompts in the 2023 benchmark, and guided multi-step prompting often beat one-shot generation when good seed studies were available [[1.12]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.13]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[12.10]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/). Chained prompting and structured decomposition can raise recall much further in newer work, including average recall around 0.87 to 0.90 on one benchmark subset [[18.2]](https://consensus.app/papers/nasser-trad-chained-prompting-for-better-systematic-review/w:2a607f54-74f4-4d0a-813a-87b0d63d8b61/) [[18.3]](https://consensus.app/papers/nasser-trad-chained-prompting-for-better-systematic-review/w:2a607f54-74f4-4d0a-813a-87b0d63d8b61/).

Model choice also matters substantially. In the 2025 reassessment, o1 generally produced the highest recall among tested general models, while some models such as GPT-4 performed very poorly on recall for this task [[12.11]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[12.12]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/). Later evaluation papers similarly report that newer generations outperform older ones, but still need oversight because improvements are uneven across tasks and topics [[29.1]](https://consensus.app/papers/laignelot-martin-large-language-models-show-promising-performance/w:960441ec-2858-46f1-9389-49ca3c8af497/) [[30.1]](https://consensus.app/papers/looareesuwan-ponthongmak-artificial-intelligencedriven-study-selection-in/w:8d9e2725-8048-4cd0-a4fa-59fff2805ac7/).

Methodological quality of the evaluation matters too. Query validation was a major source of disagreement between the original Wang study and the Staudinger reproduction, because malformed or non-executable queries can collapse retrieval performance if left unfiltered [[12.3]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[12.13]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[12.8]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/). Prospective evaluation remains an open need because current retrospective benchmarks risk train-test leakage from public systematic reviews appearing in model training data [[1.14]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[12.14]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[31.1]](https://consensus.app/papers/kusa-scells-leveraging-cochrane-systematic-literature-reviews/w:30bd5ba1-c518-4358-a561-67b3f887b39c/).

A separate recurring failure mode is controlled vocabulary. The original benchmark found that 55% or more of generated MeSH terms were invalid, and later librarian-centered and qualitative studies repeatedly note weakness in subject headings, thesaurus relationships, and database-specific syntax [[1.15]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.16]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[4.4]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[20.3]](https://consensus.app/papers/walz-human-vs-machine-in-medical-search-strategy/w:9fdaa152-b478-4d7e-98c1-479ab322f674/). That failure matters because expert search quality depends on exactly those controlled-vocabulary decisions highlighted in PRESS and librarian practice standards [[32.1]](https://consensus.app/papers/mcgowan-sampson-press-peer-review-of-electronic-search-strategies/w:c19a36dc-0f8f-4897-bece-b275364bbf59/) [[33.1]](https://consensus.app/papers/bramer-jonge-a-systematic-approach-to-searching-an-efficient/w:bc866069-029f-42f0-b818-e9e3692f413b/).

## Methodological Context

Several methodological papers clarify what “effective as humans” should mean here. Expert searchers are not judged only by whether a query runs; they are judged by transparent translation of the review question, appropriate Boolean logic, controlled-vocabulary use, text-word completeness, syntax, and defensible limits, as formalized in PRESS [[32.2]](https://consensus.app/papers/mcgowan-sampson-press-peer-review-of-electronic-search-strategies/w:c19a36dc-0f8f-4897-bece-b275364bbf59/) [[32.1]](https://consensus.app/papers/mcgowan-sampson-press-peer-review-of-electronic-search-strategies/w:c19a36dc-0f8f-4897-bece-b275364bbf59/). Human search strategy construction is complex precisely because systematic reviews prioritize sensitivity and reproducibility over convenience [[33.2]](https://consensus.app/papers/bramer-jonge-a-systematic-approach-to-searching-an-efficient/w:bc866069-029f-42f0-b818-e9e3692f413b/) [[34.1]](https://consensus.app/papers/wang-scells-from-little-things-big-things-grow-a-collection/w:380f47a8-8bfb-4d2f-a59f-f77ae0857b4a/) [[35.1]](https://consensus.app/papers/scells-schlatt-smooth-operators-for-effective-systematic-review/w:999750e6-5cb0-4d38-8b63-24dbd0ffc57d/).

That standard explains why some apparently positive LLM findings still stop short of human equivalence. A strategy can retrieve many relevant papers, yet still be too brittle, too narrow, too unstable, or too dependent on post-hoc correction to qualify as expert-level systematic review searching [[1.17]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[2.8]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) [[20.4]](https://consensus.app/papers/walz-human-vs-machine-in-medical-search-strategy/w:9fdaa152-b478-4d7e-98c1-479ab322f674/). The best evidence summaries therefore converge on augmentation rather than replacement: LLMs can help propose terms, draft a structure, detect omissions, or support refinement, but autonomous deployment is not supported [[4.5]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[26.2]](https://consensus.app/papers/fleurence-qureshı-the-use-of-generative-artificial-intelligence-in/w:d630e445-f0f5-4678-b435-cd3dd5b0ec1f/) [[27.2]](https://consensus.app/papers/fleurence-qureshı-generative-artificial-intelligence-for-systematic/w:40adae4c-85c8-45e4-9b75-57fc37fd7bf6/) [[5.2]](https://consensus.app/papers/clark-barton-generative-artificial-intelligence-use-in-evidence/w:182a3495-3275-4bc4-8fee-284218d3756b/).

Other relevant methodological work suggests where LLMs may fit best. ChatGPT can help recover omitted keywords in drug-harms reviews, recreating 49% of omitted keywords by strict matching and 71% by semantic matching [[22.3]](https://consensus.app/papers/gitman-maxwell-enhancing-search-strategies-for-systematic-reviews/w:1c4ea8ff-63d8-45c1-b5f9-93a6d4f1087a/) [[22.2]](https://consensus.app/papers/gitman-maxwell-enhancing-search-strategies-for-systematic-reviews/w:1c4ea8ff-63d8-45c1-b5f9-93a6d4f1087a/). Practical prompt-template papers show that AI can produce syntactically runnable strategies from user-supplied keyword lists, but such pilots do not establish expert-level retrieval quality [[24.1]](https://consensus.app/papers/yadav-trushna-aiassisted-search-strategy-construction-with/w:3fc860fa-2c7a-4d3e-a9fe-cfa68d43fdcc/) [[24.2]](https://consensus.app/papers/yadav-trushna-aiassisted-search-strategy-construction-with/w:3fc860fa-2c7a-4d3e-a9fe-cfa68d43fdcc/).

Another live methodological question is whether Boolean query generation should remain the main target at all. Some newer studies instead let LLMs screen large database outputs directly, and one RCT-filtering study found GPT-4o-mini screening all PubMed diabetes records achieved 100% sensitivity and 85.9% specificity, outperforming the Cochrane highly sensitive search on that task [[36.1]](https://consensus.app/papers/tran-graña-using-large-language-models-to-directly-screen/w:505cc906-358e-4184-baa7-f39d12272862/) [[36.2]](https://consensus.app/papers/tran-graña-using-large-language-models-to-directly-screen/w:505cc906-358e-4184-baa7-f39d12272862/) [[36.3]](https://consensus.app/papers/tran-graña-using-large-language-models-to-directly-screen/w:505cc906-358e-4184-baa7-f39d12272862/). That does not answer the Boolean-query question directly, but it suggests that future evidence-synthesis workflows may shift from perfecting rigid queries toward combining simpler retrieval with LLM screening [[36.4]](https://consensus.app/papers/tran-graña-using-large-language-models-to-directly-screen/w:505cc906-358e-4184-baa7-f39d12272862/) [[36.5]](https://consensus.app/papers/tran-graña-using-large-language-models-to-directly-screen/w:505cc906-358e-4184-baa7-f39d12272862/).

## Interpretation and Open Questions

The most defensible answer is that LLMs can generate Boolean search strategies for systematic reviews, but not yet as effectively as expert human searchers in the general case. Direct head-to-head studies usually show lower recall, weaker controlled-vocabulary handling, higher variability, or heavier dependence on expert correction than human or published strategies [[1.1]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[2.4]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) [[3.1]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/) [[4.4]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[14.4]](https://consensus.app/papers/reed-barnett-assessing-the-quality-of-biomedical-boolean-search/w:71e4dd2b-8dd2-4d3c-b292-6a0d8c5d39b2/). The exception is not generic ChatGPT-style prompting, but increasingly specialized systems that use better prompts, seed studies, training data, retrieval feedback, or reinforcement learning [[8.1]](https://consensus.app/papers/wang-scells-autobool-reinforcementlearned-llm-for-effective/w:871cff4a-7dd1-4e9b-a842-6b6832fb884c/) [[9.3]](https://consensus.app/papers/wang-cao-accelerating-clinical-evidence-synthesis-with/w:7ff94013-5606-4e8e-900a-0078c8c79135/) [[10.4]](https://consensus.app/papers/wang-cao-a-foundation-model-for-humanai-collaboration-in/w:86373679-a5ff-4d8c-a8f4-70c591ac5fb5/).

The single most important shift in this literature is from asking whether a general-purpose LLM can write a good Boolean query from a review title to building retrieval-optimized, domain-specific, human-in-the-loop systems that learn from systematic review corpora and search feedback [[1.18]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[8.2]](https://consensus.app/papers/wang-scells-autobool-reinforcementlearned-llm-for-effective/w:871cff4a-7dd1-4e9b-a842-6b6832fb884c/) [[10.5]](https://consensus.app/papers/wang-cao-a-foundation-model-for-humanai-collaboration-in/w:86373679-a5ff-4d8c-a8f4-70c591ac5fb5/). The single biggest open question is whether these stronger systems will still perform prospectively, without training-data leakage and across diverse databases, topics, and librarian-quality benchmarks designed for true high-recall review practice [[12.14]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[31.2]](https://consensus.app/papers/kusa-scells-leveraging-cochrane-systematic-literature-reviews/w:30bd5ba1-c518-4358-a561-67b3f887b39c/) [[4.6]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/).

In short, large language models can assist and sometimes substantially improve Boolean search strategy generation, but the current evidence does not support the claim that they generally match expert human searchers for systematic review search quality.
 
_These search results were found and analyzed using Consensus, an AI-powered search engine for research. Try it at https://consensus.app. © 2026 Consensus NLP, Inc. Personal, non-commercial use only; redistribution requires copyright holders’ consent._
 
## References
 
`1.` Wang S, Scells H, Koopman B, Zuccon G. Can ChatGPT Write a Good Boolean Query for Systematic Review Literature Search?. *International ACM SIGIR Conference on Research and Development in Information Retrieval (SIGIR).* 2023. doi:10.1145/3539618.3591703
 
> [1.1] All the ChatGPT generated queries obtain a lower recall than the baseline methods, suggesting that ChatGPT generated queries may be not suitable for high-recall retrieval, but rather best suited when time is limited; e.g., for rapid reviews [40]. (Results)
 
> [1.2] 4. The results indicate that queries generated from ChatGPT generally obtain a higher precision compared to the current-state-of-the-art automatic query formulation methods, with a trade off of lower recall. (Results)
 
> [1.3] In terms of automatic query formulation, our results indicate that the use of ChatGPT compares favourably with the current state-of-the-art automated Boolean query generation methods in terms of precision, at the expenses of a lower recall. (Discussion)
 
> [1.4] The ability of ChatGPT to follow complex instructions and generate queries with high precision makes it a valuable tool for researchers conducting systematic reviews, particularly for rapid reviews where time is a constraint and often trading-off higher precision for lower recall is acceptable. (Abstract)
 
> [1.5] High recall is often a key requirement for traditional systematic reviews and thus ChatGPT may not be well suited in these settings. (Discussion)
 
> [1.6] Overall, our findings indicate that including a high quality systematic review query example in the prompt is crucial, while the level of detail in the task description may not have a significant impact. (Results)
 
> [1.7] Our results show that guided prompts lead to higher effectiveness than single prompt strategies: improvements are observed for both precision and recall. (Discussion)
 
> [1.8] 8 • Shuai Wang, Harrisen Scells, Guido Zuccon, and Bevan Koopman Prompts Precision F1 F3 Recall CLEF Baselines Original 0.0207∗ 0.0290∗ 0.0481∗ 0.8317∗ Conceptual 0.0015∗ 0.0027∗ 0.0101∗ 0.6997∗ Objective 0.0002∗ 0.0005∗ 0.0023∗ 0.9128∗ Simple q1 0.0543 0.0500 0.0590 0.1293 ∗ Detailed q2 0.1166 0.0654 0.0696 0.1310 ∗q3 0.0844 0.0443 0.0497 ∗ 0.1175∗ With Example q4 0.0752 0.0642 0.0847 0.5035q5 0.0958 0.0717 0.0844 0.3335 ∗ SC Baselines Original 0.0367 0.0651∗ 0.1099∗ 0.7366∗ Conceptual 0.0018 0.4138 Objective 0.0057 0.5192 Simple q1 0.0501 0.0274 0.0298 0.0528 Detailed q2 0.0983 0.0310 0.0278 0.0394 ∗q3 0.0730 0.0329 0.0329 0.0519 With Example q4 0.0283 0.0274 0.0374 0.1290q5 0.0188 0.0193 0.0271 0.0785 Table 4. (Results)
 
> [1.9] To our knowledge, this is the first such attempt to comprehensively evaluate the effectiveness of using ChatGPT for creating Boolean queries. (Introduction)
 
> [1.10] Queries generated by ChatGPT obtained higher precision but lowered recall compared to the queries generated by the current state-of-the-art automatic query formulation methods. (Conclusion)
 
> [1.11] We then used set-based measures such as precision, f-measure, and recall to assess the retrieved PubMed IDs using the abstract-level relevant assessment in the collection. (Methods)
 
> [1.12] However, we found that prompts that include a high quality systematic review topic as example are able to significantly outperform those without, shown as a consistently higher F_1, F_3 and recall. (Results)
 
> [1.13] 5.3 Guided Prompt Query Formulation The result of guided prompt query formulation from Table 7 shows that if using well-chosen seed study, queries generated from guided prompt are more effective than single prompt queries. (Results)
 
> [1.14] Therefore, we do acknowledge that ChatGPT may have already seen the original queries for the systematic review topics in our test collection during model training and this might impact the effectiveness of the queries ChatGPT generated. (Body)
 
> [1.15] For the best performing prompt for query formulation, on average three MeSH Terms were generated, and 55% of the MeSH Terms generated were not in the MeSH vocabulary. (Results)
 
> [1.16] 55% and over of the MeSH terms generated by ChatGPT are actually not in the MeSH vocabulary, and thus are incorrect. (Discussion)
 
> [1.17] The second caveat refers to the results showed in Figures 1- 4, which highlight that if multiple generations are performed with ChatGPT for the same prompt, different queries are generated – and their effectiveness can largely differ. (Discussion)
 
> [1.18] This paper investigates how to use ChatGPT to construct high-quality systematic review Boolean queries effectively. (Introduction)
 
`2.` Adam GP, DeYoung J, Paul A, et al. Literature search sandbox: a large language model that generates search queries for systematic reviews. *JAMIA Open.* 2024;7:ooae098-ooae098. doi:10.1093/jamiaopen/ooae098 · [Access through your institution](https://libkey.io/libraries/646/articles/629098122/full-text-file?utm_source=api_3508&allow_speedbump=true)
 
> [2.1] The interviews suggested that the models lack both the necessary sensitivity and precision to be used without scrutiny but could be useful for topic scoping or as initial queries to be refined. (Abstract)
 
> [2.2] Sensitivity, % Precision, % NNR, N Word count, N Failed queries, N (%)b Overall Human querya 100 (88-100) 0.17 (0.03-0.62) 580 (161-3466) 144 (96-240) 0 (0%) Mistral-Instruct-7b trained on title and key questions query 86 (51-100) 0.11 (0.03-0.58) 908 (171-3906) 66 (49-83) 2 (3%) Mistral-Instruct-7b trained on title only query 85 (40-100) 0.08 (0.02-0.49) 1206 (205-5810) 71 (55-83) 1 (2%) Wang data Human querya 91.29 (84.29-100) 0.19 (0.03-0.74) 526 (135-3553) 120 (84-208) 0 (0%) Mistral-Instruct-7b trained on title and key questions query 69.23 (40.94-99.74) 0.07 (0.02-0.65) 1477 (155-4689) 65 (44-74) 2 (3%) Mistral-Instruct-7b trained on title only query 58.33 (38.34-100) 0.06 (0.01-0.87) 1653 (115-7031) 67 (52-76) 1 (2%) Adam data Human querya 100 (100-100) 0.17 (0.12-0.35) 590 (282-836) 230 (116-304) 0 (0%) Mistral-Instruct-7b trained on title and key questions query 91.83 (68.09-100) 0.15 (0.03-0.53) 661 (188-3226) 70 (57-84) 0 (0%) Mistral-Instruct-7b trained on title only query 88.16 (69.93-99.75) 0.30 (0.02-0.44) 331 (227-4588) 70 (56-90) 0 (0%) All measures median (IQR), except where explicitly noted. (Results)
 
> [2.3] Results: The model-generated search queries had median sensitivity of 85% (interquartile range [IQR] 40%-100%) and number needed to read of 1206 citations (IQR 205-5810). (Abstract)
 
> [2.4] The model-generated queries yielded moderate sensitivity but are not ready for unaudited use in searches where the goal is to include all eligible studies. (Discussion)
 
> [2.5] There were 3 takeaways from the 5 themes: First, the queries developed are sensitive enough to be a good starting place in the search development process for systematic reviews. (Results)
 
> [2.6] Although none of the interviewed librarians felt that this query tool was ready to be incorporated into their current workflows, they had useful suggestions for future development based on their expertise in designing search queries and teaching others to do so. (Conclusion)
 
> [2.7] We evaluated the models quantitatively using an evaluation dataset of 57 SRs and qualitatively through semi-structured interviews with 8 experienced medical librarians. (Abstract)
 
> [2.8] They lack both the necessary sensitivity and pre- cision to be used without scrutiny. (Results)
 
`3.` De Cassai A, Dost B, Karapınar YE, et al. Evaluating the utility of large language models in generating search strings for systematic reviews in anesthesiology: a comparative analysis of top-ranked journals. *Regional Anesthesia & Pain Medicine.* 2025;51:554-557. doi:10.1136/rapm-2024-106231 · [Access through your institution]([institutional link resolver URL removed])
 
> [3.1] The primary finding was that the original search strings demonstrated a significantly higher retrieval rate. (Body)
 
> [3.2] The quality of the database search strategy is a foundational element of an SR search plan, with sensitivity, or recall, being its most critical aspect. (Body)
 
> [3.3] The original search string used by the PubMed retrieved studies achieved a significantly higher retrieval rate of 65% (43%–81%), which was statistically different from both LLM groups (p=0.001 for both comparisons). (Body)
 
> [3.4] The Meta-Analysis Librarian achieved a superior median retrieval rate to ChatGPT 4o (median, (IQR); 24% (13%-38%) vs 6% (0%-14%), respectively). (Abstract)
 
`4.` Park HW, Shin DM, Kim NW. Quality Evaluation of Generative AI–Based Search Strategies in Systematic Reviews and Comparison of Search Performance with Human Expert (Medical Librarian). *한국의학도서관협회지.* 2025;52:28-47. doi:10.69528/jkmla.2025.52.1.28 · [Access through your institution]([institutional link resolver URL removed])
 
> [4.1] In the performance evaluation, the human expert achieved the highest sensitivity (54.7%), followed by Gemini 2.5 (advanced prompt) at 49.6% and ChatGPT-5 (intermediate prompt) at 46.8%. (Abstract)
 
> [4.2] Its performance was evaluated qualitatively using the PRESS 2015 Evidence-Based Guideline Checklist and quantitatively by calculating sensitivity (recall) and precision. (Abstract)
 
> [4.3] Precision was low (less than 1%) for all groups. (Abstract)
 
> [4.4] As prompt levels advanced, generative AI showed improved structural systematicity in search strategies; however, limitations persisted in the accurate application of database-specific syntax (truncation, field tags) and controlled vocabularies (MeSH/Emtree). (Abstract)
 
> [4.5] Generative AI is a useful auxiliary tool for deriving initial search concepts and expanding natural language terms; however, verification by medical librarians remains essential to ensure appropriate controlled vocabulary use and syntactic accuracy. (Abstract)
 
> [4.6] Future research should encompass diverse clinical questions beyond a single topic and continuously evaluate the performance of rapidly evolving AI models. (Abstract)
 
`5.` Clark JM, Barton B, Albarqouni L, et al. Generative artificial intelligence use in evidence synthesis: A systematic review. *Research Synthesis Methods.* 2025;16:601-619. doi:10.1017/rsm.2025.16 · [Access through your institution](https://libkey.io/libraries/646/articles/662630996/full-text-file?utm_source=api_3508&allow_speedbump=true)
 
> [5.1] When used for (1) searching GenAI missed 68% to 96% (median = 91%) of studies, (2) screening made incorrect inclusion decisions ranging from 0% to 29% (median = 10%); and incorrect exclusion decisions ranging from 1% to 83% (median = 28%), (3) incorrect data extractions ranging from 4% to 31% (median = 14%), (4) incorrect risk-of-bias assessments ranging from 10% to 56% (median = 27%). (Abstract)
 
> [5.2] Conclusion: Our review shows that the current evidence does not support GenAI use in evidence synthesis without human involvement or oversight. (Abstract)
 
`6.` Xie C, Huang X, Zhengquan D, Huang K, Wang B, Liang H. Evaluating Large Language Models for Query Refinement in Systematic Review Retrieval of Traditional Chinese Medicine. *Current Bioinformatics.* 2026;21. doi:10.2174/0115748936492177260915061800 · [Access through your institution]([institutional link resolver URL removed])
 
> [6.1] results: Results: Compared with manual queries, LLM assisted retrieval achieved higher precision and F1 scores but generally showed slightly lower recall. (Abstract)
 
> [6.2] Results: Compared with manual queries, LLM-assisted retrieval showed numerically higher precision and F1 scores in many evaluated settings, whereas recall was generally slightly lower. (Abstract)
 
> [6.3] Manually constructed search queries served as the reference comparator. (Abstract)
 
> [6.4] Retrieval performance was evaluated using recall, miss rate (1 - recall), precision, and F1 score. (Abstract)
 
> [6.5] Across the full modelprompt evaluation matrix, recall ranged from 0.081 to 0.310, precision from 0.0016 to 0.036, and F1 scores from 0.003 to 0.062. (Abstract)
 
> [6.6] Discussion: The findings suggest that LLM-based query optimization may improve certain aspects of literature retrieval efficiency under the current evaluation framework, particularly in terms of observed precision relative to the study reference set. (Abstract)
 
`7.` Chelli M, Descamps J, Lavoué V, et al. Hallucination Rates and Reference Accuracy of ChatGPT and Bard for Systematic Reviews: Comparative Analysis. *Journal of Medical Internet Research.* 2024;26:e53164-e53164. doi:10.2196/53164 · [Access through your institution](https://libkey.io/libraries/646/articles/617432904/full-text-file?utm_source=api_3508&allow_speedbump=true)
 
> [7.1] Conclusions: Given their current performance, it is not recommended for LLMs to be deployed as the primary or exclusive tool for conducting systematic reviews. (Abstract)
 
`8.` Wang S, Scells H, Koopman B, Zuccon G. AutoBool: Reinforcement-Learned LLM for Effective Automatic Systematic Reviews Boolean Query Generation. *Conference of the European Chapter of the Association for Computational Linguistics.* 2026. doi:10.18653/v1/2026.eacl-long.68
 
> [8.1] Experiments on our new dataset and two established datasets (CLEF TAR and Seed Collection) show that AutoBool significantly out-performs zero-shot/few-shot prompting and matches or exceeds the effectiveness of much larger GPT-based models (e.g., GPT-4o, O3) using smaller backbones. (Abstract)
 
> [8.2] AutoBool addresses this challenge by using RL to directly optimize query generation with retrieval measures, without requiring target queries. (Abstract)
 
> [8.3] It also approaches effectiveness of expert-authored queries while retrieving 10–16 times fewer documents. (Abstract)
 
`9.` Wang Z, Cao L, Danek BP, Jin Q, Lu Z, Sun J. Accelerating clinical evidence synthesis with large language models. *npj Digital Medicine.* 2025;8:509-509. doi:10.1038/s41746-025-01840-7 · [Access through your institution](https://libkey.io/libraries/646/articles/670710935/full-text-file?utm_source=api_3508&allow_speedbump=true)
 
> [9.1] For study search, it achieves high recall rates (Ours 0.711-0.834 v.s. Human baseline 0.138-0.232). (Abstract)
 
> [9.2] We created two baselines as the comparison: GPT-4 and Human. (Body)
 
> [9.3] Here, we propose a generative artificial intelligence (AI) pipeline named TrialMind to streamline study search, study screening, and data extraction tasks in SR. (Abstract)
 
`10.` Wang Z, Cao L, Jin Q, et al. A foundation model for human-AI collaboration in medical literature mining. *Nature Communications.* 2025;16:8361-8361. doi:10.1038/s41467-025-62058-5 · [Access through your institution](https://libkey.io/libraries/646/articles/676258595/full-text-file?utm_source=api_3508&allow_speedbump=true)
 
> [10.1] This approach significantly increased the coverage of synthetic queries, retrieving over 80% of ground-truth studies, making it possible for LEADS to surpass GPT-4o while learning from GPT-4o’s outputs. (Body)
 
> [10.2] The remaining queries are then designated as synthetic ground-truth queries, achieving an average recall of 0.82. (Body)
 
> [10.3] Our test set encompasses over 10,000 systematic reviews across diverse therapeutic areas (Fig.2b). (Body)
 
> [10.4] In experiments, LEADS demonstrates consistent improvements over four cutting-edge large language models (LLMs) on six literature mining tasks, e.g., study search, screening, and data extraction. (Abstract)
 
> [10.5] Here, we present LEADS, an AI foundation model trained on 633,759 samples curated from 21,335 systematic reviews, 453,625 clinical trial publications, and 27,015 clinical trial registries. (Abstract)
 
`11.` Budau L, Ensan F. Fully Automated Scholarly Search for Biomedical Systematic Literature Reviews. *IEEE Access.* 2024;12:83764-83773. doi:10.1109/access.2024.3405529 · [Access through your institution](https://libkey.io/libraries/646/articles/617826958/full-text-file?utm_source=api_3508&allow_speedbump=true)
 
> [11.1] We show that the introduced model is even more effective than manual queries in terms of Precision, Recall, NDCG, and MAP in positions 10, and 100, but falls short of the recall that manual queries achieve at position 1000. (Abstract)
 
> [11.2] We also report the retrieval performance of different models when a number of relevant articled have been provided as seed documents. (Abstract)
 
> [11.3] We demonstrate that, when three documents are used as seed articles, the introduced model outperforms manual queries in all metrics except Recall@1000, on which its performance is comparable with the performance attained by manual queries. (Abstract)
 
`12.` Wang S, Scells H, Koopman B, Zuccon G. Reassessing Large Language Model Boolean Query Generation for Systematic Reviews. *International ACM SIGIR Conference on Research and Development in Information Retrieval (SIGIR).* 2025. doi:10.1145/3726302.3730329
 
> [12.1] Overall, LLMs show promise for Boolean query generation, but their effectiveness depends on model selection and prompt strategies. (Conclusion)
 
> [12.2] Our results show that query effective- ness varies significantly across models and prompt designs, with guided query formulation benefiting from well-chosen seed studies. (Abstract)
 
> [12.3] [2023c], the impact of which is illustrated in Table 1, namely: 1.Query Validation: The original study checked the validity of generated Boolean queries and regenerated them when a malformed query was generated. (Introduction)
 
> [12.4] Average recall is now only approximately 15% lower than that of the manual queries on both collections, whereas the original study reported a 35% gap on CLEF and a 60% gap on the Seed collection. (Results)
 
> [12.5] Our findings show that query formulation effectiveness varies significantly across models and prompt designs. (Conclusion)
 
> [12.6] While newer models, such as o1, generally perform better, results remain inconsistent. (Conclusion)
 
> [12.7] In this work, we systematically reproduce both studies while addressing these overlooked factors. (Introduction)
 
> [12.8] 1. query validation plays the biggest role in the difference in query formulation effectiveness observed by Staudinger et al. (Discussion)
 
> [12.9] The retrieved PubMed IDs were compared against abstract-level relevance judgments in the collection using set-based evaluation measures, including precision, recall, and F-measure. (Methods)
 
> [12.10] Our results, shown as Guided-best, support the original claim that with a well-chosen seed study, queries generated from the guided prompt are more effective than those generated from the unguided prompt. (Results)
 
> [12.11] When comparing models using the same prompt, o1 (the most recent reasoning model) consistently obtains higher recall than other variants, except when p4 is used. (Results)
 
> [12.12] For example, GPT-4 consistently exhibits very low recall across all queries it generates. (Discussion)
 
> [12.13] This discrepancy highlights one of the issues with the reproducibility study: it does not verify the validity of generated Boolean queries, leading to many invalid queries that retrieve no results. (Results)
 
> [12.14] Given the fact that the test collections used in this paper and the systematic reviews underlying them are openly available on the web, this increase in effectiveness could be due to them ending up in the training data for many of these models. (Discussion)
 
`13.` AutoBool: An Reinforcement-Learning trained LLM for Effective Automated Boolean Query Generation for Systematic Reviews. *arXiv.org.* 2025;abs/2602.00005. doi:10.48550/arxiv.2602.00005
 
> [13.1] It also approaches effectiveness of expert-authored queries while retrieving 10 to 16 times fewer documents. (Abstract)
 
`14.` Reed R, Barnett DJ. Assessing the Quality of Biomedical Boolean Search Strings Generated by Prompted and Unprompted Models Using ChatGPT: A Pilot Study. *Medical Reference Services Quarterly.* 2024;44:31-40. doi:10.1080/02763869.2024.2440848 · [Access through your institution](https://libkey.io/libraries/646/articles/637828248/full-text-file?utm_source=api_3508&allow_speedbump=true)
 
> [14.1] Overall averages of accuracy and equivalent by each GPT method were determined, included in the bottom row of Figure 3 and found to be between 6.9 - 9.4% (accuracy) and 28.2 - 35.3% (equivalent). (Results)
 
> [14.2] This sometimes low and highly varied retrieval suggests using our GPT approaches to create search strings for systematic reviews would be very limited. (Results)
 
> [14.3] The percent equivalent and percent accuracy were calculated as seen in Figure 2. (Methods)
 
> [14.4] In analyzing the outcomes from the AI generated searches and comparing to researcher searches, high variability (high standard deviations) was observed across the board. (Results)
 
`15.` Chen Z, Liu T, Mo Y, et al. MedRAGent: An Automatic Literature Retrieval and Screening System Utilizing Large Language Models with Retrieval-Augmented Generation. *medRxiv.* 2025. doi:10.1101/2025.09.18.25335860
 
> [15.1] The population, intervention, comparison, outcome, study design and exclusion criteria of these 6 reviews are shown in eTable 1-6 in Supplement 1. (Abstract)
 
> [15.2] These values are used to calculate precision, recall, and F1-score using the following formulas.17 (Body)
 
`16.` Yu F, Kincaide H, Carlson R. An Empirical Study Evaluating ChatGPT 's Performance in Generating Search Strategies for Systematic Reviews. *Proceedings of the Association for Information Science and Technology.* 2024;61:423-434. doi:10.1002/pra2.1039 · [Access through your institution](https://libkey.io/libraries/646/articles/698617316/full-text-file?utm_source=api_3508&allow_speedbump=true)
 
> [16.1] Both qualitative and quantitative evaluation results confirmed ChatGPT‐4's superiority. (Abstract)
 
> [16.2] This study evaluated the performance of ChatGPT‐3.5 and ChatGPT‐4 in developing search strategies for systematic reviews. (Abstract)
 
> [16.3] Using the Peer Review of Electronic Search Strategies (PRESS) framework, we employed a two‐round testing format for each version. (Abstract)
 
`17.` Staudinger M, Kusa W, Piroi F, Lipani A, Hanbury A. A Reproducibility and Generalizability Study of Large Language Models for Query Generation. *Annual International ACM SIGIR Conference on Research and Development in Information Retrieval in the Asia Pacific Region (SIGIR-AP).* 2024. doi:10.1145/3673791.3698432
 
> [17.1] This paper presents an extensive study of Boolean query generation using LLMs for systematic reviews, reproducing and extending the work of Wang et al. (Abstract)
 
> [17.2] We study the following research questions: - RQ1 To what extent are results of Boolean query generation reproducible and reliable, when repeatedly running the experiment? (Abstract)
 
> [17.3] Despite ChatGPT's ability to simplify technical content, its shortcomings in accurately incorporating synonymous terms, organizing search terms, and excluding irrelevant information challenge its reliability. (Abstract)
 
> [17.4] [14] emphasize the importance of not solely depending on ChatGPT or other LLM for search strategies, advocating for researcher and methodologist awareness of their limitations. (Abstract)
 
`18.` Nasser F, Trad FS, Mohanna A, Fuleihan GE, Chehab A. Chained Prompting for Better Systematic Review Search Strategies. *International Conference on Foundation and Large Language Models (FLLM).* 2025. doi:10.1109/fllm67465.2025.11391048
 
> [18.1] Evaluation on a subset of the LEADSInstruct dataset demonstrates that the framework attains a 0.9 average recall. (Body)
 
> [18.2] Using our designed prompt to extract PICO elements significantly enhanced the results, raising the average recall to 0.87, and to 0.90 when strategies with recall below 0.2 were excluded as shown in Table I. (Results)
 
> [18.3] Evaluation on a subset of the LEADSInstruct dataset demonstrates that the framework attains a 0.9 average recall. (Abstract)
 
`19.` Bourgeois JP, Ellingson H. Ability of ChatGPT to Generate Systematic Review Search Strategies Compared to a Published Search Strategy. *Medical Reference Services Quarterly.* 2025;44:279-291. doi:10.1080/02763869.2025.2537075 · [Access through your institution](https://libkey.io/libraries/646/articles/670231724/full-text-file?utm_source=api_3508&allow_speedbump=true)
 
> [19.1] Using a recently published systematic review as a model, we compared the review's published Medline OVID search strategy with 3 strategies that ChatGPT created when prompted with the review's objective. (Abstract)
 
> [19.2] Then we ran the published review and each LLM search strategy through Medline to compare the results with the articles identified by the review's authors to be important. (Abstract)
 
`20.` Walz J. Human vs. machine in medical search strategy development: a comparative evaluation of ChatGPT-4.1. *Journal of EAHIL.* 2025;21:18-21. doi:10.32384/jeahil21697 · [Access through your institution]([institutional link resolver URL removed])
 
> [20.1] The AI-generated and the benchmark strategies were evaluated using the PRESS (Peer Review of Electronic Search Strategies) checklist (5) . (Body)
 
> [20.2] However, significant limitations exist in subject heading and text word selection: while the AI reliably identifies central terms, it struggles with indiscriminate term explosion, hallucinated descriptors, and incomplete coverage of multidimensional topics. (Body)
 
> [20.3] Consequently, AI-generated subject heading usage was qualitatively inferior to the expert strategies, requiring manual verification and correction, which mitigates any potential time savings. (Body)
 
> [20.4] Expert judgment remains essential to identify and correct errors. (Body)
 
`21.` Chen XS, Feng Y. Exploring the use of generative artificial intelligence in systematic searching: A comparative case study of a human librarian, ChatGPT-4 and ChatGPT-4 Turbo. *IFLA Journal.* 2024;51:84-93. doi:10.1177/03400352241263532 · [Access through your institution](https://libkey.io/libraries/646/articles/623121555/full-text-file?utm_source=api_3508&allow_speedbump=true)
 
> [21.1] After excluding the duplicate references, the traditional human librarian search located 1582 articles. (Results)
 
> [21.2] The findings suggest that AI could expand the scope of search terms and queries, automating the more repetitive and formulaic aspects of the systematic-review process, while human expertise remains crucial in refining search terms and ensuring methodological rigor. (Abstract)
 
`22.` Gitman V, Maxwell CJ, Gamble J. Enhancing search strategies for systematic reviews on drug Harms: An evaluation of the utility of ChatGPT in error detection and keyword generation. *Computers in Biology and Medicine.* 2025;193:110464-110464. doi:10.1016/j.compbiomed.2025.110464 · [Access through your institution](https://libkey.io/libraries/646/articles/664998512/full-text-file?utm_source=api_3508&allow_speedbump=true)
 
> [22.1] ChatGPT's (GPT-4) performance was evaluated based on error detection, similarity between the extracted and generated search strategies via strict and semantic keyword matching, and proportion of omitted keywords generated. (Abstract)
 
> [22.2] Similarly, the mean proportion of keywords recreated by ChatGPT was 49 % using strict matching increasing to 71 % with semantic matching. (Abstract)
 
> [22.3] Under strict matching, the mean Jaccard's similarity measure was 0.17 (range: 0.00-0.52) and with semantic matching this increased to 0.23 (range: 0.00-0.53). (Abstract)
 
`23.` Gotlib J, Cieślak I, Jaworski M, Pańczyk M. Evidence-based advanced prompt engineeringin nursing research: quality analysisof ChatGPT-generated Boolean search query. *Pielegniarstwo XXI wieku / Nursing in the 21st Century.* 2025;24:9-19. doi:10.12923/pielxxiw-2025-0002 · [Access through your institution](https://libkey.io/libraries/646/articles/760249214/content-location?utm_source=api_3508&allow_speedbump=true)
 
> [23.1] A manual literature search of the PUBMED database using the ChatGPT-generated BSQs yielded highly variable results, ranging from 153 to 1,468 publications. (Body)
 
> [23.2] While ChatGPT proved valuable for generating search terms and synonyms, it often struggles to produce fully accurate BSQs. (Abstract)
 
`24.` Yadav V, Trushna T, Mandal UK, et al. AI-assisted search strategy construction with step-by-step instructions to execute and manage searches across major databases. *Medical Reference Services Quarterly.* 2025;45:1-26. doi:10.1080/02763869.2025.2595567 · [Access through your institution](https://libkey.io/libraries/646/articles/693537696/full-text-file?utm_source=api_3508&allow_speedbump=true)
 
> [24.1] This manuscript introduces a generative artificial intelligence (AI)-assisted prompt template designed to help users translate their self-compiled keyword lists into database-ready, syntactically correct search strategies. (Abstract)
 
> [24.2] A small pilot test with three independent reviewers demonstrated that the workflow was usable and generated search strategies that ran without syntax errors. (Abstract)
 
`25.` Marassi DA, Pereira JA, Felizardo KR. Comparing LLMs and Proposing an ML-Based Approach for Search String Generation in Systematic Literature Reviews. *Simpósio Brasileiro de Engenharia de Software (SBES).* 2025. doi:10.5753/sbes.2025.11612
 
> [25.1] (i) An empirical evaluation of how three different LLMs (LLaMA, Mistral, and Gemma) perform in the task of generating search strings for SLRs, using a real-world SLR as the ground truth. (Body)
 
> [25.2] Our results suggest that, while LLMs can assist in search string formulation, their effectiveness is inconsistent and sensitive to input conditions. (Abstract)
 
`26.` Fleurence R, Qureshı R, Aggarwal R, et al. The Use of Generative Artificial Intelligence in Systematic Literature Reviews: A Rapid Review of the Literature. *Value in Health.* 2026. doi:10.1016/j.jval.2026.06.012 · [Access through your institution](https://libkey.io/libraries/646/articles/715178604/full-text-file?utm_source=api_3508&allow_speedbump=true)
 
> [26.1] For search strategy development, qualitative synthesis, and report writing, GenAI was most effective as a supportive tool; fully autonomous end-to-end SLR generation was unreliable. (Abstract)
 
> [26.2] Conclusions: GenAI can improve efficiency across multiple SLR tasks when used in hybrid human-AI workflows. (Abstract)
 
`27.` Fleurence R, Qureshı R, Aggarwal R, et al. Generative Artificial Intelligence for Systematic Literature Reviews: A Good Practices Report of an ISPOR Special Task Force. *Value in Health.* 2026. doi:10.1016/j.jval.2026.08.007 · [Access through your institution](https://libkey.io/libraries/646/articles/722322742/full-text-file?utm_source=api_3508&allow_speedbump=true)
 
> [27.1] Results: Evidence supported GenAI use for high-recall title and abstract screening and structured first-pass data extraction within human-in-the-loop workflows with explicit oversight. (Abstract)
 
> [27.2] Conclusions: Based on current evidence, GenAI can augment, but not replace, human expertise in SLRs. (Abstract)
 
`28.` Adam GP, Davies MC, Caputo EL, et al. Artificial intelligence tools for evidence synthesis in the biomedical field: A living rapid review and evidence map. *Research Synthesis Methods.* 2026. doi:10.1017/rsm.2026.10118 · [Access through your institution](https://libkey.io/libraries/646/articles/847211329/full-text-file?utm_source=api_3508&allow_speedbump=true)
 
> [28.1] Search automation tools showed poor recall (median 17%), although human-in-the-loop approaches improved performance. (Abstract)
 
`29.` Laignelot F, Martin GL, Ossman M, et al. Large language models show promising performance for some systematic review tasks but call for cautious implementation: a systematic review. *Journal of Clinical Epidemiology.* 2026;194:112221-112221. doi:10.1016/j.jclinepi.2026.112221 · [Access through your institution](https://libkey.io/libraries/646/articles/700754947/full-text-file?utm_source=api_3508&allow_speedbump=true)
 
> [29.1] Late-generation LLMs released after GPT-4 seemed to provide higher performance than earlier models. (Abstract)
 
`30.` Looareesuwan P, Ponthongmak W, Tansawet A, et al. Artificial intelligence-driven study selection in systematic reviews of randomized controlled trials, emulated trials and economic evaluation studies using large language models. *PLOS Digital Health.* 2026;5:e0001668-e0001668. doi:10.1371/journal.pdig.0001668 · [Access through your institution](https://libkey.io/libraries/646/articles/720882301/full-text-file?utm_source=api_3508&allow_speedbump=true)
 
> [30.1] LLMs-particularly Llama 3.1 and Gemini 2.0 Flash-can substantially reduce SR screening workload while maintaining high recall when guided by a recall-first prompting framework. (Abstract)
 
`31.` Kusa W, Scells H, Staudinger M, Hanbury A. Leveraging Cochrane Systematic Literature Reviews for Prospective Evaluation of Large Language Models. *CEUR Workshop Proceedings.* 2024.
 
> [31.1] However, evaluating methods that use LLMs poses one glaring risk: it is often unknown whether the LLM was trained on systematic reviews, the data used to evaluate many areas of systematic review automation. (Abstract)
 
> [31.2] We propose a conceptual framework for constructing a new dataset based on the Cochrane Database of Systematic Reviews. (Abstract)
 
`32.` McGowan J, Sampson M, Salzwedel DM, Cogo E, Foerster V, Lefebvre C. PRESS Peer Review of Electronic Search Strategies: 2015 Guideline Statement. *Journal of Clinical Epidemiology.* 2016;75:40-46. doi:10.1016/j.jclinepi.2016.01.021 · [Access through your institution](https://libkey.io/libraries/646/articles/58330356/full-text-file?utm_source=api_3508&allow_speedbump=true)
 
> [32.1] Consensus development forum: Of the seven original PRESS elements, six were retained: translation of the research question; Boolean and proximity operators; subject headings; text word search; spelling, syntax and line numbers; and limits and filters. (Abstract)
 
> [32.2] Results suggested that structured PRESS could identify search errors and improve the selection of search terms. (Abstract)
 
`33.` Bramer WM, De Jonge GB, Rethlefsen ML, Mast F, Kleijnen J. A systematic approach to searching: an efficient and complete method to develop literature searches. *Journal of the Medical Library Association JMLA.* 2018;106:531-541. doi:10.5195/jmla.2018.283 · [Access through your institution](https://libkey.io/libraries/646/articles/237451245/content-location?utm_source=api_3508&allow_speedbump=true)
 
> [33.1] To help ensure term completeness, we developed a novel optimization technique that is mainly based on comparing the results retrieved by thesaurus terms with those retrieved by the free-text search words to identify potentially relevant candidate search terms. (Abstract)
 
> [33.2] Creating search strategies for systematic reviews, finding the best balance between sensitivity and specificity, and translating search strategies between databases is challenging. (Abstract)
 
`34.` Wang S, Scells H, Clark JM, Koopman B, Zuccon G. From Little Things Big Things Grow: A Collection with Seed Studies for Medical Systematic Review Literature Search. *International ACM SIGIR Conference on Research and Development in Information Retrieval (SIGIR).* 2022. doi:10.1145/3477495.3531748
 
> [34.1] To ensure comprehensiveness, creators of systematic reviews employ a standardised approach to searching for literature in the form of Boolean queries. (Body)
 
`35.` Scells H, Schlatt F, Potthast M. Smooth Operators for Effective Systematic Review Queries. *International ACM SIGIR Conference on Research and Development in Information Retrieval (SIGIR).* 2023. doi:10.1145/3539618.3591768
 
> [35.1] Effective queries are crucial to minimising the time and cost of medical systematic reviews, as all retrieved documents must be judged for relevance. (Abstract)
 
`36.` Tran V, Graña C, Boutron I, Ravaud P. Using large language models to directly screen electronic databases as an alternative to traditional search strategies such as the Cochrane highly sensitive search for filtering randomized controlled trials in systematic reviews. *Research Synthesis Methods.* 2025;16:1035-1041. doi:10.1017/rsm.2025.10034 · [Access through your institution](https://libkey.io/libraries/646/articles/680110987/full-text-file?utm_source=api_3508&allow_speedbump=true)
 
> [36.1] To investigate this matter, we compared two methods to identify randomized controlled trials (RCTs) in electronic databases: filtering databases using the Cochrane highly sensitive search and an assessment by an LLM.We retrieved studies indexed in PubMed with a publication date between September 1 and September 30, 2024 using the sole keyword "diabetes." (Abstract)
 
> [36.2] The Cochrane highly sensitive search filtered 2197 records and missed one RCT (sensitivity 99.5%, 95% CI 97.4% to100%; specificity 67.8%, 95% CI 66.6% to 68.9%). (Abstract)
 
> [36.3] Assessment of all titles and abstracts from the electronic database by GPT filtered 1080 records and included all 210 primary reports of RCTs (sensitivity 100%, 95% CI 98.3% to100%; specificity 85.9%, 95% CI 85.0% to 86.8%). (Abstract)
 
> [36.4] In contrast to current uses of LLMs to accelerate search in systematic reviews by mimicking and improving human tasks, we show that it is possible to envision the process of systematic reviews differently, accounting for the ability of LLMs to treat large volumes of data automatically and at low costs. (Body)
 
> [36.5] LLMs can screen all articles in electronic databases to identify RCTs as an alternative to the Cochrane highly sensitive search. (Abstract)
