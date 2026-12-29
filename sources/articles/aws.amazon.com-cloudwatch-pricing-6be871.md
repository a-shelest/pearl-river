---
id: web:aws.amazon.com/cloudwatch/pricing
url: https://aws.amazon.com/cloudwatch/pricing/
published: "unknown"
read: "2026-12-30"
depth: L3
grade: C
topics: [practice,cloud]
---
# Amazon CloudWatch Pricing

## What the source says

- In US East the first 5 gigabytes of logs a month are free, then 0.50 dollars for each gigabyte. A class of logs that can be searched less freely costs 0.25.
- Keeping logs costs 0.03 dollars a month for each gigabyte after packing.
- Ten own measures and ten alarms are free, then 0.30 dollars for each measure and 0.10 for each alarm a month.
- Measures sent with OpenTelemetry cost 0.50 dollars for each gigabyte, with no charge for each measure and 15 months of storage.

## What we conclude

- Logs drive the bill. Send own measures with OpenTelemetry, because their number is then free. Use the cheaper class for logs that you seldom read.

## Limits

- List prices for one region, read on 30 December 2026. The page fills in most prices by a script, so they were checked against the seller's [public price list](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonCloudWatch/current/us-east-1/index.json), published on 2026-12-17.

## Claim check

- **Measured:** Nothing. These are prices set by the seller.
- **Compared with:** Nothing on this page. Other clouds are in their own notes.
- **Size of the effect:** Does not apply, because no gain is claimed.
- **Typical or best:** Prices for the first step. Measures get cheaper after 10,000.
- **Sample and chance:** Does not apply.
- **Costs:** As above. Searching logs, special alarms and following requests cost extra.
- **End result:** The size of a real bill depends on use.
- **Holds for:** US East (Northern Virginia). Other regions differ.
- **Cause or link:** Does not apply.
- **Version:** The page on 2026-12-30 and the price list of 2026-12-17.
- **Where:** Free amounts: section "Free tier". 0.50 for OpenTelemetry and 15 months: section "Publishing OpenTelemetry (OTel) Metrics". 0.25 for logs: section "Example 2 - Detecting and masking sensitive log data with Data Protection". 0.50 for logs, 0.30, 0.10 and 0.03: price list, entries for "DataProcessing-Bytes", "MetricMonitorUsage", "AlarmMonitorUsage" and "TimedStorage-ByteHrs".
