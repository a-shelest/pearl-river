---
id: web:aws.amazon.com/lambda/pricing
url: https://aws.amazon.com/lambda/pricing/
published: "unknown"
read: "2026-12-30"
depth: L3
grade: C
topics: [practice,cloud]
---
# AWS Lambda Pricing

## What the source says

- A function costs 0.0000166667 dollars for each gigabyte-second and 0.20 dollars for a million calls. On Arm processors a gigabyte-second costs 0.0000133334, a fifth less.
- The first 400,000 gigabyte-seconds and one million calls a month are free.

## What we conclude

- By our sums, a function with 1 gigabyte costs about 43 dollars when it never stops. A Fargate container with half a processor and 1 gigabyte costs about 18. So the container is cheaper once one call at a time keeps the function busy for more than about 41% of the time.
- A container also answers several calls at once, so in practice it wins earlier.

## Limits

- List prices for US East, partly from the worked examples. Load balancer and network cost extra.
- The sums use the usual processors for both. The price of calls was left out, because it is small for calls that last seconds.

## Claim check

- **Measured:** does not apply. A price list.
- **Compared with:** a container on Fargate, by our own sums.
- **Size of the effect:** 43 against 18 dollars a month at full use.
- **Typical or best:** list prices without a contract.
- **Sample and chance:** does not apply.
- **Costs:** 2,592,000 seconds in 30 days times the price is 43.20 dollars. 18 of 43.20 is 41%.
- **End result:** does not apply.
- **Holds for:** US East, a small program with a steady load.
- **Cause or link:** does not apply.
- **Version:** page as read on 30 December 2026.
- **Where:** x86 price and free amount: worked example with 1,536 MB. Arm price: worked example with durable functions. Calls: heading "Request charges".
