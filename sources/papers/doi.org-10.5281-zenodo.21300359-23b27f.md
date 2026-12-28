---
id: web:doi.org/10.5281/zenodo.21300359
url: https://doi.org/10.5281/zenodo.21300359
published: "2026-07-10"
read: "2026-12-29"
depth: summary
grade: B
topics: [frameworks-and-platforms,operations-and-cost]
---
# An Empirical Comparison of Agentic AI Frameworks Across Six Language Models

## What the source says

- Runs LangGraph, CrewAI, AutoGen and the OpenAI Agents SDK on the same three tool tasks with six models, 450 runs in all.
- Success depended almost entirely on the model. On a fixed model the frameworks nearly always reached the same success rate.
- Cost did not: CrewAI used 10 to 20 times the tokens of AutoGen for identical tasks.
- Calling tools through MCP added no measurable delay once the connection was reused.
- With a model that has no built-in tool calling, four of the five setups failed every request. CrewAI fell back to another method and worked.

## What we conclude

Do not choose a framework to get better answers. Choose it for control, language and cost, and measure tokens on your own task first.

## Limits

A preprint on Zenodo with no citations yet, by one team, on three very simple tasks with five runs each. The five setups are four frameworks, one of them used twice: with its own tools and through MCP.
Set back to a summary reading on 2026-12-29, because a later run could not open the full text to check it.
