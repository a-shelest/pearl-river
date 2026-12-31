---
status: Answered
confidence: medium
applies_to: "Code libraries for building your own agent, in 2026. Visual builders and cloud platforms are not compared yet"
tested: no
reviewed: "2026-12-31"
next_review: "2027-03-31"
independent_sources: 18
disagreement: "Sources differ on whether to use a framework at all. See What is known"
---
# Frameworks and platforms

What to build an agent with: plain code, a library, or a ready-made [harness](../../glossary.md#harness).

## Short answer

Write the first version as plain code that calls the model directly. The core is a short loop, and 17 of 20 interviewed teams with agents in real use work this way. In a wider survey 61% do use a framework. Take a framework when you need what is hard to build: progress that survives failures, waiting for people, or a record of each run. Among open ones LangGraph has the best evidence so far, and Microsoft Agent Framework fits teams that use C#. In a test with simple tasks no framework gave better answers than another.

## What is known

- In 450 runs on three tiny tasks, four frameworks nearly always solved the same ones. Harder tasks were not tried. Corrected on 2026-12-30: this line said that success depends on the model and not the framework, but most models scored the same too. ([framework benchmark](../../sources/papers/doi.org-10.5281-zenodo.21300359-23b27f.md))
- Cost differs a lot: CrewAI used 11 to 18 times the tokens of AutoGen for the same tasks. ([framework benchmark](../../sources/papers/doi.org-10.5281-zenodo.21300359-23b27f.md))
- 17 of 20 interviewed teams with agents in real use built their own code, and two had moved away from a framework. In the wider survey 61% use one, most often LangChain or LangGraph. ([agents in production](../../sources/papers/2512.04123.md))
- Suppliers give the same advice: begin with direct calls, because a framework can hide what the model receives. ([Anthropic on agents](../../sources/articles/anthropic.com-engineering-building-effective-agents-090bba.md))
- LangGraph scored best of ten frameworks on six good practices, but only one point of 18 ahead of LangChain and CrewAI. 33% of the projects built on it were updated within six months, the highest share. ([framework practices](../../sources/papers/2612.36371.md))
- 97% of projects built on frameworks still show at least one weak practice, most often no records of runs. Whether they work worse was not measured. ([framework practices](../../sources/papers/2612.36371.md))
- Two studies disagree on how bugs show. Of 5,669 reports 76% were sorted as a wrong result, not a crash. Of 409 fixed bugs 54% were a crash or an error message, and silent ones are missing there. Check results as well as crashes. ([bug reports](../../sources/papers/2602.21806.md), [framework bugs](../../sources/papers/doi.org-10.1145-3832783.3834378-d9beca.md))
- An answer in the right form can still be wrong. With one model three frameworks did better than the plain library at fixed forms, so test this part. ([six ways to get structured answers](../../sources/papers/2611.27106.md))
- The part that connects to models has the most bugs, 25% of 409, closely followed by the coordination of steps with 20%. Signs and causes are alike in all five frameworks studied, but the weakest part differs. ([framework bugs](../../sources/papers/doi.org-10.1145-3832783.3834378-d9beca.md))
- None of six widely used frameworks fully stops when it says so. While one step waits for approval, another can act. ([stop does not always stop](../../sources/papers/doi.org-10.1109-access.2026.3740448-6d3279.md))
- LangGraph's development server, as delivered, started an action that nobody had approved when an earlier approval arrived twice. So did CrewAI and LlamaIndex. Microsoft Agent Framework, Mastra and OpenAI's example did not, and the six others repeated the approved action. ([approvals sent twice](../../sources/papers/2612.44732.md))
- After an interruption, coding harnesses often tell the model that a command failed while it is still running. Agents then repeated it in 203 of 315 test runs, and in 11 of 314 when the harness said that the outcome was unknown. ([interrupted commands](../../sources/papers/2612.46686.md))
- In a finished product such as Claude Code the loop is simple. Most of the code handles permissions, context and recovery. Nobody measured how much these parts improve the results. ([inside Claude Code](../../sources/papers/2604.14228.md))
- A general coding agent did as well as or better than agents built for one purpose on 17 of 20 tests outside coding, with the same model, and mostly at a lower cost. ([coding agent for other work](../../sources/papers/2612.33016.md))
- For the strongest models a very small harness is enough: one shell, a history that the model may edit, and a meter for cost. It beat three makers' harnesses, but lost with cheaper models. ([Freehand](../../sources/papers/2612.02442.md))
- Harnesses written by models scored clearly lower than those by people for code and research. The figures for people come mostly from public rankings, so the gap is rough. ([agents that build harnesses](../../sources/papers/2609.01437.md))
- Restructuring a working agent system for speed cut waiting time by 44% at the median, and restructuring to save money cut cost by 60%. ([cleaning up agent systems](../../sources/papers/2612.08565.md))

## Approaches compared

| Approach | Good for | Weak point | Evidence |
|---|---|---|---|
| Plain code with direct calls | Most first versions, full control | You build saving, waiting and records yourself | [agents in production](../../sources/papers/2512.04123.md) |
| LangGraph (Python, TypeScript) | Long work with saved state, mixed fixed and free steps | More to learn than a simple agent needs | [LangGraph](../../sources/articles/docs.langchain.com-oss-python-langgraph-overview-2c25b7.md), [framework practices](../../sources/papers/2612.36371.md) |
| Microsoft Agent Framework (.NET, Python) | Teams on C# or Azure | No independent test found | [Microsoft Agent Framework](../../sources/articles/learn.microsoft.com-en-us-agent-framework-overview-agent-framework-overview-f81a10.md) |
| CrewAI | A quick trial with several roles | High token use in one test | [framework benchmark](../../sources/papers/doi.org-10.5281-zenodo.21300359-23b27f.md) |
| A ready-made harness, such as Claude Code or Codex | Work with files and a command line | Costs differ, tied to a product | [inside Claude Code](../../sources/papers/2604.14228.md), [HarnessTax](../../sources/papers/2612.05657.md) |

## Best choice for each type of job

Default for a new agent: **plain code with direct calls to the model**, in the language the team knows.

Choose something else when:

- Work runs for hours, must survive failures or waits for people: LangGraph, or Microsoft Agent Framework for C#. In LangGraph, turn on the mode in which each call has its own question (`per_call`), and record approved calls so that each starts only once. Added on 2026-12-31. ([approvals sent twice](../../sources/papers/2612.44732.md))
- The agent mainly edits files and runs commands: build on an existing harness.
- You must be free to change model supplier: avoid a supplier's own library, or hide it behind a small interface of your own.

Whatever you choose, send one approval twice as a test, fix its version, set your own limit on steps and cost, and log tool calls yourself.

## Practical examples

Nothing yet. Notes on single projects will be linked from [projects](../../projects/index.md).

## Open questions

- How do visual builders such as Dify, n8n and Langflow compare?
- What do the cloud platforms for agents from AWS, Microsoft, Google and Alibaba add, and what do they cost?
- How do the libraries from OpenAI, Google, AWS and Anthropic compare in an independent test?

## Where to look next

- [Nine agent frameworks compared](https://dev.to/aws/nine-agent-frameworks-compared-with-data-and-code-2imh) shows the same small agent in nine libraries. The author works for AWS, which makes one of them, and used AI for the research. It is from March 2026.
- [Agent developer practices](https://arxiv.org/abs/2512.01939) compares ten frameworks from what developers write about them.
- [The 2025 AI Agent Index](https://aiagentindex.mit.edu) documents 30 finished products, with what is known about their safety.

## Sources

- [An Empirical Comparison of Agentic AI Frameworks Across Six Language Models](../../sources/papers/doi.org-10.5281-zenodo.21300359-23b27f.md), grade B
- [Measuring Agents in Production](../../sources/papers/2512.04123.md), grade A
- [Building effective agents](../../sources/articles/anthropic.com-engineering-building-effective-agents-090bba.md), grade C
- [From Design Choices to Engineering Risks: A Large-Scale Empirical Study of Best Practices and Code Smells in Developer-Facing Open-Source Agent Frameworks](../../sources/papers/2612.36371.md), grade B
- [Where Agent Frameworks Fall Short](../../sources/papers/2602.21806.md), grade B
- [Understanding Bugs in Modern Agentic Frameworks](../../sources/papers/doi.org-10.1145-3832783.3834378-d9beca.md), grade A
- [Dive into Claude Code: The Design Space of Today's and Future AI Agent Systems](../../sources/papers/2604.14228.md), grade B
- [LangGraph overview](../../sources/articles/docs.langchain.com-oss-python-langgraph-overview-2c25b7.md), grade C
- [Microsoft Agent Framework overview](../../sources/articles/learn.microsoft.com-en-us-agent-framework-overview-agent-framework-overview-f81a10.md), grade C
- [HarnessTax: How Much Does the Harness Matter for Coding Agents?](../../sources/papers/2612.05657.md), grade B
- [Generalization Beyond Coding: An Empirical Comparison of Coding Agents and Purpose-Built Agents](../../sources/papers/2612.33016.md), grade B
- [How Do Developers Refactor Agents? Types, Technical Debt, and Effects in LangGraph Systems](../../sources/papers/2612.08565.md), grade B
- [Schema-Validated LLM Workflows: A Benchmark Protocol and Comparative Evaluation Across Six Python Implementations](../../sources/papers/2611.27106.md), grade B
- [Freehand: The Bitter Lesson Comes to Agent Harnesses](../../sources/papers/2612.02442.md), grade B
- [HarnessDev: Can LLMs Create and Evolve Their Own Agent Harness?](../../sources/papers/2609.01437.md), grade B
- [Stop Means Stop: Measuring and Repairing the Enforcement Gap in Agent-Framework Control Primitives](../../sources/papers/doi.org-10.1109-access.2026.3740448-6d3279.md), grade A
- [Repeated and Misapplied Human Approvals of Tool Calls: A Study of Twelve LLM Agent Frameworks](../../sources/papers/2612.44732.md), grade B
- [Tell Only What You Know: An Empirical Study of How Coding-Agent Harnesses Report Interrupted Tool Calls](../../sources/papers/2612.46686.md), grade B
