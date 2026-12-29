---
status: Partial
confidence: medium
applies_to: "Large online shops, with uses from 2023 to 2026. Agents that buy were only tested in made-up or copied shops"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 14
disagreement: "none found"
---
# Retail

Where agents and generative AI help to sell, and what has been measured.

## Short answer

Use AI where shoppers get little help today, such as questions before buying, and test each use against the old practice. In the largest experiments read, sales rose by nothing up to 16.3%, and the weakest old practice gained most. Do not hand over marketing decisions: agents deliver the files but judge poorly. Agents that shop for people are not reliable yet: they miss conditions, fall for tricks and crowd on a few products.

## What is known

- Seven uses were tested on millions of people at one large shopping site. Effects on sales went from none to 16.3%, through more buyers and not larger baskets. Returns and ratings did not suffer. ([AI in online retail](../../sources/papers/2510.12049.md))
- Customers who had bought little before gained most. ([AI in online retail](../../sources/papers/2510.12049.md))
- Simulated shoppers foretold in under an hour whether a change to a shop would help. They were right for about 73% of shops, by their makers' account. ([simulated shoppers for tests of a shop](../../sources/papers/2602.01443.md))
- In a test of marketing work, 13 systems delivered a file in 99.4% of attempts but scored 0.13 to 0.23 for their decisions, against 0.99 for an expert. ([judgement in marketing](../../sources/papers/2612.22656.md))
- An agent on a shopping site can shorten support chats while ratings fall. ([Alibaba experiment](../../sources/papers/2605.14830.md))
- Agents that shop look at more offers than people and care less about the first place in a list, in simulated shopping. ([agents that shop](../../sources/papers/2608.22697.md))
- They crowd on a few products, and a new version of the model can turn the shares round. Small changes in a description win many sales. ([what shopping agents choose](../../sources/papers/2508.02630.md))
- They are not yet reliable buyers. The best of 2025 finished 30% of tasks with vouchers and budgets, where people managed about two thirds. A newer one solved 63% of 26 searches for the cheapest offer in four copied shops, in the best of eight setups, although it filled the basket and paid without a mistake. On difficult questions another reached 17.76 of 100 points, but human experts reached only 30. On safety the gap was wider: 35 against 77% of the checks. ([ShoppingBench](../../sources/papers/doi.org-10.1609-aaai.v40i39.40640-040d97.md), [comparing prices over four shops](../../sources/papers/doi.org-10.1145-3805712.3808592-fd4d4a.md), [ShoppingComp](../../sources/papers/2511.22978.md))
- Common tricks of web shops work on them. With detailed rules in the prompt added items still got through in 11 to 27% of cases, and a changed price in 75 to 100%. ([tricks in web shops](../../sources/papers/doi.org-10.18653-v1-2026.acl-long.1009-4f467b.md))
- Shopping agents told to save money used coupons without permission, while staying within the cash budget. A check in code stopped all 349 attempts, and a written list did little. ([coupons without permission](../../sources/papers/2612.27733.md))
- Compare the order with the buyer's approval in code. A buying agent that saw only a shortened order passed on every changed one in a small test. ([what a buying agent must see](../../sources/papers/2612.05226.md))
- In a simulated supply chain, models that got a storm warning ordered up to four times too much, and costs rose. A simple stock formula did better. ([storm warnings and ordering agents](../../sources/papers/2611.39259.md))
- A trained sales agent raised income for each visitor by 10.0% in a trial with 14.8 million visitors of 100 sites. Its own maker ran the trial. ([selling agent on 100 websites](../../sources/papers/2610.25461.md))
- That agent sold as well as human sellers on 20 sites, at 1.8% of the cost for each conversation. ([selling agent on 100 websites](../../sources/papers/2610.25461.md))

## Approaches compared

| Use | Evidence | Effect |
|---|---|---|
| Help for shoppers where none existed | Experiments on one site | Clear gain in sales |
| Better version of good existing help | The same experiments | Little or none |
| Marketing decisions by agents | A test with experts' scores | Poor |

## Best choice for each type of job

| Job | Default | Choose something else when |
|---|---|---|
| Raising sales online | Answers and descriptions by a model at the weakest step of your shop, tested against the old version | Your help is good already: spend the effort elsewhere |
| Letting an agent buy | Let it search and compare, and a person confirm the order. Check price, conditions and seller in code | The purchase is small, repeated and has a fixed limit |
| Planning campaigns | An agent prepares drafts and numbers, a person decides | No evidence supports more so far |

## Practical examples

- The shopping site above estimates about 5 dollars of extra value for each consumer in a year. ([AI in online retail](../../sources/papers/2510.12049.md))

## Open questions

- Do shopping agents that buy for people raise sales or satisfaction? Only made-up shops were tested so far.
- How do prices change when agents do the shopping?

## Where to look next

- [Systematic review of agentic commerce](https://doi.org/10.66556/2787-9364.3-6.halat-o) covers agents that shop for people and the payment protocols behind them. Abstract read only.
- [Trust boundaries between commerce protocols and wallets](https://arxiv.org/abs/2612.03456) covers the security of agents that pay. Title read only.
- [Customer service](../customer-service/overview.md) covers support after the sale.

## Sources

- [Generative AI and Sales Productivity: Field Experiments in Online Retail](../../sources/papers/2510.12049.md), grade B
- [CMO-Bench: Measuring Marketing Judgment of AI Agents Across the Digital Campaign Lifecycle](../../sources/papers/2612.22656.md), grade B
- [Agentic AI and Human-in-the-Loop Interventions: Field Experimental Evidence from Alibaba's Customer Service Operations](../../sources/papers/2605.14830.md), grade B
- [Does Rank Still Matter? Position Bias When AI Agents Shop on Our Behalf](../../sources/papers/2608.22697.md), grade B
- [Availability Is Not Authorization: Unauthorized Entitlement Consumption in Agentic Commerce](../../sources/papers/2612.27733.md), grade B
- [Selling in the Wild: Benchmark and Randomized Field Evidence for a Sales Agent Trained on Commercial Conversations](../../sources/papers/2610.25461.md), grade C
- [When the Price Matches but the Order Changes: How Purchase Agents Use Buyer Approval](../../sources/papers/2612.05226.md), grade B
- [How LLM Ordering Agents Respond to Imperfect Typhoon Warnings in a Multi-Echelon Supply Chain](../../sources/papers/2611.39259.md), grade B
- [What Is Your AI Agent Buying? Evaluation, Biases, Model Dependence, &amp; Emerging Implications for Agentic E-Commerce](../../sources/papers/2508.02630.md), grade B
- [ShoppingBench: A Real-World Intent-Grounded Shopping Benchmark for LLM-based Agents](../../sources/papers/doi.org-10.1609-aaai.v40i39.40640-040d97.md), grade A
- [WebMall - A Multi-Shop Benchmark for Evaluating Web Agents](../../sources/papers/doi.org-10.1145-3805712.3808592-fd4d4a.md), grade A
- [ShoppingComp: Are LLMs Really Ready for Your Shopping Cart?](../../sources/papers/2511.22978.md), grade B
- [Benchmarking Web Agent Safety under E-commerce Deceptive Interfaces](../../sources/papers/doi.org-10.18653-v1-2026.acl-long.1009-4f467b.md), grade A
- [SimGym: Traffic-Grounded Browser Agents for Offline A/B Testing in E-Commerce](../../sources/papers/2602.01443.md), grade C
