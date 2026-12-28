---
id: web:doi.org/10.1109/access.2026.3704541
url: https://doi.org/10.1109/access.2026.3704541
published: "2026-01-01"
read: "2026-12-29"
depth: main
grade: A
topics: [multi-agent-systems,safety-and-security]
---
# AgentLeak: A Benchmark for Internal-Channel Privacy Leakage in Multi-Agent LLM Systems

## What the source says

- In 1,000 made-up tasks, teams of agents showed secrets in the final answer less often than one agent, 27.2% against 43.2%.
- Counted with the messages between agents and the shared memory, secrets escaped in 68.9% of the team's tasks. So a team was worse as a whole, and a check of the final answers misses 41.7% of the leaks.

Corrected on 2026-12-29: an earlier version left out the total, so that teams seemed safer.

## What we conclude

- Check messages and memory for secrets too, and give each agent only the data it needs.

## Limits

Models of 2024. Read through the authors' copy on [arXiv](https://arxiv.org/abs/2602.11510). Published in IEEE Access.
