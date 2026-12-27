---
status: Partial
confidence: medium
applies_to: "Graphs built from text to help an agent answer questions. Graph databases as products are not compared"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 3
disagreement: "One study finds the standard graph method worse than plain search, others find graphs better on multi-step questions. See What is known"
---
# Knowledge graphs

When storing facts as linked items helps an agent, and when it does not.

## Short answer

Do not start with a graph. Plain search with an agent that may search again answers most questions for much less work. A graph earns its place when questions join several facts, the collection is stable, and many questions share the cost of building it. Keep the original text searchable beside the graph, because graphs built by a model leave facts out.

## What is known

- Graphs help most on questions that need several steps of reasoning, and least on questions about one detail. ([RAG or GraphRAG](../../sources/papers/2502.11371.md))
- An agent that searches in rounds closes much of the gap between plain search and graphs. What remains is on multi-step questions, where graphs also give steadier results. ([RAGSearch](../../sources/papers/2604.09666.md))
- Graphs built by a model are incomplete. In two public test sets only about 65% of the items in the answers were in the graph. ([RAG or GraphRAG](../../sources/papers/2502.11371.md))
- Building costs more. The strongest graph method in one study used 1.5 to 2.75 times as many tokens for its index as a simpler entity index. ([UnWeaver](../../sources/papers/2603.29875.md))
- The same study found the standard graph method worse than plain vector search from start to finish. ([UnWeaver](../../sources/papers/2603.29875.md))
- Combining both methods gave up to 6.4% over the better one alone on one test set. ([RAG or GraphRAG](../../sources/papers/2502.11371.md))

## Approaches compared

| Approach | Good for | Weak point | Evidence |
|---|---|---|---|
| No graph, agent searches in rounds | Most questions | More tokens for each question | [RAGSearch](../../sources/papers/2604.09666.md) |
| Entity index, no links | Finding all text about one thing | One study, by its authors | [UnWeaver](../../sources/papers/2603.29875.md) |
| Full graph beside the text | Multi-step questions, overviews | Cost to build, missing facts | [RAG or GraphRAG](../../sources/papers/2502.11371.md), [RAGSearch](../../sources/papers/2604.09666.md) |

## Best choice for each type of job

Default: **no graph**. Use plain search, as described in [retrieval](../retrieval-and-rag/overview.md).

Choose a graph beside the text when questions often join three or more facts, the facts change slowly, and someone will check what the graph holds. If you already have a trusted graph, such as a product or parts catalogue, use it as a tool. That last point is our reasoning. The studies here tested graphs built from text by a model, not ones kept by people.

## Practical examples

Nothing yet.

## Open questions

- Which graph database suits agents, and does a separate one beat a table in the database you have?
- How much work is it to keep a graph correct as documents change?
- Do graphs kept by people help agents more than graphs built by a model?

## Where to look next

- [LLM Agents for Financial Knowledge Graphs](https://arxiv.org/abs/2611.33584) surveys how agents build and use graphs in finance.
- [Agentic Medical Knowledge Graphs](https://aclanthology.org/2025.findings-emnlp.679.pdf) describes a graph that an agent keeps up to date for medical questions.

## Sources

- [RAG vs. GraphRAG: A Systematic Evaluation and Key Insights](../../sources/papers/2502.11371.md), grade B
- [Do We Still Need GraphRAG? Benchmarking RAG and GraphRAG for Agentic Search Systems](../../sources/papers/2604.09666.md), grade B
- [UnWeaving the knots of GraphRAG -- turns out VectorRAG is almost enough](../../sources/papers/2603.29875.md), grade B
