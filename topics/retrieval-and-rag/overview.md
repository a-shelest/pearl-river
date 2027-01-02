---
status: Answered
confidence: medium
applies_to: "Finding facts in your own documents to answer questions. Memory of past conversations has its own page"
tested: no
reviewed: "2027-01-01"
next_review: "2027-04-01"
independent_sources: 29
disagreement: "Sources differ on how much graphs add. See What is known"
---
# Retrieval and RAG

How agents find and use outside information, such as your documents, at the moment they need it.

## Short answer

Start with plain vector search over simply split text, inside a fixed pipeline: decide whether to search, rewrite the question, search, reorder the results, answer. Let an agent search in several rounds when questions vary a lot or need several facts. Add a knowledge graph only when questions join many facts and the same collection is used often enough to repay the cost of building it.

[RAG](../../glossary.md#retrieval-augmented-generation) means giving the model the right text from outside at the moment it answers.

## What is known

- An agent that controls the search is not always better than a fixed pipeline, and it costs more: 3.3 times the input tokens and 1.5 times the time on average. It wrote better search questions when these could be of any kind. It chose worse among the found texts than a fixed pipeline that sorts them again, and judged badly when to search on a fact-checking test. Final answers were not compared. Corrected on 2027-01-01: this line praised the agent for judging when to search. ([fixed or agentic RAG](../../sources/papers/2601.07711.md))
- For checking claims, neither way won clearly. The agent was ahead with one model, sometimes with two and mostly behind with a fourth, and most of the differences could be chance. More pages did not help reliably. ([checking claims with search](../../sources/papers/2612.14537.md))
- Search agents often guess the answer and then find pages that contain their guess. 92% of wrong numbers also came back in the first results. ([guessing before searching](../../sources/papers/2612.40000.md))
- A small model that judges the found texts first, and searches again when they do not fit, improved several designs. ([checking what the search found](../../sources/papers/2401.15884.md))
- Texts that look related but lack the answer do the harm, more than unrelated ones. ([the power of noise](../../sources/papers/2401.14887.md))
- During long answers, search again where the model is unsure. ([searching when unsure](../../sources/papers/2305.06983.md))
- On questions with several steps, searching after each step raised answers by up to 15 points. ([search after every thought](../../sources/papers/2212.10509.md))
- A model trained on right and wrong texts together learns to ignore the wrong ones. ([training a model for its own documents](../../sources/papers/2403.10131.md))
- Score the search and the answer separately, to see which part needs repair. ([Ragas](../../sources/papers/2309.15217.md)) A few hundred marks by people make such an automatic judge trustworthy. ([ARES](../../sources/papers/2311.09476.md)) A small model trained on 18,000 marked answers finds claims without support about as well as large ones. ([RAGTruth](../../sources/papers/2401.00396.md))
- A source behind a sentence is no proof. The best models of 2023 lacked full support in half of the cases on one set. ([answers with sources](../../sources/papers/2305.14627.md)) A small model can check every claim at one four-hundredth of the cost of GPT-4. ([a small checker of facts](../../sources/papers/2404.10774.md))
- Three real systems failed in seven ways. They could only be judged in use. ([seven ways a search system fails](../../sources/papers/2401.05856.md))
- Training a small model to search raised its results by 20 to 24% over the usual ways. ([Search-R1](../../sources/papers/2503.09516.md))
- Links in reports by research agents mostly work, but only 39 to 77% of claims are supported by the page behind them. More searching made this worse. ([links that do not prove it](../../sources/papers/2605.06635.md))
- Letting an agent search in several rounds helps plain vector search only if the agent splits the question well. One did, on five of six sets, and another made three of six worse. With a small model the best graph kept its lead on questions that join facts, 27 points of 100 before and after. Corrected on 2027-01-01: this line said that rounds narrow the gap. ([RAGSearch](../../sources/papers/2604.09666.md))
- More searches help only up to about three. Joining word search with search by meaning and sorting the hits again gained most: 9.3 points on average on one test, but only about 1 for the strongest model. ([search with a budget](../../sources/papers/doi.org-10.63317-3wfsiry9yjog-7fc908.md))
- Give the agent three tools: word search, search by meaning, and reading a passage. That beat fixed designs in one study. Most of the gain came from letting the agent search again, even with one tool. ([three search tools for the agent](../../sources/papers/2602.03442.md))
- Plain search does slightly better on questions about one fact, by about 2 points of 100, and the best graph method by about 3 on questions that need several steps. Building the graph took 41 times as long. On one test set, each solved about one question in eight that the other missed. ([RAG or GraphRAG](../../sources/papers/2502.11371.md))
- With a strong open model plain vector search was level with the best graph method: ahead on two sets and behind on two, by about 2 points of 100 or less. It was far better than the best known graph method. ([UnWeaver](../../sources/papers/2603.29875.md))
- Splitting text by meaning did not beat splitting it by size on long academic texts. ([chunking](../../sources/papers/2607.01852.md))
- For finding source files in code, plain word search is as good as search by meaning while test files are in the index. Without them most models for search by meaning lead, and joining both kinds is best: 0.55 on a scale to 1, against 0.53 and 0.43 alone. Inside an agent the choice of search tool changed little. Corrected on 2027-01-02: this line named only the added words from the first version of the paper. ([searching code by word or meaning](../../sources/papers/2611.20455.md))
- Models of 2023 used facts at the start or end of a long text best and missed those in the middle. Send few passages, with the best ones first. ([lost in the middle](../../sources/papers/2307.03172.md))
- A model trained to look things up only when needed was better at facts than one that always looks up. ([Self-RAG](../../sources/papers/2310.11511.md))
- Rewarding each good search step, and not only the answer, made search agents better on new subjects. ([training the search and not the answer](../../sources/papers/doi.org-10.1038-s41467-026-78807-z-8505bb.md))
- Checking rights only by instruction or filter leaks secret documents. The search must see only what everyone in the conversation may see. ([rights in shared search](../../sources/papers/2509.14608.md))
- Names of things stored beside each text, in an ordinary database, helped most on questions with several steps. Much of that gain came from a model that picks the passages. Shown by its makers. ([graph at question time](../../sources/papers/2606.15971.md))
- The same holds for memory of conversations: search over the raw text, with a second round, is a strong default. See [memory](../memory/overview.md). ([memory tax](../../sources/papers/2610.34073.md)) Corrected on 2026-12-30: the source named here before does not show this.

## Approaches compared

| Approach | Good for | Weak point | Evidence |
|---|---|---|---|
| Vector search in a fixed pipeline | Questions of a known kind about single facts | Misses answers spread over many documents | [fixed or agentic RAG](../../sources/papers/2601.07711.md), [RAG or GraphRAG](../../sources/papers/2502.11371.md) |
| An agent that searches in rounds | Mixed or multi-step questions | About three times the tokens, and slower | [RAGSearch](../../sources/papers/2604.09666.md), [fixed or agentic RAG](../../sources/papers/2601.07711.md) |
| Knowledge graph | Joining many facts, summaries of a whole collection | Costly to build and keep up to date, and misses facts | [RAG or GraphRAG](../../sources/papers/2502.11371.md), [RAGSearch](../../sources/papers/2604.09666.md) |
| Entity index without a graph | A middle way between the two | One study, by its authors | [UnWeaver](../../sources/papers/2603.29875.md) |

## Best choice for each type of job

Default for questions about your own documents: **vector search over simply split text in a fixed pipeline**.

Choose something else when:

- Questions vary a lot or need several facts: let an agent search in rounds, and set a limit on the number of rounds.
- Questions join many facts across a stable collection: add a graph beside the vector search, not in its place.
- Everything fits in the model's [context window](../../glossary.md#context-window) and is used rarely: put the text in directly. This is our reasoning. No source read here measured it.

The evidence is four comparisons on public question sets, one of them peer reviewed, and all reviewed critically on 2027-01-01. They agree for questions about single facts. They disagree on how much a graph brings when facts must be joined: 2 to 3 points of 100 in two studies, and 27 in a third with a small model and the best of five graphs. None of them used a company's own documents, and none compared the final answers of a fixed pipeline with those of an agent.

## Practical examples

- Customer service, law and medicine use retrieval heavily. See [customer service](../../industries/customer-service/overview.md) and [legal](../../industries/legal/overview.md).

## Open questions

- How do these methods compare on a company's own mixed documents, with tables and scans?
- When does putting everything in a long context beat searching?
- How should access rights be enforced when an agent searches for several users?
- How can answer quality be checked automatically? One common score failed to compute in 44% of cases. ([chunking](../../sources/papers/2607.01852.md))

## Where to look next

- [Questions to databases](questions-to-databases.md) covers answers from tables and not from texts.
- [Web research and reports](web-research.md) covers agents that search the web and write a report.
- [Agentic RAG survey](https://arxiv.org/abs/2501.09136) sorts the designs by control, number of agents and use of knowledge.
- [Chunking survey in IEEE Access](https://doi.org/10.1109/access.2026.3742213) reviews ways to split text in full.
- [Evaluation of RAG survey](https://arxiv.org/abs/2405.07437) lists measures and test sets for retrieval.

## Sources

- [Is Agentic RAG worth it? An experimental comparison of RAG approaches](../../sources/papers/2601.07711.md), grade B
- [Do We Still Need GraphRAG? Benchmarking RAG and GraphRAG for Agentic Search Systems](../../sources/papers/2604.09666.md), grade B
- [RAG vs. GraphRAG: A Systematic Evaluation and Key Insights](../../sources/papers/2502.11371.md), grade B
- [UnWeaving the knots of GraphRAG -- turns out VectorRAG is almost enough](../../sources/papers/2603.29875.md), grade B
- [Evaluating Chunking Strategies for Retrieval-Augmented Generation on Academic Texts](../../sources/papers/2607.01852.md), grade A
- [Harness the Memory: A Holistic Evaluation of Memory Substrates in Memory Agents](../../sources/papers/2608.15008.md), grade B
- [Beyond Hallucinated References: A Benchmark of RAG and Agentic Approaches for Claim Verification](../../sources/papers/2612.14537.md), grade B
- [A Good Hunch: Search Agents Write Part of the Answer Before They See a Result](../../sources/papers/2612.40000.md), grade B
- [Enterprise AI Must Enforce Participant-Aware Access Control](../../sources/papers/2509.14608.md), grade D
- [SAG: SQL-Retrieval Augmented Generation with Query-Time Dynamic Hyperedges](../../sources/papers/2606.15971.md), grade C
- [Lost in the Middle: How Language Models Use Long Contexts](../../sources/papers/2307.03172.md), grade A
- [Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection](../../sources/papers/2310.11511.md), grade A
- [Embeddings vs. Grep: Rethinking the Dense Advantage in Code Search](../../sources/papers/2611.20455.md), grade B
- [Cited but Not Verified: Parsing and Evaluating Source Attribution in LLM Deep Research Agents](../../sources/papers/2605.06635.md), grade B
- [Quantifying the Accuracy and Cost Impact of Design Decisions in Budget-Constrained Agentic LLM Search](../../sources/papers/doi.org-10.63317-3wfsiry9yjog-7fc908.md), grade A
- [A-RAG: Scaling Agentic Retrieval-Augmented Generation via Hierarchical Retrieval Interfaces](../../sources/papers/2602.03442.md), grade B
- [Supervising the search process produces reliable and generalizable information-seeking agents](../../sources/papers/doi.org-10.1038-s41467-026-78807-z-8505bb.md), grade A
- [Corrective Retrieval Augmented Generation](../../sources/papers/2401.15884.md), grade B
- [The Power of Noise: Redefining Retrieval for RAG Systems](../../sources/papers/2401.14887.md), grade A
- [Active Retrieval Augmented Generation](../../sources/papers/2305.06983.md), grade A
- [Ragas: Automated Evaluation of Retrieval Augmented Generation](../../sources/papers/2309.15217.md), grade C
- [ARES: An Automated Evaluation Framework for Retrieval-Augmented Generation Systems](../../sources/papers/2311.09476.md), grade A
- [RAGTruth: A Hallucination Corpus for Developing Trustworthy Retrieval-Augmented Language Models](../../sources/papers/2401.00396.md), grade A
- [Search-R1: Training LLMs to Reason and Leverage Search Engines with Reinforcement Learning](../../sources/papers/2503.09516.md), grade A
- [Interleaving Retrieval with Chain-of-Thought Reasoning for Knowledge-Intensive Multi-Step Questions](../../sources/papers/2212.10509.md), grade A
- [RAFT: Adapting Language Model to Domain Specific RAG](../../sources/papers/2403.10131.md), grade A
- [Enabling Large Language Models to Generate Text with Citations](../../sources/papers/2305.14627.md), grade A
- [MiniCheck: Efficient Fact-Checking of LLMs on Grounding Documents](../../sources/papers/2404.10774.md), grade A
- [Seven Failure Points When Engineering a Retrieval Augmented Generation System](../../sources/papers/2401.05856.md), grade A
