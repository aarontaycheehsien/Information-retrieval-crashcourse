# Can large language models generate Boolean search strategies for systematic…

**Question:** Can large language models generate Boolean search strategies for systematic reviews as effectively as expert human searchers? Identify empirical evaluations and methodological studies of LLM-generated Boolean database search strategies for systematic reviews, including comparisons with expert or published human strategies and measurements of recall, precision and search quality. Include relevant studies regardless of whether results favour LLMs or humans. Provide a ranked list of relevant papers, most relevant first, with titles and DOIs where available, and summarise the evidence. Aim for at least 20 relevant papers if available; do not pad with irrelevant papers.

# No, **LLMs do not yet match expert human searchers** for systematic-review Boolean strategies, though the best systems are improving.


The literature points to a clear answer: generic LLM prompting usually underperforms expert or published human strategies on the high-recall retrieval that systematic reviews require. Newer, task-specific pipelines and fine-tuned systems narrow that gap, but the evidence still favors human or human-supervised search design.
**Figure 1:** Consensus on LLM effectiveness versus expert searchers

LLMs can generate usable Boolean strategies, but in most direct head-to-head evaluations they trade away too much recall, make vocabulary or syntax mistakes, or show unstable performance across prompts and runs [[1.1]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[2.1]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) [[3.1]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/) [[4.1]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[5.1]](https://consensus.app/papers/parisi-sutton-the-role-of-chatgpt-in-developing-systematic/w:03a294c3-5f24-47a7-8e6a-04586e34f7ca/). The strongest positive results come from guided prompting, fine-tuning on large corpora of human searches, reinforcement learning, or hybrid pipelines that use seed studies, structured objectives, or post-processing rather than one-shot chatbot prompting [[1.2]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[2.2]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) [[6.1]](https://consensus.app/papers/wang-scells-autobool-reinforcementlearned-llm-for-effective/w:871cff4a-7dd1-4e9b-a842-6b6832fb884c/) [[7.1]](https://consensus.app/papers/wang-cao-accelerating-clinical-evidence-synthesis-with/w:7ff94013-5606-4e8e-900a-0078c8c79135/) [[8.1]](https://consensus.app/papers/budau-finney-empowering-open-mediumsized-generative-language/w:419a6a79-b83d-493a-bd44-ffd07009a981/).

## Direct Answer

For traditional systematic reviews, LLMs are not yet as effective as expert human searchers at generating Boolean database search strategies, because expert or published human strategies usually achieve higher recall and more reliable search quality [[1.3]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[2.3]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) [[3.1]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/) [[4.2]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[9.1]](https://consensus.app/papers/xie-huang-evaluating-large-language-models-for-query/w:6b3c6878-cf92-41cd-b2ae-94d26045eaad/). For rapid reviews, topic scoping, first-draft strategy generation, or search refinement, LLMs appear more useful, especially when recall can be traded for precision or when a human librarian will revise the output [[1.4]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[2.4]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) [[4.3]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[10.1]](https://consensus.app/papers/yadav-trushna-aiassisted-search-strategy-construction-with/w:3fc860fa-2c7a-4d3e-a9fe-cfa68d43fdcc/) [[11.1]](https://consensus.app/papers/gitman-maxwell-enhancing-search-strategies-for-systematic-reviews/w:1c4ea8ff-63d8-45c1-b5f9-93a6d4f1087a/).

## Effectiveness of LLM Boolean Strategies

| Evidence Strength | Claim |
|---|---|
| Evidence strength: Strong (9/10) | **Expert or published human strategies usually achieve higher recall** than generic LLM-generated Boolean strategies in direct or quasi-direct comparisons, which matters most for systematic reviews [[1.3]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[2.3]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) [[3.1]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/) [[4.2]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) |
| Evidence strength: Moderate (7/10) | **LLMs often improve precision or F-scores** relative to some automatic baselines, and guided or refined LLM outputs can substantially outperform naive prompting [[1.5]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.6]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[8.2]](https://consensus.app/papers/budau-finney-empowering-open-mediumsized-generative-language/w:419a6a79-b83d-493a-bd44-ffd07009a981/) [[12.1]](https://consensus.app/papers/nasser-trad-chained-prompting-for-better-systematic-review/w:2a607f54-74f4-4d0a-813a-87b0d63d8b61/) |
| Evidence strength: Moderate (5/10) | **Specialized pipelines can approach human effectiveness** on some benchmarks, but results depend heavily on evaluation setup, seed studies, prompt design, and whether the relevance standard is exhaustive [[6.2]](https://consensus.app/papers/wang-scells-autobool-reinforcementlearned-llm-for-effective/w:871cff4a-7dd1-4e9b-a842-6b6832fb884c/) [[8.3]](https://consensus.app/papers/budau-finney-empowering-open-mediumsized-generative-language/w:419a6a79-b83d-493a-bd44-ffd07009a981/) [[7.2]](https://consensus.app/papers/wang-cao-accelerating-clinical-evidence-synthesis-with/w:7ff94013-5606-4e8e-900a-0078c8c79135/) [[13.1]](https://consensus.app/papers/kusa-scells-leveraging-cochrane-systematic-literature-reviews/w:30bd5ba1-c518-4358-a561-67b3f887b39c/) |

**Figure 2:** Strength of evidence for major effectiveness claims

The earliest large-scale benchmark study found that ChatGPT-generated queries had higher precision than prior automated query formulation methods but lower recall than baseline authored strategies, making them a poor fit for high-recall review searching despite some gains in F-measures on CLEF topics [[1.5]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.7]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.8]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.9]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/). That same study also showed ChatGPT could refine existing Boolean queries to improve precision and F-measure, but again usually with some loss of recall [[1.6]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.10]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.11]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/).

Later direct human-comparison studies reinforced the recall gap. In a 57-review evaluation using a fine-tuned Mistral-Instruct-7b model, human queries had median sensitivity of 100% and median number needed to read of 580, while model-generated queries had median sensitivity of 85% to 86% and higher NNRs of 908 to 1206 [[2.3]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) [[2.5]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) [[2.6]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/). In anesthesiology, original published PubMed strategies had a median retrieval rate of 65%, versus 24% for a structured “Meta-Analysis Librarian” model and 6% for ChatGPT 4o [[3.1]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/) [[3.2]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/) [[3.3]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/).

Some newer studies show narrower gaps. A Korean comparison on a psychotherapy-in-obesity topic found the human medical librarian achieved the highest sensitivity at 54.7%, but Gemini 2.5 with an advanced prompt reached 49.6% and ChatGPT-5 with an intermediate prompt 46.8%, suggesting competent LLMs can come close on some topics even while still lagging in syntax and controlled-vocabulary use [[4.4]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[4.2]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[4.3]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/). In orthopedic retrospective replication, ChatGPT-4 search strategies captured a median 91% of articles from five published reviews, although this benchmark used prior review outputs as the target and did not prospectively compare full search-team workflows [[14.1]](https://consensus.app/papers/yao-lopez-evaluation-of-a-popular-large-language-model-in/w:81edd902-3144-412f-8613-2eaa50f58154/) [[14.2]](https://consensus.app/papers/yao-lopez-evaluation-of-a-popular-large-language-model-in/w:81edd902-3144-412f-8613-2eaa50f58154/) [[14.3]](https://consensus.app/papers/yao-lopez-evaluation-of-a-popular-large-language-model-in/w:81edd902-3144-412f-8613-2eaa50f58154/).

## Why Results Differ

Prompt design strongly changes performance. In Wang et al., example-based prompts improved recall relative to simpler prompts, semantically related examples increased precision, and guided multi-step prompting improved both precision and recall over single prompts when good seed studies were available [[1.12]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.13]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.2]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.14]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/). The 2025 reassessment likewise found that zero-shot prompts generally had higher precision and lower recall than one-shot prompts, while model choice and prompt choice jointly determined effectiveness [[15.1]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[15.2]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[15.3]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/).

Validation choices also matter. The main reproduction dispute turned on malformed queries, query validation, seed selection, and formatting constraints: once regenerated invalid queries were filtered and better seed selection was used, reproduced recall rose substantially and aligned more closely with the original study [[15.4]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[15.5]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[15.6]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[15.7]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/). That is why the empirical literature is not simply “LLMs good” or “LLMs bad”; some discrepancies are methodological rather than purely model-based [[15.8]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[16.1]](https://consensus.app/papers/staudinger-kusa-a-reproducibility-and-generalizability-study-of/w:ed137fa1-310b-43a5-9c54-b82d39599189/) [[13.2]](https://consensus.app/papers/kusa-scells-leveraging-cochrane-systematic-literature-reviews/w:30bd5ba1-c518-4358-a561-67b3f887b39c/).

A major recurring source of error is poor handling of controlled vocabulary and database syntax. ChatGPT-generated queries in the original benchmark frequently contained incorrect MeSH terms, with more than half of suggested MeSH terms not actually in the MeSH vocabulary [[1.15]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.16]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.17]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/). Librarian interviews in the JAMIA Open study similarly flagged overmatching to MeSH and weak end-to-end readiness, even though the models often captured the main conceptual chunks and useful keywords [[2.7]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) [[2.8]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) [[2.9]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/).

## Ranked Papers

Most relevant papers compare LLM-generated Boolean strategies with expert or published human strategies, or directly evaluate retrieval quality with recall, precision, sensitivity, F-score, PRESS-style quality review, or similar metrics.

| Rank | Paper | Why It Matters | DOI |
|---|---|---|---|
| 1 | Can ChatGPT Write a Good Boolean Query for Systematic Review Literature Search? | First major benchmark; large-scale quantitative evaluation of formulation and refinement, with recall/precision trade-offs and prompt analysis [[1.18]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.5]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) | 10.1145/3539618.3591703 |
| 2 | Literature search sandbox: a large language model that generates search queries for systematic reviews | Fine-tuned model plus librarian interviews; direct comparison with human PubMed queries on 57 reviews [[2.10]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) [[2.6]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) | 10.1093/jamiaopen/ooae098 |
| 3 | Reassessing Large Language Model Boolean Query Generation for Systematic Reviews | Reproduction and extension across 10 models; clarifies why earlier reproducibility results diverged [[15.9]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[15.10]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) | 10.1145/3726302.3730329 |
| 4 | A Reproducibility and Generalizability Study of Large Language Models for Query Generation | Reproducibility study across ChatGPT, Mistral, Zephyr; important counterpoint on instability and generalization [[16.2]](https://consensus.app/papers/staudinger-kusa-a-reproducibility-and-generalizability-study-of/w:ed137fa1-310b-43a5-9c54-b82d39599189/) [[16.3]](https://consensus.app/papers/staudinger-kusa-a-reproducibility-and-generalizability-study-of/w:ed137fa1-310b-43a5-9c54-b82d39599189/) | 10.1145/3673791.3698432 |
| 5 | Evaluating the utility of large language models in generating search strings for systematic reviews in anesthesiology | Direct comparison against original published strategies on 85 SRs; clear human advantage in retrieval [[3.4]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/) [[3.3]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/) | 10.1136/rapm-2024-106231 |
| 6 | Quality Evaluation of Generative AI–Based Search Strategies in Systematic Reviews and Comparison of Search Performance with Human Expert (Medical Librarian) | Direct human-versus-AI comparison across three databases with PRESS, recall, and precision [[4.5]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[4.6]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) | 10.69528/jkmla.2025.52.1.28 |
| 7 | Evaluation of a Popular Large Language Model in Orthopedic Literature Review: Comparison to Previously Published Reviews | Retrospective published-review comparison; high capture at search stage, but weaker downstream screening performance [[14.4]](https://consensus.app/papers/yao-lopez-evaluation-of-a-popular-large-language-model-in/w:81edd902-3144-412f-8613-2eaa50f58154/) [[14.5]](https://consensus.app/papers/yao-lopez-evaluation-of-a-popular-large-language-model-in/w:81edd902-3144-412f-8613-2eaa50f58154/) | 10.22038/abjs.2025.84896.3874 |
| 8 | Development of search strategies for systematic reviews in health using ChatGPT: a critical analysis | Early critical appraisal of ChatGPT-generated strategies across MEDLINE, LILACS, and Embase versus methodologist/librarian strategies [[17.1]](https://consensus.app/papers/guimarães-joviano‐santos-development-of-search-strategies-for-systematic/w:6007b483-4351-4309-9ab1-c5aa3b4ffa10/) [[17.2]](https://consensus.app/papers/guimarães-joviano‐santos-development-of-search-strategies-for-systematic/w:6007b483-4351-4309-9ab1-c5aa3b4ffa10/) | 10.1186/s12967-023-04371-5 |
| 9 | AutoBool: Reinforcement-Learned LLM for Effective Automatic Systematic Reviews Boolean Query Generation | Newer specialized model; approaches expert effectiveness while retrieving far fewer documents [[6.3]](https://consensus.app/papers/wang-scells-autobool-reinforcementlearned-llm-for-effective/w:871cff4a-7dd1-4e9b-a842-6b6832fb884c/) [[6.2]](https://consensus.app/papers/wang-scells-autobool-reinforcementlearned-llm-for-effective/w:871cff4a-7dd1-4e9b-a842-6b6832fb884c/) | 10.18653/v1/2026.eacl-long.68 |
| 10 | Chained Prompting for Better Systematic Review Search Strategies | Strong methodological study showing chained prompting can raise recall sharply on benchmark data [[12.2]](https://consensus.app/papers/nasser-trad-chained-prompting-for-better-systematic-review/w:2a607f54-74f4-4d0a-813a-87b0d63d8b61/) [[12.3]](https://consensus.app/papers/nasser-trad-chained-prompting-for-better-systematic-review/w:2a607f54-74f4-4d0a-813a-87b0d63d8b61/) | 10.1109/fllm67465.2025.11391048 |
| 11 | Accelerating clinical evidence synthesis with large language models | Pipeline approach with human baseline; study-search recall clearly exceeds guided GPT-4 and manual baseline on its benchmark [[7.3]](https://consensus.app/papers/wang-cao-accelerating-clinical-evidence-synthesis-with/w:7ff94013-5606-4e8e-900a-0078c8c79135/) [[7.4]](https://consensus.app/papers/wang-cao-accelerating-clinical-evidence-synthesis-with/w:7ff94013-5606-4e8e-900a-0078c8c79135/) [[7.2]](https://consensus.app/papers/wang-cao-accelerating-clinical-evidence-synthesis-with/w:7ff94013-5606-4e8e-900a-0078c8c79135/) | 10.1038/s41746-025-01840-7 |
| 12 | A foundation model for human-AI collaboration in medical literature mining | Large domain-specific model and very large training set; shows specialized models outperform general LLM baselines on search tasks [[18.1]](https://consensus.app/papers/wang-cao-a-foundation-model-for-humanai-collaboration-in/w:86373679-a5ff-4d8c-a8f4-70c591ac5fb5/) [[18.2]](https://consensus.app/papers/wang-cao-a-foundation-model-for-humanai-collaboration-in/w:86373679-a5ff-4d8c-a8f4-70c591ac5fb5/) | 10.1038/s41467-025-62058-5 |
| 13 | Fully Automated Scholarly Search for Biomedical Systematic Literature Reviews | Important methodological benchmark showing generative methods can beat simple baselines yet still trail manual queries on deepest recall [[19.1]](https://consensus.app/papers/budau-ensan-fully-automated-scholarly-search-for-biomedical/w:dd4cac0a-e722-4ad0-b81d-3611ef78628b/) [[19.2]](https://consensus.app/papers/budau-ensan-fully-automated-scholarly-search-for-biomedical/w:dd4cac0a-e722-4ad0-b81d-3611ef78628b/) [[19.3]](https://consensus.app/papers/budau-ensan-fully-automated-scholarly-search-for-biomedical/w:dd4cac0a-e722-4ad0-b81d-3611ef78628b/) | 10.1109/access.2024.3405529 |
| 14 | Empowering open medium-sized generative language models for effective structured search in biomedical systematic reviews | Fine-tuned BioGPT/BioT5 comparison against commercial LLMs and baselines on CLEF and FASS [[8.4]](https://consensus.app/papers/budau-finney-empowering-open-mediumsized-generative-language/w:419a6a79-b83d-493a-bd44-ffd07009a981/) [[8.2]](https://consensus.app/papers/budau-finney-empowering-open-mediumsized-generative-language/w:419a6a79-b83d-493a-bd44-ffd07009a981/) | 10.1016/j.ijmedinf.2026.106463 |
| 15 | MedRAGent: An Automatic Literature Retrieval and Screening System Utilizing Large Language Models with Retrieval-Augmented Generation | Hybrid RAG system with strong recall on six reviews; useful evidence for high-recall assistance rather than pure prompting [[20.1]](https://consensus.app/papers/chen-liu-medragent-an-automatic-literature-retrieval-and/w:03b1676f-46a5-42f0-94ed-9971095aeb1f/) [[20.2]](https://consensus.app/papers/chen-liu-medragent-an-automatic-literature-retrieval-and/w:03b1676f-46a5-42f0-94ed-9971095aeb1f/) | 10.1101/2025.09.18.25335860 |
| 16 | Evaluating Large Language Models for Query Refinement in Systematic Review Retrieval of Traditional Chinese Medicine | Multidatabase refinement study versus manual queries; higher precision/F1 but slightly lower recall [[9.2]](https://consensus.app/papers/xie-huang-evaluating-large-language-models-for-query/w:6b3c6878-cf92-41cd-b2ae-94d26045eaad/) [[9.1]](https://consensus.app/papers/xie-huang-evaluating-large-language-models-for-query/w:6b3c6878-cf92-41cd-b2ae-94d26045eaad/) | 10.2174/0115748936492177260915061800 |
| 17 | Enhancing systematic reviews in orthodontics: a comparative examination of GPT-3.5 and GPT-4 for generating PICO-based queries with tailored prompts and configurations | Search-quality and PICO-query quality study; not a direct retrieval head-to-head, but relevant for query-generation quality [[21.1]](https://consensus.app/papers/demir-sükut-enhancing-systematic-reviews-in-orthodontics-a/w:26508d9b-cedb-4cda-8eba-88a48cf9db05/) [[21.2]](https://consensus.app/papers/demir-sükut-enhancing-systematic-reviews-in-orthodontics-a/w:26508d9b-cedb-4cda-8eba-88a48cf9db05/) | 10.1093/ejo/cjae011 |
| 18 | Ability of ChatGPT to Generate Systematic Review Search Strategies Compared to a Published Search Strategy | Direct published-strategy comparison in MEDLINE Ovid; highly relevant empirical head-to-head [[22.1]](https://consensus.app/papers/bourgeois-ellingson-ability-of-chatgpt-to-generate-systematic-review/w:be94d95a-9b5f-419f-ab5f-3efcbf21b700/) [[22.2]](https://consensus.app/papers/bourgeois-ellingson-ability-of-chatgpt-to-generate-systematic-review/w:be94d95a-9b5f-419f-ab5f-3efcbf21b700/) | 10.1080/02763869.2025.2537075 |
| 19 | Enhancing search strategies for systematic reviews on drug Harms: An evaluation of the utility of ChatGPT in error detection and keyword generation | Not full query generation, but strong evidence for use in error detection and omitted-term recovery [[11.2]](https://consensus.app/papers/gitman-maxwell-enhancing-search-strategies-for-systematic-reviews/w:1c4ea8ff-63d8-45c1-b5f9-93a6d4f1087a/) [[11.3]](https://consensus.app/papers/gitman-maxwell-enhancing-search-strategies-for-systematic-reviews/w:1c4ea8ff-63d8-45c1-b5f9-93a6d4f1087a/) | 10.1016/j.compbiomed.2025.110464 |
| 20 | The Utility of Artificial Intelligence for Systematic Reviews and Boolean Query Formulation and Translation | Early pragmatic study of iterative query drafting and cross-database translation; more demonstration than benchmark [[23.1]](https://consensus.app/papers/alaniz-vu-the-utility-of-artificial-intelligence-for/w:bcfe0737-9920-4d62-8a64-e9a12db6d131/) [[23.2]](https://consensus.app/papers/alaniz-vu-the-utility-of-artificial-intelligence-for/w:bcfe0737-9920-4d62-8a64-e9a12db6d131/) | 10.1097/gox.0000000000005339 |
| 21 | Large language models streamline automated systematic review: A preliminary study | Broader SR-automation study including search strategy development and retrieval efficacy across three LLMs [[24.1]](https://consensus.app/papers/chen-xue-large-language-models-streamline-automated/w:80cc58d3-6fd9-4c09-9c6d-b51b8e9850f1/) [[24.2]](https://consensus.app/papers/chen-xue-large-language-models-streamline-automated/w:80cc58d3-6fd9-4c09-9c6d-b51b8e9850f1/) | 10.48550/arxiv.2502.15702 |
| 22 | AI-assisted search strategy construction with step-by-step instructions to execute and manage searches across major databases | Methodological prompt-template paper with pilot usability and syntactic correctness testing [[10.1]](https://consensus.app/papers/yadav-trushna-aiassisted-search-strategy-construction-with/w:3fc860fa-2c7a-4d3e-a9fe-cfa68d43fdcc/) [[10.2]](https://consensus.app/papers/yadav-trushna-aiassisted-search-strategy-construction-with/w:3fc860fa-2c7a-4d3e-a9fe-cfa68d43fdcc/) | 10.1080/02763869.2025.2595567 |
| 23 | The role of ChatGPT in developing systematic literature searches: an evidence summary | Evidence summary of the field; useful overview of limitations and librarian perspective [[5.2]](https://consensus.app/papers/parisi-sutton-the-role-of-chatgpt-in-developing-systematic/w:03a294c3-5f24-47a7-8e6a-04586e34f7ca/) [[5.1]](https://consensus.app/papers/parisi-sutton-the-role-of-chatgpt-in-developing-systematic/w:03a294c3-5f24-47a7-8e6a-04586e34f7ca/) | 10.32384/jeahil20623 |
| 24 | Leveraging Cochrane Systematic Literature Reviews for Prospective Evaluation of Large Language Models | Methodological paper on contamination-resistant prospective benchmarking for future evaluations [[13.3]](https://consensus.app/papers/kusa-scells-leveraging-cochrane-systematic-literature-reviews/w:30bd5ba1-c518-4358-a561-67b3f887b39c/) [[13.1]](https://consensus.app/papers/kusa-scells-leveraging-cochrane-systematic-literature-reviews/w:30bd5ba1-c518-4358-a561-67b3f887b39c/) | DOI not available |
| 25 | Comparing LLMs and Proposing an ML-Based Approach for Search String Generation in Systematic Literature Reviews | Software-engineering SLR search-string evaluation framework; useful but less directly biomedical than the top-ranked papers [[25.1]](https://consensus.app/papers/marassi-pereira-comparing-llms-and-proposing-an-mlbased-approach/w:9c50a1fc-a968-40a3-b530-f8f569d02ebf/) [[25.2]](https://consensus.app/papers/marassi-pereira-comparing-llms-and-proposing-an-mlbased-approach/w:9c50a1fc-a968-40a3-b530-f8f569d02ebf/) | 10.5753/sbes.2025.11612 |

**Figure 3:** Ranked studies of LLM Boolean search generation

## Main Patterns in the Evidence

A consistent pattern is that generic chat-style LLM prompting can produce surprisingly high precision but often misses too many known included studies for comprehensive systematic-review searching [[1.19]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[2.11]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) [[18.3]](https://consensus.app/papers/wang-cao-a-foundation-model-for-humanai-collaboration-in/w:86373679-a5ff-4d8c-a8f4-70c591ac5fb5/) [[12.4]](https://consensus.app/papers/nasser-trad-chained-prompting-for-better-systematic-review/w:2a607f54-74f4-4d0a-813a-87b0d63d8b61/). That pattern appears across benchmark collections, real published reviews, and specialty-domain case studies [[1.8]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[2.12]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) [[3.5]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/) [[9.3]](https://consensus.app/papers/xie-huang-evaluating-large-language-models-for-query/w:6b3c6878-cf92-41cd-b2ae-94d26045eaad/).

Another consistent pattern is that LLMs work better when the task is narrowed from “write the whole search from scratch” to “improve, expand, validate, translate, or structure an initial human or seed-based strategy” [[1.20]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[11.2]](https://consensus.app/papers/gitman-maxwell-enhancing-search-strategies-for-systematic-reviews/w:1c4ea8ff-63d8-45c1-b5f9-93a6d4f1087a/) [[23.3]](https://consensus.app/papers/alaniz-vu-the-utility-of-artificial-intelligence-for/w:bcfe0737-9920-4d62-8a64-e9a12db6d131/) [[10.3]](https://consensus.app/papers/yadav-trushna-aiassisted-search-strategy-construction-with/w:3fc860fa-2c7a-4d3e-a9fe-cfa68d43fdcc/). ChatGPT identified all inserted omission errors in one drug-harms evaluation and recreated 49% of omitted keywords by strict matching, rising to 71% by semantic matching, which is better evidence for augmentation than replacement [[11.3]](https://consensus.app/papers/gitman-maxwell-enhancing-search-strategies-for-systematic-reviews/w:1c4ea8ff-63d8-45c1-b5f9-93a6d4f1087a/) [[11.4]](https://consensus.app/papers/gitman-maxwell-enhancing-search-strategies-for-systematic-reviews/w:1c4ea8ff-63d8-45c1-b5f9-93a6d4f1087a/).

The best-performing newer systems are also less like plain LLMs and more like engineered retrieval pipelines. TrialMind uses generation, augmentation, and refinement, and on its benchmark substantially exceeded both a guided GPT-4 baseline and a manual PICO-term baseline in recall [[7.5]](https://consensus.app/papers/wang-cao-accelerating-clinical-evidence-synthesis-with/w:7ff94013-5606-4e8e-900a-0078c8c79135/) [[7.1]](https://consensus.app/papers/wang-cao-accelerating-clinical-evidence-synthesis-with/w:7ff94013-5606-4e8e-900a-0078c8c79135/) [[7.4]](https://consensus.app/papers/wang-cao-accelerating-clinical-evidence-synthesis-with/w:7ff94013-5606-4e8e-900a-0078c8c79135/) [[7.2]](https://consensus.app/papers/wang-cao-accelerating-clinical-evidence-synthesis-with/w:7ff94013-5606-4e8e-900a-0078c8c79135/). LEADS and AutoBool similarly rely on large domain-specific training corpora or RL optimization rather than generic prompting alone [[18.4]](https://consensus.app/papers/wang-cao-a-foundation-model-for-humanai-collaboration-in/w:86373679-a5ff-4d8c-a8f4-70c591ac5fb5/) [[6.1]](https://consensus.app/papers/wang-scells-autobool-reinforcementlearned-llm-for-effective/w:871cff4a-7dd1-4e9b-a842-6b6832fb884c/) [[6.4]](https://consensus.app/papers/wang-scells-autobool-reinforcementlearned-llm-for-effective/w:871cff4a-7dd1-4e9b-a842-6b6832fb884c/).

## Methodological Limits

This literature has important benchmark problems. Many studies score recall against studies included in published reviews rather than against an exhaustive gold standard of all eligible studies, so “false positives” may include genuinely relevant studies omitted from the original review [[1.21]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[3.6]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/) [[9.4]](https://consensus.app/papers/xie-huang-evaluating-large-language-models-for-query/w:6b3c6878-cf92-41cd-b2ae-94d26045eaad/) [[14.2]](https://consensus.app/papers/yao-lopez-evaluation-of-a-popular-large-language-model-in/w:81edd902-3144-412f-8613-2eaa50f58154/). Several papers explicitly call for prospective evaluation to avoid train-test leakage from open review corpora and prompt-sensitive retrospective benchmarking [[1.22]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[15.11]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[13.3]](https://consensus.app/papers/kusa-scells-leveraging-cochrane-systematic-literature-reviews/w:30bd5ba1-c518-4358-a561-67b3f887b39c/) [[13.4]](https://consensus.app/papers/kusa-scells-leveraging-cochrane-systematic-literature-reviews/w:30bd5ba1-c518-4358-a561-67b3f887b39c/).

Results are also highly topic- and dataset-dependent. The JAMIA Open model performed materially better on the Adam/AHRQ-derived set than on the Wang/Cochrane-derived set [[2.13]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) [[2.14]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/). Domain studies in anesthesiology, orthopedics, orthodontics, TCM, plastic surgery, and software engineering all reach somewhat different conclusions because they vary in databases, prompt inputs, human comparator quality, and whether they emphasize recall, precision, PRESS quality, or usability [[3.7]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/) [[14.6]](https://consensus.app/papers/yao-lopez-evaluation-of-a-popular-large-language-model-in/w:81edd902-3144-412f-8613-2eaa50f58154/) [[21.1]](https://consensus.app/papers/demir-sükut-enhancing-systematic-reviews-in-orthodontics-a/w:26508d9b-cedb-4cda-8eba-88a48cf9db05/) [[9.5]](https://consensus.app/papers/xie-huang-evaluating-large-language-models-for-query/w:6b3c6878-cf92-41cd-b2ae-94d26045eaad/) [[23.4]](https://consensus.app/papers/alaniz-vu-the-utility-of-artificial-intelligence-for/w:bcfe0737-9920-4d62-8a64-e9a12db6d131/) [[25.3]](https://consensus.app/papers/marassi-pereira-comparing-llms-and-proposing-an-mlbased-approach/w:9c50a1fc-a968-40a3-b530-f8f569d02ebf/).

One visual summary of the field’s progression helps: query-generation research has moved from early prompt-based feasibility tests toward reproducibility checks, fine-tuning, and specialized retrieval pipelines.

LLM search-strategy research has shifted from feasibility to specialization.
- **Jul 2023**
  - 1 paper: [[1]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/)
- **Jan 2024**
  - 2 papers: [[17]](https://consensus.app/papers/guimarães-joviano‐santos-development-of-search-strategies-for-systematic/w:6007b483-4351-4309-9ab1-c5aa3b4ffa10/) [[19]](https://consensus.app/papers/budau-ensan-fully-automated-scholarly-search-for-biomedical/w:dd4cac0a-e722-4ad0-b81d-3611ef78628b/)
- **Jun 2024**
  - 1 paper: [[5]](https://consensus.app/papers/parisi-sutton-the-role-of-chatgpt-in-developing-systematic/w:03a294c3-5f24-47a7-8e6a-04586e34f7ca/)
- **Jul 2024**
  - 1 paper: [[2]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/)
- **Nov 2024**
  - 1 paper: [[13]](https://consensus.app/papers/kusa-scells-leveraging-cochrane-systematic-literature-reviews/w:30bd5ba1-c518-4358-a561-67b3f887b39c/)
- **Dec 2024**
  - 1 paper: [[16]](https://consensus.app/papers/staudinger-kusa-a-reproducibility-and-generalizability-study-of/w:ed137fa1-310b-43a5-9c54-b82d39599189/)
- **Jan 2025**
  - 2 papers: [[3]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/) [[14]](https://consensus.app/papers/yao-lopez-evaluation-of-a-popular-large-language-model-in/w:81edd902-3144-412f-8613-2eaa50f58154/)
- **May 2025**
  - 1 paper: [[11]](https://consensus.app/papers/gitman-maxwell-enhancing-search-strategies-for-systematic-reviews/w:1c4ea8ff-63d8-45c1-b5f9-93a6d4f1087a/)
- **Jul 2025**
  - 1 paper: [[15]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/)
- **Aug 2025**
  - 1 paper: [[7]](https://consensus.app/papers/wang-cao-accelerating-clinical-evidence-synthesis-with/w:7ff94013-5606-4e8e-900a-0078c8c79135/)
- **Sep 2025**
  - 2 papers: [[18]](https://consensus.app/papers/wang-cao-a-foundation-model-for-humanai-collaboration-in/w:86373679-a5ff-4d8c-a8f4-70c591ac5fb5/) [[20]](https://consensus.app/papers/chen-liu-medragent-an-automatic-literature-retrieval-and/w:03b1676f-46a5-42f0-94ed-9971095aeb1f/)
- **Nov 2025**
  - 1 paper: [[12]](https://consensus.app/papers/nasser-trad-chained-prompting-for-better-systematic-review/w:2a607f54-74f4-4d0a-813a-87b0d63d8b61/)
- **Dec 2025**
  - 2 papers: [[4]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[10]](https://consensus.app/papers/yadav-trushna-aiassisted-search-strategy-construction-with/w:3fc860fa-2c7a-4d3e-a9fe-cfa68d43fdcc/)
- **Jan 2026**
  - 1 paper: [[6]](https://consensus.app/papers/wang-scells-autobool-reinforcementlearned-llm-for-effective/w:871cff4a-7dd1-4e9b-a842-6b6832fb884c/)
- **May 2026**
  - 1 paper: [[8]](https://consensus.app/papers/budau-finney-empowering-open-mediumsized-generative-language/w:419a6a79-b83d-493a-bd44-ffd07009a981/)
- **Sep 2026**
  - 1 paper: [[9]](https://consensus.app/papers/xie-huang-evaluating-large-language-models-for-query/w:6b3c6878-cf92-41cd-b2ae-94d26045eaad/)
More recent work improves on early one-shot prompting by adding validation, seeds, fine-tuning, RL, or RAG. The trajectory suggests that plain chatbot prompting is plateauing, while domain-trained and workflow-integrated systems are the main route toward human-competitive performance.
**Figure 4:** Timeline of LLM search-strategy research evolution

## Practical Synthesis

The evidence supports a human-AI collaboration model rather than replacement. Multiple studies conclude that LLM outputs can be useful starting points, scoping tools, teaching aids, or keyword generators, but should not be used without expert scrutiny in reviews where missing studies would bias conclusions [[2.15]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) [[2.9]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) [[4.3]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[23.5]](https://consensus.app/papers/alaniz-vu-the-utility-of-artificial-intelligence-for/w:bcfe0737-9920-4d62-8a64-e9a12db6d131/) [[5.3]](https://consensus.app/papers/parisi-sutton-the-role-of-chatgpt-in-developing-systematic/w:03a294c3-5f24-47a7-8e6a-04586e34f7ca/). That recommendation is especially strong for controlled-vocabulary selection, database translation, and final sensitivity checking [[4.4]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[17.2]](https://consensus.app/papers/guimarães-joviano‐santos-development-of-search-strategies-for-systematic/w:6007b483-4351-4309-9ab1-c5aa3b4ffa10/) [[5.4]](https://consensus.app/papers/parisi-sutton-the-role-of-chatgpt-in-developing-systematic/w:03a294c3-5f24-47a7-8e6a-04586e34f7ca/).

The single most important shift is that the best results now come from specialized, validated, domain-trained pipelines rather than from generic one-shot prompting [[8.5]](https://consensus.app/papers/budau-finney-empowering-open-mediumsized-generative-language/w:419a6a79-b83d-493a-bd44-ffd07009a981/) [[18.2]](https://consensus.app/papers/wang-cao-a-foundation-model-for-humanai-collaboration-in/w:86373679-a5ff-4d8c-a8f4-70c591ac5fb5/) [[6.3]](https://consensus.app/papers/wang-scells-autobool-reinforcementlearned-llm-for-effective/w:871cff4a-7dd1-4e9b-a842-6b6832fb884c/) [[7.6]](https://consensus.app/papers/wang-cao-accelerating-clinical-evidence-synthesis-with/w:7ff94013-5606-4e8e-900a-0078c8c79135/). The single biggest open question is whether these newer systems will still outperform expert human searchers in prospective, contamination-resistant, multi-database evaluations that use exhaustive relevance standards rather than retrospective included-study lists [[13.1]](https://consensus.app/papers/kusa-scells-leveraging-cochrane-systematic-literature-reviews/w:30bd5ba1-c518-4358-a561-67b3f887b39c/) [[14.3]](https://consensus.app/papers/yao-lopez-evaluation-of-a-popular-large-language-model-in/w:81edd902-3144-412f-8613-2eaa50f58154/) [[4.7]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/).
 
_These search results were found and analyzed using Consensus, an AI-powered search engine for research. Try it at https://consensus.app. © 2026 Consensus NLP, Inc. Personal, non-commercial use only; redistribution requires copyright holders’ consent._
 
## References
 
`1.` Wang S, Scells H, Koopman B, Zuccon G. Can ChatGPT Write a Good Boolean Query for Systematic Review Literature Search?. *International ACM SIGIR Conference on Research and Development in Information Retrieval (SIGIR).* 2023. doi:10.1145/3539618.3591703
 
> [1.1] Queries generated by ChatGPT obtained higher precision but lowered recall compared to the queries generated by the current state-of-the-art automatic query formulation methods. (Conclusion)
 
> [1.2] Our results show that guided prompts lead to higher effectiveness than single prompt strategies: improvements are observed for both precision and recall. (Discussion)
 
> [1.3] requires high-recall to ensure that all evidence can be found relating to the research topic. (Results)
 
> [1.4] The ability of ChatGPT to follow complex instructions and generate queries with high precision makes it a valuable tool for researchers conducting systematic reviews, particularly for rapid reviews where time is a constraint and often trading-off higher precision for lower recall is acceptable. (Introduction)
 
> [1.5] 4. The results indicate that queries generated from ChatGPT generally obtain a higher precision compared to the current-state-of-the-art automatic query formulation methods, with a trade off of lower recall. (Results)
 
> [1.6] 5.2 Single Prompt Query Refinement The results of single prompt query refinement, as shown in Table 6, indicate that ChatGPT is capable of improving the effectiveness of systematic review Boolean queries. (Results)
 
> [1.7] For F-measure (which captures both precision and recall), ChatGPT generated queries are more effective than both state-of-the-art and original authored queries on the CLEF collection. (Results)
 
> [1.8] All the ChatGPT generated queries obtain a lower recall than the baseline methods, suggesting that ChatGPT generated queries may be not suitable for high-recall retrieval, but rather best suited when time is limited; e.g., for rapid reviews [40]. (Results)
 
> [1.9] In terms of automatic query formulation, our results indicate that the use of ChatGPT compares favourably with the current state-of-the-art automated Boolean query generation methods in terms of precision, at the expenses of a lower recall. (Discussion)
 
> [1.10] Specifically, the use of ChatGPT for query refinement leads to an increase in precision and F-measure, while obtaining a lower recall. (Results)
 
> [1.11] These improvements come at the expense of losses in recall (though for the best query refinement settings these losses are only marginal). (Discussion)
 
> [1.12] However, we found that prompts that include a high quality systematic review topic as example are able to significantly outperform those without, shown as a consistently higher F_1, F_3 and recall. (Results)
 
> [1.13] Using a relevant topic as example can result in queries with higher precision, but lower recall. (Results)
 
> [1.14] 5.3 Guided Prompt Query Formulation The result of guided prompt query formulation from Table 7 shows that if using well-chosen seed study, queries generated from guided prompt are more effective than single prompt queries. (Results)
 
> [1.15] (2) We also notice that some of the ChatGPT queries contain many incorrect MeSH Terms. (Results)
 
> [1.16] For the best performing prompt for query formulation, on average three MeSH Terms were generated, and 55% of the MeSH Terms generated were not in the MeSH vocabulary. (Results)
 
> [1.17] 55% and over of the MeSH terms generated by ChatGPT are actually not in the MeSH vocabulary, and thus are incorrect. (Discussion)
 
> [1.18] To our knowledge, this is the first such attempt to comprehensively evaluate the effectiveness of using ChatGPT for creating Boolean queries. (Introduction)
 
> [1.19] Through a number of extensive experiments on standard test collections for the task, we find that ChatGPT is capable of generating queries that lead to high search precision, although trading-off this for recall. (Introduction)
 
> [1.20] Therefore, it is crucial to first create a seed query with a high recall, and then use ChatGPT to refine the query in order to achieve highly effective Boolean queries. (Results)
 
> [1.21] But there is also a possibility that they actually managed to find clusters of documents relevant to topics but never assessed by reviewers. (Results)
 
> [1.22] Therefore, we do acknowledge that ChatGPT may have already seen the original queries for the systematic review topics in our test collection during model training and this might impact the effectiveness of the queries ChatGPT generated. (Discussion)
 
`2.` Adam GP, DeYoung J, Paul A, et al. Literature search sandbox: a large language model that generates search queries for systematic reviews. *JAMIA Open.* 2024;7:ooae098-ooae098. doi:10.1093/jamiaopen/ooae098 · [Access through your institution](https://libkey.io/libraries/646/articles/629098122/full-text-file?utm_source=api_3508&allow_speedbump=true)
 
> [2.1] The interviews suggested that the models lack both the necessary sensitivity and precision to be used without scrutiny but could be useful for topic scoping or as initial queries to be refined. (Abstract)
 
> [2.2] We used this dataset to fine-tune a set of models to generate search queries based on Mistral-Instruct-7b. (Methods)
 
> [2.3] The median sensitivity of the human generated searches was 100% (IQR 88%-100%), with a median NNR of 580 (IQR 161-1466); the median NNR with field tags and punc- tuation in the original data was 125 (IQR 57-456). (Results)
 
> [2.4] There were 3 takeaways from the 5 themes: First, the queries developed are sensitive enough to be a good starting place in the search development process for systematic reviews. (Results)
 
> [2.5] Results: The model-generated search queries had median sensitivity of 85% (interquartile range [IQR] 40%-100%) and number needed to read of 1206 citations (IQR 205-5810). (Abstract)
 
> [2.6] Sensitivity, % Precision, % NNR, N Word count, N Failed queries, N (%)b Overall Human querya 100 (88-100) 0.17 (0.03-0.62) 580 (161-3466) 144 (96-240) 0 (0%) Mistral-Instruct-7b trained on title and key questions query 86 (51-100) 0.11 (0.03-0.58) 908 (171-3906) 66 (49-83) 2 (3%) Mistral-Instruct-7b trained on title only query 85 (40-100) 0.08 (0.02-0.49) 1206 (205-5810) 71 (55-83) 1 (2%) Wang data Human querya 91.29 (84.29-100) 0.19 (0.03-0.74) 526 (135-3553) 120 (84-208) 0 (0%) Mistral-Instruct-7b trained on title and key questions query 69.23 (40.94-99.74) 0.07 (0.02-0.65) 1477 (155-4689) 65 (44-74) 2 (3%) Mistral-Instruct-7b trained on title only query 58.33 (38.34-100) 0.06 (0.01-0.87) 1653 (115-7031) 67 (52-76) 1 (2%) Adam data Human querya 100 (100-100) 0.17 (0.12-0.35) 590 (282-836) 230 (116-304) 0 (0%) Mistral-Instruct-7b trained on title and key questions query 91.83 (68.09-100) 0.15 (0.03-0.53) 661 (188-3226) 70 (57-84) 0 (0%) Mistral-Instruct-7b trained on title only query 88.16 (69.93-99.75) 0.30 (0.02-0.44) 331 (227-4588) 70 (56-90) 0 (0%) All measures median (IQR), except where explicitly noted. (Results)
 
> [2.7] mapping the question to a basic search, at least identifying what are the different chunks” [Participant 7] 3b. (Results)
 
> [2.8] Second, the tool-generated queries are not an end point in and of themselves. (Results)
 
> [2.9] They lack both the necessary sensitivity and pre- cision to be used without scrutiny. (Results)
 
> [2.10] We evaluated the models quantitatively using an evaluation dataset of 57 SRs and qualitatively through semi-structured interviews with 8 experienced medical librarians. (Methods)
 
> [2.11] Wang et al13 developed a zero-shot (in that the models were not spe- cifically trained for the task) approach using ChatGPT-3.5, producing very high precision but (unacceptably) low sensi- tivity results. (Body)
 
> [2.12] The Wang’s prompts, when run in GPT-4, had worse sensitivity than the GPT-3.5 results reported in their paper. (Results)
 
> [2.13] 7, No. 3 5 largely derived from systematic reviews for the AHRQ EPC program) than on the Wang dataset (which was mostly based on Cochrane reviews). (Results)
 
> [2.14] However, it may be that the Wang topics were more challenging, given that the sensitivity of the human generated queries for this dataset was also lower. (Results)
 
> [2.15] The models cannot replace thoughtful search query design but may be useful in providing suggestions for key words and the framework for the query. (Abstract)
 
`3.` De Cassai A, Dost B, Karapınar YE, et al. Evaluating the utility of large language models in generating search strings for systematic reviews in anesthesiology: a comparative analysis of top-ranked journals. *Regional Anesthesia & Pain Medicine.* 2025;51:554-557. doi:10.1136/rapm-2024-106231 · [Access through your institution](https://search.library.smu.edu.sg/openurl/65SMU_INST/65SMU_INST:SMU_NDE?genre=article&aulast=De+Cassai&issn=1098-7339&title=Regional+Anesthesia+and+Pain+Medicine&atitle=Evaluating+the+utility+of+large+language+models+in+generating+search+strings+for+systematic+reviews+in+anesthesiology%3A+a+comparative+analysis+of+top-ranked+journals&volume=51&issue=5&spage=554&epage=557&date=2026-05-01&rft_id=info%3Adoi%2F10.1136%2Frapm-2024-106231&rft_id=info%3Apmid%2F39828514&sid=LibKey&utm_source=consensus)
 
> [3.1] The original search string used by the PubMed retrieved studies achieved a significantly higher retrieval rate of 65% (43%–81%), which was statistically different from both LLM groups (p=0.001 for both comparisons). (Results)
 
> [3.2] The “Meta-Analysis Librarian” model successfully retrieved 24% (13%–38%) of the relevant references, outperforming other LLM strategies, which achieved lower retrieval rates at 6% (0%–14%). (Results)
 
> [3.3] Results: Original search strings demonstrated superior performance with a 65% (IQR: 43%-81%) retrieval rate, which was statistically different from both LLM groups in PubMed retrieved studies (p=0.001). (Abstract)
 
> [3.4] This study evaluated the effectiveness of LLMs in generating search strings capable of accurately retrieving studies from PubMed, as compared with the original search strings. (Results)
 
> [3.5] Conclusion: The findings of this study highlight the significant advantage of using original search strings over LLM-generated search strings in PubMed retrieval studies. (Abstract)
 
> [3.6] Third, we did not specifically track whether the search strategies generated by the LLMs identified references that were relevant to the SR topic but not included in the original references. (Results)
 
> [3.7] Second, our study focused on a narrow range of SRs within anesthesiology, which may reduce the generalizability of our findings to other medical fields. (Results)
 
`4.` Park HW, Shin DM, Kim NW. Quality Evaluation of Generative AI–Based Search Strategies in Systematic Reviews and Comparison of Search Performance with Human Expert (Medical Librarian). *한국의학도서관협회지.* 2025;52:28-47. doi:10.69528/jkmla.2025.52.1.28 · [Access through your institution](https://search.library.smu.edu.sg/openurl/65SMU_INST/65SMU_INST:SMU_NDE?genre=article&aulast=Park&issn=2383-8809&title=Journal+of+the+Korean+Medical+Library+Association&atitle=Quality+Evaluation+of+Generative+AI%E2%80%93Based+Search+Strategies+in+Systematic+Reviews+and+Comparison+of+Search+Performance+with+Human+Expert+%28Medical+Librarian%29&volume=52&issue=1&spage=28&epage=47&date=2025-12-01&rft_id=info%3Adoi%2F10.69528%2Fjkmla.2025.52.1.28&rft_id=info%3Apmid%2F&sid=LibKey&utm_source=consensus)
 
> [4.1] Recently, generative artificial intelligence (AI) tools such as ChatGPT and Gemini have been explored as aids for search strategy development; however, concerns remain regarding logical errors, limited understanding of controlled vocabularies, and reproducibility. (Abstract)
 
> [4.2] In the performance evaluation, the human expert achieved the highest sensitivity (54.7%), followed by Gemini 2.5 (advanced prompt) at 49.6% and ChatGPT-5 (intermediate prompt) at 46.8%. (Abstract)
 
> [4.3] Generative AI is a useful auxiliary tool for deriving initial search concepts and expanding natural language terms; however, verification by medical librarians remains essential to ensure appropriate controlled vocabulary use and syntactic accuracy. (Abstract)
 
> [4.4] As prompt levels advanced, generative AI showed improved structural systematicity in search strategies; however, limitations persisted in the accurate application of database-specific syntax (truncation, field tags) and controlled vocabularies (MeSH/Emtree). (Abstract)
 
> [4.5] This study evaluates the quality of search strategies generated by generative AI for a specific clinical topic and compares their retrieval performance with those developed by professional medical librarians. (Abstract)
 
> [4.6] Its performance was evaluated qualitatively using the PRESS 2015 Evidence-Based Guideline Checklist and quantitatively by calculating sensitivity (recall) and precision. (Abstract)
 
> [4.7] Future research should encompass diverse clinical questions beyond a single topic and continuously evaluate the performance of rapidly evolving AI models. (Abstract)
 
`5.` Parisi V, Sutton A. The role of ChatGPT in developing systematic literature searches: an evidence summary. *Journal of EAHIL.* 2024;20:30-34. doi:10.32384/jeahil20623 · [Access through your institution](https://search.library.smu.edu.sg/openurl/65SMU_INST/65SMU_INST:SMU_NDE?genre=article&aulast=Parisi&issn=1841-0715&title=Journal+of+the+European+Association+for+Health+Information+and+Libraries&atitle=The+role+of+ChatGPT+in+developing+systematic+literature+searches%3A+an+evidence+summary&volume=20&issue=2&spage=30&epage=34&date=2024-06-27&rft_id=info%3Adoi%2F10.32384%2Fjeahil20623&rft_id=info%3Apmid%2F&sid=LibKey&utm_source=consensus)
 
> [5.1] At present, limitations outweigh the strengths of ChatGPT for systematic literature searching, caution should be exercised, and human oversight is essential. (Abstract)
 
> [5.2] The aim of this article is to identify and summarise the current research literature on using ChatGPT to develop systematic literature searches. (Methods)
 
> [5.3] More research is required, and information specialists and librarians are in a prime position to develop guidelines and share examples of best practice. (Abstract)
 
> [5.4] Expert intervention is necessary to tailor the queries to the specific requirements of the systematic review and to optimise the search results (5). (Body)
 
`6.` Wang S, Scells H, Koopman B, Zuccon G. AutoBool: Reinforcement-Learned LLM for Effective Automatic Systematic Reviews Boolean Query Generation. *Conference of the European Chapter of the Association for Computational Linguistics.* 2026. doi:10.18653/v1/2026.eacl-long.68
 
> [6.1] AutoBool addresses this challenge by using RL to directly optimize query generation with retrieval measures, without requiring target queries. (Abstract)
 
> [6.2] It also approaches effectiveness of expert-authored queries while retrieving 10–16 times fewer documents. (Abstract)
 
> [6.3] Experiments on our new dataset and two established datasets (CLEF TAR and Seed Collection) show that AutoBool significantly out-performs zero-shot/few-shot prompting and matches or exceeds the effectiveness of much larger GPT-based models (e.g., GPT-4o, O3) using smaller backbones. (Abstract)
 
> [6.4] To support this effort, we create and release the largest dataset of its kind: 65 588 topics in total for training and evaluating the task of automatic Boolean query formulation. (Abstract)
 
`7.` Wang Z, Cao L, Danek BP, Jin Q, Lu Z, Sun J. Accelerating clinical evidence synthesis with large language models. *npj Digital Medicine.* 2025;8:509-509. doi:10.1038/s41746-025-01840-7 · [Access through your institution](https://libkey.io/libraries/646/articles/670710935/full-text-file?utm_source=api_3508&allow_speedbump=true)
 
> [7.1] In contrast, TrialMind is designed to produce comprehensive queries through a pipeline that includes query generation, augmentation, and refinement. (Results)
 
> [7.2] For study search, it achieves high recall rates (Ours 0.711-0.834 v.s. Human baseline 0.138-0.232). (Abstract)
 
> [7.3] We created two baselines as the comparison: GPT-4 and Human. (Results)
 
> [7.4] 106, and the Human baseline got Recall = 0 . (Results)
 
> [7.5] Previous approaches propose to prompt LLMs to generate the searching query directly, 9 which can induce incomplete searching results due to the limited knowledge of LLMs. (Results)
 
> [7.6] These findings show the promise of accelerating clinical evidence synthesis driven by human-AI collaboration. (Abstract)
 
`8.` Budau L, Finney R, Ensan F. Empowering open medium-sized generative language models for effective structured search in biomedical systematic reviews. *International Journal of Medical Informatics.* 2026;216:106463-106463. doi:10.1016/j.ijmedinf.2026.106463 · [Access through your institution](https://libkey.io/libraries/646/articles/709358983/full-text-file?utm_source=api_3508&allow_speedbump=true)
 
> [8.1] Methods: This study proposes a novel, three-stage framework that employs medium-sized, open-source generative models, specifically BioGPT and BioT5, for automated Boolean query generation over PubMed. (Abstract)
 
> [8.2] On the CLEF TAR dataset, it achieves a Precision of 0.2544, F1 of 0.2392, MAP@1000 of 0.1424, and NDCG@1000 of 0.2490, which surpasses all baselines. (Abstract)
 
> [8.3] On the FASS dataset, it reaches a Recall of 0.1801 and NDCG@1000 of 0.0900, again outperforming all competing models. (Abstract)
 
> [8.4] We evaluate performance on two benchmark datasets: CLEF TAR and FASS-BSLR. (Abstract)
 
> [8.5] Recent advances in large language models (LLMs) have demonstrated potential, yet most existing approaches rely on zero-shot prompting of commercial models, overlooking the cost-efficiency and domain adaptability of fine-tuned open-source alternatives. (Abstract)
 
`9.` Xie C, Huang X, Zhengquan D, Huang K, Wang B, Liang H. Evaluating Large Language Models for Query Refinement in Systematic Review Retrieval of Traditional Chinese Medicine. *Current Bioinformatics.* 2026;21. doi:10.2174/0115748936492177260915061800 · [Access through your institution](https://search.library.smu.edu.sg/openurl/65SMU_INST/65SMU_INST:SMU_NDE?genre=article&aulast=Xie&issn=1574-8936&title=Current+Bioinformatics&atitle=Evaluating+Large+Language+Models+for+Query+Refinement+in+Systematic+Review+Retrieval+of+Traditional+Chinese+Medicine&volume=21&issue=&spage=&epage=&date=2026-09-30&rft_id=info%3Adoi%2F10.2174%2F0115748936492177260915061800&rft_id=info%3Apmid%2F&sid=LibKey&utm_source=consensus)
 
> [9.1] results: Results: Compared with manual queries, LLM assisted retrieval achieved higher precision and F1 scores but generally showed slightly lower recall. (Abstract)
 
> [9.2] Manually constructed search queries served as the reference comparator. (Abstract)
 
> [9.3] Conclusion: LLMs and prompt engineering may function as complementary tools for literature retrieval in TCM systematic reviews but cannot currently replace manual query construction. (Abstract)
 
> [9.4] These metrics were calculated against a reference dataset derived from previously published systematic reviews and meta-analyses rather than an exhaustive relevance standard. (Abstract)
 
> [9.5] Literature retrieval was conducted in CNKI, Wanfang Data, PubMed, and Embase for three representative disease domains: psoriasis, COVID-19, and type 2 diabetes mellitus. (Abstract)
 
`10.` Yadav V, Trushna T, Mandal UK, et al. AI-assisted search strategy construction with step-by-step instructions to execute and manage searches across major databases. *Medical Reference Services Quarterly.* 2025;45:1-26. doi:10.1080/02763869.2025.2595567 · [Access through your institution](https://libkey.io/libraries/646/articles/693537696/full-text-file?utm_source=api_3508&allow_speedbump=true)
 
> [10.1] This manuscript introduces a generative artificial intelligence (AI)-assisted prompt template designed to help users translate their self-compiled keyword lists into database-ready, syntactically correct search strategies. (Abstract)
 
> [10.2] A small pilot test with three independent reviewers demonstrated that the workflow was usable and generated search strategies that ran without syntax errors. (Abstract)
 
> [10.3] The template is supported by detailed, step-by-step guidance for executing and managing searches across major databases, including PubMed, Embase, Scopus, Web of Science, and the Cochrane Library. (Abstract)
 
`11.` Gitman V, Maxwell CJ, Gamble J. Enhancing search strategies for systematic reviews on drug Harms: An evaluation of the utility of ChatGPT in error detection and keyword generation. *Computers in Biology and Medicine.* 2025;193:110464-110464. doi:10.1016/j.compbiomed.2025.110464 · [Access through your institution](https://libkey.io/libraries/646/articles/664998512/full-text-file?utm_source=api_3508&allow_speedbump=true)
 
> [11.1] Discussion and conclusion: ChatGPT effectively detected errors and generated relevant keywords, showing potential as a tool for evidence retrieval on drug harms. (Abstract)
 
> [11.2] The aim of this study was to evaluate ChatGPT's ability to enhance search strategies for systematic reviews of drug harms by identifying missing and generating omitted keywords. (Abstract)
 
> [11.3] Results: ChatGPT identified the introduced errors in all search strategies. (Abstract)
 
> [11.4] Similarly, the mean proportion of keywords recreated by ChatGPT was 49 % using strict matching increasing to 71 % with semantic matching. (Abstract)
 
`12.` Nasser F, Trad FS, Mohanna A, Fuleihan GE, Chehab A. Chained Prompting for Better Systematic Review Search Strategies. *International Conference on Foundation and Large Language Models (FLLM).* 2025. doi:10.1109/fllm67465.2025.11391048
 
> [12.1] When considering all strategies (without filtering), our method achieves an average recall of 0.87 for the full pipeline. (Results)
 
> [12.2] Using our designed prompt to extract PICO elements significantly enhanced the results, raising the average recall to 0.87, and to 0.90 when strategies with recall below 0.2 were excluded as shown in Table I. (Results)
 
> [12.3] | Model / Approach | Average Recall | Average Recall ( > 0.2 only) | |-------------------------------|------------------|--------------------------------| | GPT-4o | 0.10 | - | | LEADS | 0.24 | - | | LEADS+ensemble | - | 0.82 | | Our model (LEADS' PICO start) | 0.62 | 0.80 | | Our model (Full pipeline) | 0.87 | 0.90 | setting, our pipeline starting from the PICO elements provided by LEADS achieves a recall of 0.80, while our full pipeline , which includes the objective reformulation step, reaches 0.90. (Results)
 
> [12.4] The baseline GPT-4o achieves only 0.10 average recall, highlighting the limitations of direct prompting. (Results)
 
`13.` Kusa W, Scells H, Staudinger M, Hanbury A. Leveraging Cochrane Systematic Literature Reviews for Prospective Evaluation of Large Language Models. *CEUR Workshop Proceedings.* 2024.
 
> [13.1] In essence, we provide a way to evaluate systematic review automation methods that strictly guarantees no train-test leakage. (Abstract)
 
> [13.2] This paper highlights limitations in current LLM evaluation methodologies by advocating for a real-world, evolving and dynamic dataset. (Abstract)
 
> [13.3] However, evaluating methods that use LLMs poses one glaring risk: it is often unknown whether the LLM was trained on systematic reviews, the data used to evaluate many areas of systematic review automation. (Abstract)
 
> [13.4] We aim to mitigate data contamination and prompt sensitivity through prospective evaluation. (Abstract)
 
`14.` Yao JJ, Lopez RD, Rizk AA, Aggarwal ML, Namdari S. Evaluation of a Popular Large Language Model in Orthopedic Literature Review: Comparison to Previously Published Reviews.. *The archives of bone and joint surgery.* 2025;13:460-469. doi:10.22038/abjs.2025.84896.3874
 
> [14.1] Results: ChatGPT captured a median of 91% (interquartile range, IQR 84%, 94%) of articles in the published systematic reviews. (Abstract)
 
> [14.2] By using previously published systematic reviews as a gold standard, we engineered our approaches in an artificial way to identify target articles, which does not fully answer the question of whether ChatGPT can conduct a systematic literature review. (Results)
 
> [14.3] A prospective study of ChatGPT’s capabilities in systematic review, comparing ChatGPT’s performance head-to-head to a human, traditional search team is needed. (Results)
 
> [14.4] During each part of this study, the primary outcome was the percentage of articles in the systematic reviews that ChatGPT’s search strategy captured, and the secondary outcomes were measures of search efficiency – precision and F-score. (Results)
 
> [14.5] After screening of these abstracts, ChatGPT was able to capture a median of 75% (IQR 70%, 79%) of articles included in the published systematic reviews. (Abstract)
 
> [14.6] Methods: We identified five systematic reviews published in the Journal of Bone and Joint Surgery from 2021 to 2022. (Abstract)
 
`15.` Wang S, Scells H, Koopman B, Zuccon G. Reassessing Large Language Model Boolean Query Generation for Systematic Reviews. *International ACM SIGIR Conference on Research and Development in Information Retrieval (SIGIR).* 2025. doi:10.1145/3726302.3730329
 
> [15.1] When comparing different prompts, zero-shot formulation prompts (p1–p3) generally obtain higher precision but lower recall compared to one-shot formulation prompts (p4–p5). (Results)
 
> [15.2] Our findings show that query formulation effectiveness varies significantly across models and prompt designs. (Conclusion)
 
> [15.3] Overall, LLMs show promise for Boolean query generation, but their effectiveness depends on model selection and prompt strategies. (Conclusion)
 
> [15.4] [2023c], the impact of which is illustrated in Table 1, namely: 1.Query Validation: The original study checked the validity of generated Boolean queries and regenerated them when a malformed query was generated. (Introduction)
 
> [15.5] This discrepancy highlights one of the issues with the reproducibility study: it does not verify the validity of generated Boolean queries, leading to many invalid queries that retrieve no results. (Results)
 
> [15.6] 1. query validation plays the biggest role in the difference in query formulation effectiveness observed by Staudinger et al. (Discussion)
 
> [15.7] In properly validating generated queries and choosing appropriate seed studies, we were able to replicate the results of Wang et al. (Discussion)
 
> [15.8] As a result, its findings diverged significantly from the original study. (Introduction)
 
> [15.9] In this work, we systematically reproduce both studies while addressing these overlooked factors. (Introduction)
 
> [15.10] Average recall is now only approximately 15% lower than that of the manual queries on both collections, whereas the original study reported a 35% gap on CLEF and a 60% gap on the Seed collection. (Results)
 
> [15.11] Given the fact that the test collections used in this paper and the systematic reviews underlying them are openly available on the web, this increase in effectiveness could be due to them ending up in the training data for many of these models. (Discussion)
 
`16.` Staudinger M, Kusa W, Piroi F, Lipani A, Hanbury A. A Reproducibility and Generalizability Study of Large Language Models for Query Generation. *Annual International ACM SIGIR Conference on Research and Development in Information Retrieval in the Asia Pacific Region (SIGIR-AP).* 2024. doi:10.1145/3673791.3698432
 
> [16.1] Therefore, we implemented a pipeline, which automatically creates a Boolean query for a given review topic by using a previously defined LLM, retrieves all documents for this query from the PubMed database and then evaluates the results. (Abstract)
 
> [16.2] This paper presents an extensive study of Boolean query generation using LLMs for systematic reviews, reproducing and extending the work of Wang et al. and Alaniz et al. (Abstract)
 
> [16.3] When looking at the Recall, as displayed in Table 3, we can see that the all our models outperform the presented results on the Seed dataset by the authors, but perform worse on the CLEF TAR dataset. (Results)
 
`17.` Guimarães NS, Joviano‐Santos JV, Reis MG, Martins‐Chaves RR. Development of search strategies for systematic reviews in health using ChatGPT: a critical analysis. *Journal of Translational Medicine.* 2024;22:1-1. doi:10.1186/s12967-023-04371-5 · [Access through your institution](https://libkey.io/libraries/646/articles/599795592/full-text-file?utm_source=api_3508&allow_speedbump=true)
 
> [17.1] After structuring the central question, we asked ChatGPT to create the search strategy for the MEDLINE database (Additional file 1: Fig S1) and, after this guidance, we requested the development of search strategies that reflected the central question adapted for two other databases widely used in systematic reviews, LILACS and Embase, with the specific inclusion of descriptor bases (MeSH, DeCS, and Emtree) (Additional file1: Fig S2). (Results)
 
> [17.2] We present the manual search performed by a methodologist and validated by the librarian (Additional file1: Fig S3). (Results)
 
`18.` Wang Z, Cao L, Jin Q, et al. A foundation model for human-AI collaboration in medical literature mining. *Nature Communications.* 2025;16:8361-8361. doi:10.1038/s41467-025-62058-5 · [Access through your institution](https://libkey.io/libraries/646/articles/676258595/full-text-file?utm_source=api_3508&allow_speedbump=true)
 
> [18.1] Our test set encompasses over 10,000 systematic reviews across diverse therapeutic areas (Fig.2b). (Results)
 
> [18.2] In experiments, LEADS demonstrates consistent improvements over four cutting-edge large language models (LLMs) on six literature mining tasks, e.g., study search, screening, and data extraction. (Abstract)
 
> [18.3] In our previous study, we observed that queries directly synthesized by GPT-4o typically retrieved fewer than 10% of ground-truth studies in the search results32. (Results)
 
> [18.4] Here, we present LEADS, an AI foundation model trained on 633,759 samples curated from 21,335 systematic reviews, 453,625 clinical trial publications, and 27,015 clinical trial registries. (Abstract)
 
`19.` Budau L, Ensan F. Fully Automated Scholarly Search for Biomedical Systematic Literature Reviews. *IEEE Access.* 2024;12:83764-83773. doi:10.1109/access.2024.3405529 · [Access through your institution](https://libkey.io/libraries/646/articles/617826958/full-text-file?utm_source=api_3508&allow_speedbump=true)
 
> [19.1] PubMed-Title shows a better performance in terms of precision, recall, and NDCG at the position of 10 than all methods that search over the indexed dump and the manual queries searched over PubMed. (Results)
 
> [19.2] Table 4 shows that manually crafted queries outperform all basic methods in terms of recall at the position of 1000. (Results)
 
> [19.3] We show that the introduced model is even more effective than manual queries in terms of Precision, Recall, NDCG, and MAP in positions 10, and 100, but falls short of the recall that manual queries achieve at position 1000. (Abstract)
 
`20.` Chen Z, Liu T, Mo Y, et al. MedRAGent: An Automatic Literature Retrieval and Screening System Utilizing Large Language Models with Retrieval-Augmented Generation. *medRxiv.* 2025. doi:10.1101/2025.09.18.25335860
 
> [20.1] We first evaluated the Boolean query construction ability of MedRAGent. (Results)
 
> [20.2] MedRAGent achieved an overall precision of 0.0271, recall of 0.8308, and an F1-score of 0.0525 in Boolean query construction (Table 1). (Results)
 
`21.` Demir GB, Sükut Y, Duran GS, Topsakal KG, Görgülü S. Enhancing systematic reviews in orthodontics: a comparative examination of GPT-3.5 and GPT-4 for generating PICO-based queries with tailored prompts and configurations. *European Journal of Orthodontics.* 2024;46:cjae011. doi:10.1093/ejo/cjae011 · [Access through your institution](https://search.library.smu.edu.sg/openurl/65SMU_INST/65SMU_INST:SMU_NDE?genre=article&aulast=Demir&issn=0141-5387&title=The+European+Journal+of+Orthodontics&atitle=Enhancing+systematic+reviews+in+orthodontics%3A+a+comparative+examination+of+GPT-3.5+and+GPT-4+for+generating+PICO-based+queries+with+tailored+prompts+and+configurations&volume=46&issue=2&spage=cjae011&epage=&date=2024-04-01&rft_id=info%3Adoi%2F10.1093%2Fejo%2Fcjae011&rft_id=info%3Apmid%2F38452222&sid=LibKey&utm_source=consensus)
 
> [21.1] Materials/methods: Five databases were perused to curate a sample of 77 systematic reviews and meta-analyses published between 2016 and 2021. (Abstract)
 
> [21.2] Statistically significant differences in accuracy were observed in specific categories, with GPT-4 often outperforming GPT-3.5. (Abstract)
 
`22.` Bourgeois JP, Ellingson H. Ability of ChatGPT to Generate Systematic Review Search Strategies Compared to a Published Search Strategy. *Medical Reference Services Quarterly.* 2025;44:279-291. doi:10.1080/02763869.2025.2537075 · [Access through your institution](https://libkey.io/libraries/646/articles/670231724/full-text-file?utm_source=api_3508&allow_speedbump=true)
 
> [22.1] Using a recently published systematic review as a model, we compared the review's published Medline OVID search strategy with 3 strategies that ChatGPT created when prompted with the review's objective. (Abstract)
 
> [22.2] Then we ran the published review and each LLM search strategy through Medline to compare the results with the articles identified by the review's authors to be important. (Abstract)
 
`23.` Alaniz L, Vu C, Pfaff MJ. The Utility of Artificial Intelligence for Systematic Reviews and Boolean Query Formulation and Translation. *Plastic & Reconstructive Surgery Global Open.* 2023;11:e5339-e5339. doi:10.1097/gox.0000000000005339 · [Access through your institution](https://libkey.io/libraries/646/articles/592416802/full-text-file?utm_source=api_3508&allow_speedbump=true)
 
> [23.1] [See Figure 1 for example of translations] - Its next task was to formulate a Boolean query for PubMed, which was comprehensive and yielded 766 results. (Results)
 
> [23.2] All translated search strings were reliable and produced relevant results. (Results)
 
> [23.3] ChatGPT-4’s final task was to translate the PubMed Boolean query into a search string compatible with other databases (Fig. 1). (Results)
 
> [23.4] To confirm the generalizability across diverse topics, we implemented our process on existing systematic reviews published in Plastic and Reconstructive Surgery within the reconstructive and cosmetic sections. (Results)
 
> [23.5] Although ChatGPT should not replace researchers, we have demonstrated how it can enhance and streamline the process of conducting thorough literature searches. (Results)
 
`24.` Chen X, Xue Z. Large language models streamline automated systematic review: A preliminary study. *arXiv.* 2025;abs/2502.15702. doi:10.48550/arxiv.2502.15702
 
> [24.1] We assessed GPT-4, Claude-3, and Mistral 8x7B across four systematic review tasks: study design formulation, search strategy development, literature screening, and data extraction. (Results)
 
> [24.2] Search Strategies: Large Language Models (LLMs) were provided with standard PICO and eligibility criteria and were tasked with formulating search terms for MEDLINE, Embase, and the Cochrane Library using this information. (Methods)
 
`25.` Marassi DA, Pereira JA, Felizardo KR. Comparing LLMs and Proposing an ML-Based Approach for Search String Generation in Systematic Literature Reviews. *Simpósio Brasileiro de Engenharia de Software (SBES).* 2025. doi:10.5753/sbes.2025.11612
 
> [25.1] (i) An empirical evaluation of how three different LLMs (LLaMA, Mistral, and Gemma) perform in the task of generating search strings for SLRs, using a real-world SLR as the ground truth. (Results)
 
> [25.2] Our results suggest that, while LLMs can assist in search string formulation, their effectiveness is inconsistent and sensitive to input conditions. (Abstract)
 
> [25.3] (iii) A methodological framework for evaluating AI-assisted search strategies in SLRs, including standardized metrics (precision, coverage, relative precision of review, and F1-score) and a controlled experimental setup. (Results)
