---
status: Partial
confidence: medium
applies_to: "Agents that answer questions from databases and tables, or carry out an analysis with statistics"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 14
disagreement: "None found"
---
# Data analysis

How far agents can be trusted with questions to a database, and with whole analyses.

## Short answer

Let an agent help people who can check it, and do not let it send numbers straight to managers. It writes many simple queries correctly, and then fails on a company's own large and untidy data. The dangerous mistakes give no error. Give one agent a list that links the words of your business to the right columns, let it look at real values first, and make it name the statistical question before it answers. Test it with about 50 questions of your own.

## What is known

### Questions to a database

- On old tests with small databases agents reach about 90%. On 632 tasks from real companies an agent of late 2024 solved 21.3%. ([questions in real companies](../../sources/papers/2411.07763.md))
- At LinkedIn experts judged 53% of the answers correct or close to it. ([a chatbot for data at LinkedIn](../../sources/papers/2507.14372.md))
- Unclear requests are the hard part. With follow-up questions GPT-5 finished 8.67 to 17% of 600 tasks. ([talking about a query](../../sources/papers/2510.05318.md))
- A plain list from business words to column names beat a cleverer tool in eight of eight settings, and used about 40% less text. ([lists beat a clever tool](../../sources/papers/2611.41327.md))
- One agent that writes the query directly was as good as a manager with helpers, in less than half the time. ([splitting questions](../../sources/papers/2611.38183.md))
- Letting the agent look at samples of the data first, and finish in Python, solved about 60% of a hard test. ([look first, then query](../../sources/papers/2606.05836.md))
- Looking up tables one by one used up to 87% fewer tokens than showing all of them. ([looking up tables](../../sources/papers/2510.14808.md))
- Weak queries read up to 20 times more data than those of the best model, and the time they took did not show it. ([what queries cost](../../sources/papers/2512.22364.md))

### Whole analyses

- In 49.9% of pieces of analysis with models there was a mistake in method that gave no error, such as testing on data the model had already seen. ([silent failures](../../sources/papers/2610.14115.md))
- Naming the statistical question first, and checking the conclusion against the numbers, raised supported conclusions from 74.1 to 85.4%. ([conclusions that hold](../../sources/papers/2612.26972.md))
- In long analyses the best model lost nearly 47 points from the first questions to the last. It lost track of earlier changes to the data. ([long analyses](../../sources/papers/2605.30434.md))
- Agents finished under 20% of tasks that prepare data in several steps. ([data work in companies](../../sources/papers/2512.04324.md))
- People prefer reports that look full, with many charts and tables. That does not show that they are right. ([what people prefer](../../sources/papers/2611.36888.md))

### Tests

- Experts found mistakes in 52.8 and 62.8% of the tasks of two well-known tests. Corrected answers moved agents by up to nine places. ([wrong answers in SQL tests](../../sources/papers/2601.08778.md))

## Approaches compared

| Approach | For | Against |
|---|---|---|
| The agent writes its own queries | Answers new questions | Can pick the wrong column or meaning, without an error |
| The agent uses fixed, approved numbers of the company | Rules and rights stay in one place. ([approved interfaces](../../sources/papers/2605.21027.md)) | Can't answer what nobody prepared |
| The agent runs a whole analysis | Fast first draft | Half of them held a silent mistake in one study |

## Best choice for each type of job

| Job | Default | Choose something else when |
|---|---|---|
| Questions to a company's database | One agent that may only read, a list from business words to columns, a look at real values, and a limit on the data that a query may read. It shows the query | The number is used for decisions: use fixed, approved numbers |
| A statistical analysis | The agent writes down the question, the design and the checks first, and a person who knows statistics reviews the method | It is only a first look at the data: go ahead without |
| A long analysis | A script that starts from the raw data each time, and a new conversation for each part | Never |
| Choosing a tool | About 50 of your own questions with checked answers | Never by a public ranking |

## Practical examples

- [Logs of phone networks](../../industries/telecoms/overview.md) shows a small model with a checked plan.
- [Office work](../../industries/office-work/overview.md) has the results for spreadsheets.

## Open questions

- How often do people notice a silent mistake in an analysis by an agent?
- How good are the models of late 2026 on real company data? Most tests here used older ones.

## Where to look next

- [DSArena](../../sources/papers/2611.36888.md) compares models on the tasks of its users, by their taste and not by what is right.

## Sources

- [Spider 2.0: Evaluating Language Models on Real-World Enterprise Text-to-SQL Workflows](../../sources/papers/2411.07763.md), grade B
- [Text-to-SQL for Enterprise Data Analytics](../../sources/papers/2507.14372.md), grade C
- [BIRD-INTERACT](../../sources/papers/2510.05318.md), grade B
- [What Does Tool Ablation Measure? A Text-to-SQL Agent Study](../../sources/papers/2611.41327.md), grade B
- [Rethinking Decomposition: A Controlled Pilot Study of Agentic Text-to-SQL](../../sources/papers/2611.38183.md), grade B
- [ProSPy](../../sources/papers/2606.05836.md), grade B
- [Agentic NL2SQL to Reduce Computational Costs](../../sources/papers/2510.14808.md), grade B
- [Cost Trade-offs of Reasoning and Non-Reasoning Large Language Models in Text-to-SQL](../../sources/papers/2512.22364.md), grade B
- [The Silent Failures in Agentic Data Science](../../sources/papers/2610.14115.md), grade B
- [StatValidBench](../../sources/papers/2612.26972.md), grade B
- [LongDS-Bench: On the Failure of Long-Horizon Agentic Data Analysis](../../sources/papers/2605.30434.md), grade B
- [DAComp](../../sources/papers/2512.04324.md), grade B
- [DSArena](../../sources/papers/2611.36888.md), grade B
- [Pervasive Annotation Errors Break Text-to-SQL Benchmarks and Leaderboards](../../sources/papers/2601.08778.md), grade B
- [Beyond Text-to-SQL: An Agentic LLM System for Governed Enterprise Analytics APIs](../../sources/papers/2605.21027.md), grade B
