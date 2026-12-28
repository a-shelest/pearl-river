---
id: web:docs.aws.amazon.com/decision-guides/latest/storage-on-aws-how-to-choose/choosing-aws-storage-service.html
url: https://docs.aws.amazon.com/decision-guides/latest/storage-on-aws-how-to-choose/choosing-aws-storage-service.html
published: "2026-11-24"
read: "2026-12-28"
depth: main
grade: C
topics: [practice]
---
# Choosing an AWS storage service

## What the source says

AWS's guide to storage. Object storage in S3 suits unstructured data and archives. EBS is a disk for one machine. EFS and FSx are file systems that many machines share. New forms of S3 hold tables, vectors for search, and files that programs can open by path.

## What we conclude

S3 is the base, and the newer forms bring other ways of access to the same data. S3 Files is for data that already lives in S3, and EFS for data whose home is the file system.

## Limits

Written by the seller, without prices.
