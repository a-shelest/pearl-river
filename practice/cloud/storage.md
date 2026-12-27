---
status: Partial
confidence: low
applies_to: "New services on AWS, Azure, Google Cloud or Alibaba Cloud. Based on the suppliers' own guides"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 2
disagreement: "None found"
---
# File and object storage

Where to keep files, media, backups and data that does not belong in a database.

## Short answer

Use object storage: S3 on AWS, Blob Storage on Azure, Cloud Storage on Google Cloud. Use a shared file system only when existing software needs to open files by path from many machines, and a disk only for software that runs its own database.

Confidence is low, because the comparison rests on the suppliers' own guides, and prices were not compared.

## What is known

- On AWS object storage is S3, EBS is a disk for one machine, and EFS and FSx are shared file systems. ([AWS storage](../../sources/articles/docs.aws.amazon.com-decision-guides-latest-storage-on-aws-how-to-choose-choosing-696487.md))
- S3 now also holds tables, and vectors for search at low cost. ([AWS storage](../../sources/articles/docs.aws.amazon.com-decision-guides-latest-storage-on-aws-how-to-choose-choosing-696487.md))
- S3 Files lets programs open data in S3 by path, so older software no longer needs a copy. ([AWS storage](../../sources/articles/docs.aws.amazon.com-decision-guides-latest-storage-on-aws-how-to-choose-choosing-696487.md))
- Azure splits in the same way: Blob Storage, managed disks and Azure Files. ([Azure storage](../../sources/articles/learn.microsoft.com-en-us-azure-architecture-guide-technology-choices-storage-op-44ad8f.md))

## Approaches compared

| Job | AWS | Azure | Avoid when |
|---|---|---|---|
| Files, media, backups, archives | S3 | Blob Storage | Software must open files by path, unless you use S3 Files |
| Shared folder for many machines | EFS, FSx | Azure Files, NetApp Files | You write new software and could use objects |
| Disk for one machine | EBS | Managed disks | The service could run without its own disk |
| Vectors for search at low cost | S3 Vectors | Not checked yet | Search must be very fast |

The last column is partly our reading. Google Cloud and Alibaba Cloud were not checked.

## Best choice for each type of job

Starting point: **object storage**. It is not in [best-fit.md](../../best-fit.md) yet, because mostly the suppliers support it.

| If this matters most | Change the starting point like this |
|---|---|
| Old software that needs paths | S3 Files, EFS or Azure Files |
| Running cost | Cheaper classes for data that is seldom read |
| Freedom to move | A library that hides the supplier, because the interfaces differ |

## Practical examples

Nothing yet.

## Open questions

- What does it cost to take data out of each cloud?
- How do Google Cloud and Alibaba Cloud compare?

## Where to look next

- [AWS storage guide](https://docs.aws.amazon.com/decision-guides/latest/storage-on-aws-how-to-choose/choosing-aws-storage-service.html) covers every service.
- [Azure storage guide](https://learn.microsoft.com/en-us/azure/architecture/guide/technology-choices/storage-options) lists situations with a service for each.
- [Google Cloud storage options](https://cloud.google.com/products/storage) was not read yet.

## Sources

- [Choosing an AWS storage service](../../sources/articles/docs.aws.amazon.com-decision-guides-latest-storage-on-aws-how-to-choose-choosing-696487.md), grade C
- [Review your storage options on Azure](../../sources/articles/learn.microsoft.com-en-us-azure-architecture-guide-technology-choices-storage-op-44ad8f.md), grade C
