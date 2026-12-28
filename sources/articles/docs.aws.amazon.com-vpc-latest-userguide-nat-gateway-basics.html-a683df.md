---
id: web:docs.aws.amazon.com/vpc/latest/userguide/nat-gateway-basics.html
url: https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateway-basics.html
published: "unknown"
read: "2026-12-28"
depth: main
grade: C
topics: [practice]
---
# NAT gateway basics

## What the source says

A NAT gateway lets private machines reach the internet. AWS advises one in each zone, because a zone that shares another's gateway loses access when that zone fails.

## What we conclude

The safe setup needs several gateways, each with its own cost, which matters for a small system.

## Limits

Prices were not read.
