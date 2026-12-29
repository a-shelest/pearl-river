---
status: Partial
confidence: medium
applies_to: "Choosing a library in code for building an agent, at the end of 2026"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 17
disagreement: "None found"
---
# Agent frameworks compared

Eleven projects for building agents in code.

## Short answer

Try plain code first. If you need a library, take LangGraph for Python or TypeScript, Microsoft Agent Framework for C#, and Google ADK for Java or Go. Leave MetaGPT and Eliza alone for now, and measure tokens before you choose CrewAI. The reasons for starting without a library are on the page about [frameworks](../topics/frameworks-and-platforms/overview.md).

## What is known

- On the same model, four libraries nearly always solved the same three tiny tasks. CrewAI used 11 to 18 times the tokens of AutoGen. ([framework test](../sources/papers/doi.org-10.5281-zenodo.21300359-23b27f.md))
- LangGraph scored best of ten on six good practices, one point of 18 ahead of LangChain and CrewAI. Projects built on LangGraph were most often kept up to date. Nobody measured whether such points make better agents. ([framework practices](../sources/papers/2612.36371.md))
- The bugs of five libraries look alike. A quarter are in the part that connects to models, the largest share, and a fifth in the coordination of steps. Corrected on 2026-12-30: this line said that most are in the first part. ([framework bugs](../sources/papers/doi.org-10.1145-3832783.3834378-d9beca.md))
- For answers in a fixed form PydanticAI, LangGraph and DSPy did best in 5,400 runs. CrewAI, Agno and the plain library of the model's maker did much worse in the versions used. This was one small model, and the connecting code may explain part of it. ([six ways to get structured answers](../sources/papers/2611.27106.md))
- LangGraph's simple store loses everything at a restart. Use the PostgreSQL store in real use, and delete old states. ([saving progress in LangGraph](../sources/articles/docs.langchain.com-oss-python-langgraph-durable-execution-841fce.md))
- The leading libraries are growing alike. LangGraph, Google ADK, Microsoft Agent Framework and CrewAI all offer fixed workflows, waiting for people and records of runs. ([langgraph](../sources/repos/langchain-ai--langgraph.md), [adk-python](../sources/repos/google--adk-python.md), [agent-framework](../sources/repos/microsoft--agent-framework.md), [crewAI](../sources/repos/crewaiinc--crewai.md))
- MetaGPT has been quiet since January 2026. ([MetaGPT](../sources/repos/foundationagents--metagpt.md))
- DeerFlow was rewritten completely, and Eliza is being rebuilt. ([deer-flow](../sources/repos/bytedance--deer-flow.md), [eliza](../sources/repos/elizaos--eliza.md))
- AutoGPT began as a free-running agent and is now a platform of narrow roles. ([AutoGPT](../sources/repos/significant-gravitas--autogpt.md))

## Approaches compared

| Project | Best for | Languages | Watch out for |
|---|---|---|---|
| [langgraph](../sources/repos/langchain-ai--langgraph.md) | Work that must survive failures and wait for people | Python, TypeScript | More to learn |
| [langchain](../sources/repos/langchain-ai--langchain.md) | Ready connections to models and tools | Python, TypeScript | Hides detail |
| [agent-framework](../sources/repos/microsoft--agent-framework.md) | C# teams, Azure | C#, Python, Go in preview | No independent test |
| [adk-python](../sources/repos/google--adk-python.md) | Google Cloud, Java, Go or Kotlin | Five languages | Made for Gemini first |
| [agno](../sources/repos/agno-agi--agno.md) | Library and hosting in your own cloud from one maker | Python | No independent test |
| [crewAI](../sources/repos/crewaiinc--crewai.md) | A quick trial with roles | Python | High token use in one test |
| [deer-flow](../sources/repos/bytedance--deer-flow.md) | An example for long research tasks | Python | Rewritten once already |
| [camel](../sources/repos/camel-ai--camel.md) | Research on many agents | Python | Aimed at research first |
| [AutoGPT](../sources/repos/significant-gravitas--autogpt.md) | Ready roles for office work | Python | The platform's licence forbids a competing hosted service |
| [eliza](../sources/repos/elizaos--eliza.md) | Nothing new yet | TypeScript | Being rebuilt |
| [MetaGPT](../sources/repos/foundationagents--metagpt.md) | Reading | Python | Quiet since January 2026 |

## Best choice for each type of job

Default: **LangGraph**, once plain code is no longer enough.

Choose something else when:

- The team works in C#: Microsoft Agent Framework.
- The team works in Java, Go or Kotlin: Google ADK.
- You want the hosting solved too and stay in your own cloud: try Agno.

The evidence for LangGraph is one study of practices and one survey of use. The others are judged from what the projects say.

## Practical examples

- In a survey of agents in real use, LangChain and LangGraph were the most used library, at 25%. ([agents in production](../sources/papers/2512.04123.md))

## Open questions

- How do the libraries from OpenAI, Anthropic and AWS compare? They are not in the list of studied projects yet.
- What does it cost to move an agent from one library to another?

## Where to look next

- [Open Agent Specification](https://arxiv.org/abs/2510.04173) is Oracle's proposal to describe an agent once and run it in several libraries.
- [Nine frameworks with code](https://dev.to/aws/nine-agent-frameworks-compared-with-data-and-code-2imh) shows the same agent nine times, by an author at AWS.

## Sources

- [An Empirical Comparison of Agentic AI Frameworks Across Six Language Models](../sources/papers/doi.org-10.5281-zenodo.21300359-23b27f.md), grade B
- [From Design Choices to Engineering Risks: A Large-Scale Empirical Study of Best Practices and Code Smells in Developer-Facing Open-Source Agent Frameworks](../sources/papers/2612.36371.md), grade B
- [Understanding Bugs in Modern Agentic Frameworks](../sources/papers/doi.org-10.1145-3832783.3834378-d9beca.md), grade A
- [langchain-ai/langgraph](../sources/repos/langchain-ai--langgraph.md), grade C
- [google/adk-python](../sources/repos/google--adk-python.md), grade C
- [microsoft/agent-framework](../sources/repos/microsoft--agent-framework.md), grade C
- [crewAIInc/crewAI](../sources/repos/crewaiinc--crewai.md), grade C
- [FoundationAgents/MetaGPT](../sources/repos/foundationagents--metagpt.md), grade C
- [bytedance/deer-flow](../sources/repos/bytedance--deer-flow.md), grade C
- [elizaOS/eliza](../sources/repos/elizaos--eliza.md), grade C
- [Significant-Gravitas/AutoGPT](../sources/repos/significant-gravitas--autogpt.md), grade C
- [langchain-ai/langchain](../sources/repos/langchain-ai--langchain.md), grade C
- [agno-agi/agno](../sources/repos/agno-agi--agno.md), grade C
- [camel-ai/camel](../sources/repos/camel-ai--camel.md), grade C
- [Measuring Agents in Production](../sources/papers/2512.04123.md), grade A
- [Schema-Validated LLM Workflows: A Benchmark Protocol and Comparative Evaluation Across Six Python Implementations](../sources/papers/2611.27106.md), grade B
- [LangGraph: Persistence](../sources/articles/docs.langchain.com-oss-python-langgraph-durable-execution-841fce.md), grade C
