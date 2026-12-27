---
status: Partial
confidence: low
applies_to: "Agents that read monitoring data to support maintenance and quality decisions"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 2
disagreement: "none found"
---
# Manufacturing

Where agents have a measured result in manufacturing.

## Short answer

An agent can answer maintenance questions from an existing monitoring system, if you use a model with a reasoning mode and check how it used its tools. This was shown in a test on one production process, not in a running factory.

## What is known

- Models with a reasoning mode answered 99% of the questions about a welding line correctly, and two older ones without it 53%. ([manufacturing decision support](../../sources/papers/2611.41691.md))
- All failures came from how the agent used its tools, such as leaving out some of the data. ([manufacturing decision support](../../sources/papers/2611.41691.md))
- At Amazon's warehouses, agents write fixed rules for network changes and people approve them. New rules per week more than tripled. Amazon measured this itself. ([Amazon network rules](../../sources/papers/2612.20439.md))

## Approaches compared

Nothing yet.

## Best choice for each type of job

The evidence is too thin to name a default.

## Practical examples

- The Amazon system above is in daily use for its warehouse network. ([Amazon network rules](../../sources/papers/2612.20439.md))

## Open questions

- Which factories use agents, and what changed in output, faults or downtime?
- Can agents write to machine controllers safely?

## Where to look next

- [Scoping review of 164 studies on agents in manufacturing](https://doi.org/10.3390/make8120414) is the widest map found, from December 2026. Abstract read only.
- [Defending LLM Agents That Write to Industrial Controllers](https://arxiv.org/abs/2612.33286) is about safety. Title read only.

## Sources

- [Orchestration reliability and failure modes of tool-using LLM agents for manufacturing decision support](../../sources/papers/2611.41691.md), grade B
- [Scaling Fleet-Wide Network Configuration Review with a Deployed Multi-Agent LLM Rule-Authoring System](../../sources/papers/2612.20439.md), grade C
