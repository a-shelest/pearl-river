---
status: Partial
confidence: low
applies_to: "What OpenAI offers and publishes about agents, at the end of 2026"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 8
disagreement: "None found"
---
# OpenAI

The company behind the GPT models, ChatGPT and Codex.

## Short answer

Its main agent product is Codex, whose command-line part is open source. For your own agents it has a small Python library. Read its developer site for guides and its changelog for what is new.

## What is known

- Codex runs in the command line, editors, the desktop and the cloud. The command-line part is under Apache 2.0. ([codex](../sources/repos/openai--codex.md))
- The Agents SDK is small, records each run, and supports voice, MCP, A2A and isolated workspaces. ([OpenAI Agents SDK](../sources/articles/openai.github.io-openai-agents-python-ed2670.md))
- In an outside test on simple tasks, its library reached the same success as others on the same model. ([framework benchmark](../sources/papers/doi.org-10.5281-zenodo.21300359-23b27f.md))
- Turning on subagents in Codex tripled the cost of one test without better results. ([HarnessTax](../sources/papers/2612.05657.md))
- Since 2026-12-23 Codex lets a model review requests for approval by default when it may write in the project. ([Codex changelog](../sources/articles/learn.chatgpt.com-docs-changelog-701faa.md))
- Its own staff now mostly use Codex and not ChatGPT, also in legal and finance: more than 85% of the text that models write for the average worker comes from it. This shows use and not better results. Corrected on 2026-12-30: this line read as if it were 85% of the staff's own work. ([OpenAI on its own use of agents](../sources/articles/openai.com-index-how-agents-are-transforming-work-939f17.md))
- An agent there reads contracts overnight and marks unusual terms, and finance staff confirm them. ([contracts read overnight at OpenAI](../sources/articles/openai.com-index-openai-contract-data-agent-8b6346.md))
- Cisco reports repairs of defects 10 to 15 times faster in large old code, without saying how it was measured. ([Cisco with Codex](../sources/articles/openai.com-index-cisco-07542f.md))

## Approaches compared

Nothing yet.

## Best choice for each type of job

See [coding agents](../projects/coding-agents.md) and [frameworks](../topics/frameworks-and-platforms/overview.md). No default is named on a company page.

## Practical examples

- [Codex use cases](https://developers.openai.com/codex/use-cases) shows how teams use it, in the company's own words.

## Open questions

- What do its customers report when someone else measures the result?

## Where to look next

- [OpenAI for developers](https://developers.openai.com/) has documentation, guides and examples in one place.
- [OpenAI news](https://openai.com/news/) announces models and products.
- [Why OpenAI no longer uses SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/) is a useful warning about public tests.

## Sources

- [openai/codex](../sources/repos/openai--codex.md), grade C
- [OpenAI Agents SDK](../sources/articles/openai.github.io-openai-agents-python-ed2670.md), grade C
- [An Empirical Comparison of Agentic AI Frameworks Across Six Language Models](../sources/papers/doi.org-10.5281-zenodo.21300359-23b27f.md), grade B
- [HarnessTax: How Much Does the Harness Matter for Coding Agents?](../sources/papers/2612.05657.md), grade B
- [ChatGPT and Codex changelog](../sources/articles/learn.chatgpt.com-docs-changelog-701faa.md), grade C
- [How agents are transforming work](../sources/articles/openai.com-index-how-agents-are-transforming-work-939f17.md), grade C
- [OpenAI contract data agent](../sources/articles/openai.com-index-openai-contract-data-agent-8b6346.md), grade C
- [Cisco and OpenAI redefine enterprise engineering with Codex](../sources/articles/openai.com-index-cisco-07542f.md), grade C
