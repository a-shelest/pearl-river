---
id: web:aws.amazon.com/lambda/pricing
url: https://aws.amazon.com/lambda/pricing/
published: "unknown"
read: "2026-12-28"
depth: main
grade: C
topics: [practice,cloud]
---
# AWS Lambda Pricing

## What the source says

- A function costs 0.0000166667 dollars for each gigabyte-second and 0.20 dollars for a million calls. The first 400,000 gigabyte-seconds a month are free.

## What we conclude

- By our sums, a function with 1 gigabyte costs about 43 dollars when it never stops. A Fargate container with half a processor and 1 gigabyte costs about 18. So the container is cheaper once one call at a time keeps the function busy for more than about 41% of the time.
- A container also answers several calls at once, so in practice it wins earlier.

## Limits

- List prices for US East, partly from the worked examples, read on 28 December 2026. Load balancer and network cost extra.
