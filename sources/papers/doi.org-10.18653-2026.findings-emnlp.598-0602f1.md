---
id: web:doi.org/10.18653/2026.findings-emnlp.598
url: https://doi.org/10.18653/2026.findings-emnlp.598
published: "2026-01-01"
read: "2026-12-29"
depth: main
grade: A
topics: [operations-and-cost,evaluation]
---
# AgentRx: Diagnosing AI Agent Failures from Execution Trajectories

## What the source says

- People marked the step that caused the failure in 170 failed agent runs from 11 kinds of task.
- A method that checks rules at every step, and then lets a model judge with these results, found that step 75% more often than earlier methods.

## What we conclude

Record every step of a run and check simple rules on each one. This finds the cause sooner than asking a model to read the whole record.

## Limits

Peer reviewed (Findings of EMNLP 2026). The authors test their own method. "75% more" is a share of a low starting point, not 75% right. On long runs the named step was still 12 steps away on average.
