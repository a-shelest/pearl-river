---
id: web:doi.org/10.1609/aaai.v40i39.40640
url: https://doi.org/10.1609/aaai.v40i39.40640
published: "2026-03-14"
read: "2026-12-30"
depth: L3
grade: A
topics: [industry-retail,evaluation]
---
# ShoppingBench: A Real-World Intent-Grounded Shopping Benchmark for LLM-based Agents

## What the source says

- With vouchers, budgets and several sellers, the best models of 2025 finished under half of the shopping tasks in a shop with 2.5 million real products.
- The best large model, GPT-4.1, finished 59.6% of simple searches for a product, 46.4% of purchases of several things from one seller and 30.4% of those with a voucher and a budget. On average it reached 48.2%.
- Three people tried 200 of the tasks. Read from a chart, they finished about 90% of simple searches and about two thirds of the tasks with vouchers and of those with one seller.
- A model of only 4 billion parameters, trained on this shop, did as well as GPT-4.1 with 48.7%.

## What we conclude

- Agents could find a product, and failed at conditions on the whole purchase. People found these tasks hard too, but did clearly better.

Corrected on 2026-12-30: this note said that there was no comparison with people.

## Limits

- Models of 2025. Wishes and buyers were made up by a model from real products. The trained model learned on tasks of the same kind as the test.
- Three people are few. Published at AAAI 2026. The open version on [arXiv](https://arxiv.org/abs/2508.04266) was read, without the appendices.

## Claim check

- **Measured:** share of tasks where every condition is met, checked by a program.
- **Compared with:** 17 models, a trained small model, and three people on 200 tasks.
- **Size of the effect:** 48.2% on average, 30.4% with vouchers.
- **Typical or best:** the best large model.
- **Sample and chance:** 900 tasks for the test. No test for chance found.
- **Costs:** not stated.
- **End result:** the right basket in a made-up shop. No money moved.
- **Holds for:** a copy of one online shop in South East Asia.
- **Cause or link:** does not apply.
- **Version:** AAAI 2026, read as arXiv 2508.04266.
- **Where:** shares: Table 1. People: section "Compared with human performance", Figure 6, values read from the chart. Test size: section "Dataset".
