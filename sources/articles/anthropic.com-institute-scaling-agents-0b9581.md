---
id: web:anthropic.com/institute/scaling-agents
url: https://www.anthropic.com/institute/scaling-agents
published: "2026-12-15"
read: "2026-12-28"
depth: main
grade: C
topics: [multi-agent-systems,operations-and-cost,agentic-software-development]
---
# Evidence from scaling agents at Anthropic

## What the source says

- In 14 internal tests, 100 agents reached 95% of the final score about ten times as fast as 10 agents, for 1.14 times the tokens. Reaching 50% took 2.5 times the tokens.
- Given enough time, smaller teams reach the same result. The gain of a large team is time.
- Each added agent helps less than the one before. How much less depends on how well the work splits.
- A better model did more than a larger team: one newer agent sped up a training step 1.9 times, and four older ones 1.4 times.
- About 75% of the code changes by agents and 85% of those by people were still largely in place a month later.
- One team of agents asked for permission 61,435 times in a day, after it made up its own paperwork.

## What we conclude

- Pay for a larger team only when the wait matters and the work splits into parts. Try a better model first.
- Count results, not messages or merged code.

## Limits

- Anthropic measures its own models and work, and a model estimated the length of tasks. The tests were chosen by the company. The comparison is between team sizes, mostly not with one agent.
