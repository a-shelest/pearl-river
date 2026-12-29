---
id: web:docs.cloud.google.com/run/docs/overview/what-is-cloud-run
url: https://docs.cloud.google.com/run/docs/overview/what-is-cloud-run
published: "unknown"
read: "2026-12-30"
depth: L3
grade: C
topics: [practice]
---
# What is Cloud Run

## What the source says

- Google's service for containers. It runs web services, jobs that end, workers that take from a queue, and single instances that stay alive.
- Services grow with the load and drop to zero. The first request after that takes longer.
- Workers do not grow by themselves and never drop to zero: at least one must run, and growing needs an extra tool.
- Single instances are meant for agents that run for hours or days. They are a preview, without full support.
- Services are billed for requests or for the time that an instance is alive, in steps of 100 milliseconds. There is a free amount.

## What we conclude

One service covers functions, web applications and jobs, so it is the simplest first choice on Google Cloud. Do not build on the single instances yet if you need support.

## Limits

Written by the seller. Only the overview was read, without prices and limits of time.

## Claim check

- **Measured:** Nothing. The page describes the product.
- **Compared with:** Nothing. Other Google services are named and not compared.
- **Size of the effect:** Does not apply, because no gain is claimed in numbers.
- **Typical or best:** Does not apply. A single instance starts in about 20 seconds or less, by the seller's word.
- **Sample and chance:** Does not apply.
- **Costs:** Paid by use. Amounts are on another page.
- **End result:** Does not apply.
- **Holds for:** Code that fits in a container. Files written inside it are lost when it stops.
- **Cause or link:** Does not apply.
- **Version:** The page as last changed on 2026-12-18, read on 2026-12-30.
- **Where:** Four kinds: section "Services, jobs, worker pools, and instances". Zero: section "Scale to zero". Workers: section "Cloud Run worker pools". Preview and 20 seconds: section "Cloud Run instances". 100 milliseconds: section "Pay-per-use pricing for services".
