---
id: web:docs.aws.amazon.com/decision-guides/latest/fargate-or-lambda/fargate-or-lambda.html
url: https://docs.aws.amazon.com/decision-guides/latest/fargate-or-lambda/fargate-or-lambda.html
published: "unknown"
read: "2026-12-28"
depth: main
grade: C
topics: [practice]
---
# AWS Fargate or AWS Lambda?

## What the source says

AWS compares functions with containers. Lambda suits events, uneven load and work that mostly waits. Fargate suits long tasks and steady services. Lambda has up to 10 GiB of memory, and Fargate up to 244 GiB. Durable functions can run a workflow for up to a year by saving their progress.

## What we conclude

The shape of the work decides, not the size of the team. The guide says a function may run for 15 minutes, while the page with the limits now says 30.

## Limits

Written by the seller. It leaves out the comparison of cost at a steady load.
