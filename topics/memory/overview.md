---
status: Answered
confidence: medium
applies_to: "Agents that talk with people over many sessions, or that act and write code step by step. Most tests used simulated tasks and small to middle-sized models"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 38
disagreement: "Studies differ on how much a memory system adds over plain search. See What is known"
---
# Memory

How agents store, find, update and forget what they learned.

## Short answer

Keep the raw history and search it, with a second round when the first finds too little. That plain setup beat all 11 memory systems on one well-known test and most of them on two others. While the history still fits in the prompt, just keep it there. Add more only for a job that needs it: a few short lessons for agents that act, or a graph for hard questions over long histories if you can accept longer waiting. No tested product deletes or corrects facts reliably, so do that with ordinary code.

## What is known

### Kinds of memory

- Memory is sorted by where it is kept (inside the model or in an outside store), by what it holds, and by whom it is about (the user, or the agent's own experience). What it holds can be working memory (the current task), episodic (what happened), semantic (facts) or procedural (how to do something). ([survey](../../sources/papers/2602.06052.md))
- Common names for these kinds come from one paper of 2023. ([parts of a language agent](../../sources/papers/2309.02427.md))
- The agent can manage its own memory, and move text between what it sees and a store outside. ([MemGPT](../../sources/papers/2310.08560.md))

### What helps

- Plain search over the raw history, with a second round, beat all 11 memory systems on LongMemEval, with three different models. On two other tests it beat most of them. With one round it was only about as good as the best of them. ([memory tax](../../sources/papers/2610.34073.md))
- Sellers report the opposite for their own products: 26% better marks for Mem0, and 71 against 60% right answers for Zep on very long conversations, compared with giving the model all of it. In the test by Mem0 a graph added only about 2%, and giving the model the whole conversation still scored highest, at more cost and waiting. ([Mem0](../../sources/papers/2504.19413.md), [Zep](../../sources/papers/2501.13956.md))
- A cheaper kind of structure is a note with key words and links to related notes. ([A-MEM](../../sources/papers/2502.12110.md))
- A smaller test agrees that plain word search beats search by meaning for old conversations, as long as the agent gets the hits directly and not in a file. ([word search is often enough](../../sources/papers/2605.15184.md))
- No kind of store is best for every job. Retrieving more helps with questions about long histories, and hurts agents that act step by step. ([11 stores compared](../../sources/papers/2608.15008.md))
- A comparison of four memory products agrees: the best was right in only 20.5%, and the differences were uncertain. ([four memory products](../../sources/papers/2608.13883.md))
- A graph with text search beat plain search with one round by 6 to 15 points on questions, at 10 to 30 times the waiting time. Plain search with a second round, the default here, was not in that test. For acting, short lessons from earlier runs helped most with one of three models. For writing code no store helped clearly. ([11 stores compared](../../sources/papers/2608.15008.md))
- For learning from old work, a coding agent that searches raw records as files was right in 72.5% and search by meaning in 48.5%. It takes about two minutes for each question. ([experience as files](../../sources/papers/2605.12493.md))
- A side path for each part of a long task, of which only the result is kept, beat normal agents on search and matched them on code, with a text ten times smaller. The model was trained for this. Without training it did worse than keeping the whole text, and slightly better than summaries. ([side work folded away](../../sources/papers/2510.11967.md))
- Rules for shortening that were improved after failed runs cut the text by 26 to 54% and beat other ways of shortening. ([rules for shortening learned from failures](../../sources/papers/2510.00615.md))
- Over long streams of work, stores for memory lowered cost but did not reliably raise success. Runs differed a lot. ([learning over long work](../../sources/papers/2612.10884.md))
- Finding the cause of a failure first, and testing each lesson several times before keeping it, raised results by 4.8 to 10 points together. Lessons tested once could make it worse. ([lucky runs](../../sources/papers/2612.32088.md))
- Change single entries of a growing list of lessons. Rewriting the whole text loses details. With single changes an agent finished 70.3% of the tasks in one test, with full rewrites 56.9% and without lessons 53.3%. Where nothing tells right from wrong, such lessons can also do harm. ([playbook that grows](../../sources/papers/2510.04618.md))
- Short lessons from failures as well as successes beat stored raw runs in one study. ([lessons from failures too](../../sources/papers/2509.25140.md))
- Lessons written down during practice tasks helped as early as 2023. Together with similar solved cases they raised right answers to questions from 28 to 39%. ([lessons from practice tasks](../../sources/papers/2308.10144.md))
- Meta keeps knowledge in files with tests. A correction becomes a change that must pass a set of test questions with all cases repaired before, and a person approves it. Meta gives no numbers on how right the answers are. ([Meta's second brain](../../sources/articles/engineering.fb.com-2026-09-02-ml-applications-organizational-second-brain-ai-lea-39ccb4.md))
- Finding a fact is not the same as using it. The best existing method could find the deciding detail in 57.5% of cases and acted on it correctly in 27.9%. ([DC-Bench](../../sources/papers/2612.01503.md))

### What harms

- Dropping old messages is costly. Success fell from 56.7 to 22.0% in one simulated task, and saving only the plan did not repair it. ([plans fade fast](../../sources/papers/2606.22953.md))
- A summary can lose the direction of the work. In one case that was repeated many times, a coding agent kept its chosen solution in 13 of 35 runs after the usual summary, and in all 15 runs without one. Write decisions into a file first. ([direction lost in summaries](../../sources/papers/2611.38421.md))
- A wrong record can cost more than no memory. Read first and with no test afterwards, it cut the number of solved functions by 44% and 78% for two small models. ([memory in the last place](../../sources/papers/2612.41406.md))
- Agents repeat what they did in a stored case that looks similar, so mistakes spread. Results of later tasks show which records to delete. ([agents follow their memories](../../sources/papers/doi.org-10.18653-v1-2026.acl-long.27-2df1d2.md))
- When a later event silently made a memory wrong, the best model handled 55.2% of the questions. ([memories that are out of date](../../sources/papers/2605.06527.md))
- Agents trust their own notes. In long work with easy steps 16 pairs of model and harness did 31 to 99% of the actions right. Many errors were wrong values from their own records, and agents followed a record that had been changed in secret. ([records nobody checks](../../sources/papers/2612.11030.md))
- Lessons that an agent draws from its own work often do nothing. Of seven that could be tested, two solved the problem and four had no effect. ([lessons that do not help](../../sources/papers/2610.34938.md))
- About a quarter of stored lessons were out of date after a website was changed at the places they describe. Learning the lessons again worked best. Repairing only those behind a failed run helped less, and that gain could be chance. ([old memories of changed websites](../../sources/papers/2612.11614.md))
- When one rule had changed, agents that reused an old note got all changed cases wrong and checked less than before. Tie each stored rule to its source and date. ([rules that change](../../sources/papers/2612.38409.md))
- Stored notes can turn into permission by mistake. Keep permissions outside memory. ([memory is not permission](../../sources/papers/2612.40629.md))
- No method of shortening keeps everything. None kept more than about two thirds of facts spread through prose, so keep the original too. ([what summaries keep](../../sources/papers/2612.22551.md))
- Forgetting on request mostly fails. No tested system carried out more than 1.5% of the requests completely in one test. In another, the best erased 47% of the facts. ([Bemula](../../sources/papers/2610.18052.md), [HEAMS](../../sources/papers/2611.20144.md))
- ChatGPT and Claude showed information that they were asked to forget, ignore or not store in 39 to 65% of cases. Of six memory systems, two mostly obeyed "do not store this". None reliably obeyed "forget". Naming each fact helped ChatGPT, but it then dropped related facts too. So keep sensitive facts out at the moment of writing. ([asking a memory to forget](../../sources/papers/2612.16892.md))
- Good recall can go with poor privacy. One system gave helpful answers on 95% of the privacy tasks and leaked private facts on 72%. ([HEAMS](../../sources/papers/2611.20144.md))
- A poisoned record steers later answers. Rules about what may be stored cut the share of poisoned answers from 60 to 15% in one system. ([HEAMS](../../sources/papers/2611.20144.md))
- Planted records with a trigger word worked in over 80% of cases on three agents, while normal use looked unchanged. ([AgentPoison](../../sources/papers/2407.12784.md))
- Agents that save eagerly are easier to poison: attacks worked in 67% of cases on one agent and in 34% on another. The usual defences against planted instructions do not cover this. ([ways to poison a memory](../../sources/papers/2606.04329.md))
- Comparing several related memories before acting helps, but in its makers' tests 6 to 43% of such attacks still reached their goal. ([memory that checks itself](../../sources/papers/2510.02373.md))
- Agents that learn from their own work can become less safe. Repeat the safety tests. ([agents that learn bad habits](../../sources/papers/2509.26354.md))

## Approaches compared

| Approach | Good for | Weak point | Evidence |
|---|---|---|---|
| Keep the whole history in the prompt | Short to middle-sized histories, and decisions that hang on a detail | Cost grows with length, and one test shows plain search doing better on long ones | [DC-Bench](../../sources/papers/2612.01503.md), [memory tax](../../sources/papers/2610.34073.md) |
| Search the raw history (keywords or [embeddings](../../glossary.md#embedding)) | The default for facts and past conversations | Weak at preferences that are never said directly | [memory tax](../../sources/papers/2610.34073.md) |
| Extracted facts and summaries | Small stores, and rules about what is kept | Details get lost or changed on the way | [memory tax](../../sources/papers/2610.34073.md) |
| Graph with search | Hard questions over long histories | 10 to 30 times the waiting time | [11 stores compared](../../sources/papers/2608.15008.md) |
| Short lessons from past runs | Agents that repeat a kind of task | A wrong lesson does harm, so test before trusting it | [11 stores compared](../../sources/papers/2608.15008.md), [memory in the last place](../../sources/papers/2612.41406.md) |
| Running list of deciding facts | Long tasks that outgrow the prompt | Tested by its authors only | [DC-Bench](../../sources/papers/2612.01503.md) |

## Best choice for each type of job

| Job | Default | Choose something else when |
|---|---|---|
| Remembering conversations and facts | Search over the raw history, with two rounds of searching | Private data comes first: add rules for storing and for recall. Hard questions that connect many facts: test a graph |
| Long tasks that outgrow the prompt | Keep the goal, limits, recent results and open steps together, not only the plan | The history still fits: keep all of it |
| Getting better at a repeated task | A few short lessons, compared with no memory | The task has a reliable test: try without memory first, and read a record only after a failure |

Confidence is medium for the first row, where two studies agree, and low for the others.

## Practical examples

Nothing yet. All evidence so far comes from tests and not from products in use.

## Open questions

- Does plain search still win with the largest 2026 models and in real use over months?
- How should an agent correct a fact without losing its history?
- When is it worth training a model to manage its own memory?

## Where to look next

- [Context](../context/overview.md) covers what to show the agent and how to shorten a long history.
These were not read, only their titles or abstracts.

- [DolphinBench](https://arxiv.org/abs/2609.24971) tests memory through finished work tasks and reports cost and waiting time too. It comes from the company behind Mem0.
- [MemoryArena](https://arxiv.org/abs/2602.16313) tests tasks where later steps depend on earlier sessions. Systems that do well on older tests do poorly on it.
- [AgentForgetBench](https://arxiv.org/abs/2612.33038) looks at how precisely a memory can delete.
- [Decomposing the Residue of Deletion Requests in Agent Memory](https://arxiv.org/abs/2612.41075) is about what stays behind after a deletion.

## Sources

- [A Survey of Agent Memory in the Second Half: Towards Self-Evolving and Long-Horizon Agents](../../sources/papers/2602.06052.md), grade C
- [Memory Tax: Dissecting the Net Value of Agent Memory](../../sources/papers/2610.34073.md), grade B
- [Harness the Memory: A Holistic Evaluation of Memory Substrates in Memory Agents](../../sources/papers/2608.15008.md), grade B
- [DC-Bench: Does Agent Memory Keep What Decisions Depend On?](../../sources/papers/2612.01503.md), grade B
- [Plans Fade Fast: Why Context Management Is Load-Bearing for LLM Agents](../../sources/papers/2606.22953.md), grade B
- [Memory in the Last Place: Stored Records for Coding Agents with a Bounded Net Loss](../../sources/papers/2612.41406.md), grade C
- [Can Agents Forget When Asked? A Benchmark for Memory Unlearning in LLM Agents](../../sources/papers/2610.18052.md), grade B
- [HEAMS: Holistic Evaluation of Agent Memory Systems](../../sources/papers/2611.20144.md), grade B
- [Lucky Runs or Real Lessons? Evidence-Gated Memory for Self-Improving Multimodal Agents](../../sources/papers/2612.32088.md), grade B
- [Wait... what was I doing? How Context Compaction Methods Shape a Coding Agent's Task Continuity](../../sources/papers/2611.38421.md), grade B
- [When Useful Experience Fails Silently: Applicability Boundaries and Selective Adaptation of Agent Memory in Evolving Environments](../../sources/papers/2612.38409.md), grade B
- [Memory Is Not Permission: Guarding Tool Calls Driven by Agent Long-term Memory](../../sources/papers/2612.40629.md), grade B
- [Testing Context Compression for Long AI Agent Runs: An Evidence-Retention Benchmark](../../sources/papers/2612.22551.md), grade B
- [DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?](../../sources/papers/2612.10884.md), grade B
- [MemCtrl: Do users have control over their agent's memory?](../../sources/papers/2612.16892.md), grade B
- [MemGPT: Towards LLMs as Operating Systems](../../sources/papers/2310.08560.md), grade B
- [An Organizational Second Brain: Building an AI That Learns From Experts](../../sources/articles/engineering.fb.com-2026-09-02-ml-applications-organizational-second-brain-ai-lea-39ccb4.md), grade C
- [Remembering Is Not Being Right: Long-Horizon Agents Hold State but Do Not Check It](../../sources/papers/2612.11030.md), grade B
- [How Do Coding-Agent Harnesses Self-Evolve? An Empirical Study of Retrospective Adaptation](../../sources/papers/2610.34938.md), grade B
- [When Knowledge Goes Stale: Evaluating and Repairing Externalized Knowledge in GUI Agents under Environment Drift](../../sources/papers/2612.11614.md), grade B
- [LongMemEval-V2: Evaluating Long-Term Agent Memory Toward Experienced Colleagues](../../sources/papers/2605.12493.md), grade B
- [Scaling Long-Horizon LLM Agent via Context-Folding](../../sources/papers/2510.11967.md), grade A
- [ACON: Optimizing Context Compression for Long-horizon LLM Agents](../../sources/papers/2510.00615.md), grade A
- [How Memory Management Impacts LLM Agents: An Empirical Study of Experience-Following Behavior](../../sources/papers/doi.org-10.18653-v1-2026.acl-long.27-2df1d2.md), grade A
- [STALE: Can LLM Agents Know When Their Memories Are No Longer Valid?](../../sources/papers/2605.06527.md), grade B
- [Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models](../../sources/papers/2510.04618.md), grade A
- [ReasoningBank: Scaling Agent Self-Evolving with Reasoning Memory](../../sources/papers/2509.25140.md), grade A
- [Is Grep All You Need? How Agent Harnesses Reshape Agentic Search](../../sources/papers/2605.15184.md), grade B
- [From Untrusted Input to Trusted Memory: A Systematic Study of Memory Poisoning Attacks in LLM Agents](../../sources/papers/2606.04329.md), grade B
- [Your Agent May Misevolve: Emergent Risks in Self-evolving LLM Agents](../../sources/papers/2509.26354.md), grade A
- [A-MemGuard: A Proactive Defense Framework for LLM-Based Agent Memory](../../sources/papers/2510.02373.md), grade A
- [Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory](../../sources/papers/2504.19413.md), grade C
- [Zep: A Temporal Knowledge Graph Architecture for Agent Memory](../../sources/papers/2501.13956.md), grade C
- [A-MEM: Agentic Memory for LLM Agents](../../sources/papers/2502.12110.md), grade A
- [Cognitive Architectures for Language Agents](../../sources/papers/2309.02427.md), grade D
- [ExpeL: LLM Agents Are Experiential Learners](../../sources/papers/2308.10144.md), grade A
- [AgentPoison: Red-teaming LLM Agents via Poisoning Memory or Knowledge Bases](../../sources/papers/2407.12784.md), grade A
- [MemoryLake on MemoryArena: A Matched Study of Agent Memory Backends](../../sources/papers/2608.13883.md), grade C
