---
id: web:docs.aws.amazon.com/vpc/latest/userguide/nat-gateway-basics.html
url: https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateway-basics.html
published: "unknown"
read: "2026-12-30"
depth: L3
grade: C
topics: [practice]
---
# NAT gateway basics

## What the source says

- A NAT gateway lets private machines reach the internet. It stands in one zone and has spare parts within that zone.
- AWS advises one in each zone, because a zone that shares another's gateway loses access when that zone fails.
- It grows by itself from 5 to 100 gigabits a second.

## What we conclude

The safe setup needs several gateways, each with its own cost, which matters for a small system. A small test system can share one and accept the risk.

## Limits

The maker's documentation. Prices are on another page and were not read here.

## Claim check

- **Measured:** does not apply. The page describes how a service behaves.
- **Compared with:** one shared gateway with one in each zone.
- **Size of the effect:** does not apply.
- **Typical or best:** does not apply.
- **Sample and chance:** does not apply.
- **Costs:** not stated on this page.
- **End result:** does not apply.
- **Holds for:** gateways that stand in one zone, as described here.
- **Cause or link:** does not apply.
- **Version:** no date on the page. Opened again on 30 December 2026.
- **Where:** paragraph 1 and 2, and the list of characteristics for the speed.
