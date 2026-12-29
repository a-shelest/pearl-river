---
status: Partial
confidence: low
applies_to: "Software in use that agents help to look after"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 18
disagreement: "None found"
---
# Monitoring and gardening

How to notice failures, and how to keep code, packages and documents in good order over time.

## Short answer

Give the upkeep to agents as many small, named tasks, and never as an open request to improve the code. A tool finds the problem, the agent repairs that one problem, the checks run, and a person approves. For failures in use, let an agent collect the evidence and suggest a cause, and give it a map of which service depends on which. A person decides what to change in the running system.

## What is known

### Gardening

- Agents never stopped by themselves when asked to improve code. They rewrote up to 31 times the size of the original in small programs, and less in complete projects. ([endless tidying](../../sources/papers/2610.36346.md))
- Programs by agents hide their faults. In 200 small systems at most 13.99% of failures left a clear sign, although logs were written. ([programs that hide their faults](../../sources/papers/2607.05785.md))
- A strong model with the data and a query tool found the right cause first in 65 to 77% of cases. Agents with fixed steps and roles managed 16 to 53%. ([simple design finds causes best](../../sources/papers/2610.35767.md))
- In 20 faults in real applications the best models stayed below 64.3%, and with overlapping faults the best way, which leaned on fixed rules, reached 41.3 of 100. General coding agents reached 8 to 20 there. ([faults in real applications](../../sources/papers/2610.00648.md), [faults that overlap](../../sources/papers/2609.33023.md))
- An agent that could not see locks and live data guessed the cause wrongly in all five database failures that came from things happening at the same time. ([wrong guesses about a live database](../../sources/papers/2611.17304.md))
- When an update of a package breaks something without notice, the best agent repaired 49.3% of 203 cases. ([updates that break without a word](../../sources/papers/2608.30300.md))
- Much of the tidying by agents is on the surface, such as names. The gain in structure is small but real. ([refactoring by agents](../../sources/papers/2511.04824.md))
- 22.7% of the problems that AI tools added to code were still in the latest version. ([debt behind the AI boom](../../sources/papers/2603.28592.md))
- Packages added by agents nearly always exist. More common faults are versions left open and a forgotten lockfile. ([packages by agents](../../sources/papers/doi.org-10.1109-access.2026.3764482-b6230e.md))
- Reviews by agents cost fewer tokens in tidier code, which also has shorter files. This is a link and not a proven saving. ([cost of unhealthy code](../../sources/papers/2610.21914.md))

### Failures in use

- An agent that knows which service depends on which finds the cause more often than other agents, on test systems: 74 and 73% of planted failures, against 48% for the best other agent. Simple statistical methods without a model already found 67%, some of them in under a second. ([finding causes of failures](../../sources/papers/doi.org-10.1145-3832783.3834335-f67ed4.md))
- A team of agents named the fault and its service exactly in 47.91% of 455 cases with a cheap model. ([how a fault spreads](../../sources/papers/2612.30905.md))
- An agent that starts with the alarm gives engineers at WhatsApp a first analysis in about five minutes. Among alarms whose cause was clear, it named the exact cause for 41%, pointed in the right direction for another 24% and misled for 4%. A general agent with the same model misled for 16%. ([WhatsApp's operations agent](../../sources/papers/2612.21445.md))
- ByteDance lets a rule close a case: it says what proves that a data job is repaired. In 462 of 492 cases that could be checked, the job then worked. ([proof of a repaired job](../../sources/papers/2612.10222.md))
- Only 12% of people in a supplier's survey were very confident that they would quickly notice an agent getting worse. ([LangChain survey](../../sources/articles/langchain.com-state-of-agent-engineering-7c5d29.md))
- Removing personal data from records can hide faults. With one word for every address, no mix-up of two customers was found, against 35 of 79 with full records. Use a different token for each person. ([hidden names, hidden faults](../../sources/papers/2612.23685.md))
- A company compares what its agents said with the cause that people found when they close a case. By the judgement of a model, about two thirds of the errors were evidence that was there but not used. ([learning from closed cases](../../sources/papers/2612.38007.md))

## Approaches compared

| Job | Tool finds it | Agent does | Person does |
|---|---|---|---|
| Old packages | A bot for updates | Repairs what an update breaks | Approves large steps |
| Problems in code | A code checker | Repairs one named problem | Chooses which ones matter |
| Old documents | A check that links and examples still work | Suggests the new text | Reads it |
| Failures in use | Alarms | Collects evidence and suggests a cause | Decides on the repair |

This division is our own proposal from the notes above. It was not tested as a whole.

## Best choice for each type of job

**Regular upkeep of code.** Default: small named tasks from a tool, one change each, with the usual checks. Low confidence.

| If this matters most | Change the default like this |
|---|---|
| Little time to review | Only updates that close a security hole |
| Correctness | No tidying without tests around the code first |
| An old system that few people understand | Let the agent write tests and explain first, and change nothing |

**Finding why a service fails.** Default: a simple statistical method ranks the likely services, and an agent that starts with each alarm and may only read adds its evidence and a suggested cause for the engineer on duty. Medium confidence that it helps, from companies' own measurements. Low that it can repair alone. The step with statistics was added on 2026-12-29, because it found nearly as many causes on two test systems at almost no cost.

| If this matters most | Change the default like this |
|---|---|
| Speed on small, known faults | Let the agent run a repair from an approved list that can be undone |
| Few alarms, or low cost | No agent. Send the alarm with the ranking and links to the right measures and logs |

## Practical examples

Nothing yet.

## Open questions

- Does regular upkeep by agents lower the number of failures?
- How can outdated documents be found automatically?
- How often is the cause that an agent names wrong in real use?

## Where to look next

- [Dependabot](https://docs.github.com/en/code-security/dependabot) and [Renovate](https://docs.renovatebot.com/) are two common bots for updates.
- [Google's books on reliability](https://sre.google/books/) explain alarms and learning from failures.
- [Monitoring in the cloud](../cloud/monitoring.md) helps to choose a service.

## Sources

- [Your Wish Is My Commit: Over-Compliant Refactoring in AI Coding Agents](../../sources/papers/2610.36346.md), grade B
- [Agentic Refactoring: An Empirical Study of AI Coding Agents](../../sources/papers/2511.04824.md), grade A
- [Debt Behind the AI Boom: A Large-Scale Empirical Study of AI-Generated Code in the Wild](../../sources/papers/2603.28592.md), grade B
- [Dependency Hygiene in Agent-Authored Pull Requests](../../sources/papers/doi.org-10.1109-access.2026.3764482-b6230e.md), grade A
- [CodeHealth Predicts the Token Cost of Agentic Code Review: A Pre-Registered Study of 465 Agent-Authored Pull Requests](../../sources/papers/2610.21914.md), grade B
- [GALA: Graph-Augmented LLM Agents for Root Cause Analysis and Incident Response in Microservices](../../sources/papers/doi.org-10.1145-3832783.3834335-f67ed4.md), grade A
- [2027 State of Agent Engineering](../../sources/articles/langchain.com-state-of-agent-engineering-7c5d29.md), grade C
- [When Redaction Breaks Debugging: Measuring and Mitigating Diagnostic Information Loss in LLM Agent Traces](../../sources/papers/2612.23685.md), grade B
- [Where Does the Error Live? A Three-Level Framework for Evaluating Multi-Agent Workflows in Production](../../sources/papers/2612.38007.md), grade C
- [Beyond Coding Agents: Deploying LLM Agents for Production Operations at WhatsApp](../../sources/papers/2612.21445.md), grade C
- [Can Large Language Models Generate Observability-Aware Code?](../../sources/papers/2607.05785.md), grade B
- [Free to Look, Free to Reason: Simple LLM Harnesses Outdiagnose Hand-Crafted Root Cause Analysis Agents](../../sources/papers/2610.35767.md), grade B
- [Update from Hell: Can Coding Agents Survive Hidden Breakage in Dependency Upgrades?](../../sources/papers/2608.30300.md), grade B
- [HierarchicalRCA: A Multi-Agent Framework for Joint Root-Cause Diagnosis and Fault Propagation Reconstruction](../../sources/papers/2612.30905.md), grade B
- [Building a Contract-Guided Agent for Big Data at ByteDance: Evidence, Plans, and Verified Outcomes](../../sources/papers/2612.10222.md), grade C
- [Incident-Arena: Getting agents to the last nine of reliability](../../sources/papers/2610.00648.md), grade B
- [SRE-Marathon: A Continuous, Change-Driven Benchmark for Autonomous Site Reliability Agents](../../sources/papers/2609.33023.md), grade B
- [Where LLM Agents Get Stuck Debugging Databases: Access More Than Reasoning](../../sources/papers/2611.17304.md), grade B
