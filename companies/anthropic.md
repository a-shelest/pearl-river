---
status: Partial
confidence: low
applies_to: "What Anthropic offers and publishes about agents, at the end of 2026"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 9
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
- Its own agents outnumbered its people by about eight to one in October 2026, and three quarters worked in teams of ten or more. ([scaling agents at Anthropic](../sources/articles/anthropic.com-institute-scaling-agents-0b9581.md))
- It moved its main interface from Python to Rust with agents. Writing took a week, and proving it equal took months. ([moving an API to Rust](../sources/articles/anthropic.com-research-migrating-api-to-rust-9b4519.md))
- It studies how teams of agents go wrong, and publishes the tests. ([governing teams of agents](../sources/articles/anthropic.com-research-multi-agent-governance-158b1c.md))
- Its newest models at the end of 2026 are Claude Opus 5.6 and Sonnet 5.6. ([Claude release notes](../sources/articles/platform.claude.com-docs-en-release-notes-overview-38b691.md))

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
- [Evidence from scaling agents at Anthropic](../sources/articles/anthropic.com-institute-scaling-agents-0b9581.md), grade C
- [Migrating our Messages API to Rust](../sources/articles/anthropic.com-research-migrating-api-to-rust-9b4519.md), grade C
- [The political economy of multi-agent governance](../sources/articles/anthropic.com-research-multi-agent-governance-158b1c.md), grade C
- [Claude Platform release notes](../sources/articles/platform.claude.com-docs-en-release-notes-overview-38b691.md), grade C
