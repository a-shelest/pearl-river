---
id: web:learn.microsoft.com/en-us/rest/api/cost-management/retail-prices/azure-retail-prices
url: https://learn.microsoft.com/en-us/rest/api/cost-management/retail-prices/azure-retail-prices
published: "unknown"
read: "2026-12-28"
depth: main
grade: C
topics: [practice]
---
# Azure Retail Prices REST API

## What the source says

A free public service answers any question on Azure list prices, without signing in. In US East, Container Apps cost 0.000024 dollars for each busy processor-second, 0.000003 while waiting, and 0.000003 for each gigabyte-second. The smallest PostgreSQL machine costs 0.017 dollars an hour and storage 0.115 for each gigabyte a month.

More prices in US East: Blob Storage 0.0208 dollars for each gigabyte a month, data sent to the internet free up to 100 gigabytes a month and then 0.087 for each gigabyte, a NAT gateway 0.045 an hour plus 0.045 for each gigabyte. In Service Bus, one million operations cost 0.05 dollars in the basic plan.

For monitoring in US East, the first 5 gigabytes of full logs a month are free, then 2.30 dollars for each gigabyte. Basic logs cost 0.50 and auxiliary logs 0.05. Ten measures in alarms are free, then 0.10 for each a month.

## What we conclude

Let an agent ask this service for Azure prices, so that it does not guess.

## Limits

List prices without discounts, asked on 28 December 2026.
