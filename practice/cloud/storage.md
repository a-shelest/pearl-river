---
status: Partial
confidence: low
applies_to: "New services on AWS, Azure, Google Cloud or Alibaba Cloud. Based on the suppliers' own guides"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 6
disagreement: "None found"
---
# File and object storage

Where to keep files, media, backups and data that does not belong in a database.

## Short answer

Use object storage: S3 on AWS, Blob Storage on Azure, Cloud Storage on Google Cloud. Use a shared file system only when existing software needs to open files by path from many machines, and a disk only for software that runs its own database.

Keeping files costs almost the same in the three large clouds, about 2 cents for each GB a month. Sending them to users costs 9 to 12 cents for each GB, so traffic decides the bill.

Confidence is low, because the comparison rests on the suppliers' own guides and price lists.

## What is known

- On AWS object storage is S3, EBS is a disk for one machine, and EFS and FSx are shared file systems. ([AWS storage](../../sources/articles/docs.aws.amazon.com-decision-guides-latest-storage-on-aws-how-to-choose-choosing-696487.md))
- S3 now also holds tables, and vectors for search at low cost. ([AWS storage](../../sources/articles/docs.aws.amazon.com-decision-guides-latest-storage-on-aws-how-to-choose-choosing-696487.md))
- S3 Files lets programs open data in S3 by path, so older software no longer needs a copy. ([AWS storage](../../sources/articles/docs.aws.amazon.com-decision-guides-latest-storage-on-aws-how-to-choose-choosing-696487.md))
- Azure splits in the same way: Blob Storage, managed disks and Azure Files. ([Azure storage](../../sources/articles/learn.microsoft.com-en-us-azure-architecture-guide-technology-choices-storage-op-44ad8f.md))
- Google's standard class costs about $0.020 for each GB a month, and sending data out $0.12 for each GB. ([Google storage prices](../../sources/articles/cloud.google.com-storage-pricing-e48160.md))
- S3 costs $0.023 for each GB a month. The first 100 GB sent out each month are free, and after that each GB costs $0.09. Reading costs $0.0004 and writing $0.005 for each 1,000 requests. ([AWS storage prices](../../sources/articles/aws.amazon.com-s3-pricing-4b25ec.md))
- Blob Storage costs $0.0208 for each GB a month, and sending data out $0.087 after 100 GB. ([Azure's price service](../../sources/articles/learn.microsoft.com-en-us-rest-api-cost-management-retail-prices-azure-retail-pr-a4ad7b.md))
- Alibaba Cloud has the same kind of service with five classes, from Standard to Deep Cold Archive. The two coldest keep their copies in one zone only, so do not put the only copy there. ([Alibaba storage classes](../../sources/articles/alibabacloud.com-help-en-oss-user-guide-overview-53-b98bdd.md))

## Approaches compared

| Job | AWS | Azure | Avoid when |
|---|---|---|---|
| Files, media, backups, archives | S3 | Blob Storage | Software must open files by path, unless you use S3 Files |
| Shared folder for many machines | EFS, FSx | Azure Files, NetApp Files | You write new software and could use objects |
| Disk for one machine | EBS | Managed disks | The service could run without its own disk |
| Vectors for search at low cost | S3 Vectors | Not checked yet | Search must be very fast |

The last column is partly our reading. On Google Cloud the first row is Cloud Storage, and on Alibaba Cloud it is Object Storage Service.

| List price in December 2026 | AWS | Azure | Google Cloud |
|---|---|---|---|
| Keeping 1 GB for a month | $0.023 | $0.0208 | $0.020 |
| Sending 1 GB to the internet | $0.09, after 100 GB free | $0.087, after 100 GB free | $0.12 |

The prices are for regions in the United States, for the first step of use. For 100 GB of files and 1,000 GB of traffic a month, this makes about $83 on AWS, $80 on Azure and $122 on Google Cloud. The sums are ours.

## Best choice for each type of job

Starting point: **object storage**. It is not in [best-fit.md](../../best-fit.md) yet, because mostly the suppliers support it.

| If this matters most | Change the starting point like this |
|---|---|
| Old software that needs paths | S3 Files, EFS or Azure Files |
| Running cost | Put a content network in front when many people load the same files. Use cheaper classes for data that is seldom read |
| Freedom to move | A library that hides the supplier, because the interfaces differ |

## Practical examples

Nothing yet.

## Open questions

- What does traffic cost on Alibaba Cloud?
- How much does a content network save in practice?

## Where to look next

- [AWS storage guide](https://docs.aws.amazon.com/decision-guides/latest/storage-on-aws-how-to-choose/choosing-aws-storage-service.html) covers every service.
- [Azure storage guide](https://learn.microsoft.com/en-us/azure/architecture/guide/technology-choices/storage-options) lists situations with a service for each.
- [Google's guide to storage](https://cloud.google.com/architecture/storage-advisor) has a list of questions and was reviewed in September 2026. Read in part only.

## Sources

- [Choosing an AWS storage service](../../sources/articles/docs.aws.amazon.com-decision-guides-latest-storage-on-aws-how-to-choose-choosing-696487.md), grade C
- [Review your storage options on Azure](../../sources/articles/learn.microsoft.com-en-us-azure-architecture-guide-technology-choices-storage-op-44ad8f.md), grade C
- [Google Cloud Storage pricing](../../sources/articles/cloud.google.com-storage-pricing-e48160.md), grade C
- [Amazon S3 pricing](../../sources/articles/aws.amazon.com-s3-pricing-4b25ec.md), grade C
- [Azure Retail Prices REST API](../../sources/articles/learn.microsoft.com-en-us-rest-api-cost-management-retail-prices-azure-retail-pr-a4ad7b.md), grade C
- [Alibaba Cloud OSS storage classes](../../sources/articles/alibabacloud.com-help-en-oss-user-guide-overview-53-b98bdd.md), grade C
