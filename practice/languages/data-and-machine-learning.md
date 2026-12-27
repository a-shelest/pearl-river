---
status: Partial
confidence: low
applies_to: "Analysis, data pipelines and training of models"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 4
disagreement: "None found"
---
# Language for data and machine learning

What to write analysis, data pipelines and machine learning in.

## Short answer

Python for the program and SQL for the questions to the database. The libraries are there, and models write Python with the fewest tokens. Let the database do the heavy work where it can. Whatever the language, let someone who knows statistics check the method, because agents make mistakes there that give no error.

The advice on libraries is general knowledge. No study was read that compares languages for this work.

## What is known

- Python costs the fewest tokens for small problems with most models. ([languages and tokens](../../sources/papers/2607.22807.md))
- SQL is used by 58.4% and Python by 58.0% of people in a large survey. ([developer survey](../../sources/articles/survey.stackoverflow.co-2026-technology-179763.md))
- Agents that wrote whole pieces of analysis made at least one silent mistake in method in 49.9% of them. The code ran, and the score looked good. ([silent failures](../../sources/papers/2610.14115.md))
- Once the request is clear, the best models write pandas, Polars, Ibis and PySpark equally well. Vague answers to their questions can make the result worse. ([agents that work with tables](../../sources/papers/2612.04701.md))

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

Nothing yet.

## Open questions

- Which kind of SQL do models write best?
- Which automatic checks find silent mistakes in an analysis?

## Where to look next

- [DSArena](https://arxiv.org/abs/2611.36888) compares models as data scientists by people's preferences, not read yet.

## Sources

- [The Best Programming Language for Tokenmaxxing: An Investigation of Coding Agent Behavior Across Programming Languages](../../sources/papers/2607.22807.md), grade B
- [Stack Overflow Developer Survey 2026: technology](../../sources/articles/survey.stackoverflow.co-2026-technology-179763.md), grade C
- [The Silent Failures in Agentic Data Science](../../sources/papers/2610.14115.md), grade B
- [dfArena: An Empirical Study of Coding Agent Behavior in DataFrame Programming](../../sources/papers/2612.04701.md), grade B
