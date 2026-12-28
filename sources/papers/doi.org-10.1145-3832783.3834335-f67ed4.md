---
id: web:doi.org/10.1145/3832783.3834335
url: https://doi.org/10.1145/3832783.3834335
published: "2026-10-07"
read: "2026-12-29"
depth: main
grade: A
topics: [practice, operations-and-cost]
---
# GALA: Graph-Augmented LLM Agents for Root Cause Analysis and Incident Response in Microservices

## What the source says

Agents that look for the cause of a failure do better when a map of which service depends on which guides them. On two test sets of 90 planted failures each, the authors' system named the right cause first in 74.44 and 73.33% of cases. That is more than 25 percentage points above the best other system with a language model. Three engineers also rated its reports highest.

The gain over methods without a language model is much smaller. The best of these reached 66.67% on each set, and one of them needs less than a second.

Without the map the result fell from 74 to 36% on the small system, but only from 73 to 69% on the large one.

## What we conclude

Give an agent that investigates failures the map of services, and not only the logs. Run a simple statistical method first, because it finds most causes for almost nothing. The agent adds a little accuracy and a report that people can use.

## Limits

Test systems with six kinds of planted failures, not real failures in use. Made by the authors of the method. The difference to the best other agent was tested for chance. We saw no such test against the statistical methods. The open version on [arXiv](https://arxiv.org/abs/2608.08968) was read.

Corrected on 2026-12-29: the small gain over methods without a model was missing here.
