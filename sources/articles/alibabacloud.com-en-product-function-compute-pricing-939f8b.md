---
id: web:alibabacloud.com/en/product/function-compute/pricing
url: https://www.alibabacloud.com/en/product/function-compute/pricing
published: "unknown"
read: "2026-12-30"
depth: L3
grade: C
topics: [practice]
---
# Alibaba Cloud Function Compute pricing

## What the source says

This page gives prices that the seller's newer [billing guide](https://www.alibabacloud.com/help/en/functioncompute/billing-overview-of-fc) of 2026-12-16 no longer uses.

- The page: the first million calls and 400,000 gigabyte-seconds a month are free. After that a million calls cost 0.20 dollars and a gigabyte-second 0.00001668.
- The guide: everything is counted in one unit called CU, at 0.000020 dollars each for the first 100 million a month. A processor-second is 1 CU, a gigabyte-second 0.15 and a call 0.0075, so a million calls cost 0.15 dollars.
- The guide names a trial amount for new users and no free amount for every month. A function that ran in an hour costs at least 0.01 dollars for that hour.

## What we conclude

Go by the guide. Prices for each processor-second are close to those of others. Unlike the others it has no monthly free amount that we could find, and the smallest charge adds up: a function called once every hour costs about 7 dollars a month.

Corrected on 2026-12-30: this note gave only the prices of the older page.

## Limits

Written by the seller. The page shows no date. Which of the two a new customer pays was not tried. The 7 dollars are our own sum, 730 hours at 0.01 dollars.

## Claim check

- **Measured:** Nothing. These are prices set by the seller.
- **Compared with:** Nothing in the source.
- **Size of the effect:** Does not apply, because no gain is claimed.
- **Typical or best:** Prices of the first step, without discounts.
- **Sample and chance:** Does not apply.
- **Costs:** As above. Traffic to the internet costs extra.
- **End result:** The guide's own example: 1 million calls and 10 busy hours of a small function cost 0.67 dollars.
- **Holds for:** The guide gives one price list and counts use for each region by itself.
- **Cause or link:** Does not apply.
- **Version:** The page as it was on 2026-12-30, and the guide as last changed on 2026-12-16.
- **Where:** Free amounts and old prices: page, section "Free Tier", section "Request Fee" and section "Duration Fee". CU prices: guide, section "Unit prices". 0.01 dollars: guide, section "Billing cycle". Trial: guide, section "Trial quota". Example: guide, section "CPU workload billing example".
