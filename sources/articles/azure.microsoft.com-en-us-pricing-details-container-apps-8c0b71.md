---
id: web:azure.microsoft.com/en-us/pricing/details/container-apps
url: https://azure.microsoft.com/en-us/pricing/details/container-apps/
published: "unknown"
read: "2026-12-30"
depth: L3
grade: C
topics: [practice]
---
# Azure Container Apps pricing

## What the source says

- Each month the first 180,000 processor-seconds, 360,000 gigabyte-seconds and 2 million requests are free, once for each subscription and not for each application.
- After that you pay by the second. An application that is scaled to zero costs nothing.
- If you keep one copy running, it is charged a lower rate while it waits. It counts as busy as soon as it uses more than 0.01 of a processor or receives more than 1,000 bytes a second.
- Jobs always pay the busy rate. A private endpoint and planned maintenance each add an hourly charge.

## What we conclude

A small application that drops to zero can cost nothing. One that is polled all the time, for example by a health check or a queue, may pay the busy rate.

## Limits

- The page loads its prices by script, so the amounts were taken from Azure's price service for East US on 30 December 2026.
- The lower rate holds only for the processor. Memory costs the same busy or waiting.

## Claim check

- **Measured:** Does not apply, because this is the seller's price list.
- **Compared with:** Nothing. Prices of other clouds are in their own notes.
- **Size of the effect:** A busy processor-second costs 0.000024 dollars and a waiting one 0.000003, an eighth. A gigabyte-second costs 0.000003 in both cases, a million requests 0.40 dollars, and a private endpoint 0.10 dollars an hour, about 73 a month.
- **Typical or best:** List prices without discounts.
- **Sample and chance:** Does not apply to a price list.
- **Costs:** Network, records and storage are not on the page.
- **End result:** Yes, these are the units on the bill.
- **Holds for:** The plan with pay by use in East US. A fixed plan has other prices, and so do other regions.
- **Cause or link:** Does not apply to a price list.
- **Version:** Read on 30 December 2026. The page has no date.
- **Where:** free amounts and scale to zero: section "Consumption plan"; busy and waiting: section "Active usage"; hourly charge: section "Dedicated plan"; amounts: the answer of Azure's price service for "Azure Container Apps" in "eastus".
