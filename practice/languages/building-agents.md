---
status: Partial
confidence: low
applies_to: "Software that is itself an agent, or that calls one"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 8
disagreement: "None found"
---
# Language for building agents

Which language to write an agent in.

## Short answer

Python, unless your product already lives in another language. It has the most libraries for agents, and models write it with the fewest tokens. TypeScript is just as sound a choice for agents inside a web product. For C#, Java, Kotlin and Go there are now official libraries, so there is no need to change language for the sake of an agent.

Confidence is low. It rests on which libraries exist and on one agent that was moved from Rust to Python without losing results.

## What is known

- Google's library exists for Python, Java, Kotlin, Go and TypeScript. ([adk-python](../../sources/repos/google--adk-python.md))
- Microsoft's supports C# and Python, with Go in preview. ([agent-framework](../../sources/repos/microsoft--agent-framework.md))
- AWS's library Strands exists for Python, TypeScript and Rust. ([Strands](../../sources/articles/strandsagents.com-457960.md))
- On simple tasks, four libraries gave about the same success with the same model. Harder tasks were not tried. So success is no reason to change library or language. ([framework benchmark](../../sources/papers/doi.org-10.5281-zenodo.21300359-23b27f.md))
- By the end of 2026 the best model solved 81.5% of 202 problems in 13 less common languages. Erlang, Haskell and R did best on average, and Clojure, F# and Elixir worst. ([repairs in 13 less common languages](../../sources/papers/2611.10304.md))
- An earlier test found more mistakes in Haskell and OCaml than in Java, and a style borrowed from other languages. ([functional languages](../../sources/papers/doi.org-10.18653-2026.findings-emnlp.710-025ed2.md))
- A copy of the agent Codex in Python did about as well as the original in Rust on two public tests of 80 tasks each, with far less code. An agent mostly waits for the model, so a fast language brings little. ([an agent moved from Rust to Python](../../sources/papers/2604.11518.md))
- Models pick Python partly from habit. In projects where it fits badly, strong models of 2026 mostly used it in 10 to 25% of answers and small open ones in up to 67%, far more often than they recommend it. Name the language yourself, or ask for a recommendation first: that cut Python to 1.2% in nine models. Corrected on 2026-12-30: the line gave only the average of 35.3%. ([language habits](../../sources/papers/2608.06041.md))

## Approaches compared

| Language | Libraries to look at | Good for |
|---|---|---|
| Python | LangGraph, OpenAI Agents SDK, Google ADK, and most others | Most agents, and any work with data |
| TypeScript | LangGraph, Google ADK, Strands | Agents inside a web product |
| C# | Microsoft Agent Framework | Companies on Microsoft's tools |
| Java, Kotlin, Go | Google ADK | Agents inside existing services |
| Rust | Strands | Rare. Choose it only if the team already writes Rust |

The libraries are compared on the page about [agent frameworks](../../projects/agent-frameworks.md).

## Best choice for each type of job

Starting point: **Python**.

| If this matters most | Change the starting point like this |
|---|---|
| The agent sits in a web product | TypeScript |
| The team works in C#, Java or Go | Stay there, and use the official library |
| Little code to maintain | No library at all. A loop with direct calls is short in any language |

## Practical examples

- The coding agent Codex, written in Rust, was moved to Python by a model. The copy did about as well. ([an agent moved from Rust to Python](../../sources/papers/2604.11518.md))

## Open questions

- Is the version of each library for a second language as complete as the first?
- Do agents fail less when their own code is checked by types?

## Where to look next

- [Frameworks and platforms](../../topics/frameworks-and-platforms/overview.md) helps to decide whether you need a library.
- [MCP libraries](https://modelcontextprotocol.io/docs/sdk) lists the official ones for tools in many languages.

## Sources

- [google/adk-python](../../sources/repos/google--adk-python.md), grade C
- [microsoft/agent-framework](../../sources/repos/microsoft--agent-framework.md), grade C
- [Strands Agents](../../sources/articles/strandsagents.com-457960.md), grade C
- [An Empirical Comparison of Agentic AI Frameworks Across Six Language Models](../../sources/papers/doi.org-10.5281-zenodo.21300359-23b27f.md), grade B
- [LangChoiceBench: Measuring and Explaining Programming-Language Choice in LLMs](../../sources/papers/2608.06041.md), grade A
- [From Translation to Superset: Benchmark-Driven Evolution of a Production AI Agent from Rust to Python](../../sources/papers/2604.11518.md), grade B
- [Longtail-SWE: High-Quality SWE Tasks for Underrepresented Languages](../../sources/papers/2611.10304.md), grade B
- [Perish or Flourish? A Holistic Evaluation of Large Language Models for Code Generation in Functional Programming](../../sources/papers/doi.org-10.18653-2026.findings-emnlp.710-025ed2.md), grade A
