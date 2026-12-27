---
status: Partial
confidence: low
applies_to: "What Google offers and publishes about agents, at the end of 2026"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 8
disagreement: "None found"
---
# Google

The company behind the Gemini models, Google Cloud and the Agent Development Kit.

## Short answer

Its strongest offers for builders are an open library in five languages and a cloud platform that runs and controls agents. Its research on agents for science is worth following too.

## What is known

- The Agent Development Kit exists for Python, Java, Kotlin, Go and TypeScript. Version 2 adds fixed workflows and a step that asks before a tool runs. ([adk-python](../sources/repos/google--adk-python.md))
- The Gemini platform runs agents, keeps sessions and memory, and checks tool calls through a gateway. ([Gemini platform](../sources/articles/docs.cloud.google.com-gemini-enterprise-agent-platform-overview-759674.md))
- Researchers there built a group of agents that proposes scientific ideas, some of which were tested in the laboratory. See [scientific research](../industries/scientific-research/overview.md). ([AI co-scientist](../sources/papers/2502.18864.md))
- Its agent for failed tests offered repairs on 295,508 changes, and developers used 28,554. ([Google repairs failed tests](../sources/papers/2610.07289.md))
- It runs agent tests in the open Harbor format as a service, in public preview. ([testing agents with Harbor](../sources/articles/developers.googleblog.com-evaluating-sandbox-agents-with-harbor-on-gemini-platfo-50611e.md))
- Agents that first write down what code must keep found 9.8 points more bugs in Google's own code. ([contracts before tests](../sources/papers/2608.17177.md))
- Its researchers found that teams of agents rarely beat one well-tuned agent with the newest models. ([tuned single agent](../sources/papers/2612.28759.md))
- Customers report less time for reading documents, disputes, complaints and network faults. Each figure is one line chosen by Google. ([Google's customers in 2026](../sources/articles/cloud.google.com-blog-products-ai-machine-learning-welcome-to-gemini-at-work-202-f695b4.md))

## Approaches compared

The cloud platforms are compared on the page about [models and agent hosting](../practice/cloud/models-and-agent-hosting.md).

## Best choice for each type of job

No default is named on a company page. Google ADK is the choice for teams on Java, Go or Kotlin in [agent frameworks](../projects/agent-frameworks.md).

## Practical examples

- See [scientific research](../industries/scientific-research/overview.md).

## Open questions

- How does its platform compare with others in cost and quality when someone else measures it?

## Where to look next

- [Google Cloud blog on AI](https://cloud.google.com/blog/products/ai-machine-learning) has news and a monthly summary.
- [ADK documentation](https://adk.dev/) covers building, running and testing agents.
- [Gemini API documentation](https://ai.google.dev/) covers models and prices.

## Sources

- [google/adk-python](../sources/repos/google--adk-python.md), grade C
- [Gemini platform overview](../sources/articles/docs.cloud.google.com-gemini-enterprise-agent-platform-overview-759674.md), grade C
- [Towards an AI co-scientist](../sources/papers/2502.18864.md), grade A
- [Catching Developers in the Flow: Low-Latency Agentic Program Repair at Google Scale](../sources/papers/2610.07289.md), grade C
- [Grounding AI Agents in Contracts: An Empirical Evaluation of Spec-Driven Test Generation](../sources/papers/2608.17177.md), grade C
- [What Do Additional Agents Buy? A Controlled Comparison of Single- & Multi-Agent Systems](../sources/papers/2612.28759.md), grade B
- [Evaluating sandbox agents with Harbor on Gemini platform](../sources/articles/developers.googleblog.com-evaluating-sandbox-agents-with-harbor-on-gemini-platfo-50611e.md), grade C
- [Gemini at Work 2026: Introducing Gemini agent](../sources/articles/cloud.google.com-blog-products-ai-machine-learning-welcome-to-gemini-at-work-202-f695b4.md), grade C
