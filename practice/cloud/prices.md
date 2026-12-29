---
status: Partial
confidence: medium
applies_to: "List prices for one small web application with one database, in the United States, on 28 December 2026"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 4
disagreement: "None found"
---
# What a small system costs

List prices for one small application and one small database on three clouds, worked out by us from the suppliers' price pages.

## Short answer

For a small application with little traffic, use a container service that drops to zero: Azure Container Apps or Cloud Run. Both give the same free amount each month, and their prices are nearly equal, so choose by what your team knows. The database is then the main cost, at roughly 10 to 25 dollars a month, because it runs all the time. For a container that is busy all day, Fargate is cheaper.

## What is known

### Running the application

- Container Apps and Cloud Run both give 180,000 processor-seconds, 360,000 gigabyte-seconds and 2 million requests free each month, on Azure once for each subscription. ([Container Apps prices](../../sources/articles/azure.microsoft.com-en-us-pricing-details-container-apps-8c0b71.md), [Cloud Run prices](../../sources/articles/cloud.google.com-run-pricing-1e0413.md))
- On Container Apps the lower price for waiting holds only for the processor, and only below 0.01 of a processor and 1,000 bytes a second. A private endpoint adds about 73 dollars a month. ([Container Apps prices](../../sources/articles/azure.microsoft.com-en-us-pricing-details-container-apps-8c0b71.md))
- A busy processor-second costs 0.000024 dollars on both, and a waiting one an eighth to a tenth of that. ([Azure's price service](../../sources/articles/learn.microsoft.com-en-us-rest-api-cost-management-retail-prices-azure-retail-pr-a4ad7b.md), [Cloud Run prices](../../sources/articles/cloud.google.com-run-pricing-1e0413.md))
- Fargate costs 0.000011244 dollars for each processor-second, busy or waiting. ([Fargate prices](../../sources/articles/aws.amazon.com-fargate-pricing-bffc83.md))
- Function Compute at Alibaba Cloud takes 0.00002 dollars for each processor-second and 0.15 for each million calls, by its billing guide of December 2026. A function that ran in an hour costs at least 0.01 dollars for that hour, and only new users get a free amount. Corrected on 2026-12-30: this line gave the prices of an older page. ([Function Compute prices](../../sources/articles/alibabacloud.com-en-product-function-compute-pricing-939f8b.md))

### Running the database

- The smallest PostgreSQL machine costs 0.016 dollars an hour on AWS with 1 gigabyte of memory, and 0.017 on Azure. ([RDS prices](../../sources/articles/aws.amazon.com-rds-postgresql-pricing-1cec69.md), [Azure's price service](../../sources/articles/learn.microsoft.com-en-us-rest-api-cost-management-retail-prices-azure-retail-pr-a4ad7b.md))
- Google's smallest one costs 0.0105 dollars an hour, with 0.6 gigabytes and without a promise of availability. ([Cloud SQL prices](../../sources/articles/cloud.google.com-sql-pricing-f4576b.md))

### Asking for prices

- Azure answers questions about its list prices through a free public service, so an agent does not have to guess. ([Azure's price service](../../sources/articles/learn.microsoft.com-en-us-rest-api-cost-management-retail-prices-azure-retail-pr-a4ad7b.md))

## Approaches compared

Our own sums for half a processor and 1 gigabyte of memory during all 730 hours of a month, before free amounts, load balancer, network and records.

| Situation | AWS Fargate | Azure Container Apps | Google Cloud Run |
|---|---|---|---|
| Runs only on request, a few hours a month | Not offered: it runs all the time | 0 dollars, within the free amount | 0 dollars, within the free amount |
| Always on, almost always waiting | 18 dollars | 12 dollars | 10 dollars |
| Always on, always busy | 18 dollars | 39 dollars | 29 dollars, with the billing for steady use |

| Smallest database, all month | AWS | Azure | Google Cloud |
|---|---|---|---|
| Machine | 12 dollars | 12 dollars | 8 dollars, or 26 for the next size |
| Storage | Not checked | 4 dollars for 32 gigabytes | Not checked |

## Best choice for each type of job

Starting point for a small system: **a container service that drops to zero, and the smallest PostgreSQL that the cloud runs for you**. Confidence is medium: the prices are official, and the sums leave out network and records.

| If this matters most | Change the starting point like this |
|---|---|
| A container that is busy all day | Fargate, or a fixed plan |
| The team knows only AWS | Fargate, and accept that a waiting container costs the same |
| No bill at all | Run the samples in GitHub Actions, with a database in a container |

## Practical examples

Nothing yet.

## Open questions

- What do network, load balancer and records add for a real application?
- What does the same system cost on Alibaba Cloud? Only its functions were checked.
- From which size is a small Kubernetes cluster cheaper?

## Where to look next

- [AWS price calculator](https://calculator.aws/) adds up a whole system on AWS.
- [Google Cloud price calculator](https://cloud.google.com/products/calculator) does the same for Google Cloud.
- [Azure price calculator](https://azure.microsoft.com/en-us/pricing/calculator/) does the same for Azure.

## Sources

- [Azure Container Apps pricing](../../sources/articles/azure.microsoft.com-en-us-pricing-details-container-apps-8c0b71.md), grade C
- [Cloud Run pricing](../../sources/articles/cloud.google.com-run-pricing-1e0413.md), grade C
- [Azure Retail Prices REST API](../../sources/articles/learn.microsoft.com-en-us-rest-api-cost-management-retail-prices-azure-retail-pr-a4ad7b.md), grade C
- [AWS Fargate pricing](../../sources/articles/aws.amazon.com-fargate-pricing-bffc83.md), grade C
- [Alibaba Cloud Function Compute pricing](../../sources/articles/alibabacloud.com-en-product-function-compute-pricing-939f8b.md), grade C
- [Amazon RDS for PostgreSQL pricing](../../sources/articles/aws.amazon.com-rds-postgresql-pricing-1cec69.md), grade C
- [Cloud SQL pricing](../../sources/articles/cloud.google.com-sql-pricing-f4576b.md), grade C
