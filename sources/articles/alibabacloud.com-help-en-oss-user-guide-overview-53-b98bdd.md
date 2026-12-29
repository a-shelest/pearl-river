---
id: web:alibabacloud.com/help/en/oss/user-guide/overview-53
url: https://www.alibabacloud.com/help/en/oss/user-guide/overview-53
published: "unknown"
read: "2026-12-30"
depth: L3
grade: C
topics: [practice]
---
# Alibaba Cloud OSS storage classes

## What the source says

Object Storage Service, or OSS, has five classes: Standard, Infrequent Access, Archive, Cold Archive and Deep Cold Archive.

- A new file goes to Standard unless you say otherwise.
- The first three can keep copies in several zones, and Alibaba advises that. The two cold ones keep their copies in one zone only, so the data cannot be reached if that zone fails.
- The cheaper classes have a shortest time that you pay for: 30 days, 60 days, and 180 days for both cold ones. Files below 64 KB are charged as 64 KB, and reading costs extra.
- Standard and Infrequent Access are read at once. Archive too, or after about a minute if you restore it first. Cold Archive takes 1 to 12 hours, Deep Cold Archive 12 or 48 hours.

## What we conclude

OSS does the same job as S3 and Blob Storage. Do not put the only copy of something important into the two cold classes, because they stay in one zone.

## Limits

Official documentation, last changed on 17 December 2026. It says what the product offers, not how well it works. Prices are on another page and were not read.

## Claim check

- **Measured:** Nothing. The page describes a product.
- **Compared with:** The five classes with each other. No other supplier.
- **Size of the effect:** Does not apply. No effect is claimed.
- **Typical or best:** Does not apply. The figures for availability are promises by design.
- **Sample and chance:** Does not apply.
- **Costs:** Shortest paid time, smallest paid size and a charge for reading are named. Prices are not stated here.
- **End result:** Does not apply.
- **Holds for:** Not every class and every kind of copy is offered in every region.
- **Cause or link:** Does not apply.
- **Version:** The page as last updated on 2026-12-17, read on 2026-12-30.
- **Where:** The section of each class, and the table "Comparison of storage classes" at the end of the page.
