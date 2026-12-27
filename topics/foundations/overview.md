---
status: Partial
confidence: medium
applies_to: "Anyone deciding whether to build an agent and how much freedom to give it. How language models work inside is not covered"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 7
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
- Research on agents falls in three parts: reasoning, acting and working together. ([agent survey](../../sources/papers/2503.23037.md))

### How agents are used

- Agents in real use are kept short and controlled. 68% take at most ten steps before a person steps in. ([agents in production](../../sources/papers/2512.04123.md))
- Most makers of agent products publish little about safety and testing. ([agent index](../../sources/papers/doi.org-10.1145-3805689.3806728-30a4d2.md))

## Approaches compared

From least to most freedom. Move down only when the line above fails your test.

| Approach | Use it when | Read more |
|---|---|---|
| One call to a model | The answer needs no actions | [Anthropic on agents](../../sources/articles/anthropic.com-engineering-building-effective-agents-090bba.md) |
| Fixed workflow with model steps | You can list the steps | [workflows](../workflows-and-orchestration/overview.md) |
| One agent with tools | The steps differ from case to case | [tools](../tools-and-protocols/overview.md), [oversight](../human-oversight/overview.md) |
| Several agents | The work splits into independent parts | [multi-agent systems](../multi-agent-systems/overview.md) |

## Best choice for each type of job

Default for a new idea: **the simplest line in the table above that passes your own test**. The reasons and the evidence are on the pages it links to.

## Practical examples

- See the pages by [industry](../../industries/index.md).

## Open questions

- Which scale of autonomy do teams use in practice, and does it help them?
- How will the best design change as models get better at long tasks?

## Where to look next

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
