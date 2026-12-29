---
status: Partial
confidence: low
applies_to: "Running your own agent on AWS, Azure, Google Cloud or Alibaba Cloud. Based on the suppliers' own pages"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 7
disagreement: "None found"
---
# AI models and agent hosting

Which cloud service to use to run an agent and reach models.

## Short answer

Use the platform of the cloud you already work in, because the three large ones now offer much the same parts. On AWS that is Bedrock AgentCore, on Azure the Foundry Agent Service, on Google Cloud the Gemini platform. Keep the agent itself in a container with an open library, so that you can move it. A simple agent with few users needs no such platform and can run like any other web service.

Close each session when the talk ends, because these platforms keep a machine reserved for it. Computing costs only a few per cent of what the model costs, so choose by isolation and not by price.

Confidence is low. Nearly everything here comes from the suppliers, with one independent measurement of AgentCore.

## What is known

- AgentCore runs any library and models from outside AWS. Each session has its own small virtual machine, and rules are checked before each tool call. ([AgentCore](../../sources/articles/docs.aws.amazon.com-bedrock-agentcore-latest-devguide-what-is-bedrock-agentcore-2fac5b.md))
- AgentCore is paid by the second in use, with no minimum. Waiting for a model costs no processor time. ([AgentCore prices](../../sources/articles/aws.amazon.com-bedrock-agentcore-pricing-e99b8d.md))
- Computing on AgentCore costs only a few per cent of what the model costs, worked out from list prices for support agents. Each talk keeps its own machine for 15 more minutes unless the program closes it, and counts against the limit on open sessions. ([cost of waiting on agent platforms](../../sources/papers/2611.26480.md))
- AgentCore and Azure's hosted agents give every session its own space, and Google's shares one by default when the code allows it. ([cost of waiting on agent platforms](../../sources/papers/2611.26480.md))
- Foundry runs agents made of instructions, voice agents and your own containers, with sign-in through Entra and sharing in Teams. ([Foundry agents](../../sources/articles/learn.microsoft.com-en-us-azure-foundry-agents-overview-7eebf4.md))
- In Foundry, agents made only of instructions have no fee beside the model and tools. Containers are charged for computing power. ([Foundry prices](../../sources/articles/azure.microsoft.com-en-us-pricing-details-foundry-agent-service-5628b0.md))
- The Gemini platform has a place to run agents, sessions, memory, an identity for each agent and a gateway for tool calls. ([Gemini platform](../../sources/articles/docs.cloud.google.com-gemini-enterprise-agent-platform-overview-759674.md))
- Alibaba's Model Studio has a builder for agents and workflows, but in Singapore it is closed to new users. ([Model Studio](../../sources/articles/alibabacloud.com-help-en-model-studio-application-introduction-36ad35.md))

## Approaches compared

| Option | Good for | Watch out for | How you pay |
|---|---|---|---|
| Bedrock AgentCore (AWS) | Your own code with any library and model | Many separate services to understand | By the second in use, each service apart |
| Foundry Agent Service (Azure) | Agents for people in Microsoft 365, and a quick start | Several parts are previews | Nothing extra for simple agents, computing power for containers |
| Gemini platform (Google Cloud) | Teams on Google's data services and ADK | Prices not checked yet | Not checked yet |
| Model Studio (Alibaba Cloud) | Reaching Qwen models | The builder is closed to new users in Singapore | Not checked yet |
| A normal container service | One simple agent with few users | You build isolation, memory and records yourself | See [containers](containers-and-kubernetes.md) |

The facts come from the notes linked above. The column on what to watch out for is partly our reading.

## Best choice for each type of job

Starting point: **your own container on the agent platform of the cloud you already use**. It is not in [best-fit.md](../../best-fit.md) yet, because only the suppliers support it.

| If this matters most | Change the starting point like this |
|---|---|
| Delivery speed | An agent made of instructions in Foundry |
| Correctness and security | AgentCore, for separate sessions and rules checked in code |
| Freedom to move | An open library in a container, with records in the OpenTelemetry format |
| Running cost | Save on the model first. Then close sessions early, or use a normal container service if the agent runs no code |

## Practical examples

Nothing yet.

## Open questions

- What does the same agent cost on each platform for a month?
- How hard is it to move an agent from one to another?
- Do the rule checks stop real attacks?

## Where to look next

- [AgentCore prices](https://aws.amazon.com/bedrock/agentcore/pricing/) includes worked examples.
- [Foundry prices](https://azure.microsoft.com/en-us/pricing/details/foundry-agent-service/) lists each kind of agent.
- [Google's agent platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/overview) links to each part.

## Sources

- [What is Amazon Bedrock AgentCore?](../../sources/articles/docs.aws.amazon.com-bedrock-agentcore-latest-devguide-what-is-bedrock-agentcore-2fac5b.md), grade C
- [Amazon Bedrock AgentCore pricing](../../sources/articles/aws.amazon.com-bedrock-agentcore-pricing-e99b8d.md), grade C
- [Agents in Microsoft Foundry](../../sources/articles/learn.microsoft.com-en-us-azure-foundry-agents-overview-7eebf4.md), grade C
- [Foundry Agent Service pricing](../../sources/articles/azure.microsoft.com-en-us-pricing-details-foundry-agent-service-5628b0.md), grade C
- [Gemini platform overview](../../sources/articles/docs.cloud.google.com-gemini-enterprise-agent-platform-overview-759674.md), grade C
- [Alibaba Cloud Model Studio: agent and workflow applications](../../sources/articles/alibabacloud.com-help-en-model-studio-application-introduction-36ad35.md), grade C
- [Held While Waiting: What LLM Agent Sessions Reserve on Serverless and Agent Runtimes](../../sources/papers/2611.26480.md), grade B
