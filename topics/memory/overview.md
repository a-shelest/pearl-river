---
status: Pointers only
confidence: low
applies_to: Coding agents that can read records of earlier fixes and have tests to check their work. Other kinds of memory are not covered yet
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 1
disagreement: none found
---
# Memory

How agents store, find, update and forget what they learned.

## Short answer

Memory can harm an agent as well as help it. If a task has a reliable test, let the agent try without stored records first, and read one only after it fails. This rests on one small study of coding agents, so treat it as a careful starting point and not as settled advice.

## What is known

- A wrong record can cost more than no memory. Read first and with no test afterwards, it cut the number of solved functions by 44% and 78% for two small models. ([memory in the last place](../../sources/papers/2612.41406.md))
- What the record holds decides the gain. A record with the actual repair solved three to four times as many failed functions as a retry, but one that only described the fault gave the smaller model no clear gain. ([memory in the last place](../../sources/papers/2612.41406.md))
- Records with the whole repair are rare: a simple text search found one in 0.3% of cases in 79 public projects. ([memory in the last place](../../sources/papers/2612.41406.md))

## Approaches compared

Nothing yet.

## Best choice for each type of job

The evidence is too thin to name a default: one preprint with two small models and records built by its author.

## Practical examples

Nothing yet.

## Open questions

- Which kinds of memory exist, and which one fits which job?
- Does memory still help large models on real projects when it is compared with a plain retry?
- How should an agent forget or correct what it stored?

## Where to look next

The introduction, discussion and conclusion of the first paper were read, and only the titles of the others.

- [Memory in the Last Place](https://arxiv.org/abs/2612.41406) lists many earlier studies of memory for coding agents in its introduction, with their gains and losses.
- [Decomposing the Residue of Deletion Requests in Agent Memory](https://arxiv.org/abs/2612.41075) is about what stays behind after a deletion.
- [When Should Robot-Use Agents Forget?](https://arxiv.org/abs/2612.41181) is about forgetting in agents that control robots.

## Sources

- [Memory in the Last Place](../../sources/papers/2612.41406.md), grade C
