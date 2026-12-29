---
id: web:doi.org/10.5281/zenodo.21300359
url: https://doi.org/10.5281/zenodo.21300359
published: "2026-07-10"
read: "2026-12-30"
depth: L3
grade: B
topics: [frameworks-and-platforms,operations-and-cost]
---
# An Empirical Comparison of Agentic AI Frameworks Across Six Language Models

## What the source says

- Runs LangGraph, CrewAI, AutoGen and the OpenAI Agents SDK on the same three small tool tasks with six models, 450 runs in all.
- In 24 of 30 combinations the result was the same: two tasks solved and one failed. The tasks were too easy or too hard to tell frameworks apart, and they did not separate the five models with tool calling either.
- Cost did differ: CrewAI used 11 to 18 times the tokens of AutoGen for identical tasks. With GPT-4o a run cost 1.35 cents against 0.13.
- With a very small model on a laptop CrewAI solved half as many as the leaner ones, and so did tools through MCP.
- Calling tools through MCP added no measurable delay once the connection was reused.
- With a model that has no built-in tool calling, four of the five setups failed every request. CrewAI fell back to another method and worked.

## What we conclude

Do not expect a framework to give better answers on simple tasks. Choose it for control, language and cost, and measure tokens on your own task first. Whether frameworks differ on hard tasks is not shown here.

Corrected on 2026-12-30: this note said that success depended almost entirely on the model. Five of the six models scored the same too, so the test shows only that nothing differed.

## Limits

- A preprint on Zenodo by two independent authors. Three tiny tasks with five runs each, on one day and with fixed versions.
- The five setups are four frameworks, one of them used twice: with its own tools and through MCP.
- CrewAI's memory of earlier calls was switched off, which would have lowered its cost.
- Models of 2024 and 2025. The authors warn that work with many steps or several agents may give another order.

## Claim check

- **Measured:** Share of runs whose answer passes a fixed check, tokens, time and list price.
- **Compared with:** The same model, tasks and tools in each framework.
- **Size of the effect:** None on success with five of six models, except the smallest one. 11 to 18 times the tokens for CrewAI.
- **Typical or best:** Averages of 15 runs for each pair.
- **Sample and chance:** Five runs for each task. No test for chance. The gap in tokens is far larger than chance.
- **Costs:** 1.35 against 0.13 cents a run, as above.
- **End result:** Right answers to three tiny tasks.
- **Holds for:** LangGraph 1.2.9, CrewAI 1.15.2, AutoGen 0.7.5 and the OpenAI SDK 0.18.1, with one agent and one or two tool calls.
- **Cause or link:** An experiment with everything else kept the same.
- **Version:** Version 1.0 of 2026-07-10.
- **Where:** Success: Table 3, p. 6. Tokens and price: Table 4 and section 5.2, p. 7. MCP: section 5.3, p. 8. No tool calling: section 5.4, p. 9. Smallest model: section 5.6, p. 10. Warnings: section 6.2, p. 11.
