---
status: Answered
confidence: medium
applies_to: "Drafting, research and long legal tasks, mostly American law, up to the end of 2026"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 10
disagreement: "One trial shows large gains with an assistant, and tests show that agents seldom finish a whole task alone. The two measure different things"
---
# Legal

What agents and assistants can do in legal work, and what has been measured.

## Short answer

For drafting and analysis, use a tool that searches trusted legal sources, together with a reasoning model, and have a lawyer check all of it. In one trial such tools raised productivity by 50 to 130% in most tasks. Do not expect a finished product from an agent alone: the best model of May 2026 completed 7.1% of long legal tasks without a single miss.

## What is known

- Law students with AI produced better work in five of six tasks, 50 to 130% more productively. The tool that searched sources did not add made-up facts. ([AI-powered lawyering](../../sources/papers/doi.org-10.1177-2755323x261427048-977060.md))
- In a strict test of long tasks, the best model finished 7.1%, at about 50 dollars a task. A seller of legal software made the test. ([Harvey's legal test](../../sources/articles/harvey.ai-blog-legal-agent-benchmark-initial-results-228cd5.md))
- Other researchers ran 12,510 attempts on it. The best ordinary setup got 82.8% of single points right, and finished 11.8% of the matters without a fault. Checklists and checks for dates, numbers and sources raised single points by 7 to 14 points, about as much as a better model. ([second look at the legal test](../../sources/papers/2606.04602.md))
- By December 2026 the best model finished 31.6% of that long test, and about 76% of shorter legal tasks in a second one. ([professional work in December 2026](../../sources/articles/mercor.com-apex-dbfcb7.md))
- In early 2025 legal tools beat lawyers at questions about documents and at summaries. Lawyers were better at changing contracts. ([legal tools beside lawyers](../../sources/articles/vals.ai-vlair-1a502b.md))
- Over 1,000 court papers contain citations that do not exist. The agent that found most, 84.4% of such errors in a test, was wrong in more than half of its warnings. ([made-up citations in court](../../sources/papers/2606.21155.md))
- Legal agents often reach the right answer with wrong reasons or sources. Of the right answers 68% had a legal mistake on the way. ([right answers for wrong reasons in law](../../sources/papers/2609.09754.md))
- Legal search tools made up or misstated something in 17 to 33% of answers in 2024, and GPT-4 without search in 43%, although their makers had promised the opposite. ([legal search tools that make things up](../../sources/papers/doi.org-10.1111-jels.12413-41dbc7.md))
- General chat models of 2023 made up legal facts in at least 58% of answers about court cases. ([made-up law](../../sources/papers/doi.org-10.1093-jla-laae003-08d7d3.md))
- In the USA more people go to court without a lawyer, and the jobs of lawyers have not clearly moved. ([AI and law firms](../../sources/papers/2611.23354.md))

## Approaches compared

| Approach | Result | Limit |
|---|---|---|
| A person with an assistant that searches sources | Better and faster in five of six tasks | Students, not practising lawyers |
| Tools beside lawyers, task by task | Tools better at questions and summaries, lawyers at changing contracts | February 2025, tasks chosen by the sellers |
| An agent alone on a whole matter | Most points right, few matters complete | Every miss needs a lawyer to find it |

## Best choice for each type of job

| Job | Default | Choose something else when |
|---|---|---|
| Drafting and research | An assistant that searches trusted sources, with a lawyer who checks | The matter is confidential and the tool stores data: use one on your own systems |
| Citations | A program or a person looks up each one in the official source | Never leave this to a second model |
| Long files | An agent that prepares, with checks for dates, numbers and sources in code | There is no time to check: do not use an agent |

## Practical examples

- The authors of the second study turned failures into better checklists and tools, as a law firm does after each matter. ([second look at the legal test](../../sources/papers/2606.04602.md))

## Open questions

- What happens with practising lawyers and real cases?
- Who is responsible for a matter that an agent handled?

## Where to look next

- [Legal Agent Benchmark at Mercor](https://www.mercor.com/apex/partner-benchmarks/harvey-lab-leaderboard/) shows newer results on the same test.
- [Law-Following AI](https://doi.org/10.2139/ssrn.5242643) argues that agents themselves should be built to obey the law. Title read only.

## Sources

- [AI-Powered Lawyering: AI Reasoning Models, Retrieval Augmented Generation, and the Future of Legal Practice](../../sources/papers/doi.org-10.1177-2755323x261427048-977060.md), grade A
- [Harvey: Initial Results on Legal Agent Benchmark](../../sources/articles/harvey.ai-blog-legal-agent-benchmark-initial-results-228cd5.md), grade C
- [Parthenon Law: A Self-Evolving Legal-Agent Framework](../../sources/papers/2606.04602.md), grade B
- [AI, Specialization, and the Organization of Knowledge Work: Evidence from Legal Services](../../sources/papers/2611.23354.md), grade B
- [Vals Legal AI Report](../../sources/articles/vals.ai-vlair-1a502b.md), grade B
- [Who Checks the Citations? Benchmarking Legal Hallucination Detection](../../sources/papers/2606.21155.md), grade B
- [LexAgentHallu: A Hierarchical Benchmark for Profiling Hallucinations in Legal Agents](../../sources/papers/2609.09754.md), grade A
- [APEX Benchmarks: AI Productivity Index Leaderboards](../../sources/articles/mercor.com-apex-dbfcb7.md), grade B
- [Hallucination‐Free? Assessing the Reliability of Leading AI Legal Research Tools](../../sources/papers/doi.org-10.1111-jels.12413-41dbc7.md), grade A
- [Large Legal Fictions: Profiling Legal Hallucinations in Large Language Models](../../sources/papers/doi.org-10.1093-jla-laae003-08d7d3.md), grade A
