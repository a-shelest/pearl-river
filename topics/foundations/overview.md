---
status: Pointers only
confidence: low
applies_to: Anyone deciding whether to build an agent and how much freedom to give it. How agents work inside is not covered yet
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 1
disagreement: Sources define an agent differently. See What is known
---
# Foundations

What an agent is, how agents differ from other software, and the ideas everything else builds on.

## Short answer

There is no agreed definition of an [agent](../../glossary.md#agent). A useful working meaning is a program in which a model chooses its own next steps and tools to reach a goal, while ordinary software follows steps that a developer fixed in advance. So skip the debate about the word. Write down what the system may do, which steps it chooses itself, and when a person must approve.

This page rests on one survey so far. The links below go further.

## What is known

- The word covers very different systems: one that calls a tool, one that follows a goal over many steps, and one that changes with experience. Ask which one a source means before you compare results. ([survey](../../sources/papers/2609.11018.md))
- OpenAI stresses that an agent does a task for you on its own. Anthropic stresses that the model decides its own steps and tool use. ([survey](../../sources/papers/2609.11018.md))
- Being an agent can be seen as a matter of degree. One proposal uses five lines: acting on its surroundings, learning, working without people, pursuing goals, and staying consistent over time. ([survey](../../sources/papers/2609.11018.md))
- [Autonomy](../../glossary.md#autonomy) is a design choice and separate from ability. A strong model can still be made to ask first. ([survey](../../sources/papers/2609.11018.md))
- One scale names five levels after the person's role: operator, collaborator, consultant, approver and observer. ([survey](../../sources/papers/2609.11018.md))

## Approaches compared

Nothing yet.

## Best choice for each type of job

The evidence read so far is too thin to name a default. The open choice is between one model call, a workflow with fixed steps, one agent and several agents. The first four links below are about that choice.

## Practical examples

Nothing yet.

## Open questions

- When is an agent worth its extra cost over a single model call or a fixed workflow?
- Which scale of autonomy do teams use in practice, and does it help them?
- What are the parts of an agent, and which of them matter most for good results?

## Where to look next

Only the abstracts of the papers and a summary of the Anthropic article were read.

- [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) explains the difference between a workflow with fixed steps and an agent, five common workflow patterns, and why to start with the simplest one. It is from December 2024, by a company that sells models.
- [When Does LLM Orchestration Pay Off?](https://arxiv.org/abs/2608.00685) measures how much extra model calls improve on a single one, and what they cost.
- [What Do Additional Agents Buy?](https://arxiv.org/abs/2612.28759) compares one agent with several on the same tasks, and suggests starting with one.
- [Do More Agents Help?](https://arxiv.org/abs/2606.05670) compares six setups with several agents against one agent on ten benchmarks.
- [Levels of Autonomy for AI Agents](https://arxiv.org/abs/2506.12469) describes the five levels named after the person's role in full.

## Sources

- [Defining AI Agents](../../sources/papers/2609.11018.md), grade C
