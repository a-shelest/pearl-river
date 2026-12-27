---
status: Partial
confidence: low
applies_to: "What Amazon Web Services offers and publishes about agents, at the end of 2026"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 3
disagreement: "None found"
---
# AWS

Amazon's cloud, with Bedrock AgentCore for running agents and the open Strands library.

## Short answer

AgentCore is the most open of the large platforms: bring any library and any model, and use only the parts you need. Its rule check before each tool call fits what security research advises. All of this comes from AWS itself. No outside measurement was found.

## What is known

- AgentCore sells separate services for running agents, memory, tools, identity, browser, records, tests and rules. ([AgentCore](../sources/articles/docs.aws.amazon.com-bedrock-agentcore-latest-devguide-what-is-bedrock-agentcore-2fac5b.md))
- Each session has its own small virtual machine, and rules are checked in code before every tool call. ([AgentCore](../sources/articles/docs.aws.amazon.com-bedrock-agentcore-latest-devguide-what-is-bedrock-agentcore-2fac5b.md))
- You pay by the second for processor and memory in use, with no minimum. Waiting for a model costs no processor time. ([AgentCore prices](../sources/articles/aws.amazon.com-bedrock-agentcore-pricing-e99b8d.md))
- Strands is an open library for Python, TypeScript and Rust. ([Strands](../sources/articles/strandsagents.com-457960.md))

## Approaches compared

The cloud platforms are compared on the page about [models and agent hosting](../practice/cloud/models-and-agent-hosting.md).

## Best choice for each type of job

No default is named on a company page. See [models and agent hosting](../practice/cloud/models-and-agent-hosting.md).

## Practical examples

Nothing yet.

## Open questions

- What does a real agent cost to run on AgentCore each month?

## Where to look next

- [AgentCore documentation](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html) covers each service.
- [Customer stories](https://aws.amazon.com/solutions/case-studies/) are the company's own, so look for who measured the result.
- [AWS Prescriptive Guidance](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-patterns/introduction.html) describes patterns for agents.

## Sources

- [What is Amazon Bedrock AgentCore?](../sources/articles/docs.aws.amazon.com-bedrock-agentcore-latest-devguide-what-is-bedrock-agentcore-2fac5b.md), grade C
- [Amazon Bedrock AgentCore pricing](../sources/articles/aws.amazon.com-bedrock-agentcore-pricing-e99b8d.md), grade C
- [Strands Agents](../sources/articles/strandsagents.com-457960.md), grade C
