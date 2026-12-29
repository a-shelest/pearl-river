---
id: web:aws.amazon.com/rds/postgresql/pricing
url: https://aws.amazon.com/rds/postgresql/pricing/
published: "unknown"
read: "2026-12-30"
depth: L3
grade: C
topics: [practice]
---
# Amazon RDS for PostgreSQL pricing

## What the source says

The smallest current machine for PostgreSQL (db.t4g.micro, 1 gigabyte of memory) costs 0.016 dollars an hour in US East, in one location. With a spare copy in a second location it costs 0.032. New customers may get 750 hours a month free for a time.

## What we conclude

About 12 dollars a month before storage, and about 23 with a spare copy.

## Limits

The hourly price comes from the price file that the page loads. Storage, backups and traffic come on top and were not checked. Prices differ between regions.

## Claim check

- **Measured:** does not apply. A price list.
- **Compared with:** nothing. The older machine of the same size (db.t3.micro) costs 0.018 dollars.
- **Size of the effect:** does not apply.
- **Typical or best:** the lowest price without a contract.
- **Sample and chance:** does not apply.
- **Costs:** 0.016 dollars an hour, times 730 hours is 11.68 dollars a month. Our own calculation.
- **End result:** does not apply.
- **Holds for:** US East (N. Virginia), one location, paid by the hour.
- **Cause or link:** does not apply.
- **Version:** price file of 18 December 2026, read on 30 December 2026.
- **Where:** price file "rds-postgresql-ondemand", rows "db t4g.micro", Single-AZ and Multi-AZ. Free hours: the page itself, section on the free tier.
