---
status: Partial
confidence: low
applies_to: "What LangChain offers and publishes about agents, at the end of 2026"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 6
disagreement: "None found"
---
# LangChain

The company behind the open libraries LangChain and LangGraph, and the paid platform LangSmith.

## Short answer

LangGraph is our default library when plain code is not enough. The company's yearly survey is a good view of what builders worry about, as long as you remember that it asks its own audience.

## What is known

- LangGraph saves progress, waits for people and mixes fixed and free steps. ([LangGraph](../sources/articles/docs.langchain.com-oss-python-langgraph-overview-2c25b7.md))
- Its libraries are the most used in one outside survey, at 25%. ([agents in production](../sources/papers/2512.04123.md))
- LangGraph scored best of ten libraries on good practices in an outside study. ([framework practices](../sources/papers/2612.36371.md))
- In its survey of 1,106 people, security is now the first thing that stops agents from going live, named by 33%. ([LangChain survey](../sources/articles/langchain.com-state-of-agent-engineering-7c5d29.md))
- In the same survey 70% use a model as judge, and only 12% are very confident that they would notice quickly when an agent gets worse. ([LangChain survey](../sources/articles/langchain.com-state-of-agent-engineering-7c5d29.md))
- It tested 13 models for steps that nobody allowed, and published code and data. ([models that overstep](../sources/articles/langchain.com-blog-how-current-models-misbehave-b9d7d6.md))
- It rewrote its own agent in under a month with 61 tests from real use. ([rebuilding an agent safely](../sources/articles/langchain.com-blog-how-we-rebuilt-langsmith-chat-into-a-persistent-agent-079939.md))

## Approaches compared

See [agent frameworks](../projects/agent-frameworks.md).

## Best choice for each type of job

No default is named on a company page. See [frameworks](../topics/frameworks-and-platforms/overview.md).

## Practical examples

Nothing yet.

## Open questions

- How dependent does a team become on LangSmith when it uses LangGraph?

## Where to look next

- [State of Agent Engineering](https://www.langchain.com/state-of-agent-engineering) has the yearly survey.
- [LangGraph documentation](https://docs.langchain.com/oss/python/langgraph/overview) starts with the main ideas.
- [LangChain blog](https://blog.langchain.com/) explains designs of its own agents and of customers.

## Sources

- [LangGraph overview](../sources/articles/docs.langchain.com-oss-python-langgraph-overview-2c25b7.md), grade C
- [Measuring Agents in Production](../sources/papers/2512.04123.md), grade A
- [From Design Choices to Engineering Risks: A Large-Scale Empirical Study of Best Practices and Code Smells in Developer-Facing Open-Source Agent Frameworks](../sources/papers/2612.36371.md), grade B
- [2027 State of Agent Engineering](../sources/articles/langchain.com-state-of-agent-engineering-7c5d29.md), grade C
- [How current models misbehave](../sources/articles/langchain.com-blog-how-current-models-misbehave-b9d7d6.md), grade C
- [How we rebuilt LangSmith Chat into a persistent agent](../sources/articles/langchain.com-blog-how-we-rebuilt-langsmith-chat-into-a-persistent-agent-079939.md), grade C
