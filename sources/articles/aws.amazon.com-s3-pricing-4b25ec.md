---
id: web:aws.amazon.com/s3/pricing
url: https://aws.amazon.com/s3/pricing/
published: "unknown"
read: "2026-12-30"
depth: L3
grade: C
topics: [practice,operations-and-cost]
---
# Amazon S3 pricing

## What the source says

Prices for Northern Virginia, from AWS's own price list of December 2026:

- Standard storage costs $0.023 for each GB a month for the first 50 TB, and slightly less above. The class for data that is seldom read (Standard-IA) costs $0.0125.
- Writing or listing costs $0.005 for each 1,000 requests, and reading $0.0004.
- Data sent to the internet is free up to 100 GB a month, over all AWS services and regions together except China and GovCloud. After that it costs $0.09 for each GB up to 10 TB a month, and $0.085 to $0.05 above.
- In the class for seldom read data each file counts as at least 128 KB and at least 30 days.

## What we conclude

- A small system pays almost nothing for keeping files. Traffic to users is what grows.
- Do not put many small or short-lived files in the cheaper class.

## Limits

- List prices for one region in the United States, read on 30 December 2026. Reading from the cheaper class also costs a fee for each GB, which was not looked up.
- The page itself fills in most prices by program, so a plain download shows gaps. The numbers here are from the price list that AWS publishes for programs.
- 2026-12-30: the $0.09 was first taken from an example for Ireland. The price list gives the same for Northern Virginia.

## Claim check

- **Measured:** Does not apply. These are prices and not measurements.
- **Compared with:** Nothing. Other suppliers are compared on our page about storage.
- **Size of the effect:** Does not apply.
- **Typical or best:** The first step of each price, which is what a small system pays. Large users pay less.
- **Sample and chance:** Does not apply, for the same reason.
- **Costs:** Storage, requests and traffic as above. Reading from the cheaper class costs extra.
- **End result:** Yes, for the price of these parts. A real bill also has other services.
- **Holds for:** Northern Virginia, without a contract.
- **Cause or link:** Does not apply.
- **Version:** Price list valid from 2026-12-01.
- **Where:** Storage and requests: price list for AmazonS3, us-east-1 (`pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonS3/current/us-east-1/index.csv`), usage types TimedStorage-ByteHrs, TimedStorage-SIA-ByteHrs, Requests-Tier1 and Requests-Tier2. Traffic: price list for AWSDataTransfer, us-east-1. 100 GB free, 128 KB and 30 days: notes on the page under storage and data transfer.
