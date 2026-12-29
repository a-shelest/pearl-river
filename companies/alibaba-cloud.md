---
status: Partial
confidence: low
applies_to: "What Alibaba Cloud offers for agents outside China, at the end of 2026"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 6
disagreement: "None found"
---
# Alibaba Cloud

The Qwen models, Model Studio, and lessons from Alibaba's own shops.

## Short answer

Outside China, use it for its models, not for its agent builder, which is closed to new users in Singapore. Its interface copies those of OpenAI and Anthropic, so existing code can call the models with small changes. For running agents it has a newer service called AgentCore, which this page has not compared with others yet.

## What is known

- Model Studio offers agents set up by instructions and workflows drawn on a screen. In Singapore only people who used it before 21 April 2025 can open the builder. ([Model Studio](../sources/articles/alibabacloud.com-help-en-model-studio-application-introduction-36ad35.md))
- The features of that builder are previews, and the company advises caution in real use. ([Model Studio](../sources/articles/alibabacloud.com-help-en-model-studio-application-introduction-36ad35.md))
- A separate service for customers around the world, Qwen Cloud, opened in May 2026. Ready skills let an agent operate more than 60 of the company's cloud products. ([Qwen Cloud and skills](../sources/articles/alibabacloud.com-blog-603186-3f597c.md))
- Its service for running agents is called AgentCore, the same name as a service of AWS. The company advises two identities: one that may create agents and one that the new agent uses. ([Alibaba's AgentCore](../sources/articles/alibabacloud.com-blog-603932-a9f6cd.md))
- AgentScope Durable, an open tool, saves the steps of long work so that it can go on after a failure. ([agents that outlive their process](../sources/articles/alibabacloud.com-blog-603928-1131e2.md))
- At Alibaba's shop Taobao, chats that suited an agent were 16.8% shorter with it, and their ratings fell. ([Alibaba experiment](../sources/papers/2605.14830.md))
- An assistant that suggests answers made Alibaba's support staff faster and better rated, most of all the weakest. ([assistant for support staff](../sources/papers/2603.29888.md))

## Approaches compared

The cloud platforms are compared on the page about [models and agent hosting](../practice/cloud/models-and-agent-hosting.md).

## Best choice for each type of job

No default is named on a company page.

## Practical examples

- Support chats at Taobao, described on the page about [customer service](../industries/customer-service/overview.md).

## Open questions

- What does the platform offer inside China?
- How do the newest Qwen models do in outside tests of agents?

## Where to look next

- [Model Studio documentation](https://www.alibabacloud.com/help/en/model-studio/what-is-model-studio) covers models, regions and code examples.
- [Coze Studio](../projects/visual-workflow-builders.md) is another Chinese platform, from ByteDance, that you can host yourself.

## Sources

- [Alibaba Cloud Model Studio: agent and workflow applications](../sources/articles/alibabacloud.com-help-en-model-studio-application-introduction-36ad35.md), grade C
- [Agentic AI and Human-in-the-Loop Interventions: Field Experimental Evidence from Alibaba's Customer Service Operations](../sources/papers/2605.14830.md), grade B
- [Generative AI in Action: Field Experimental Evidence from Alibaba's Customer Service Operations](../sources/papers/2603.29888.md), grade B
- [Alibaba Cloud Brings Full-Stack AI Ecosystem to Global Customers for the Agentic Era](../sources/articles/alibabacloud.com-blog-603186-3f597c.md), grade C
- [Let an Agent Build Your Agent: It's That Simple with AgentCore](../sources/articles/alibabacloud.com-blog-603932-a9f6cd.md), grade C
- [How Does the Recently Open-Sourced Durable Harness Help with Always-On Agents?](../sources/articles/alibabacloud.com-blog-603928-1131e2.md), grade C
