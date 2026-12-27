---
status: Partial
confidence: low
applies_to: "New services on AWS, Azure, Google Cloud or Alibaba Cloud. Based on the suppliers' own guides"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 4
disagreement: "None found"
---
# Databases

Which managed database to use for a new application.

## Short answer

Start with one PostgreSQL database that the cloud runs for you: Aurora PostgreSQL or RDS on AWS, Azure Database for PostgreSQL on Azure, Cloud SQL on Google Cloud. It covers normal data, documents in JSON and search by meaning through pgvector, and it is the same product on every cloud. Add a second kind of database only when you can name what PostgreSQL cannot do for you.

Confidence is low, because the comparison rests on the suppliers' own guides. Prices for a small system are on [their own page](prices.md).

## What is known

- AWS advises a small team to begin with one database. For new applications it names Aurora DSQL, Aurora PostgreSQL and DynamoDB. ([AWS databases](../../sources/articles/docs.aws.amazon.com-decision-guides-latest-databases-on-aws-how-to-choose-databa-07bd6b.md))
- Aurora DSQL has nothing to manage and costs nothing for computing when idle, but it lacks extensions such as pgvector, and triggers. ([AWS databases](../../sources/articles/docs.aws.amazon.com-decision-guides-latest-databases-on-aws-how-to-choose-databa-07bd6b.md))
- Microsoft names Azure Database for PostgreSQL for new applications on open source, and Cosmos DB for low delay across the world. ([Azure databases](../../sources/articles/learn.microsoft.com-en-us-azure-architecture-guide-technology-choices-data-store-3d575a.md))
- Google runs MySQL, PostgreSQL and SQL Server for you under the name Cloud SQL. ([Google Cloud SQL](../../sources/articles/docs.cloud.google.com-sql-docs-introduction-ba3cb5.md))
- Of 254 public MCP servers for databases, 81.5% ask for more rights than they need and 18.1% contain a fixed password. ([rights of database servers](../../sources/papers/2611.35948.md))

## Approaches compared

| Job | AWS | Azure | Google Cloud | Leaving it |
|---|---|---|---|---|
| Normal application data | Aurora PostgreSQL, RDS | Azure Database for PostgreSQL, SQL Database | Cloud SQL | Easy with PostgreSQL, because each cloud has it |
| Relational, with nothing to manage | Aurora DSQL | Not checked yet | Not checked yet | Harder, because it is only like PostgreSQL |
| Looking up items by key at great scale | DynamoDB | Cosmos DB | Not checked yet | Hard, because the interface is the supplier's own |
| Cache | ElastiCache, MemoryDB | Managed Redis | Not checked yet | Easy with Redis |

The last column is our own reading. Alibaba Cloud was not checked. For search by meaning see [retrieval](../../topics/retrieval-and-rag/overview.md).

## Best choice for each type of job

Starting point: **one managed PostgreSQL**. It is not in [best-fit.md](../../best-fit.md) yet, because mostly the suppliers support it.

| If this matters most | Change the starting point like this |
|---|---|
| Running cost of something seldom used | Aurora DSQL, if you need no extensions |
| Very many simple lookups | DynamoDB or Cosmos DB |
| An existing SQL Server | RDS for SQL Server or SQL Database |
| Agents that ask questions of the data | PostgreSQL still, through an account that can only read. Use an approved interface instead when it holds the rules for the numbers |

## Practical examples

Nothing yet.

## Open questions

- What does a small PostgreSQL database cost each month on each cloud?
- What does Alibaba Cloud offer for the same job?
- When did a real team outgrow one PostgreSQL database?

## Where to look next

- [AWS database guide](https://docs.aws.amazon.com/decision-guides/latest/databases-on-aws-how-to-choose/databases-on-aws-how-to-choose.html) has the full table of services.
- [Azure guide to data stores](https://learn.microsoft.com/en-us/azure/architecture/guide/technology-choices/data-store-decision-tree) compares features side by side.
- [ApsaraDB for PostgreSQL](https://www.alibabacloud.com/en/product/apsaradb-for-rds-postgresql) is Alibaba Cloud's offer, not read yet.

## Sources

- [Choosing an AWS database service](../../sources/articles/docs.aws.amazon.com-decision-guides-latest-databases-on-aws-how-to-choose-databa-07bd6b.md), grade C
- [Choose a data store for your Azure workload](../../sources/articles/learn.microsoft.com-en-us-azure-architecture-guide-technology-choices-data-store-3d575a.md), grade C
- [Cloud SQL overview](../../sources/articles/docs.cloud.google.com-sql-docs-introduction-ba3cb5.md), grade C
- [MAP: Remapping Runtime Intent in Database-Backed Model Context Protocol (MCP) Servers](../../sources/papers/2611.35948.md), grade B
