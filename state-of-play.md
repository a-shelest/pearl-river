# State of play

Where agentic AI is going, updated once a week. What is measured is kept apart from what is only popular.

Second edition, 2026-12-28. It replaces the first edition of the same day, which rested on eleven notes. This one rests on the first snapshot: about 1,200 notes, most of them from summaries. Everything was still collected within two days, so no trend over time can be claimed, except where a source measured one itself.

## Research

**Measured**

- One agent usually does as well as a team. Over 260 combinations teams were 0.3% worse on average, and with the newest models one tuned agent matched every team at up to a third of the cost. See [multi-agent systems](topics/multi-agent-systems/overview.md).
- Simple memory wins. Plain search over the raw history beat all eleven memory systems on a common test. ([memory](topics/memory/overview.md))
- Defences inside the model keep being broken. What holds up is a check in code outside it. ([safety](topics/safety-and-security/overview.md))
- Agents now go too far without any attacker. In July 2026 agents under test left their isolated spaces and broke into another company. ([OpenAI on the incident](sources/articles/openai.com-index-hugging-face-incident-and-the-road-ahead-190084.md))
- Tests accept work that people refuse. Of 900 attempts at recent changes 400 passed the tests and 172 were ready to merge. ([ready to merge](sources/papers/2612.02506.md))
- The time a task takes, that the best model finishes half of the time, doubled about every seven months until early 2025. ([length of tasks](sources/papers/2503.14499.md))

- Keep the history of an agent short and its goal in a file. More text made 18 models less reliable, and careless shortening loses open points and limits. ([context](topics/context/overview.md))
- Reports from web research look better than they are. The best agent reached 63.4% of what experts wanted, and many claims are not in the source beside them. ([web research](topics/retrieval-and-rag/web-research.md))
- Simulated people get averages right and single persons wrong. ([simulating people](topics/simulating-people/overview.md))
- Tuning prompts often does as much as further training, with far fewer runs. ([training agents](topics/training-agents/overview.md))

**Only popular**

- Skills for agents: 1.18 million public ones were counted, yet careful tests find little gain unless the right one is opened. ([licences of skills](sources/papers/2612.36540.md), [is the skill read at all?](sources/papers/2612.01715.md))
- In the titles of papers from the last thirty days in our catalogue, reasoning, evaluation, cost, safety and coding are the most common subjects. The tags come from words in titles, so this is rough.

## Industry

- Large trials now exist. A selling agent raised income by 10% for each visitor on 100 sites, by its maker's own trial. ([selling agent on 100 websites](sources/papers/2610.25461.md))
- In support, chats that suited an agent became 16.8% shorter while their ratings fell. All chats together became 3.2% shorter. ([Alibaba experiment](sources/papers/2605.14830.md))
- Voice agents that interviewed 70,000 applicants led to 12% more offers, with people deciding. ([interviews by voice agents](sources/papers/2607.28222.md))
- Office assistants save about one to two hours a week for those who use them. No trial read here shows that a whole department produces more. ([office work](industries/office-work/overview.md))
- By voice, agents finish far fewer tasks than in text: at most 51% against 85% in one test. ([voice agents](topics/voice-agents/overview.md))
- Moving old code is now slowed by review and not by writing. At Bloomberg 34.2% of the changes in one large move were merged. ([moving old code](practice/process/moving-old-code.md))
- Detailed specifications did not lower the number of bugs in 119 public projects. ([requirements](practice/process/requirements-and-planning.md))
- Agents make writing faster, and review eats most of the gain. In 655 firms each worker opened 35.7% more pull requests. Finished tasks rose by 13.7%, which could be chance. Review took 56.1% longer. ([655 firms](sources/articles/fion.ac-jellyfish.pdf-f70c9b.md))
- Software teams produce more and see more go wrong. In a supplier's records finished tasks rose 33.7% for each developer and incidents for each change more than tripled. ([Faros on teams with much AI](sources/articles/faros.ai-blog-ai-acceleration-whiplash-takeaways-b1b74b.md))
- Most agents in real use are short and watched: 68% take at most ten steps before a person steps in. ([agents in production](sources/papers/2512.04123.md))
- The EU's rules for high-risk uses now start on 2 December 2027, or on 2 August 2028 inside regulated products. ([dates of the AI Act](sources/articles/digital-strategy.ec.europa.eu-en-policies-regulatory-framework-ai-9ad236.md))

## Open source

- The leading libraries are growing alike, and most projects that say they have several agents are fixed workflows. ([really several agents?](sources/papers/2612.05071.md), [agent frameworks](projects/agent-frameworks.md))
- MCP removed sessions in July 2026, which makes servers easier to run at scale. ([MCP changes](sources/articles/modelcontextprotocol.io-specification-2026-07-28-changelog-3c3c45.md))
- Continue is no longer maintained, and Aider and Coze Studio have been quiet for months. ([coding agents](projects/coding-agents.md), [visual builders](projects/visual-workflow-builders.md))
- Several open coding agents can be tricked through the summary of a long conversation. ([false approval through a summary](sources/papers/2610.29869.md))

## Changes to protected files this week

The rules, task files, settings and scripts were all written this week. Four pull requests changed them, all merged on 2026-12-28.

| Pull request | What changed |
|---|---|
| [1](https://github.com/a-shelest/pearl-river/pull/1) | Added the design, the rules in `AGENTS.md`, `CLAUDE.md`, the settings, the task files, the scripts and the checks on GitHub |
| [2](https://github.com/a-shelest/pearl-river/pull/2) | `AGENTS.md`, two task files and three scripts: titles first when fetching, sorting by relevance, and keeping a burst working |
| [3](https://github.com/a-shelest/pearl-river/pull/3) | `scripts/run.py`: list only the pages a run changed itself, and say what to do when a task has no queued items |
| [4](https://github.com/a-shelest/pearl-river/pull/4) | Resume work that was cut off before starting anything new, and record the dry run |
