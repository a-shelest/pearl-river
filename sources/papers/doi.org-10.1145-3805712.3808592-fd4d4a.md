---
id: web:doi.org/10.1145/3805712.3808592
url: https://doi.org/10.1145/3805712.3808592
published: "2026-07-19"
read: "2026-12-30"
depth: L3
grade: A
topics: [industry-retail,evaluation]
---
# WebMall - A Multi-Shop Benchmark for Evaluating Web Agents

## What the source says

- Agents shopped in four copied shops. A search task counted only if the agent returned every right offer and no wrong one.
- The best result of eight setups was 63% for the cheapest product, 64% for a vague wish and 69% for a named product. No single setup was best at all three.
- Filling the basket and paying worked in all 15 tasks with the strongest model (GPT-5.4), as long as it read the structure of the page. Whole purchases from search to payment worked in 6 of 8.
- Reading the structure of the page worked much better than looking only at pictures of it. Adding pictures to the structure mostly made results worse.
- The cheaper model (Qwen 3.6 Plus) did as well on named products and whole purchases, and worse on the rest, at about a fifth of the price.

## What we conclude

- Do not rely on an agent to have found the cheapest offer. The search is the weak part, and not the payment.
- Give a shopping agent the structure of the page and not pictures.

## Limits

- Copied shops without tricks or changing prices, and 91 tasks, with only 8 to 31 in a group. One task more or less moves a whole purchase by 12.5 points.
- One run for each task, as far as the paper says, and no test for chance. The best of eight setups flatters the result.
- No people did the same tasks.

## Claim check

- **Measured:** Whether the list of offers, the basket or the order equals the right answer exactly. Checked by a program.
- **Compared with:** Two models in four setups each. No people, no simple search program.
- **Size of the effect:** Cheapest product: 63% at best and 37% with pictures only for the same model.
- **Typical or best:** 63, 64 and 69% are the best setup for each group. Over the setups that read the structure, GPT-5.4 finished 43 to 63% of the cheapest-product tasks.
- **Sample and chance:** 91 tasks: 23 named, 19 vague, 26 cheapest, 15 basket and payment, 8 whole purchases. Repeats and spread are not stated.
- **Costs:** 0.34 to 0.56 dollars and 2 to 3 minutes for a task with GPT-5.4, and 0.07 to 0.12 dollars and 4 to 6 minutes with Qwen.
- **End result:** Yes for whole purchases, in copied shops. The others are steps.
- **Holds for:** Four copied shops in English with real product data, and two models of 2026.
- **Cause or link:** The setups differ in one thing at a time, so the effect of page structure is shown by experiment.
- **Version:** Version 3 on [arXiv](https://arxiv.org/abs/2508.13024), of 2026-04-30, accepted at SIGIR 2026. Not withdrawn.
- **Where:** All results: Table 3. Costs and minutes: Table 4. Number of tasks: Table 2. Exact match: section 4.1.
