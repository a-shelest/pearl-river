---
id: web:anthropic.com/engineering/how-we-contain-claude
url: https://www.anthropic.com/engineering/how-we-contain-claude
published: "2026-05-25"
read: "2026-12-28"
depth: main
grade: C
topics: [safety-and-security,human-oversight]
---
# How we contain Claude across products

## What the source says

- Describes three protections: the space in which an agent runs, the model itself, and the content it may read. The first sets the hard limit.
- Attacks on one model succeeded in about 0.1% of single tries, and in 5% to 6% after a hundred adapted tries.
- An attacker got files out through an address that was allowed, using their own key. The part that failed was one the company had built itself.
- People without technical knowledge cannot judge commands, so for them the limit should be absolute.

## What we conclude

Keep secrets out of the agent's space, block the network by default, and prefer proven isolation over your own.

## Limits

A maker's report about its own products, though it includes its failures. We read parts of the article.
