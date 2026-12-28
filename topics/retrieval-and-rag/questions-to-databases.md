---
status: Answered
confidence: medium
applies_to: "Agents that answer questions from tables and databases of a company, up to the end of 2026"
disagreement: "Whether a layer of defined measures is needed, or a short document is enough"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 18
---
# Questions to databases

How to let people ask a company's data in plain words, which is often called text-to-SQL.

## Short answer

Define the important numbers once, for example "active customer" or "net sales", and let the agent choose from these definitions. For questions outside them, let one agent write the query itself, with a short document that explains the tables, and show the query to someone who can read it. Give it an account that may only read, only sees what the user may see, and has a limit on the data for each query.

Do not give managers numbers that nobody checked. With the tables alone, strong models were right about half the time in one test, and at LinkedIn about half of the answers were good. Test with your own questions, because the public tests contain many wrong answers.

## What is known

### How good it is

- In a test with real company databases, an agent solved 21.3% of the tasks in 2024, against 91.2% in an older and simpler test. ([Spider 2.0](../../sources/papers/2411.07763.md))
- On the usual public test the best system of 2023 was right in 56% and people in 93%. ([the BIRD test](../../sources/papers/2305.03111.md))
- A good result in one kind of SQL does not carry over to all. Over 16 kinds, the average ran from 29.0 to 48.9%. ([the same question in 16 kinds of SQL](../../sources/papers/2606.08018.md))
- By 2026 an agent that looks at the data first reached about 60% on versions of that test. ([look at the data, then ask](../../sources/papers/2606.05836.md))
- Experts judged 53% of the answers of LinkedIn's chatbot correct or close. More than 300 people use it each week. ([LinkedIn's data chatbot](../../sources/papers/2507.14372.md))
- With unclear requests and follow-up questions, GPT-5 finished 9% to 17% of the tasks. ([data questions with follow-ups](../../sources/papers/2510.05318.md))
- When a question joins several databases and texts, the best agent got 57% of 104 cases right. ([data questions across systems](../../sources/papers/doi.org-10.18653-2026.emnlp-main.1872-f641dd.md))
- Two well-known tests have mistakes in more than half of their tasks. Correcting them moved agents by up to nine places. ([wrong answers in SQL tests](../../sources/papers/2601.08778.md))

### What helps

- Choosing from defined measures was right in 98.2% and 100% of runs, and free SQL on the same tables in 84.1% and 90.0%. The seller of such a layer ran this test, with 11 questions. ([approved measures or free SQL](../../sources/articles/docs.getdbt.com-blog-semantic-layer-vs-text-to-sql-2026-1259d7.md))
- A document of 4 KB about the meaning of the data raised three models from about 47% to 68%. The choice of model made no clear difference. Another seller ran this test. ([four pages of meaning](../../sources/papers/2604.25149.md))
- A look-up from business words to column names beat a tool that writes the SQL, in all eight settings. With a strong model the gain was 8 points on small databases and 18 on large ones. A weak model did better when it saw whole tables. ([dictionary beats translator](../../sources/papers/2611.41327.md))
- A graph with the business meaning raised an old model from 16% to 54%. ([company questions through a graph](../../sources/papers/2311.07509.md))
- An agent that asks for the tables it needs used up to 87% fewer tokens than one that gets them all. ([ask for the tables you need](../../sources/papers/2510.14808.md))
- Company interfaces with fixed rules can take the place of free SQL. One system answered 77% of 90 cases right, by its makers' report. ([questions to approved interfaces](../../sources/papers/2605.21027.md))

### What does not help, or goes wrong

- Splitting a question between agents did not raise accuracy and took more than twice as long. ([no gain from splitting questions](../../sources/papers/2611.38183.md))
- Small models noticed that a result was corrupt and used it all the same. ([seen and used anyway](../../sources/papers/2612.04866.md))
- A weak query can read 20 times more data than a good one, and the time it takes does not show this. ([what a query costs](../../sources/papers/2512.22364.md))
- People prefer long reports with many charts. This does not show that they are right. ([what users like in an analysis](../../sources/papers/2611.36888.md))

## Approaches compared

| Approach | Strong | Weak |
|---|---|---|
| The agent chooses from defined measures | Same question, same number. It refuses rather than guesses | Covers only what somebody has defined |
| The agent writes SQL, with a document about the data | Any question, quick to start | About one answer in three was still wrong in one test |
| The agent writes SQL from the tables alone | No preparation | Wrong about half the time, and it looks right |
| The agent calls approved company interfaces | Rights and rules are already there | Needs such interfaces |

All tests of defined measures that we found come from companies that sell them. The tests with a dictionary and without splitting are independent and point the same way: the meaning of the data matters more than clever steps.

## Best choice for each type of job

**Letting staff ask company data in plain words.** Default: defined measures for the numbers that matter, and one agent that writes SQL with a data document for the rest. Medium confidence.

| If this matters most | Change the default like this |
|---|---|
| Correctness of reports for managers or authorities | Only defined measures, and "I don't know" for the rest |
| Quick start | A document of a few pages about tables, measures and exceptions, before any new software |
| Running cost | A cheaper model with a good document, a limit on data for each query, and descriptions on request |
| Data that must stay in the house | A small open model with a map of terms, as on the page about [telecoms](../../industries/telecoms/overview.md) |

## Practical examples

- [Data analysis](../data-analysis/overview.md) is about whole analyses with statistics.
- LinkedIn picks the tables for each team from past use. ([LinkedIn's data chatbot](../../sources/papers/2507.14372.md))

## Open questions

- Does an independent test confirm the gain from defined measures?
- How often do wrong numbers from such an agent reach a decision?

## Where to look next

- [Cost of reasoning in text-to-SQL](https://doi.org/10.1109/icdew71238.2026.00036) is the published version of the study on query costs.
- [Survey of text-to-SQL with language models](https://doi.org/10.1145/3737873) in ACM Computing Surveys covers methods and tests up to 2025. Abstract read only.
- [Spider 2.0](https://spider2-sql.github.io/) has the current ranking. Read it with the study on wrong answers in mind.

## Sources

- [Spider 2.0: Evaluating Language Models on Real-World Enterprise Text-to-SQL Workflows](../../sources/papers/2411.07763.md), grade A
- [ProSPy: A Profiling-Driven SQL-Python Agentic Framework for Enterprise Text-to-SQL](../../sources/papers/2606.05836.md), grade B
- [Text-to-SQL for Enterprise Data Analytics](../../sources/papers/2507.14372.md), grade C
- [BIRD-INTERACT: Re-imagining Text-to-SQL Evaluation for Large Language Models via Lens of Dynamic Interactions](../../sources/papers/2510.05318.md), grade B
- [Pervasive Annotation Errors Break Text-to-SQL Benchmarks and Leaderboards](../../sources/papers/2601.08778.md), grade B
- [Semantic Layer vs. Text-to-SQL: 2026 Benchmark Update](../../sources/articles/docs.getdbt.com-blog-semantic-layer-vs-text-to-sql-2026-1259d7.md), grade C
- [Semantic Layers for Reliable LLM-Powered Data Analytics: A Paired Benchmark of Accuracy and Hallucination Across Three Frontier Models](../../sources/papers/2604.25149.md), grade C
- [What Does Tool Ablation Measure? A Text-to-SQL Agent Study](../../sources/papers/2611.41327.md), grade B
- [A Benchmark to Understand the Role of Knowledge Graphs on Large Language Model's Accuracy for Question Answering on Enterprise SQL Databases](../../sources/papers/2311.07509.md), grade C
- [Agentic NL2SQL to Reduce Computational Costs](../../sources/papers/2510.14808.md), grade B
- [Beyond Text-to-SQL: An Agentic LLM System for Governed Enterprise Analytics APIs](../../sources/papers/2605.21027.md), grade C
- [Rethinking Decomposition: A Controlled Pilot Study of Agentic Text-to-SQL](../../sources/papers/2611.38183.md), grade B
- [When Small Tool-Using Agents Flag a Corrupted Result Yet Act On It:A Knowledge--Action Gap on Tabular and SQL Tools](../../sources/papers/2612.04866.md), grade B
- [Cost Trade-offs of Reasoning and Non-Reasoning Large Language Models in Text-to-SQL](../../sources/papers/2512.22364.md), grade B
- [DSArena: Evaluating LLMs as Data Science Agents through Human Preferences](../../sources/papers/2611.36888.md), grade B
- [Can AI Agents Answer Your Data Questions? A Benchmark for Data Agents](../../sources/papers/doi.org-10.18653-2026.emnlp-main.1872-f641dd.md), grade A
- [Can LLM Already Serve as A Database Interface? A BIg Bench for Large-Scale Database Grounded Text-to-SQLs](../../sources/papers/2305.03111.md), grade A
- [UniQL: Towards Dialect-Universal Benchmarking for Text-to-SQL](../../sources/papers/2606.08018.md), grade B
