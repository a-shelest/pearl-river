---
status: Partial
confidence: low
applies_to: "What Microsoft and GitHub offer and publish about agents, at the end of 2026"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 9
disagreement: "GitHub reports a gain from using several models, while an independent test found none for the routers it studied. See What is known"
---
# Microsoft and GitHub

Microsoft Foundry on Azure, the Agent Framework, and GitHub Copilot.

## Short answer

For C# teams and for agents inside Microsoft 365 this is the natural choice. Microsoft Learn has a free course on building agents. GitHub gives the best public view of how agents work on code, because researchers can study its public projects.

## What is known

- Foundry runs agents made of instructions, voice agents and your own code in containers, with sign-in through Entra. ([Foundry agents](../sources/articles/learn.microsoft.com-en-us-azure-foundry-agents-overview-7eebf4.md))
- Agents made only of instructions have no fee beside the model and tools. ([Foundry prices](../sources/articles/azure.microsoft.com-en-us-pricing-details-foundry-agent-service-5628b0.md))
- Agent Framework supports C# and Python, with Go in preview. ([agent-framework](../sources/repos/microsoft--agent-framework.md))
- Its framework keeps a receipt for each finished request, so that a repeat after a crash does not run again. ([durable agents at Microsoft](../sources/articles/devblogs.microsoft.com-agent-framework-engineering-durable-ai-agents-for-product-52793d.md))
- Its researchers found that a very small harness beats larger ones with the strongest models. ([Freehand](../sources/papers/2612.02442.md))
- Of the pull requests from Copilot's cloud agent that were finished, 77% were merged. This is an outside study of 363,624 tasks. ([Copilot cost](../sources/papers/2612.28460.md))
- GitHub reports that several models together solved more tasks than the best single setup at under half the cost. An outside test of other routers found no such gain. ([Copilot Fusion](../sources/articles/github.blog-ai-and-ml-github-copilot-how-github-copilot-fusion-can-save-energy-o-df54dd.md), [routers](../sources/papers/2612.09311.md))
- Mixing two models as code reviewers found 66.2% of critical bugs, against 61.3% for one, in GitHub's own test. ([Copilot code review](../sources/articles/github.blog-ai-and-ml-github-copilot-more-agents-fewer-blind-spots-inside-github-a5443b.md))

## Approaches compared

The cloud platforms are compared on the page about [models and agent hosting](../practice/cloud/models-and-agent-hosting.md).

## Best choice for each type of job

No default is named on a company page. Microsoft Agent Framework is the choice for C# in [agent frameworks](../projects/agent-frameworks.md).

## Practical examples

- See [agentic software development](../topics/agentic-software-development/overview.md) for studies of agents on GitHub.

## Open questions

- Does the gain that GitHub reports from several models hold in an outside test?

## Where to look next

- [Develop AI agents on Azure](https://learn.microsoft.com/en-us/training/paths/develop-ai-agents-azure/) is a free course with ten parts.
- [GitHub blog on Copilot](https://github.blog/ai-and-ml/github-copilot/) explains new features, with measurements at times.
- [Foundry documentation](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) covers the platform.

## Sources

- [Agents in Microsoft Foundry](../sources/articles/learn.microsoft.com-en-us-azure-foundry-agents-overview-7eebf4.md), grade C
- [Foundry Agent Service pricing](../sources/articles/azure.microsoft.com-en-us-pricing-details-foundry-agent-service-5628b0.md), grade C
- [microsoft/agent-framework](../sources/repos/microsoft--agent-framework.md), grade C
- ["Fix This, Please": The Price of Delegating Tasks to the GitHub Copilot Cloud Agent](../sources/papers/2612.28460.md), grade B
- [How GitHub Copilot Fusion can save energy on coding agent tasks](../sources/articles/github.blog-ai-and-ml-github-copilot-how-github-copilot-fusion-can-save-energy-o-df54dd.md), grade C
- [RouteMatrix: Do Routers Adapt to Different Model Pools in Agentic Coding?](../sources/papers/2612.09311.md), grade B
- [More agents, fewer blind spots: Inside GitHub Copilot code review](../sources/articles/github.blog-ai-and-ml-github-copilot-more-agents-fewer-blind-spots-inside-github-a5443b.md), grade C
- [Engineering Durable AI Agents for Production](../sources/articles/devblogs.microsoft.com-agent-framework-engineering-durable-ai-agents-for-product-52793d.md), grade C
- [Freehand: The Bitter Lesson Comes to Agent Harnesses](../sources/papers/2612.02442.md), grade B
