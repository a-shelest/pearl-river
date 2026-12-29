---
id: web:doi.org/10.1145/3832783.3834335
url: https://doi.org/10.1145/3832783.3834335
published: "2026-10-07"
read: "2026-12-30"
depth: L3
grade: A
topics: [practice, operations-and-cost]
---
# GALA: Graph-Augmented LLM Agents for Root Cause Analysis and Incident Response in Microservices

## What the source says

Agents that look for the cause of a failure do better when a map of which service depends on which guides them. On two test sets of 90 planted failures each, the authors' system named the right cause first in 74.44 and 73.33% of cases. That is more than 25 percentage points above the best other system with a language model (48.35 and 47.78%). Three engineers also rated its reports highest.

The gain over methods without a language model is much smaller. The best of these reached 66.67% on each set, and one of them needs less than a second. That is a difference of six or seven failures of 90.

Without the map the result fell from 74 to 36% on the small system, but only from 73 to 69% on the large one.

## What we conclude

Give an agent that investigates failures the map of services, and not only the logs. Run a simple statistical method first, because it finds most causes for almost nothing. The agent adds a little accuracy and a report that people can use.

## Limits

- Test systems with six kinds of planted failures, not real failures in use. On a third test with 25 kinds it was also best, but the right cause was among the first three in only 62%.
- Made by the authors of the method. It needs measurements, logs and traces together.
- We saw no test for chance against the statistical methods.
- The open version on [arXiv](https://arxiv.org/abs/2608.08968) was read.

Corrected on 2026-12-29: the small gain over methods without a model was missing here.

## Claim check

- **Measured:** share of failures where the right service is named first.
- **Compared with:** methods with and without a language model.
- **Size of the effect:** about 26 points over other agents, 7 to 8 over the best statistics.
- **Typical or best:** averages of three runs.
- **Sample and chance:** 90 failures in each set. Against the best other agent 27 to 4 and 35 to 12 cases in favour (p below 0.001).
- **Costs:** about 53 to 63 seconds and 33,000 to 90,000 tokens for each failure, about 2 cents.
- **End result:** the right name, not a repaired service.
- **Holds for:** planted failures in two demonstration shops.
- **Cause or link:** cause.
- **Version:** arXiv 2608.08968, the open version of the ASE 2026 paper.
- **Where:** accuracy: Table 1, section 5.3.1. Test for chance and third set: the same section. Cost: section on the choice of model. Limits: section 8.
