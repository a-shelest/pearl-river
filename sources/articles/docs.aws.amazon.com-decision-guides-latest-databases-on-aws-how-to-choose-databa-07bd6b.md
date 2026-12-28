---
id: web:docs.aws.amazon.com/decision-guides/latest/databases-on-aws-how-to-choose/databases-on-aws-how-to-choose.html
url: https://docs.aws.amazon.com/decision-guides/latest/databases-on-aws-how-to-choose/databases-on-aws-how-to-choose.html
published: "2026-12-17"
read: "2026-12-28"
depth: main
grade: C
topics: [practice]
---
# Choosing an AWS database service

## What the source says

AWS's own guide to more than fifteen database services. It narrows a new application to three: Aurora DSQL, which is relational, has nothing to manage and drops to zero when idle; Aurora PostgreSQL, for the PostgreSQL features that DSQL lacks, such as pgvector, PostGIS and triggers; and DynamoDB, for looking things up by key without joins. It advises a small team to begin with one database.

## What we conclude

Useful for its short list. DSQL is not a full PostgreSQL, so check the features that an application and its tools need before choosing it.

## Limits

Written by the seller. It gives no prices, and compares nothing outside AWS.
