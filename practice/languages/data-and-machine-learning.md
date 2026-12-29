---
status: Partial
confidence: low
applies_to: "Analysis, data pipelines and training of models"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 11
disagreement: "None found"
---
# Language for data and machine learning

What to write analysis, data pipelines and machine learning in.

## Short answer

Python for the program and SQL for the questions to the database. The libraries are there, and models write Python with the fewest tokens. Let the database do the heavy work where it can. Whatever the language, let someone who knows statistics check the method, because agents make mistakes there that give no error.

The advice on libraries is general knowledge. No study was read that compares languages for this work.

## What is known

- Python costs the fewest tokens for small problems with most models. ([languages and tokens](../../sources/papers/2607.22807.md))
- On contest problems, right programs by strong models reached about 60 to 88% of the speed of the fastest expert solution, by our calculation. They came closer in Python than in Java, C++ and Go. Corrected on 2026-12-30: this line said at best 62%, but that score counts every wrong program as zero. ([speed of written code by language](../../sources/papers/2505.13004.md))
- SQL is used by 58.4% and Python by 58.0% of people in a large survey. ([developer survey](../../sources/articles/survey.stackoverflow.co-2026-technology-179763.md))
- Agents that wrote whole pieces of analysis made at least one silent mistake in method in 49.9% of them. The code ran, and the score looked good. ([silent failures](../../sources/papers/2610.14115.md))
- A program that compares what the agent says it uses with what happened, and stops wrong steps, raised results from 0.532 to 0.723. ([an analysis that fails loudly](../../sources/papers/2609.32528.md))
- Once the request is clear, the best models write pandas, Polars, Ibis and PySpark equally well. Vague answers to their questions can make the result worse. ([agents that work with tables](../../sources/papers/2612.04701.md))
- A workflow that names the statistical question first, and checks the conclusion against the numbers, raised right conclusions from 74.1% to 85.4% on average, and by about 6 points for the better models. ([does the conclusion follow?](../../sources/papers/2612.26972.md))
- People vote for longer analyses with more charts. Votes do not show that the method is right. ([what users like in an analysis](../../sources/papers/2611.36888.md))
- One agent that repairs until the numbers agree moved climate code from Fortran to JAX as well as a team did, with 9 model calls and not 32. ([climate code to a new language](../../sources/papers/2612.33732.md))
- A weak SQL query can read 20 times more data than a good one. ([what a query costs](../../sources/papers/2512.22364.md))
- The common databases differ little for models: 48.9% in Oracle, 46.6% in SQLite and MySQL, and 43.2% in PostgreSQL. Rare ones such as Teradata reach 29.0%. ([the same question in 16 kinds of SQL](../../sources/papers/2606.08018.md))

## Approaches compared

| Language | For | Against |
|---|---|---|
| Python | Nearly all libraries for data and models | Slow in its own loops, so use the libraries |
| SQL | Runs where the data is | Hard to test and to split into parts |
| R | Statistics | Fewer people, and less in products |
| Scala or Java | Large existing pipelines | Heavier to start |

The rows without a link are general knowledge of the languages, and nothing in them was measured for agents.

## Best choice for each type of job

Starting point: **Python and SQL**.

| If this matters most | Change the starting point like this |
|---|---|
| Very large data | SQL in the data warehouse |
| Code that runs for years | Python with types and tests, not notebooks |
| Existing statistics in R | Stay with R |

## Practical examples

- NASA's project moves parts of a climate model with an agent and compares each part with the old program. ([climate code to a new language](../../sources/papers/2612.33732.md))

## Open questions

- Which kind of SQL do models write best? How to let people ask a database is on the page about [questions to databases](../../topics/retrieval-and-rag/questions-to-databases.md).
- Which automatic checks find silent mistakes in an analysis?

## Where to look next

- [DSArena](https://arxiv.org/abs/2611.36888) compares models as data scientists by people's preferences.

## Sources

- [The Best Programming Language for Tokenmaxxing: An Investigation of Coding Agent Behavior Across Programming Languages](../../sources/papers/2607.22807.md), grade B
- [Stack Overflow Developer Survey 2026: technology](../../sources/articles/survey.stackoverflow.co-2026-technology-179763.md), grade C
- [The Silent Failures in Agentic Data Science](../../sources/papers/2610.14115.md), grade B
- [dfArena: An Empirical Study of Coding Agent Behavior in DataFrame Programming](../../sources/papers/2612.04701.md), grade B
- [StatValidBench: Benchmarking Statistical Conclusion Support in Data Analysis Agents](../../sources/papers/2612.26972.md), grade B
- [DSArena: Evaluating LLMs as Data Science Agents through Human Preferences](../../sources/papers/2611.36888.md), grade B
- [Executed Feedback, Verified Fidelity, and Retained Lessons: Evaluating Agentic Translation of GEOS Dynamical-Core Routines from Fortran to JAX with ATOM-Translate](../../sources/papers/2612.33732.md), grade B
- [Cost Trade-offs of Reasoning and Non-Reasoning Large Language Models in Text-to-SQL](../../sources/papers/2512.22364.md), grade B
- [EffiBench-X: A Multi-Language Benchmark for Measuring Efficiency of LLM-Generated Code](../../sources/papers/2505.13004.md), grade A
- [Fail Loudly: An Auditable Runtime for Agentic Data Analysis](../../sources/papers/2609.32528.md), grade B
- [UniQL: Towards Dialect-Universal Benchmarking for Text-to-SQL](../../sources/papers/2606.08018.md), grade B
