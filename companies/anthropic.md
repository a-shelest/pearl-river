---
status: Partial
confidence: low
applies_to: "What Anthropic offers and publishes about agents, at the end of 2026"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 5
disagreement: "None found"
---
# Anthropic

The company behind the Claude models, Claude Code and the first version of MCP.

## Short answer

Use its engineering blog for practical guides on tools, tests and safety. They are open about failures, but they are a supplier's own reports. Its main agent product is Claude Code, and its model platform lets you build your own.

## What is known

- Advises the simplest design that works, with direct calls before frameworks. Independent studies of real use agree. ([Anthropic on agents](../sources/articles/anthropic.com-engineering-building-effective-agents-090bba.md), [agents in production](../sources/papers/2512.04123.md))
- Found that people approve 93% of requests, and built an automatic check that catches about 83% of actions that go too far. ([auto mode](../sources/articles/anthropic.com-engineering-claude-code-auto-mode-6cdaef.md))
- Puts isolation first and the model's own resistance second. Its report describes an attack that got through. ([containing Claude](../sources/articles/anthropic.com-engineering-how-we-contain-claude-65f1b7.md))
- In an outside test, Claude Code solved about as much as other harnesses with the same model and cost more. ([HarnessTax](../sources/papers/2612.05657.md))

## Approaches compared

Nothing yet.

## Best choice for each type of job

See [coding agents](../projects/coding-agents.md) and [frameworks](../topics/frameworks-and-platforms/overview.md). No default is named on a company page.

## Practical examples

- Its guide to [writing tools](https://www.anthropic.com/engineering/writing-tools-for-agents) shows how to improve a tool with tests.

## Open questions

- Which of its published results were repeated by others?

## Where to look next

- [Engineering blog](https://www.anthropic.com/engineering) has the practical guides, about one or two a month.
- [Claude Academy](https://academy.claude.com/) has free courses on Claude Code, the platform and working with agents.
- [Claude documentation](https://platform.claude.com/docs) covers models, prices and the agent library.

## Sources

- [Building effective agents](../sources/articles/anthropic.com-engineering-building-effective-agents-090bba.md), grade C
- [Measuring Agents in Production](../sources/papers/2512.04123.md), grade A
- [How we built Claude Code auto mode](../sources/articles/anthropic.com-engineering-claude-code-auto-mode-6cdaef.md), grade C
- [How we contain Claude across products](../sources/articles/anthropic.com-engineering-how-we-contain-claude-65f1b7.md), grade C
- [HarnessTax: How Much Does the Harness Matter for Coding Agents?](../sources/papers/2612.05657.md), grade B
