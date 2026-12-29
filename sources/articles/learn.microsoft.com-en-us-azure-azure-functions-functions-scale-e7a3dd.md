---
id: web:learn.microsoft.com/en-us/azure/azure-functions/functions-scale
url: https://learn.microsoft.com/en-us/azure/azure-functions/functions-scale
published: "2026-11-17"
read: "2026-12-30"
depth: L3
grade: C
topics: [practice]
---
# Azure Functions hosting options

## What the source says

- There are five ways to run Azure Functions. Microsoft names the Flex Consumption plan for new work without fixed servers. It drops to zero, reaches private networks and grows to 1,000 copies for each group of functions.
- The old Consumption plan is a legacy. On Linux it gets no new features and ends on 30 September 2028. On Windows it goes on.
- Flex Consumption runs on Linux only. For Windows or the full .NET Framework, the page names the old Consumption, Premium or Dedicated plan.
- A function that answers a web request must answer within 230 seconds on every plan. Flex Consumption allows 30 minutes by default for other functions, and more if set. The old plan stops after 10.
- Flex Consumption has no deployment slots, which other plans use to test a version before it goes live.

## What we conclude

- Guides that start with the Consumption plan are out of date.
- An agent that works for minutes should not answer inside the web request. Return at once and finish the work in the background.

## Limits

Written by the seller. Reliable for what the plans do, not for how well they work. Limits change often, so look again before you build.

## Claim check

- **Measured:** Does not apply: documentation of a product.
- **Compared with:** Microsoft's own plans with each other. Not with other clouds.
- **Size of the effect:** Limits only: 1,000 copies, 230 seconds, 30 minutes by default.
- **Typical or best:** The limits are the most that is allowed. A quota for memory in each region can stop growth earlier.
- **Sample and chance:** Does not apply: no test is reported. "Improved cold start" has no number.
- **Costs:** Not stated here. The page links to the prices.
- **End result:** Does not apply.
- **Holds for:** Azure at the date of reading.
- **Cause or link:** Does not apply.
- **Version:** The live page, opened on 2026-12-30.
- **Where:** Plans and 1,000 copies: section "Overview of plans" and section "Scale". End date and Windows: section "Operating system support". 230 seconds, 30 and 10 minutes: section "Function app timeout duration". Slots: section "Service limits".

Corrected on 2026-12-30: this note said that the old plan had already been retired on Linux. One table on the page says so, but its text gives 30 September 2028 as the end.
