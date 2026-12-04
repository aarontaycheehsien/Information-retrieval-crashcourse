# Can large language models generate Boolean search strategies for systematic…

**Question:** Can large language models generate Boolean search strategies for systematic reviews as effectively as expert human searchers? Identify empirical evaluations and methodological studies of LLM-generated Boolean database search strategies for systematic reviews, including comparisons with expert or published human strategies and measurements of recall, precision and search quality. Include relevant studies regardless of whether results favour LLMs or humans. Provide a ranked list of relevant papers, most relevant first, with titles and DOIs where available, and summarise the evidence. Aim for at least 20 relevant papers if available; do not pad with irrelevant papers.

# No, **LLMs do not yet match expert human searchers** for **systematic-review Boolean strategies**, though newer guided systems are improving.


The literature is not evenly split. Most direct comparative evaluations find that unaided or lightly prompted LLMs retrieve fewer relevant studies than expert or published human strategies, mainly because recall remains too low or too unstable for high-recall review searching.  
**Figure 1:** Consensus on LLM versus human Boolean search effectiveness

LLM search-strategy studies cluster into direct head-to-head evaluations, prompt/method optimization studies, and methodological papers on how to evaluate search quality. Across those facets, the central pattern is consistent: LLMs can often draft usable starting queries and sometimes improve precision, but expert humans still set the standard for dependable, reproducible high-recall searching [[1.1]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[2.1]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) [[3.1]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/) [[4.1]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[5.1]](https://consensus.app/papers/xie-huang-evaluating-large-language-models-for-query/w:6b3c6878-cf92-41cd-b2ae-94d26045eaad/).

## Direct Comparative Evidence

## Boolean Query Effectiveness of LLMs
| Evidence Strength | Claim |
|---|---|
| Evidence strength: Strong (8/10) | **Published or expert human strategies usually achieve higher recall/sensitivity** than LLM-generated Boolean searches in direct comparisons [[2.2]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) [[3.2]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/) [[4.1]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[6.1]](https://consensus.app/papers/tam-tung-development-and-evaluation-of-a-generative-ai/w:124fb1fb-2ae8-4764-92cd-56883591638a/) |
| Evidence strength: Moderate (7/10) | **LLM-generated strategies often trade recall for precision** or narrower retrieval sets, which can be acceptable for scoping or rapid reviews but not standard high-recall systematic reviews [[1.2]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.3]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[3.3]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/) [[5.1]](https://consensus.app/papers/xie-huang-evaluating-large-language-models-for-query/w:6b3c6878-cf92-41cd-b2ae-94d26045eaad/) |
| Evidence strength: Moderate (6/10) | **Prompting, seed studies, and model choice materially change results**, so performance is highly method-dependent rather than a stable property of “LLMs” in general [[7.1]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[7.2]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[7.3]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[6.2]](https://consensus.app/papers/tam-tung-development-and-evaluation-of-a-generative-ai/w:124fb1fb-2ae8-4764-92cd-56883591638a/) |

**Figure 2:** Strength of evidence on LLM Boolean search effectiveness

The clearest direct evidence comes from benchmark studies that execute generated PubMed queries and compare retrieved PMIDs against gold-standard included studies. In the first large-scale evaluation, ChatGPT-generated formulation prompts achieved much higher precision than automatic baselines, but recall was consistently lower than original human-authored queries, making the method better suited to rapid reviews than exhaustive systematic reviews [[1.2]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.4]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.3]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.5]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/).

That pattern persists in later comparisons against human or published strategies. A fine-tuned Mistral model trained on 10,346 PROSPERO searches reached median sensitivity of 85% to 86% across 57 reviews, but human queries still had median sensitivity of 100% and better precision-adjusted workload in the full evaluation set [[2.3]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) [[2.2]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) [[2.4]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/). In anesthesiology, original PubMed search strings had a median retrieval rate of 65%, versus 24% for the best custom LLM and 6% for ChatGPT-4o prompts [[3.2]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/) [[3.4]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/) [[3.5]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/) [[3.6]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/).

Single-topic librarian comparisons reach similar conclusions. In a three-database obesity psychotherapy test set built from Cochrane reviews, the medical librarian achieved the highest sensitivity at 54.7%, ahead of Gemini 2.5 with advanced prompting at 49.6% and ChatGPT-5 with intermediate prompting at 46.8%, while precision stayed below 1% for all approaches [[4.2]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[4.3]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[4.1]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[4.4]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/). A 50-review evaluation of a custom ChatGPT-based searching chatbot also found only a median 67.4% identification of included studies overall, rising to 72.0% for indexed studies, which the authors explicitly framed as useful starting support rather than a replacement for experts [[6.3]](https://consensus.app/papers/tam-tung-development-and-evaluation-of-a-generative-ai/w:124fb1fb-2ae8-4764-92cd-56883591638a/) [[6.1]](https://consensus.app/papers/tam-tung-development-and-evaluation-of-a-generative-ai/w:124fb1fb-2ae8-4764-92cd-56883591638a/) [[6.4]](https://consensus.app/papers/tam-tung-development-and-evaluation-of-a-generative-ai/w:124fb1fb-2ae8-4764-92cd-56883591638a/) [[6.5]](https://consensus.app/papers/tam-tung-development-and-evaluation-of-a-generative-ai/w:124fb1fb-2ae8-4764-92cd-56883591638a/).

A few narrower studies look more favorable to LLMs, but usually under conditions that soften the comparison. In orthopedic reviews, ChatGPT-designed database strategies captured a median 91% of included articles, but did so with roughly eight times more abstracts retrieved than the original reviews, so recall came with much lower efficiency [[8.1]](https://consensus.app/papers/yao-lopez-evaluation-of-a-popular-large-language-model-in/w:81edd902-3144-412f-8613-2eaa50f58154/) [[8.2]](https://consensus.app/papers/yao-lopez-evaluation-of-a-popular-large-language-model-in/w:81edd902-3144-412f-8613-2eaa50f58154/) [[8.3]](https://consensus.app/papers/yao-lopez-evaluation-of-a-popular-large-language-model-in/w:81edd902-3144-412f-8613-2eaa50f58154/). In plastic surgery, ChatGPT-4 could help recreate or translate search strings aligned with author-generated strategies, but that study was framed as augmentation and did not report full benchmark recall/precision against exhaustive gold standards [[9.1]](https://consensus.app/papers/alaniz-vu-the-utility-of-artificial-intelligence-for/w:bcfe0737-9920-4d62-8a64-e9a12db6d131/) [[9.2]](https://consensus.app/papers/alaniz-vu-the-utility-of-artificial-intelligence-for/w:bcfe0737-9920-4d62-8a64-e9a12db6d131/).

## What Improves Performance

Search-strategy performance has progressed through three phases since 2023.

- **2016**
  - 1 paper: [[10]](https://consensus.app/papers/mcgowan-sampson-press-peer-review-of-electronic-search-strategies/w:c19a36dc-0f8f-4897-bece-b275364bbf59/)
- **2019**
  - 1 paper: [[11]](https://consensus.app/papers/oliván-cuenca-errors-in-search-strategies-used-in-systematic/w:ecc7b002-1934-4498-9c76-f66ff4bf4410/)
- **2021**
  - 1 paper: [[12]](https://consensus.app/papers/wang-li-mesh-suggester-a-library-and-system-for-mesh-term/w:9c5df1c0-ea49-4da3-8498-c7ca0abef75b/)
- **2022**
  - 1 paper: [[13]](https://consensus.app/papers/demars-perruso-mesh-and-textword-search-strategies-precision/w:9ae89d2e-1a21-4adc-bb0f-c2762bcb7d12/)
- **2023**
  - 2 papers: [[1]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[9]](https://consensus.app/papers/alaniz-vu-the-utility-of-artificial-intelligence-for/w:bcfe0737-9920-4d62-8a64-e9a12db6d131/)
- **2024**
  - 2 papers: [[2]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) [[14]](https://consensus.app/papers/yu-kincaide-an-empirical-study-evaluating-chatgpt-s/w:c978ae0f-ab19-4d78-84aa-45a8b9bd5769/)
- **2025**
  - 8 papers: [[3]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/) [[4]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[7]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[8]](https://consensus.app/papers/yao-lopez-evaluation-of-a-popular-large-language-model-in/w:81edd902-3144-412f-8613-2eaa50f58154/) [[15]](https://consensus.app/papers/nasser-trad-chained-prompting-for-better-systematic-review/w:2a607f54-74f4-4d0a-813a-87b0d63d8b61/) [[16]](https://consensus.app/papers/autobool-an-reinforcementlearning-trained-llm-for/w:2551a88b-265c-4319-9eb4-ce19a9e6604a/) [[17]](https://consensus.app/papers/treviño-ariascarrión-artificial-intelligence-in-systematic-reviews/w:48d3e1b2-05b7-4498-b706-c441054cf2d6/) [[18]](https://consensus.app/papers/lookingbill-khandelwal-ai-‐augmented-search-for-systematic-reviews-a/w:a2bdc66b-50d1-4c10-b1df-107158920b72/)
- **2026**
  - 4 papers: [[5]](https://consensus.app/papers/xie-huang-evaluating-large-language-models-for-query/w:6b3c6878-cf92-41cd-b2ae-94d26045eaad/) [[6]](https://consensus.app/papers/tam-tung-development-and-evaluation-of-a-generative-ai/w:124fb1fb-2ae8-4764-92cd-56883591638a/) [[19]](https://consensus.app/papers/wang-scells-autobool-reinforcementlearned-llm-for-effective/w:871cff4a-7dd1-4e9b-a842-6b6832fb884c/) [[20]](https://consensus.app/papers/budau-finney-empowering-open-mediumsized-generative-language/w:419a6a79-b83d-493a-bd44-ffd07009a981/)
Early work showed that naive prompting could produce valid Boolean syntax and sometimes useful keyword blocks, but usually at the cost of missed studies and poor controlled-vocabulary use. Later studies showed that examples, seed studies, and validation pipelines recover substantial recall. The newest work shifts from prompting alone toward fine-tuning, reinforcement learning, or hybrid retrieval pipelines that explicitly optimize recall and precision.  
**Figure 3:** Timeline of LLM Boolean search strategy research

## 2023 Baseline
The 2023 benchmark literature established both the promise and the main failure mode. ChatGPT could generate executable PubMed Boolean queries and often improve precision, yet recall losses were substantial and output varied across runs [[1.6]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.7]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.8]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.9]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/).

The same paper also showed that refinement is easier than formulation from scratch. When ChatGPT refined an existing seed query, precision and F-measures improved while recall dropped less severely than in de novo formulation, especially when the seed query came from the high-recall objective method [[1.10]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.11]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.12]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.13]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/).

## 2024 Optimization
The 2024 reproduction literature clarified that some apparent contradictions were methodological. Reassessments found that validating malformed queries, choosing good seed studies, and separating model from prompt effects materially change reported recall [[7.4]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[7.5]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[7.6]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[7.7]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/).

One-shot examples and guided prompting usually outperform naive zero-shot prompting. In the original benchmark, example prompts improved recall over simpler prompts [[1.14]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.15]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/), and the 2025 reassessment found guided-best strategies and combined-seed strategies could bring recall much closer to manual baselines, albeit often with lower precision [[7.8]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[7.9]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[7.10]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/).

## 2025–2026 Methods
More recent methods move beyond prompt-only generation. A chained-prompt pipeline reported mean recall of 0.87 across 81 reviews, rising to 0.90 when excluding very-low-recall failures, and 62 of 81 strategies achieved perfect recall in that evaluation [[15.1]](https://consensus.app/papers/nasser-trad-chained-prompting-for-better-systematic-review/w:2a607f54-74f4-4d0a-813a-87b0d63d8b61/) [[15.2]](https://consensus.app/papers/nasser-trad-chained-prompting-for-better-systematic-review/w:2a607f54-74f4-4d0a-813a-87b0d63d8b61/). The study still showed brittle failures when objectives were poorly reconstructed from titles and abstracts alone [[15.3]](https://consensus.app/papers/nasser-trad-chained-prompting-for-better-systematic-review/w:2a607f54-74f4-4d0a-813a-87b0d63d8b61/) [[15.4]](https://consensus.app/papers/nasser-trad-chained-prompting-for-better-systematic-review/w:2a607f54-74f4-4d0a-813a-87b0d63d8b61/).

Reinforcement-learning and domain-tuned systems appear strongest among newer methods. AutoBool reports that RL-trained smaller backbones can outperform zero-shot and few-shot prompting, match or exceed larger GPT-based models, and approach expert-authored effectiveness while retrieving 10–16 times fewer documents [[19.1]](https://consensus.app/papers/wang-scells-autobool-reinforcementlearned-llm-for-effective/w:871cff4a-7dd1-4e9b-a842-6b6832fb884c/) [[19.2]](https://consensus.app/papers/wang-scells-autobool-reinforcementlearned-llm-for-effective/w:871cff4a-7dd1-4e9b-a842-6b6832fb884c/) [[16.1]](https://consensus.app/papers/autobool-an-reinforcementlearning-trained-llm-for/w:2551a88b-265c-4319-9eb4-ce19a9e6604a/) [[16.2]](https://consensus.app/papers/autobool-an-reinforcementlearning-trained-llm-for/w:2551a88b-265c-4319-9eb4-ce19a9e6604a/). Likewise, open-source fine-tuned BioGPT outperformed commercial prompt-based baselines on benchmark datasets, though its recall on FASS remained 0.1801 and therefore still far below what expert review searching typically requires [[20.1]](https://consensus.app/papers/budau-finney-empowering-open-mediumsized-generative-language/w:419a6a79-b83d-493a-bd44-ffd07009a981/) [[20.2]](https://consensus.app/papers/budau-finney-empowering-open-mediumsized-generative-language/w:419a6a79-b83d-493a-bd44-ffd07009a981/) [[20.3]](https://consensus.app/papers/budau-finney-empowering-open-mediumsized-generative-language/w:419a6a79-b83d-493a-bd44-ffd07009a981/).

## Why LLM Strategies Fail

A recurring issue is controlled vocabulary. ChatGPT-generated searches frequently include incorrect or non-existent MeSH terms, and one benchmark found that 55% or more of generated MeSH terms were not valid vocabulary entries [[1.16]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.17]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.9]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/). That matters because controlled vocabulary often improves both recall and precision in biomedical searching, and missing or misapplied headings are a known source of retrieval error even in human strategies [[12.1]](https://consensus.app/papers/wang-li-mesh-suggester-a-library-and-system-for-mesh-term/w:9c5df1c0-ea49-4da3-8498-c7ca0abef75b/) [[13.1]](https://consensus.app/papers/demars-perruso-mesh-and-textword-search-strategies-precision/w:9ae89d2e-1a21-4adc-bb0f-c2762bcb7d12/) [[11.1]](https://consensus.app/papers/oliván-cuenca-errors-in-search-strategies-used-in-systematic/w:ecc7b002-1934-4498-9c76-f66ff4bf4410/).

Another recurring issue is instability. The same prompt can yield materially different Boolean queries and retrieval metrics across runs, especially for recall [[1.18]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.8]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.19]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/). Later work confirmed that performance depends strongly on model family, prompt style, and seed selection, making reproducibility a practical concern for systematic reviews that require transparent, auditable searches [[7.11]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[7.12]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[7.13]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[17.1]](https://consensus.app/papers/treviño-ariascarrión-artificial-intelligence-in-systematic-reviews/w:48d3e1b2-05b7-4498-b706-c441054cf2d6/).

Search quality problems identified in librarian frameworks remain highly relevant to LLM output. PRESS emphasizes correct translation of the question, Boolean logic, subject headings, text words, syntax, and limits [[10.1]](https://consensus.app/papers/mcgowan-sampson-press-peer-review-of-electronic-search-strategies/w:c19a36dc-0f8f-4897-bece-b275364bbf59/) [[10.2]](https://consensus.app/papers/mcgowan-sampson-press-peer-review-of-electronic-search-strategies/w:c19a36dc-0f8f-4897-bece-b275364bbf59/), and empirical evaluations using PRESS found GPT-4 better than GPT-3.5 but still dependent on prompt refinement and librarian judgment [[14.1]](https://consensus.app/papers/yu-kincaide-an-empirical-study-evaluating-chatgpt-s/w:c978ae0f-ab19-4d78-84aa-45a8b9bd5769/) [[14.2]](https://consensus.app/papers/yu-kincaide-an-empirical-study-evaluating-chatgpt-s/w:c978ae0f-ab19-4d78-84aa-45a8b9bd5769/). Broader methodological work also shows that even human systematic-review searches are error-prone, with 92.7% of sampled PubMed strategies containing some error and 78.1% containing recall-affecting errors, so beating weak published searches is not the same as matching expert best practice [[11.2]](https://consensus.app/papers/oliván-cuenca-errors-in-search-strategies-used-in-systematic/w:ecc7b002-1934-4498-9c76-f66ff4bf4410/) [[11.1]](https://consensus.app/papers/oliván-cuenca-errors-in-search-strategies-used-in-systematic/w:ecc7b002-1934-4498-9c76-f66ff4bf4410/).

## Ranked Papers

Most relevant papers are those that directly evaluate LLM-generated Boolean database strategies against human, published, or strong benchmark comparators and report retrieval outcomes.

Top Direct Evaluations

| Rank | Paper | Why It Matters | DOI |
|---|---|---|---|
| 1 | Can ChatGPT Write a Good Boolean Query for Systematic Review Literature Search? | First large benchmark of formulation and refinement on CLEF/Seed; reports precision, recall, F1, prompt effects, variability | 10.1145/3539618.3591703 |
| 2 | Reassessing Large Language Model Boolean Query Generation for Systematic Reviews | Reproduces and extends the original benchmark across 10 models; clarifies effects of validation, seeds, output constraints | 10.1145/3726302.3730329 |
| 3 | Literature search sandbox: a large language model that generates search queries for systematic reviews | Fine-tuned open model versus human queries on 57 reviews plus librarian interviews | 10.1093/jamiaopen/ooae098 |
| 4 | Evaluating the utility of large language models in generating search strings for systematic reviews in anesthesiology | Direct PubMed comparison of ChatGPT-4o, custom model, and original published searches | 10.1136/rapm-2024-106231 |
| 5 | Development and Evaluation of a Generative AI Chatbot for Database Searching in Systematic Review | 50 Cochrane-review evaluation of custom chatbot over PubMed and Embase | 10.1111/jnu.70076 |

**Figure 4:** Top direct evaluations of LLM Boolean search strategies

Supporting and Comparative Studies

| Rank | Paper | Why It Matters | DOI |
|---|---|---|---|
| 6 | Quality Evaluation of Generative AI–Based Search Strategies in Systematic Reviews and Comparison of Search Performance with Human Expert (Medical Librarian) | Head-to-head with medical librarian across PubMed, Embase, Cochrane; PRESS plus recall/precision | 10.69528/jkmla.2025.52.1.28 |
| 7 | Ability of ChatGPT to Generate Systematic Review Search Strategies Compared to a Published Search Strategy | Direct comparison with a published MEDLINE strategy | 10.1080/02763869.2025.2537075 |
| 8 | An Empirical Study Evaluating ChatGPT’s Performance in Generating Search Strategies for Systematic Reviews | PRESS-based empirical comparison of ChatGPT-3.5 vs 4 | 10.1002/pra2.1039 |
| 9 | Enhancing systematic reviews in orthodontics: a comparative examination of GPT-3.5 and GPT-4 for generating PICO-based queries | Domain-specific evaluation of PICO and Boolean query generation quality | 10.1093/ejo/cjae011 |
| 10 | The Utility of Artificial Intelligence for Systematic Reviews and Boolean Query Formulation and Translation | Practical validation of query drafting and translation across databases | 10.1097/gox.0000000000005339 |
| 11 | Evaluating Large Language Models for Query Refinement in Systematic Review Retrieval of Traditional Chinese Medicine | Multi-database refinement study against manual queries with recall, precision, F1 | 10.2174/0115748936492177260915061800 |
| 12 | AutoBool: Reinforcement-Learned LLM for Effective Automatic Systematic Reviews Boolean Query Generation | Strongest newer method paper; retrieval-optimized training approaches expert effectiveness | 10.18653/v1/2026.eacl-long.68 |
| 13 | AutoBool: An Reinforcement-Learning trained LLM for Effective Automated Boolean Query Generation for Systematic Reviews | Preprint version with fuller methodological context | 10.48550/arxiv.2602.00005 |
| 14 | Chained Prompting for Better Systematic Review Search Strategies | High-recall chained prompting pipeline with explicit recall analysis | 10.1109/fllm67465.2025.11391048 |
| 15 | Empowering open medium-sized generative language models for effective structured search in biomedical systematic reviews | Fine-tuned open-source model comparison against commercial LLMs and baselines | 10.1016/j.ijmedinf.2026.106463 |

**Figure 5:** Additional empirical and methodological query-generation studies

Context and evaluation-method papers that matter for interpreting the above results:

| Rank | Paper | Relevance | DOI |
|---|---|---|---|
| 16 | Search strategy formulation for systematic reviews: Issues, challenges and opportunities | Defines why Boolean strategy construction is difficult and evaluation-sensitive | 10.1016/j.iswa.2022.200091 |
| 17 | PRESS Peer Review of Electronic Search Strategies: 2015 Guideline Statement | Main quality framework used to judge search-strategy quality | 10.1016/j.jclinepi.2016.01.021 |
| 18 | Errors in search strategies used in systematic reviews and their effects on information retrieval | Shows why syntax, MeSH, and missing-term errors matter | 10.5195/jmla.2019.567 |
| 19 | MeSH Suggester: A Library and System for MeSH Term Suggestion for Systematic Review Boolean Query Construction | Methodological response to a core LLM weakness: MeSH handling | 10.1145/3539597.3573025 |
| 20 | A practical guide to evaluating sensitivity of literature search strings for systematic reviews using relative recall | Useful methodological paper on benchmarking recall for search strings | 10.1017/rsm.2024.6 |
| 21 | A Collection of Systematic Reviews in Computer Science | New cross-domain benchmark showing zero-shot GPT Boolean recall far below expert approximations | 10.48550/arxiv.2604.16330 |
| 22 | Comparing LLMs and Proposing an ML-Based Approach for Search String Generation in Systematic Literature Reviews | Software-engineering SLR framework for evaluating generated search strings | 10.5753/sbes.2025.11612 |

## Overall Judgment

The direct answer is no: current LLMs do not yet generate Boolean search strategies for systematic reviews as effectively as expert human searchers when “effectively” means reproducible, high-recall retrieval suitable for exhaustive evidence synthesis. The strongest comparative studies consistently show that humans or published human strategies still achieve better recall or sensitivity, while LLMs are more variable and often weaker on controlled vocabulary, syntax, and reproducibility [[1.20]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[2.1]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) [[3.1]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/) [[4.5]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[6.5]](https://consensus.app/papers/tam-tung-development-and-evaluation-of-a-generative-ai/w:124fb1fb-2ae8-4764-92cd-56883591638a/).

The most important shift is that newer guided, fine-tuned, and retrieval-optimized LLM systems are moving from “poor zero-shot drafting” toward genuinely competitive assistive search design, especially when humans provide examples, seed studies, validation, or post hoc correction [[7.8]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[19.1]](https://consensus.app/papers/wang-scells-autobool-reinforcementlearned-llm-for-effective/w:871cff4a-7dd1-4e9b-a842-6b6832fb884c/) [[15.5]](https://consensus.app/papers/nasser-trad-chained-prompting-for-better-systematic-review/w:2a607f54-74f4-4d0a-813a-87b0d63d8b61/) [[18.1]](https://consensus.app/papers/lookingbill-khandelwal-ai-‐augmented-search-for-systematic-reviews-a/w:a2bdc66b-50d1-4c10-b1df-107158920b72/). The biggest open question is whether these stronger hybrid or trained systems can prospectively match expert human recall on contamination-free, real-world review topics across multiple databases, not just retrospective benchmarks derived from published reviews [[7.14]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[21.1]](https://consensus.app/papers/kusa-scells-leveraging-cochrane-systematic-literature-reviews/w:30bd5ba1-c518-4358-a561-67b3f887b39c/) [[6.6]](https://consensus.app/papers/tam-tung-development-and-evaluation-of-a-generative-ai/w:124fb1fb-2ae8-4764-92cd-56883591638a/).
 
_These search results were found and analyzed using Consensus, an AI-powered search engine for research. Try it at https://consensus.app. © 2026 Consensus NLP, Inc. Personal, non-commercial use only; redistribution requires copyright holders’ consent._
 
## References
 
`1.` Wang S, Scells H, Koopman B, Zuccon G. Can ChatGPT Write a Good Boolean Query for Systematic Review Literature Search?. *International ACM SIGIR Conference on Research and Development in Information Retrieval (SIGIR).* 2023. doi:10.1145/3539618.3591703
 
> [1.1] Through a number of extensive experiments on standard test collections for the task, we find that ChatGPT is capable of generating queries that lead to high search precision, although trading-off this for recall. (Abstract)
 
> [1.2] 4. The results indicate that queries generated from ChatGPT generally obtain a higher precision compared to the current-state-of-the-art automatic query formulation methods, with a trade off of lower recall. (Results)
 
> [1.3] All the ChatGPT generated queries obtain a lower recall than the baseline methods, suggesting that ChatGPT generated queries may be not suitable for high-recall retrieval, but rather best suited when time is limited; e.g., for rapid reviews [40]. (Results)
 
> [1.4] requires high-recall to ensure that all evidence can be found relating to the research topic. (Results)
 
> [1.5] Queries generated by ChatGPT obtained higher precision but lowered recall compared to the queries generated by the current state-of-the-art automatic query formulation methods. (Conclusion)
 
> [1.6] We find that ChatGPT compares favourably with current state-of-the-art query generation methods. (Introduction)
 
> [1.7] While results are promising, they are also volatile in that effectiveness varies across runs and prompts; MeSH suggestion, in particular, is poor with ChatGPT. (Introduction)
 
> [1.8] Recall varied more than precision and F-measures: variance of recall is 12% of its mean value; precision was 7.1%, F-1 6.6% and F-3 7.2%. (Results)
 
> [1.9] 55% and over of the MeSH terms generated by ChatGPT are actually not in the MeSH vocabulary, and thus are incorrect. (Discussion)
 
> [1.10] 5.2 Single Prompt Query Refinement The results of single prompt query refinement, as shown in Table 6, indicate that ChatGPT is capable of improving the effectiveness of systematic review Boolean queries. (Results)
 
> [1.11] Therefore, it is crucial to first create a seed query with a high recall, and then use ChatGPT to refine the query in order to achieve highly effective Boolean queries. (Results)
 
> [1.12] After refinement using ChatGPT, there is only a 11% drop in recall, with considerable gains in precision, F-1, and F-3. (Results)
 
> [1.13] In particular, the ChatGPT-based refinement of queries generated using the objective method for Boolean query formulation leads to the most considerable improvements in effectiveness. (Discussion)
 
> [1.14] However, we found that prompts that include a high quality systematic review topic as example are able to significantly outperform those without, shown as a consistently higher F_1, F_3 and recall. (Results)
 
> [1.15] In this case, we observe that integrating example Boolean queries into the prompts tends to provide better queries than simple prompts (Table 4). (Discussion)
 
> [1.16] (2) We also notice that some of the ChatGPT queries contain many incorrect MeSH Terms. (Results)
 
> [1.17] For the best performing prompt for query formulation, on average three MeSH Terms were generated, and 55% of the MeSH Terms generated were not in the MeSH vocabulary. (Results)
 
> [1.18] ChatGPT will generate different responses for the same prompt. (Results)
 
> [1.19] The second caveat refers to the results showed in Figures 1- 4, which highlight that if multiple generations are performed with ChatGPT for the same prompt, different queries are generated – and their effectiveness can largely differ. (Discussion)
 
> [1.20] High recall is often a key requirement for traditional systematic reviews and thus ChatGPT may not be well suited in these settings. (Discussion)
 
`2.` Adam GP, DeYoung J, Paul A, et al. Literature search sandbox: a large language model that generates search queries for systematic reviews. *JAMIA Open.* 2024;7:ooae098-ooae098. doi:10.1093/jamiaopen/ooae098 · [Access through your institution]([institutional LibKey URL removed])
 
> [2.1] The interviews suggested that the models lack both the necessary sensitivity and precision to be used without scrutiny but could be useful for topic scoping or as initial queries to be refined. (Abstract)
 
> [2.2] Sensitivity, % Precision, % NNR, N Word count, N Failed queries, N (%)b Overall Human querya 100 (88-100) 0.17 (0.03-0.62) 580 (161-3466) 144 (96-240) 0 (0%) Mistral-Instruct-7b trained on title and key questions query 86 (51-100) 0.11 (0.03-0.58) 908 (171-3906) 66 (49-83) 2 (3%) Mistral-Instruct-7b trained on title only query 85 (40-100) 0.08 (0.02-0.49) 1206 (205-5810) 71 (55-83) 1 (2%) Wang data Human querya 91.29 (84.29-100) 0.19 (0.03-0.74) 526 (135-3553) 120 (84-208) 0 (0%) Mistral-Instruct-7b trained on title and key questions query 69.23 (40.94-99.74) 0.07 (0.02-0.65) 1477 (155-4689) 65 (44-74) 2 (3%) Mistral-Instruct-7b trained on title only query 58.33 (38.34-100) 0.06 (0.01-0.87) 1653 (115-7031) 67 (52-76) 1 (2%) Adam data Human querya 100 (100-100) 0.17 (0.12-0.35) 590 (282-836) 230 (116-304) 0 (0%) Mistral-Instruct-7b trained on title and key questions query 91.83 (68.09-100) 0.15 (0.03-0.53) 661 (188-3226) 70 (57-84) 0 (0%) Mistral-Instruct-7b trained on title only query 88.16 (69.93-99.75) 0.30 (0.02-0.44) 331 (227-4588) 70 (56-90) 0 (0%) All measures median (IQR), except where explicitly noted. (Results)
 
> [2.3] Results: The model-generated search queries had median sensitivity of 85% (interquartile range [IQR] 40%-100%) and number needed to read of 1206 citations (IQR 205-5810). (Abstract)
 
> [2.4] In addition, the NNR was too high for regular use, although the re-introduction of field tags, quotations, and validated filters would reduce the screening burden substantially. (Discussion)
 
`3.` De Cassai A, Dost B, Karapınar YE, et al. Evaluating the utility of large language models in generating search strings for systematic reviews in anesthesiology: a comparative analysis of top-ranked journals. *Regional Anesthesia & Pain Medicine.* 2025;51:554-557. doi:10.1136/rapm-2024-106231 · [Access through your institution]([institutional link resolver URL removed])
 
> [3.1] The primary finding was that the original search strings demonstrated a significantly higher retrieval rate. (Body)
 
> [3.2] The original search string used by the PubMed retrieved studies achieved a significantly higher retrieval rate of 65% (43%–81%), which was statistically different from both LLM groups (p=0.001 for both comparisons). (Body)
 
> [3.3] Among the LLM-based approaches, the “Meta-Analysis Librarian” model outperformed other LLM-generated search strings, demonstrating enhanced retrieval capabilities. (Body)
 
> [3.4] The “Meta-Analysis Librarian” model successfully retrieved 24% (13%–38%) of the relevant references, outperforming other LLM strategies, which achieved lower retrieval rates at 6% (0%–14%). (Body)
 
> [3.5] Results: Original search strings demonstrated superior performance with a 65% (IQR: 43%-81%) retrieval rate, which was statistically different from both LLM groups in PubMed retrieved studies (p=0.001). (Abstract)
 
> [3.6] The Meta-Analysis Librarian achieved a superior median retrieval rate to ChatGPT 4o (median, (IQR); 24% (13%-38%) vs 6% (0%-14%), respectively). (Abstract)
 
`4.` Park HW, Shin DM, Kim NW. Quality Evaluation of Generative AI–Based Search Strategies in Systematic Reviews and Comparison of Search Performance with Human Expert (Medical Librarian). *한국의학도서관협회지.* 2025;52:28-47. doi:10.69528/jkmla.2025.52.1.28 · [Access through your institution]([institutional link resolver URL removed])
 
> [4.1] In the performance evaluation, the human expert achieved the highest sensitivity (54.7%), followed by Gemini 2.5 (advanced prompt) at 49.6% and ChatGPT-5 (intermediate prompt) at 46.8%. (Abstract)
 
> [4.2] Based on the final reference lists of the included reviews, a gold standard comprising a total of 139 studies was constructed. (Abstract)
 
> [4.3] The derived search strategy was applied to three major academic databases (PubMed, EMBASE, and the Cochrane Library). (Abstract)
 
> [4.4] Precision was low (less than 1%) for all groups. (Abstract)
 
> [4.5] Generative AI is a useful auxiliary tool for deriving initial search concepts and expanding natural language terms; however, verification by medical librarians remains essential to ensure appropriate controlled vocabulary use and syntactic accuracy. (Abstract)
 
`5.` Xie C, Huang X, Zhengquan D, Huang K, Wang B, Liang H. Evaluating Large Language Models for Query Refinement in Systematic Review Retrieval of Traditional Chinese Medicine. *Current Bioinformatics.* 2026;21. doi:10.2174/0115748936492177260915061800 · [Access through your institution]([institutional link resolver URL removed])
 
> [5.1] Results: Compared with manual queries, LLM-assisted retrieval showed numerically higher precision and F1 scores in many evaluated settings, whereas recall was generally slightly lower. (Abstract)
 
`6.` Tam WSW, Tung N, Lee SH, Štiglic G, Huynh T, Tang A. Development and Evaluation of a Generative AI Chatbot for Database Searching in Systematic Review. *Journal of Nursing Scholarship.* 2026;58:e70076-e70076. doi:10.1111/jnu.70076 · [Access through your institution]([institutional LibKey URL removed])
 
> [6.1] In the main sample (1169 studies; median 13.5 studies per SR), the chatbot identified a median of 67.4% of included studies (IQR: 43.1%-88.4%). (Abstract)
 
> [6.2] Integration of librarian expertise, structured prompts, and controlled vocabularies may improve performance. (Abstract)
 
> [6.3] For evaluation, we randomly sampled 50 Cochrane SRs published in 2024. (Abstract)
 
> [6.4] When limited to indexed studies (n = 1114), retrieval rose to 72.0% (IQR: 46.0%-92.5%). (Abstract)
 
> [6.5] Conclusions: A GAI-based chatbot can rapidly generate SR searches (~67%-72% identification), serving as a useful starting point but not a replacement for expert-led approaches. (Abstract)
 
> [6.6] Further benchmarking and transparent reporting are needed to guide adoption. (Abstract)
 
`7.` Wang S, Scells H, Koopman B, Zuccon G. Reassessing Large Language Model Boolean Query Generation for Systematic Reviews. *International ACM SIGIR Conference on Research and Development in Information Retrieval (SIGIR).* 2025. doi:10.1145/3726302.3730329
 
> [7.1] Our results show that query effective- ness varies significantly across models and prompt designs, with guided query formulation benefiting from well-chosen seed studies. (Abstract)
 
> [7.2] More specifically, our findings highlight that selecting the best seed study for guided prompts (Guided-best) can significantly increase recall compared to all one-step query formulation prompts from the previous subsection across all the models evaluated. (Results)
 
> [7.3] In contrast, o1 models demonstrate higher effectiveness compared to all other models. (Results)
 
> [7.4] [2023c], the impact of which is illustrated in Table 1, namely: 1.Query Validation: The original study checked the validity of generated Boolean queries and regenerated them when a malformed query was generated. (Introduction)
 
> [7.5] 3.Seed Selection: The original study used the best example for the chain-of-thought approach mentioned above. (Introduction)
 
> [7.6] 1. query validation plays the biggest role in the difference in query formulation effectiveness observed by Staudinger et al. (Discussion)
 
> [7.7] 2. seed selection plays the biggest role in the difference in guided query formulation effectiveness observed by Staudinger et al. (Discussion)
 
> [7.8] Our results, shown as Guided-best, support the original claim that with a well-chosen seed study, queries generated from the guided prompt are more effective than those generated from the unguided prompt. (Results)
 
> [7.9] 7 These results demonstrate that combining queries in this way can achieve recall levels comparable to those of the original Boolean query, with no statistically significant difference for all tested models. (Results)
 
> [7.10] However, this approach comes with a trade-off of lower precision, which is usually statistically significantly different from the original Boolean query for all models except Zephyr, Mistral-L, and GPT4o-mini. (Results)
 
> [7.11] The figure reveals high variance across models in their ability to formulate effective Boolean queries, indicating that some models are inherently unsuitable for this task. (Results)
 
> [7.12] Overall, the best prompt to use is model-dependent; one prompt working well on one model does not necessarily mean it would also achieve high effectiveness on other models. (Results)
 
> [7.13] Additionally, some models, such as GPT-4o-m, frequently fail to generate valid queries, requiring multiple retries. (Conclusion)
 
> [7.14] For future work, we will investigate prospectively evaluating the methods from this study using the approach outlined by Kusa et al. (Discussion)
 
`8.` Yao JJ, Lopez RD, Rizk AA, Aggarwal ML, Namdari S. Evaluation of a Popular Large Language Model in Orthopedic Literature Review: Comparison to Previously Published Reviews.. *The archives of bone and joint surgery.* 2025;13:460-469. doi:10.22038/abjs.2025.84896.3874
 
> [8.1] The ChatGPT-designed search strategy was able to capture 78-100% (median 91%; IQR 84%, 94%) of articles included in the published systematic reviews [Table 2]. (Body)
 
> [8.2] Comparatively, the median number of articles retrieved with a ChatGPT search strategy was almost 8-fold higher with a median of 8,388 abstracts (IQR 2691, 8938; P = .095); however, this did not reach statistical significance. (Body)
 
> [8.3] Precision was statistically similar between the systematic reviews (median of 0.012; IQR 0.010, 0.014) and the ChatGPT search strategy (median of 0.002; IQR 0.001, 0.010; P = 0.211; [Table 2]). (Body)
 
`9.` Alaniz L, Vu C, Pfaff MJ. The Utility of Artificial Intelligence for Systematic Reviews and Boolean Query Formulation and Translation. *Plastic & Reconstructive Surgery Global Open.* 2023;11:e5339-e5339. doi:10.1097/gox.0000000000005339 · [Access through your institution]([institutional LibKey URL removed])
 
> [9.1] Our process was successfully able to recreate comprehensive search strategies and Boolean query translations that aligned with the author-generated strategies. (Body)
 
> [9.2] Although ChatGPT should not replace researchers, we have demonstrated how it can enhance and streamline the process of conducting thorough literature searches. (Body)
 
`10.` McGowan J, Sampson M, Salzwedel DM, Cogo E, Foerster V, Lefebvre C. PRESS Peer Review of Electronic Search Strategies: 2015 Guideline Statement. *Journal of Clinical Epidemiology.* 2016;75:40-46. doi:10.1016/j.jclinepi.2016.01.021 · [Access through your institution]([institutional LibKey URL removed])
 
> [10.1] Consensus development forum: Of the seven original PRESS elements, six were retained: translation of the research question; Boolean and proximity operators; subject headings; text word search; spelling, syntax and line numbers; and limits and filters. (Abstract)
 
> [10.2] An updated PRESS 2015 Guideline Statement was developed, which includes the following four documents: PRESS 2015 Evidence-Based Checklist, PRESS 2015 Recommendations for Librarian Practice, PRESS 2015 Implementation Strategies, and PRESS 2015 Guideline Assessment Form. (Abstract)
 
`11.` Oliván JAS, Cuenca GM, Arquero Avilés R. Errors in search strategies used in systematic reviews and their effects on information retrieval. *Journal of the Medical Library Association JMLA.* 2019;107:210-221. doi:10.5195/jmla.2019.567 · [Access through your institution]([institutional LibKey URL removed])
 
> [11.1] Errors that affected recall were the most frequent (78.1%), and the most common search errors involved missing terms in both natural language and controlled language and those related to Medical Subject Headings (MeSH) search terms and the non-retrieval of their more specific terms. (Abstract)
 
> [11.2] Results: The study included 137 systematic reviews in which the number of search strategies containing some type of error was very high (92.7%). (Abstract)
 
`12.` Wang S, Li H, Scells H, Locke D, Zuccon G. MeSH Suggester: A Library and System for MeSH Term Suggestion for Systematic Review Boolean Query Construction. *ACM International Conference on Web Search and Data Mining (WSDM).* 2021. doi:10.1145/3539597.3573025
 
> [12.1] The use of MeSH terms, in particular, has been shown to improve the quality of the search results. (Abstract)
 
`13.` DeMars MM, Perruso C. MeSH and text-word search strategies: precision, recall, and their implications for library instruction. *Journal of the Medical Library Association JMLA.* 2022;110:23-33. doi:10.5195/jmla.2022.1283 · [Access through your institution]([institutional LibKey URL removed])
 
> [13.1] Therefore, the MeSH-term search strategy yielded both greater recall and greater precision. (Abstract)
 
`14.` Yu F, Kincaide H, Carlson R. An Empirical Study Evaluating ChatGPT 's Performance in Generating Search Strategies for Systematic Reviews. *Proceedings of the Association for Information Science and Technology.* 2024;61:423-434. doi:10.1002/pra2.1039 · [Access through your institution]([institutional LibKey URL removed])
 
> [14.1] This study evaluated the performance of ChatGPT‐3.5 and ChatGPT‐4 in developing search strategies for systematic reviews. (Abstract)
 
> [14.2] Both qualitative and quantitative evaluation results confirmed ChatGPT‐4's superiority. (Abstract)
 
`15.` Nasser F, Trad FS, Mohanna A, Fuleihan GE, Chehab A. Chained Prompting for Better Systematic Review Search Strategies. *International Conference on Foundation and Large Language Models (FLLM).* 2025. doi:10.1109/fllm67465.2025.11391048
 
> [15.1] Using our designed prompt to extract PICO elements significantly enhanced the results, raising the average recall to 0.87, and to 0.90 when strategies with recall below 0.2 were excluded as shown in Table I. (Results)
 
> [15.2] The distribution of results also improved remarkably, with 62 out of 81 search strategies achieving perfect recall, and only 3 remaining with a recall of 0, as shown in Figure (Results)
 
> [15.3] - 3) Objective formulation errors: In three cases, the automatically derived objectives from the title and abstract were insufficient to capture the true scope of the review. (Results)
 
> [15.4] Notably, the results demonstrate that providing more accurate and structured objectives (e.g., those derived from systematic review protocols) markedly improves performance. (Results)
 
> [15.5] These findings confirm the capacity of LLM-based pipelines to yield transparent, reproducible, and high-performing search strategies, and highlight their potential as scalable instruments for supporting evidence synthesis and evidence-based practice. (Abstract)
 
`16.` AutoBool: An Reinforcement-Learning trained LLM for Effective Automated Boolean Query Generation for Systematic Reviews. *arXiv.org.* 2025;abs/2602.00005. doi:10.48550/arxiv.2602.00005
 
> [16.1] Experiments on our new dataset and two established datasets (CLEF TAR and Seed Collection) show that AutoBool significantly outperforms zero-shot/few-shot prompting and matches or exceeds the effectiveness of much larger GPT-based models (e.g., GPT-4o, O3) using smaller backbones. (Abstract)
 
> [16.2] It also approaches effectiveness of expert-authored queries while retrieving 10-16 times fewer documents. (Abstract)
 
`17.` Treviño M, Arias-Carrión Ó. Artificial Intelligence in Systematic Reviews: Overcoming Reproducibility, Bias and Validation Challenges. *Preprints.org.* 2025. doi:10.20944/preprints202506.1895.v1
 
> [17.1] AI-generated Boolean search strategies often lack sta-bility, frequently delivering inconsistent results for the same prompts, which under-mines the core principle of reproducibility. (Abstract)
 
`18.` Lookingbill V, Khandelwal V, Roy K, Garimella R, Surana H, Sheth A. AI ‐Augmented Search for Systematic Reviews: A Comparative Analysis. *Proceedings of the Association for Information Science and Technology.* 2025;62:705-717. doi:10.1002/pra2.1290 · [Access through your institution]([institutional LibKey URL removed])
 
> [18.1] (ii) demonstrating the value of human-in-the-loop approaches by highlighting how AI can serve as an augmentative tool rather than a replacement for librarian expertise. (Body)
 
`19.` Wang S, Scells H, Koopman B, Zuccon G. AutoBool: Reinforcement-Learned LLM for Effective Automatic Systematic Reviews Boolean Query Generation. *Conference of the European Chapter of the Association for Computational Linguistics.* 2026. doi:10.18653/v1/2026.eacl-long.68
 
> [19.1] Experiments on our new dataset and two established datasets (CLEF TAR and Seed Collection) show that AutoBool significantly out-performs zero-shot/few-shot prompting and matches or exceeds the effectiveness of much larger GPT-based models (e.g., GPT-4o, O3) using smaller backbones. (Abstract)
 
> [19.2] It also approaches effectiveness of expert-authored queries while retrieving 10–16 times fewer documents. (Abstract)
 
`20.` Budau L, Finney R, Ensan F. Empowering open medium-sized generative language models for effective structured search in biomedical systematic reviews. *International Journal of Medical Informatics.* 2026;216:106463-106463. doi:10.1016/j.ijmedinf.2026.106463 · [Access through your institution]([institutional LibKey URL removed])
 
> [20.1] Results: Fine-tuned BioGPT outperforms both traditional TAR models and commercial LLMs across key retrieval metrics. (Abstract)
 
> [20.2] On the FASS dataset, it reaches a Recall of 0.1801 and NDCG@1000 of 0.0900, again outperforming all competing models. (Abstract)
 
> [20.3] Notably, BioGPT's Recall of 0.1801 on FASS is more than twice that of PubMed-Title and PubMed-Keyword, and exceeds GPT-3.5 Turbo, GPT-4, Gemini-2, and Llama-3. (Abstract)
 
`21.` Kusa W, Scells H, Staudinger M, Hanbury A. Leveraging Cochrane Systematic Literature Reviews for Prospective Evaluation of Large Language Models. *CEUR Workshop Proceedings.* 2024.
 
> [21.1] We propose a conceptual framework for constructing a new dataset based on the Cochrane Database of Systematic Reviews. (Abstract)
