---
id: web:doi.org/10.1145/3690624.3709425
url: https://doi.org/10.1145/3690624.3709425
published: "2025-07-20"
read: "2026-12-30"
depth: L3
grade: A
topics: [industry-logistics,retrieval-and-rag]
---
# AddrLLM: Address Rewriting via Large Language Model on Nationwide Logistics Data

## What the source says

- A model that looks up earlier addresses rewrites parcel addresses that are wrong or unclear. JD Logistics uses it for parcels sent from one Chinese province with about 2 million parcels a day, and in two cities elsewhere.
- In daily use over 60 days it repaired over 40% of the addresses that another program had marked as wrong, about 754 a day. The rest still went wrong or needed people.
- In a test on stored data the share of addresses sent to a wrong station fell from 10% to 5.7%, which is 43% less than with the company's usual program. It left 99.9% of the right addresses as they were.

## What we conclude

- Start with one narrow, frequent and costly mistake that can be counted, such as wrong addresses.
- Let the model touch only cases that a check has marked as wrong, as this company does.

## Limits

- The daily use had no control group. People from the company took part. Peer reviewed. The open version on [arXiv](https://arxiv.org/abs/2411.13584) was read.
- The summary says that parcels sent the wrong way fell by 43%. The paper measures that only on stored data, in which one address in ten was wrong. In real work far fewer are, as the authors say.

Corrected on 2026-12-29: this note said that the drop of 43% was measured in daily use in a whole country. It comes from the test on stored data, and daily use covers one province.

## Claim check

- **Measured:** Whether an address leads to the right delivery station, checked against where parcels were really delivered.
- **Compared with:** The company's usual program, which is by design right in 90% of the test and repairs none of the rest, and five other models.
- **Size of the effect:** Right stations rose from 90.0 to 94.3%. The best other trained model got 87.2%.
- **Typical or best:** Averages. In daily use the share stayed steady over the 60 days.
- **Sample and chance:** The number of test addresses, ranges and tests for chance are not stated.
- **Costs:** 0.1% of right addresses were made wrong in the test. Daily use runs on four graphics cards. Money is not stated, except that such mistakes cost the company over 2 million dollars a year.
- **End result:** Yes, the right station. Money saved is not reported.
- **Holds for:** Chinese addresses, and a company with millions of earlier deliveries to learn from.
- **Cause or link:** An experiment on stored data. Daily use shows only a share of repairs.
- **Version:** The preprint of 2024. The published paper of 2025 could differ. Not withdrawn.
- **Where:** 90.0, 94.3, 87.2 and 99.9%: Table 2. 43%: section 3.4.1. One in ten: section 3.1. 60 days, 754 and 40%: section 3.5. 2 million parcels and 2 million dollars: section 1. Two cities: Appendix E.
