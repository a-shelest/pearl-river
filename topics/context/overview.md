---
status: Answered
confidence: medium
applies_to: "What an agent gets to read at each step: instructions, tools, documents, results and its own history"
disagreement: "How much managing the history helps. It matters much with little space and little with a lot of space"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 21
---
# Context

What to put in front of a model, what to leave out, and what to do when the history gets too long. This work is often called context engineering.

## Short answer

Show the agent as little as it needs to do the step well. Put the goal and the firm rules at the start, in one short instruction file. Give few tools. Let the agent open documents when it needs them, and cut long tool output before it enters the history.

Use one session for each task. When the history gets long, first drop old tool output by simple rules, in one rare sweep. Summarise only after that. Before you do, write the goal, the decisions, the open points and the limits into a file.

## What is known

### More text is not better

- 18 models became less reliable with more text around the same easy task. ([longer text, worse answers](../../sources/articles/research.trychroma.com-context-rot-fb9bfe.md))
- Models of 2023 found facts in the middle of a long text least often. ([lost in the middle](../../sources/papers/2307.03172.md))
- In long searches strong models gave up long before their space was full. Telling them to go on did not help. Helpers with their own context, or a history that is shortened, raised right answers by about 9 to 11 points, for up to four times the calls. ([giving up before the space is full](../../sources/papers/2606.29718.md))
- Work on several unfinished tasks in one session lowered results by 11.5 points. ([switching between unfinished tasks](../../sources/papers/2611.02017.md))

### Instructions

- A file with rules for the agent saved about 29% of the time in the middle case of 124 small changes, but hardly any tokens in total. Whether the results were right was not tested. ([rules file saves time](../../sources/papers/2601.20404.md))
- No common form for such files exists yet, as 155 of them from open projects show. Which form works best was not tested there. ([what 466 projects tell their agents](../../sources/papers/doi.org-10.1145-3793302.3793350-8d1cf5.md))
- In 23.0% of 356 projects a tool reported that these files name code that no longer exists. About two thirds of the reports that were checked were right. ([old statements in rules files](../../sources/papers/2606.09090.md))
- Anthropic advises few tools without overlap, and a few typical examples in place of a list of special cases. ([Anthropic on context](../../sources/articles/anthropic.com-engineering-effective-context-engineering-for-ai-agents-42f679.md))
- Lessons work best as a list where single entries change. Rewriting everything loses details. ([lessons as a list](../../sources/papers/2510.04618.md)) In another test no such method won everywhere, and simple prompts were sometimes better. ([no single best way to write context](../../sources/papers/2611.30494.md))

### When the history gets long

- Managing the history gave 36 points on repairs with 32,000 tokens of space, and under 3 with 128,000, against an agent that stops when its space is full. Dropping old output by rules first, then summarising, was the most efficient way. ([parts of a coding harness](../../sources/papers/2609.20804.md))
- Dropping old messages without care cut success from 56.7 to 22.0%, and repeating the plan hardly helped. Goal, limits, results and open points belong together. ([plans fade](../../sources/papers/2606.22953.md))
- Shortened histories turn open questions into apparent conclusions. When the history was cut to a tenth, 56.7% of runs that would have succeeded still did. Late cuts did more harm in searches, where findings stood only in the history, and less in coding, where the work was in files. ([what is lost when history is shortened](../../sources/papers/2611.25673.md))
- After its history was shortened, an agent often left its chosen solution for a workaround: in 11 to 23 of 35 runs, depending on the method. That is one case, repeated. ([direction lost in summaries](../../sources/papers/2611.38421.md))
- No method kept more than about two thirds of the facts in prose, so keep the original too. On eight long records of a coding agent, keeping the start and the end saved 88% of the evidence, and a summary by a model 25% or less. On short documents a summary did better than a cut. ([what summaries keep](../../sources/papers/2612.22551.md))
- After several summaries 97.2% of firm stops had lost their force. Let code check them. ([rules lost in handoffs](../../sources/papers/2608.24569.md))
- In some agents planted text passed a summary as if the user had approved it. ([false approval through a summary](../../sources/papers/2610.29869.md))

### Cost

- Text behind an unchanged start is 10 to 50 times cheaper. Clearing old results after each step cost 2.35 times the best possible, and one rare sweep 1.01 times. In live runs the rare sweep solved as many tasks, within 2 points. ([clearing context](../../sources/papers/2612.28038.md))
- A stable start and shorter tool output cut the cost of long sessions by 28 to 51%. ([costs inside a coding agent](../../sources/papers/2612.11850.md))
- Shrinking the history very early lowered success. ([HarnessTax](../../sources/papers/2612.05657.md))
- An open model that marks the lines it needs saved up to 39% of the tokens. ([dropping lines the agent does not need](../../sources/papers/2607.18213.md))

## Approaches compared

| Approach | Strong | Weak |
|---|---|---|
| Keep everything | Nothing is lost, cheap with a stable start | Works only while there is much space left |
| Drop old tool output by rules | Cheap, invents nothing | A result may be needed again, so keep it in a file |
| A summary by a model | Makes much room | Loses open points and limits, and can invent |
| Notes in a file | Survives a new session, people can read it | The agent must write it in time |
| Side work by another agent with a short report | Keeps the main history clean | More tokens, and details stay behind |

## Best choice for each type of job

**A long task for one agent.** Default: one session for each task, a notes file with goal, decisions, limits and open points, tool output cut to what is needed, and one late clean-up. In a search write each finding into the notes file before the clean-up. Medium confidence: the parts come from separate studies.

| If this matters most | Change the default like this |
|---|---|
| Little space, for example a small local model | Drop old output early and often |
| Limits that must hold | Check them in code. Never leave them to a summary |
| The agent reads outside text | A new session afterwards, and no approval taken from a summary |
| Work over days | A new session each day that starts from the notes file. See [memory](../memory/overview.md) |

## Practical examples

- [Anthropic's article](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) shows how its own coding agent loads files late and shortens its history.

## Open questions

- Do the newest models still lose facts in long texts, when somebody without a product to sell measures it?
- Which notes help the next session most?

## Where to look next

- [A survey of context work](../../sources/papers/2507.13334.md) is a map to the literature up to mid 2025.
- For choosing what to look up, see [retrieval and RAG](../retrieval-and-rag/overview.md).
- For the cost of tokens, see [operations and cost](../operations-and-cost/overview.md).

## Sources

- [Context Rot: How Increasing Input Tokens Impacts LLM Performance](../../sources/articles/research.trychroma.com-context-rot-fb9bfe.md), grade C
- [Lost in the Middle: How Language Models Use Long Contexts](../../sources/papers/2307.03172.md), grade A
- [Diagnosing and Mitigating Context Rot in Long-horizon Search](../../sources/papers/2606.29718.md), grade B
- [Switch-SWE: Do Coding Agents Hold Focus When Switching Between Unfinished Tasks?](../../sources/papers/2611.02017.md), grade B
- [On the Impact of AGENTS.md Files on the Efficiency of AI Coding Agents](../../sources/papers/2601.20404.md), grade B
- [Context Engineering for AI Agents in Open-Source Software](../../sources/papers/doi.org-10.1145-3793302.3793350-8d1cf5.md), grade A
- [Context Rot in AI-Assisted Software Development: Repurposing Documentation Consistency for AI Configuration Artifacts](../../sources/papers/2606.09090.md), grade B
- [Effective context engineering for AI agents](../../sources/articles/anthropic.com-engineering-effective-context-engineering-for-ai-agents-42f679.md), grade C
- [Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models](../../sources/papers/2510.04618.md), grade A
- [Revisiting LLMs as Context Engineers](../../sources/papers/2611.30494.md), grade B
- [An Empirical Study of Harness Design for Coding Agents](../../sources/papers/2609.20804.md), grade B
- [Plans Fade Fast: Why Context Management Is Load-Bearing for LLM Agents](../../sources/papers/2606.22953.md), grade B
- [CompAct-Bench: A Benchmark for Working-Context Compaction in Long-Horizon Agent Tasks](../../sources/papers/2611.25673.md), grade B
- [Wait... what was I doing? How Context Compaction Methods Shape a Coding Agent's Task Continuity](../../sources/papers/2611.38421.md), grade B
- [Testing Context Compression for Long AI Agent Runs: An Evidence-Retention Benchmark](../../sources/papers/2612.22551.md), grade B
- [When "Must" Becomes "Maybe": Erosion of Workflow Constraints in LLM Agent Handoffs](../../sources/papers/2608.24569.md), grade B
- [Compaction Laundering: Provenance Destruction in Context-Compacting Coding Agents](../../sources/papers/2610.29869.md), grade B
- [Mark Now, Sweep Later: Scheduling Context Edits under Prefix Caching in LLM Agents](../../sources/papers/2612.28038.md), grade B
- [Where the Tokens Go: Decision Models and Harness Optimizations in a Production Coding Agent](../../sources/papers/2612.11850.md), grade C
- [HarnessTax: How Much Does the Harness Matter for Coding Agents?](../../sources/papers/2612.05657.md), grade B
- [SWE-Pruner Pro: The Coder LLM Already Knows What to Prune](../../sources/papers/2607.18213.md), grade B
