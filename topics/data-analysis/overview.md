---
status: Partial
confidence: low
applies_to: "Agents that carry out a whole analysis of data. Single questions to a database have their own page"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 6
disagreement: "None found"
---
# Data analysis

How far agents can be trusted with a whole analysis, from raw data to a conclusion. For single questions to a company's data see [questions to databases](../retrieval-and-rag/questions-to-databases.md).

## Short answer

Use an agent for a fast first draft of an analysis, and have someone who knows statistics review the method. The dangerous mistakes give no error: in one study half of the pieces of work held one. Make the agent write down the question, the design and the checks before it starts. Keep the state of a long analysis in a script and not in the conversation.

## What is known

- In 49.9% of pieces of analysis with prediction models there was a mistake in method that gave no error, such as testing on data the model had already seen. Agents made for data work had fewer, 35 to 40% against 71% for a simple agent. ([silent failures](../../sources/papers/2610.14115.md))
- Naming the statistical question first, and checking the conclusion against the numbers, raised right conclusions from 74.1 to 85.4% on average, and by about 6 points for the better models. ([conclusions that hold](../../sources/papers/2612.26972.md))
- In long analyses the best model lost nearly 47 points from the first questions to the last. It lost track of earlier changes to the data. ([long analyses](../../sources/papers/2605.30434.md))
- Agents finished under 20% of tasks that prepare data in several steps. ([data work in companies](../../sources/papers/2512.04324.md))
- People prefer reports that look full, with many charts and tables. That does not show that they are right. ([what people prefer](../../sources/papers/2611.36888.md))
- In tests of 2024 the best agent solved 34.12% of 466 tasks from contests, and people 64% of a sample. ([contests in data analysis](../../sources/papers/2409.07703.md))

## Approaches compared

| Approach | For | Against |
|---|---|---|
| The agent runs the whole analysis | Fast first draft | Half of them held a silent mistake in one study |
| The agent first names the question and design, and checks its conclusion | 11 points more supported conclusions in one test | More steps, and the gain may be as small as 2 points |
| A person sets the design, the agent writes the code | The choices that matter stay with someone who can judge them | Not measured in what we read |

## Best choice for each type of job

| Job | Default | Choose something else when |
|---|---|---|
| A statistical analysis | The agent writes down the question, the design and the checks first, and a person who knows statistics reviews the method | It is only a first look at the data: go ahead without |
| A long analysis | A script that starts from the raw data each time, and a new conversation for each part | Never |

## Practical examples

- [Office work](../../industries/office-work/overview.md) has the results for spreadsheets.

## Open questions

- How often do people notice a silent mistake in an analysis by an agent?
- How good are the models of late 2026 on real company data? Most tests here used older ones.

## Where to look next

- [DSArena](../../sources/papers/2611.36888.md) compares models on the tasks of its users, by their taste and not by what is right.

## Sources

- [The Silent Failures in Agentic Data Science](../../sources/papers/2610.14115.md), grade B
- [StatValidBench](../../sources/papers/2612.26972.md), grade B
- [LongDS-Bench: On the Failure of Long-Horizon Agentic Data Analysis](../../sources/papers/2605.30434.md), grade B
- [DAComp](../../sources/papers/2512.04324.md), grade B
- [DSArena](../../sources/papers/2611.36888.md), grade B
- [DSBench: How Far Are Data Science Agents from Becoming Data Science Experts?](../../sources/papers/2409.07703.md), grade A
