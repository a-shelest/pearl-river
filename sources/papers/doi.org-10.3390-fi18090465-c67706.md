---
id: web:doi.org/10.3390/fi18090465
url: https://doi.org/10.3390/fi18090465
published: "2026-08-29"
read: "2026-12-29"
depth: main
grade: A
topics: [industry-finance,workflows-and-orchestration]
---
# ClaimPilot: An Open Multi-Agent Pipeline for Veterinary Insurance Claims Adjudication

## What the source says

- Agents read claims, fixed rules decide, every step is logged and a person must approve. On 150 invented claims 90.0% were decided correctly in a first run and 96.0% in a second one. The whole difference came from four claims that got stuck between two agents.
- In the first run 6.7% were paid that should have been refused.
- The rules themselves agreed fully with the known answers, once they received every fact that they need. When a model did the sums and changed the state, claims were lost.
- Repeating failed steps and clearing the memory between claims made no difference that could be told from chance.

## What we conclude

- For claims: a model reads the papers, code applies the policy and moves the claim forward, and a person signs.
- Repeat the whole test before you trust a number. Two identical runs differed by six points.

## Limits

- Invented claims for animals under one policy, by the makers. The person who signs was not tested. Peer reviewed. The appendices were not read.

Corrected on 2026-12-29: this note gave only the first run, and credited checks that later showed no effect.
