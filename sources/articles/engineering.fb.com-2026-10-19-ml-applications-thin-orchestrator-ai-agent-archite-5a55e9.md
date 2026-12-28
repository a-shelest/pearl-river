---
id: web:engineering.fb.com/2026/10/19/ml-applications/thin-orchestrator-ai-agent-architecture
url: https://engineering.fb.com/2026/10/19/ml-applications/thin-orchestrator-ai-agent-architecture/
published: "2026-10-19"
read: "2026-12-28"
depth: main
grade: C
topics: [multi-agent-systems, workflows-and-orchestration]
---
# The Thin Orchestrator: How We Made Our AI Agents More Reliable by Giving the Router Less to Do

## What the source says

One agent that knew everything about a data pipeline mixed up the rules of different parts. Meta replaced it with a program that only sends work on, by fixed rules, to 14 specialised agents, each with its own knowledge. Preparing a new data column fell from about a day to under an hour. About two thirds of the changes need no large edits by people.

## What we conclude

When a job covers several systems with their own rules, route in code and give each agent only its part. This is a workflow with agents inside, not a team that talks.

## Limits

Meta's own report, compared with its own first attempt. The number of cases is not given. Most of the article was read.
