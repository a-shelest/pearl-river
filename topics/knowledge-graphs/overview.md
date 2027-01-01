---
status: Answered
confidence: medium
applies_to: "Graphs built from text to help an agent answer questions. Graph databases as products are not compared"
tested: no
reviewed: "2027-01-01"
next_review: "2027-04-01"
independent_sources: 11
disagreement: "One study finds the standard graph method worse than plain search, others find graphs better on multi-step questions. See What is known"
---
# Knowledge graphs

When storing facts as linked items helps an agent, and when it does not.

## Short answer

Do not start with a graph. Plain search answers most questions for much less work, and an agent may search again. A graph earns its place when questions join several facts, the collection is stable, and many questions share the cost of building it. Keep the original text searchable beside the graph, because graphs built by a model leave facts out. For company databases, a short map of what the data means, checked by an expert, helps more than any graph a model builds alone.

## What is known

- Graphs help most on questions that need several steps of reasoning, and least on questions about one detail. ([RAG or GraphRAG](../../sources/papers/2502.11371.md))
- How much they help is disputed. Two studies find a lead of 2 to 3 points of 100 on such questions. A third finds 27, with a small model and the best of five graphs for each test, and an agent that searched in rounds did not reduce it. Corrected on 2027-01-01: this line said that rounds close much of the gap. ([RAG or GraphRAG](../../sources/papers/2502.11371.md), [UnWeaver](../../sources/papers/2603.29875.md), [RAGSearch](../../sources/papers/2604.09666.md))
- Graphs built by a model are incomplete. In two public test sets only about 65% of the items in the answers were in the graph. ([RAG or GraphRAG](../../sources/papers/2502.11371.md))
- Maps of company data that people had checked raised right answers by 8.2 to 13.2 points. Maps made by models alone gave no clear gain and sometimes did harm. ([maps of company data](../../sources/papers/2612.10226.md))
- When each fact carries an exact quote, a changed document reopens only the facts it touches. This was shown on made-up documents. ([quotes behind each fact](../../sources/papers/2612.09365.md))
- A method that joins texts by the names in them at question time, in an ordinary database, beat graph methods on three public tests, with answers 1 to 7 points better. Its makers tested it, and it is slower than the best graph methods. ([graph at question time](../../sources/papers/2606.15971.md))
- Building costs more. The strongest graph method in one study used 1.5 to 2.75 times as many tokens for its index as a simpler entity index. ([UnWeaver](../../sources/papers/2603.29875.md))
- The same study found the best known graph method worse than plain vector search on all four tests, and the strongest one level with it. ([UnWeaver](../../sources/papers/2603.29875.md))
- With fairer questions and judging, the gains of three graph methods were much smaller than first reported. ([graph search with fair questions](../../sources/papers/2506.06331.md))
- The standard graph method was made for questions about a whole collection, such as its main themes. There its makers found fuller answers than with plain search, but only a small gain over summaries made without a graph. ([GraphRAG](../../sources/papers/2404.16130.md))
- One graph built from names in the texts did in one search what others need several rounds for, 10 to 30 times cheaper. This leaves out the cost of building the graph. ([HippoRAG](../../sources/papers/2405.14831.md)) Another can take in new texts without being built again. ([LightRAG](../../sources/papers/2410.05779.md)) Both numbers and claims come from the makers.
- Where a good graph exists already, an agent can walk through it, and the path shows where the answer comes from. ([Think-on-Graph](../../sources/papers/2307.07697.md))
- Combining both methods gave up to 6.4% over the better one alone on one test set. ([RAG or GraphRAG](../../sources/papers/2502.11371.md))

## Approaches compared

| Approach | Good for | Weak point | Evidence |
|---|---|---|---|
| No graph, agent searches in rounds | Most questions | More tokens for each question | [RAGSearch](../../sources/papers/2604.09666.md) |
| Names stored beside each text, joined at question time | Multi-step questions without building a graph | Shown by its makers on public tests | [graph at question time](../../sources/papers/2606.15971.md) |
| Map of company data, checked by people | Questions about figures in databases | Needs experts' time | [maps of company data](../../sources/papers/2612.10226.md) |
| Entity index, no links | Finding all text about one thing | One study, by its authors | [UnWeaver](../../sources/papers/2603.29875.md) |
| Full graph beside the text | Multi-step questions, overviews | Cost to build, missing facts | [RAG or GraphRAG](../../sources/papers/2502.11371.md), [RAGSearch](../../sources/papers/2604.09666.md) |

## Best choice for each type of job

Default: **no graph**. Use plain search, as described in [retrieval](../retrieval-and-rag/overview.md).

Choose a graph beside the text when questions often join three or more facts, the facts change slowly, and someone will check what the graph holds. If you already have a trusted graph, such as a product or parts catalogue, use it as a tool. A map of what your data means, checked by people, is worth having even without a graph: it raised right answers by 8 to 13 points in one study. ([maps of company data](../../sources/papers/2612.10226.md))

## Practical examples

Nothing yet.

## Open questions

- Which graph database suits agents, and does a separate one beat a table in the database you have?
- How much work is it to keep a graph correct as documents change?

## Where to look next

- [LLM Agents for Financial Knowledge Graphs](https://arxiv.org/abs/2611.33584) surveys how agents build and use graphs in finance.
- [Agentic Medical Knowledge Graphs](https://aclanthology.org/2025.findings-emnlp.679.pdf) describes a graph that an agent keeps up to date for medical questions.

## Sources

- [RAG vs. GraphRAG: A Systematic Evaluation and Key Insights](../../sources/papers/2502.11371.md), grade B
- [Do We Still Need GraphRAG? Benchmarking RAG and GraphRAG for Agentic Search Systems](../../sources/papers/2604.09666.md), grade B
- [UnWeaving the knots of GraphRAG -- turns out VectorRAG is almost enough](../../sources/papers/2603.29875.md), grade B
- [OntologyBench: Benchmarking How Agents Construct, Utilize, and Refine Ontologies for Enterprise Data](../../sources/papers/2612.10226.md), grade B
- [VerbaOnto: Quote-Pinned Review Decisions for LLM-Built Agent Ontologies](../../sources/papers/2612.09365.md), grade B
- [SAG: SQL-Retrieval Augmented Generation with Query-Time Dynamic Hyperedges](../../sources/papers/2606.15971.md), grade C
- [From Local to Global: A Graph RAG Approach to Query-Focused Summarization](../../sources/papers/2404.16130.md), grade B
- [How Significant Are the Real Performance Gains? An Unbiased Evaluation Framework for GraphRAG](../../sources/papers/2506.06331.md), grade B
- [HippoRAG: Neurobiologically Inspired Long-Term Memory for Large Language Models](../../sources/papers/2405.14831.md), grade A
- [LightRAG: Simple and Fast Retrieval-Augmented Generation](../../sources/papers/2410.05779.md), grade A
- [Think-on-Graph: Deep and Responsible Reasoning of Large Language Model on Knowledge Graph](../../sources/papers/2307.07697.md), grade A
