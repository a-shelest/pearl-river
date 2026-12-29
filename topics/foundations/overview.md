---
status: Answered
confidence: medium
applies_to: "Anyone deciding whether to build an agent and how much freedom to give it. How language models work inside is not covered"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 25
disagreement: "Sources define an agent differently. See What is known"
---
# Foundations

What an agent is, how agents differ from other software, and the ideas everything else builds on.

## Short answer

There is no agreed definition of an [agent](../../glossary.md#agent). A useful working meaning is a program in which a model chooses its own next steps and tools to reach a goal, while ordinary software follows steps that a developer fixed in advance. So skip the debate about the word. Write down what the system may do, which steps it chooses itself, and when a person must approve.

Then start with the simplest design that could work, and add freedom only where a test shows that it helps.

## What is known

### What the words mean

- The word covers very different systems: one that calls a tool, one that follows a goal over many steps, and one that changes with experience. Ask which one a source means before you compare results. ([defining agents](../../sources/papers/2609.11018.md))
- OpenAI stresses that an agent does a task for you on its own. Anthropic stresses that the model decides its own steps and tool use. ([defining agents](../../sources/papers/2609.11018.md))
- A [workflow](../../glossary.md#workflow) has its steps fixed in code. In an agent the model chooses them. ([Anthropic on agents](../../sources/articles/anthropic.com-engineering-building-effective-agents-090bba.md))
- [Autonomy](../../glossary.md#autonomy) is a design choice and separate from ability. A strong model can still be made to ask first. ([defining agents](../../sources/papers/2609.11018.md))
- One scale names five levels after the person's role: operator, collaborator, consultant, approver and observer. ([defining agents](../../sources/papers/2609.11018.md))

### The parts of an agent

- The core is a short loop: call the model, run the tools it asks for, add the results, repeat. In a finished product most of the code is around the loop: permissions, context, extensions and saved sessions. ([inside Claude Code](../../sources/papers/2604.14228.md))
- The model decides most of the success, and the program around it decides much of the cost. ([HarnessTax](../../sources/papers/2612.05657.md))
- Models make things up partly because training and tests reward a guess more than "I don't know". ([why models guess](../../sources/papers/doi.org-10.1038-s41586-026-10549-w-7a6950.md))
- To notice this without a source, ask several times. If the meaning of the answers differs, the model is guessing. This misses mistakes that it repeats every time. ([finding made-up answers by asking again](../../sources/papers/doi.org-10.1038-s41586-024-07421-0-a8291b.md), [SelfCheckGPT](../../sources/papers/2303.08896.md))
- Research on agents falls in three parts: reasoning, acting and working together. ([agent survey](../../sources/papers/2503.23037.md))

### How agents are used

- Agents in real use are kept short and controlled. 68% take at most ten steps before a person steps in. ([agents in production](../../sources/papers/2512.04123.md))
- Most makers of agent products publish little about safety and testing. Only 4 of 30 had tested the safety of the agent itself in public. ([agent index](../../sources/papers/doi.org-10.1145-3805689.3806728-30a4d2.md))

### The ideas that agents grew from

- 2020: look up passages before answering. This is the first use of the name RAG. ([the first RAG paper](../../sources/papers/2005.11401.md))
- 2022: write out the steps of reasoning. Large models then became much better at mathematics and logic, and small ones did not. ([chain of thought](../../sources/papers/2201.11903.md))
- 2022: think, act, look at the result, repeat. This loop beat acting without thoughts in all four tests. Against thinking alone it was better at checking claims and slightly worse at answering questions. It is inside nearly every agent. ([ReAct](../../sources/papers/2210.03629.md))
- 2023: a model can learn when to call a tool. ([Toolformer](../../sources/papers/2302.04761.md))
- 2023: write down why an attempt failed and read it before the next one. ([Reflexion](../../sources/papers/2303.11366.md))
- 2023: keep a full diary, draw conclusions from it, and look up what matters. This is the common design for memory. ([Generative Agents](../../sources/papers/2304.03442.md))
- 2023: save working code as a skill and use it again. ([Voyager](../../sources/papers/2305.16291.md))
- 2023: give agents the roles of a company and let them hand work over. ([MetaGPT](../../sources/papers/2308.00352.md), [ChatDev](../../sources/papers/2307.07924.md), [AutoGen](../../sources/papers/2308.08155.md), [CAMEL](../../sources/papers/2303.17760.md))
- 2023: hidden text in a web page can take over an assistant that reads it. ([the first indirect injection](../../sources/papers/2302.12173.md))
- 2024: write a small program as the action, and design the tools for the agent. ([acting through code](../../sources/papers/2402.01030.md), [SWE-agent](../../sources/papers/2405.15793.md))
- An early survey puts this work in one scheme of building, use and testing. ([first large agent survey](../../sources/papers/2308.11432.md))

## Approaches compared

From least to most freedom. Move down only when the line above fails your test.

| Approach | Use it when | Read more |
|---|---|---|
| One call to a model | The answer needs no actions | [Anthropic on agents](../../sources/articles/anthropic.com-engineering-building-effective-agents-090bba.md) |
| Fixed workflow with model steps | You can list the steps | [workflows](../workflows-and-orchestration/overview.md) |
| One agent with tools | The steps differ from case to case | [tools](../tools-and-protocols/overview.md), [oversight](../human-oversight/overview.md) |
| Several agents | The work splits into independent parts, and waiting time comes first or one tuned agent falls short | [multi-agent systems](../multi-agent-systems/overview.md) |

## Best choice for each type of job

Default for a new idea: **the simplest line in the table above that passes your own test**. The reasons and the evidence are on the pages it links to.

## Practical examples

- See the pages by [industry](../../industries/index.md).

## Open questions

- Which scale of autonomy do teams use in practice, and does it help them?
- How will the best design change as models get better at long tasks?

## Where to look next

- [Context](../context/overview.md) covers what an agent should get to read.
- [Levels of Autonomy for AI Agents](https://arxiv.org/abs/2506.12469) describes the five levels named after the person's role in full.
- [Generative to Agentic AI](https://arxiv.org/abs/2504.18875) surveys how the field grew out of generative AI.
- [AI Agents vs. Agentic AI](https://doi.org/10.1016/j.inffus.2025.103599) is a widely cited attempt to separate the two terms.

## Sources

- [Defining AI Agents: A Compendium of Criteria, Metrics, and Benchmarks](../../sources/papers/2609.11018.md), grade C
- [Building effective agents](../../sources/articles/anthropic.com-engineering-building-effective-agents-090bba.md), grade C
- [Dive into Claude Code: The Design Space of Today's and Future AI Agent Systems](../../sources/papers/2604.14228.md), grade B
- [HarnessTax: How Much Does the Harness Matter for Coding Agents?](../../sources/papers/2612.05657.md), grade B
- [Agentic Large Language Models, a survey](../../sources/papers/2503.23037.md), grade B
- [Measuring Agents in Production](../../sources/papers/2512.04123.md), grade A
- [The 2025 AI Agent Index: Documenting Technical and Safety Features of Deployed Agentic AI Systems](../../sources/papers/doi.org-10.1145-3805689.3806728-30a4d2.md), grade A
- [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](../../sources/papers/2005.11401.md), grade A
- [Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](../../sources/papers/2201.11903.md), grade A
- [ReAct: Synergizing Reasoning and Acting in Language Models](../../sources/papers/2210.03629.md), grade A
- [Toolformer: Language Models Can Teach Themselves to Use Tools](../../sources/papers/2302.04761.md), grade B
- [Reflexion: Language Agents with Verbal Reinforcement Learning](../../sources/papers/2303.11366.md), grade B
- [Generative Agents: Interactive Simulacra of Human Behavior](../../sources/papers/2304.03442.md), grade B
- [Voyager: An Open-Ended Embodied Agent with Large Language Models](../../sources/papers/2305.16291.md), grade B
- [MetaGPT: Meta Programming for A Multi-Agent Collaborative Framework](../../sources/papers/2308.00352.md), grade A
- [ChatDev: Communicative Agents for Software Development](../../sources/papers/2307.07924.md), grade A
- [AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation](../../sources/papers/2308.08155.md), grade C
- [CAMEL: Communicative Agents for "Mind" Exploration of Large Language Model Society](../../sources/papers/2303.17760.md), grade A
- [Not what you've signed up for: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection](../../sources/papers/2302.12173.md), grade B
- [Executable Code Actions Elicit Better LLM Agents](../../sources/papers/2402.01030.md), grade A
- [SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering](../../sources/papers/2405.15793.md), grade A
- [A Survey on Large Language Model based Autonomous Agents](../../sources/papers/2308.11432.md), grade B
- [Evaluating large language models for accuracy incentivizes hallucinations](../../sources/papers/doi.org-10.1038-s41586-026-10549-w-7a6950.md), grade A
- [Detecting hallucinations in large language models using semantic entropy](../../sources/papers/doi.org-10.1038-s41586-024-07421-0-a8291b.md), grade A
- [SelfCheckGPT: Zero-Resource Black-Box Hallucination Detection for Generative Large Language Models](../../sources/papers/2303.08896.md), grade A
