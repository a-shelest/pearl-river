---
id: web:langchain.com/blog/evaluation-of-agentic-products-powered-by-langsmith-at-expedia-group
url: https://www.langchain.com/blog/evaluation-of-agentic-products-powered-by-langsmith-at-expedia-group
published: "2026-12-11"
read: "2026-12-28"
depth: main
grade: C
topics: [evaluation,operations-and-cost,industry-travel]
---
# Evaluation of Agentic Products Powered by LangSmith at Expedia Group

## What the source says

- Every agent at Expedia Group goes through the same steps: from requirements to one small test set for each way to fail, a check on every change, and scores on a sample of real use.
- The same check runs on a developer's machine, before each merge and on real use, so the scores mean the same.
- Code checks come first, then trained classifiers, then a model as judge. People check the judge and not the traffic. The judge comes from another model family.
- A central service became a queue, so each team now owns its tests and a small group owns the standard.

## What we conclude

- A good pattern to copy for a company with several agents.

## Limits

- Published by the supplier of the tool, without numbers on results.
