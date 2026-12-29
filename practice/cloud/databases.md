---
status: Partial
confidence: low
applies_to: "New services on AWS, Azure, Google Cloud or Alibaba Cloud. Based on the suppliers' own guides"
tested: no
reviewed: "2026-12-30"
next_review: "2027-03-28"
independent_sources: 7
disagreement: "None found"
---
# Databases

Which managed database to use for a new application.

## Short answer

Start with one PostgreSQL database that the cloud runs for you: Aurora PostgreSQL or RDS on AWS, Azure Database for PostgreSQL on Azure, Cloud SQL on Google Cloud. It covers normal data, documents in JSON and search by meaning through pgvector, and it is the same product on every cloud. Add a second kind of database only when you can name what PostgreSQL cannot do for you.

Confidence is low. The choice rests on the suppliers' own guides, and no test we read compared one PostgreSQL that holds the vectors with a separate vector database for the same small service. Prices for a small system are on [their own page](prices.md).

## What is known

- AWS advises a small team to begin with one database. For new applications it names Aurora DSQL, Aurora PostgreSQL and DynamoDB. ([AWS databases](../../sources/articles/docs.aws.amazon.com-decision-guides-latest-databases-on-aws-how-to-choose-databa-07bd6b.md))
- Aurora DSQL has nothing to manage and costs nothing for computing when idle, but it lacks extensions such as pgvector, and triggers. ([AWS databases](../../sources/articles/docs.aws.amazon.com-decision-guides-latest-databases-on-aws-how-to-choose-databa-07bd6b.md))
- Microsoft names Azure Database for PostgreSQL for new applications on open source, and Cosmos DB for low delay across the world. ([Azure databases](../../sources/articles/learn.microsoft.com-en-us-azure-architecture-guide-technology-choices-data-store-3d575a.md))
- Google runs MySQL, PostgreSQL and SQL Server for you under the name Cloud SQL. ([Google Cloud SQL](../../sources/articles/docs.cloud.google.com-sql-docs-introduction-ba3cb5.md))
- For 50,000 documents, vectors and facts in one PostgreSQL table answered filtered questions faster than in two tables joined by a program. The differences were under a hundredth of a second. Corrected on 2026-12-30: this line said that a separate vector database was slower, but none was tested. For that reason confidence in the default went from medium to low. ([one database for documents and rights](../../sources/papers/2605.03275.md))
- PostgreSQL sometimes picks a rough search when an exact one is as fast. Milvus found the right items more evenly. Put an index on the fields you filter by. ([search with filters in three databases](../../sources/papers/2602.11443.md))
- Of 254 public MCP servers for databases, 81.5% ask for more rights than they need and 18.1% contain a fixed password. ([rights of database servers](../../sources/papers/2611.35948.md))
- When agents write to a database that others use too, put the last check in code directly before the change is stored. It stopped every unsafe write by a single agent, in under 10 milliseconds. The test had only seven known dangers. ([agents on a shared database](../../sources/papers/2612.01881.md))
- None of seven models handled another person's repair of the same record at the same moment. Use locks and version numbers. ([agents on a shared database](../../sources/papers/2612.01881.md))

## Approaches compared

| Job | AWS | Azure | Google Cloud | Leaving it |
|---|---|---|---|---|
| Normal application data | Aurora PostgreSQL, RDS | Azure Database for PostgreSQL, SQL Database | Cloud SQL | Easy with PostgreSQL, because each cloud has it |
| Relational, with nothing to manage | Aurora DSQL | Not checked yet | Not checked yet | Harder, because it is only like PostgreSQL |
| Looking up items by key at great scale | DynamoDB | Cosmos DB | Not checked yet | Hard, because the interface is the supplier's own |
| Cache | ElastiCache, MemoryDB | Managed Redis | Not checked yet | Easy with Redis |

The last column is our own reading. Alibaba Cloud was not checked. For search by meaning see [retrieval](../../topics/retrieval-and-rag/overview.md).

## Best choice for each type of job

Default: **one managed PostgreSQL, with the vectors in it**.

| If this matters most | Change the starting point like this |
|---|---|
| Running cost of something seldom used | Aurora DSQL, if you need no extensions |
| Very many simple lookups | DynamoDB or Cosmos DB |
| Hundreds of millions of documents to search by meaning | PostgreSQL for what is used often, and a vector database such as Milvus for the rest |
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
- [Beyond Similarity Search: A Unified Data Layer for Production RAG Systems](../../sources/papers/2605.03275.md), grade C
- [Filtered Approximate Nearest Neighbor Search in Vector Databases: System Design and Performance Analysis](../../sources/papers/2602.11443.md), grade B
- [EnterpriseSim: A Transactional Gym and Benchmark for AI Agent Reliability](../../sources/papers/2612.01881.md), grade B
