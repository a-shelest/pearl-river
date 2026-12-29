---
status: Answered
confidence: medium
applies_to: "Agents that search the web and write a report with sources, up to the end of 2026"
disagreement: "None found. Tests agree that reports look better than they are"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 17
---
# Web research and reports

How to use agents that search the web for minutes or hours and write a report with sources, often called deep research.

## Short answer

Use a research agent for a first draft and a list of sources, not for the final word. Even the best one in a test from late 2026 met about two thirds of what experts wanted. The reports look complete, so what is missing or wrong is easy to overlook.

Write down what you want to decide with the report, and let the agent ask one or two questions before it starts. Leave out pages that anybody can write if money or health depends on the answer. Then test every link with a small program, open the source for each claim that matters, and ask in a second request for the best case against the answer.

## What is known

### How good the reports are

- On everyday and work questions written by hired people, the best of twelve agents reached 63.4% of the points that experts had set, weighted by importance. The second reached 56.1%, and the others stayed below 50%. ([research for daily life and work](../../sources/papers/2610.18092.md))
- Against articles by experts, the strongest agents met fewer than half of 9,430 points. ([reports against expert articles](../../sources/papers/2601.08536.md))
- Leading agents met under 68% of the points of another test. About half of the losses came from wishes that nobody had spelled out and from facts that were not joined. ([what experts expect in a report](../../sources/papers/2511.07685.md))
- Long lists are much harder. The best system reached 0.363 of 1 when it had to collect many records with a source for each. ([collecting long lists from the web](../../sources/papers/2608.14747.md))
- They stay behind good Wikipedia articles, in writing and in facts. ([agents against good Wikipedia articles](../../sources/papers/2602.01590.md))

### Sources

- Only 39 to 77% of claims were supported by the source beside them, although over 94% of links worked. ([links that do not support the claim](../../sources/papers/2605.06635.md))
- Another test found 3 to 13% of links that had probably never existed. Of two research agents one was the worst of all and one among the better ones. A tool that tests links while the agent writes left 0.5 to 2.4% dead or probably invented, and 10 to 20% that no program could judge. A weak model ignored the warnings, so let code remove bad links. Corrected on 2026-12-30: the line said below 1%, which holds for two of three models. ([links that never existed](../../sources/papers/2604.03173.md))
- With 150 uses of tools in place of 2, support by the sources fell by 22 points for one model and 62 for another. ([links that do not support the claim](../../sources/papers/2605.06635.md))
- Agents often put a guessed number in the question, and the search returns pages that agree, for 99% of right and 92% of wrong numbers. How many pages agree says more: a number on over half of them was right in 88% of cases, and one on a quarter or fewer in 51%. ([the answer in the question](../../sources/papers/2612.40000.md))
- On debated questions the answers were one-sided. ([one-sided answers with sources](../../sources/papers/2509.04499.md))
- Thirteen words added to one page by users, such as a talk on Reddit, got into 22 to 37% of reports of three open systems. Leaving out eight such sites stopped this at a very small measured loss of quality, from 4.30 to 4.26 of 5. Filters for odd text did not work. *(Corrected on 2026-12-29: the page said 38 to 51%, which counts only runs that found the page, and that no defence worked.)* ([thirteen words that change a report](../../sources/papers/2605.24245.md))
- Five false documents could steer which questions the agent asked next. ([false pages that steer the plan](../../sources/papers/2607.04718.md))

### What helps

- A chance to ask the user raised the fit with the request for all seven models. It harmed in about one task of five. The best single moment was before the start. ([asking the user during research](../../sources/papers/2601.06676.md)) Readers preferred reports from a system that asks along the way. ([steering the research on the way](../../sources/papers/2605.24266.md))
- Agents that summarise one document make few mistakes. The one that joins everything makes most of them. ([which agent spoiled the report](../../sources/papers/2608.24306.md))
- Checking a conclusion before it is accepted, and taking it back later if needed, cut hasty ones by 59.1%. It found only 3.6 points more of the insights. ([taking back early conclusions](../../sources/papers/2609.36344.md))
- Specialists judged only 60.8% of claims correctly without help, and 90.9% after three more rounds in which agents objected with evidence. Most of these claims had a small planted fault, so normal ones may be easier. No group had as many rounds without that help. ([experts who check claims](../../sources/papers/2603.05912.md))
- Models that judge such work miss about half of planted faults or more, so do not rely on them alone. They find clearly more when they check piece by piece and not the whole at once. ([research judges](../../sources/papers/2605.19196.md)) Single judges often differed by over 50 of 100 points on how deep a report was. ([LiveResearchBench](../../sources/papers/2510.14240.md))
- Systems with several agents made the best presented reports, but a good look said little about whether facts and sources were right. ([LiveResearchBench](../../sources/papers/2510.14240.md))

## Approaches compared

| Approach | Strong | Weak |
|---|---|---|
| A ready research product | No set-up, many sources | You cannot choose the pages, and nobody checked the claims |
| Your own agent with chosen sources | Fewer false pages, same sources each time | Work to build, and it misses what lies outside |
| A normal search and a person who reads | Best judgement of sources | Slow, and people also miss much |
| Several agents, one for each part | Broad questions | Mistakes gather where the parts are joined |

## Best choice for each type of job

**A report to prepare a decision.** Default: a research agent for the draft, a program that tests all links, and a person who opens the sources of the claims that carry the decision. Medium confidence: each step was tested, and not the whole together.

| If this matters most | Change the default like this |
|---|---|
| Health, law or money | Only chosen sources, and a specialist who judges each important claim with the case against it |
| A long list of facts | Small parts with a fixed form for each record, and a count of what is missing |
| The question changes on the way | An agent that stops and asks at each larger step |
| The same report every week | A fixed workflow with fixed sources, as in [workflows](../workflows-and-orchestration/overview.md) |

## Practical examples

- [A frozen copy of the web](../../sources/papers/2506.06287.md) lets you compare agents fairly over time.

## Open questions

- How much time do people save when they also check the sources?
- Do reports with checked sources lead to better decisions?

## Where to look next

- [DeepResearch Bench](../../sources/papers/2506.11763.md) and [LiveResearchBench](../../sources/papers/2510.14240.md) are the best known open tests.
- For attacks through web pages, see [safety and security](../safety-and-security/overview.md).
- For agents that do science and not only reading, see [scientific research](../../industries/scientific-research/overview.md).

## Sources

- [LifeSearch: Benchmarking Deep Research Agents for Real-World Life and Productivity](../../sources/papers/2610.18092.md), grade B
- [DeepResearch Bench II: Diagnosing Deep Research Agents via Rubrics from Expert Reports](../../sources/papers/2601.08536.md), grade B
- [ResearchRubrics: A Benchmark of Prompts and Rubrics For Evaluating Deep Research Agents](../../sources/papers/2511.07685.md), grade A
- [WANDR: A Benchmark for Wide and Deep Research](../../sources/papers/2608.14747.md), grade C
- [Wiki Live Challenge: Challenging Deep Research Agents with Expert-Level Wikipedia Articles](../../sources/papers/2602.01590.md), grade B
- [Cited but Not Verified: Parsing and Evaluating Source Attribution in LLM Deep Research Agents](../../sources/papers/2605.06635.md), grade B
- [Detecting and Correcting Reference Hallucinations in Commercial LLMs and Deep Research Agents](../../sources/papers/2604.03173.md), grade B
- [A Good Hunch: Search Agents Write Part of the Answer Before They See a Result](../../sources/papers/2612.40000.md), grade B
- [DeepTRACE: Auditing Deep Research AI Systems for Tracking Reliability Across Citations and Evidence](../../sources/papers/2509.04499.md), grade B
- [Deep-Research Agents Can Be Poisoned via User-Generated Content](../../sources/papers/2605.24245.md), grade B
- [FORGE: Research-Trajectory Hijacking Attacks on Deep Research Agents](../../sources/papers/2607.04718.md), grade B
- [IDRBench: Benchmarking the Interactive Capabilities of Deep Research Agents](../../sources/papers/2601.06676.md), grade B
- [An Interactive Paradigm for Deep Research](../../sources/papers/2605.24266.md), grade B
- [Who is the Agent to Blame? Localizing Faithfulness and Citation Mistakes in Agentic Deep Research](../../sources/papers/2608.24306.md), grade B
- [DeepRewind: Predicting and Repairing Premature Commitments in Deep Research Agents](../../sources/papers/2609.36344.md), grade B
- [DeepFact: Co-Evolving Benchmarks and Agents for Deep Research Factuality](../../sources/papers/2603.05912.md), grade B
- [Time to Reflect: Can We Trust LLM Judges for Evidence-based Research Agents?](../../sources/papers/2605.19196.md), grade B
