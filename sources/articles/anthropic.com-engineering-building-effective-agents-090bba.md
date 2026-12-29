---
id: web:anthropic.com/engineering/building-effective-agents
url: https://www.anthropic.com/engineering/building-effective-agents
published: "2024-12-19"
read: "2026-12-30"
depth: L3
grade: C
topics: [workflows-and-orchestration,foundations,frameworks-and-platforms]
---
# Building effective agents

## What the source says

- Separates workflows, where code fixes the steps, from agents, where the model chooses them.
- Advises the simplest thing that works. For many applications one call to a model with good examples and retrieval is usually enough. Workflows suit well-defined tasks, and agents suit open tasks whose steps nobody can foresee.
- Agents cost more, and their mistakes can build on each other. It advises tests in a closed environment first.
- Suggests starting with direct API calls, because frameworks can hide what is sent to the model. It also says that frameworks make the start easy.
- Describes five workflows: steps in a row, sorting to the right path, parallel work, a leader with helpers, and a writer with a critic.

## What we conclude

Start simple and add steps only when a measurement shows they help. A [study of teams with agents in real use](../papers/2512.04123.md) found that most of them work this way, which shows that it is common and not that it is best.

## Limits

- A company that sells models, writing in December 2024. The page says that the tools have changed since.
- It rests on work with "dozens of teams", without numbers, names or a comparison.

## Claim check

- **Measured:** Nothing. It is advice from experience.
- **Compared with:** Frameworks and complex systems, in words only.
- **Size of the effect:** Not stated.
- **Typical or best:** It speaks of the most successful teams, so not of the usual ones.
- **Sample and chance:** "Dozens of teams" that were customers. Nothing was tested.
- **Costs:** It says that agents often trade time and money for better results, without amounts.
- **End result:** Not stated.
- **Holds for:** Applications built on a model by developers, as of late 2024.
- **Cause or link:** Neither. It is an opinion based on cases.
- **Version:** Published 2024-12-19, with a later remark at the top that points to newer pages.
- **Where:** Workflows and agents: section "What are agents?". Simplest thing: section "When (and when not) to use agents". Direct calls: section "When and how to use frameworks". Cost and mistakes: section "Agents".
