---
id: web:doi.org/10.1145/3690624.3709425
url: https://doi.org/10.1145/3690624.3709425
published: "2025-07-20"
read: "2026-12-29"
depth: main
grade: A
topics: [industry-logistics,retrieval-and-rag]
---
# AddrLLM: Address Rewriting via Large Language Model on Nationwide Logistics Data

## What the source says

- A model that looks up earlier addresses rewrites parcel addresses that are wrong or unclear. JD Logistics uses it for parcels sent from one Chinese province with about 2 million parcels a day.
- In daily use over 60 days it repaired over 40% of the addresses that another program had marked as wrong, about 754 a day. The rest still went wrong or needed people.
- In a test on stored data it cut wrong delivery stations by 43% against the usual way of working, and left 99.9% of the right addresses as they were.

## What we conclude

- Start with one narrow, frequent and costly mistake that can be counted, such as wrong addresses.

## Limits

- The daily use had no control group. People from the company took part. Peer reviewed. The open version on [arXiv](https://arxiv.org/abs/2411.13584) was read, without its appendices.

Corrected on 2026-12-29: this note said that the drop of 43% was measured in daily use in a whole country. It comes from the test on stored data, and daily use covers one province.
