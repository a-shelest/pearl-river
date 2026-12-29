---
status: Partial
confidence: medium
applies_to: "New business applications by small and middle-sized teams. The evidence on modules and services is older than most use of agents"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 14
disagreement: "None found"
---
# Architecture

How to divide an application so that people and agents can change it safely.

## Short answer

Build one program with strict modules, and split off a service only when you can name the reason, such as a part that must grow or be released by itself. Tell the agent which structure you want in a few concrete rules, and let the build fail when a rule is broken. Keep files small, for which there is only indirect evidence. Written rules alone fade during long sessions.

## What is known

### One program or many services

- Four known teams went back from many services to one program. The reasons were cost, complexity, scaling, speed and organization. They told mostly of gains, and nobody counted how many teams stayed with services. The cases are from 2018 to 2023 and none is about a new application. ([back to one program](../../sources/papers/doi.org-10.3390-electronics13081452-8a5d63.md))
- One program with strict modules is seen by practitioners as another way, or as a step before services. ([one program in modules](../../sources/papers/doi.org-10.1145-3643657.3643911-445620.md))
- Agents find it hard to speed up systems made of many services. The best setup won back 42.0% of planted slowness, mostly because agents missed the real tight spot. ([slow services made faster](../../sources/papers/2610.29695.md))
- Setup code by agents is as clean as that of people in one measure, but their changes are four times larger. More services mean more of it. ([infrastructure pull requests](../../sources/papers/2610.34613.md))
- With one system spread over 46 repositories, short descriptions of each repository, folder and file helped more to find a fault than searching the code: the right file was in the first ten in 82%. ([finding faults across 46 repositories](../../sources/papers/2512.05908.md))

### Keeping the structure

- A few design rules in the request gave most of the gain in structure in a test with small programs. ([design rules in the request](../../sources/papers/doi.org-10.32604-cmc.2026.086004-b40fba.md))
- In a nine-month build with agents, 89% of rules were kept at the start of a session and 45% in steps 41 to 60. Checks in the build stopped 41 of 128 tasks, and clear messages let the agent repair 38 of them within two tries. Without the detail in the messages it repaired 7 of 32 at the first try and not 24. It is one project without a fair comparison. ([nine-month build](../../sources/papers/doi.org-10.5281-zenodo.23134431-12cc38.md))
- Faults between files, such as a missing setting or two parts that do not match, pass types and tests. In a test with two models of 2024, about one in eight pieces of code had such a fault. ([patchwork faults](../../sources/papers/2607.08981.md))
- Reviews by agents used 3.5 to 6.1% fewer tokens for each point that the files scored higher on a measure of tidy code. The better files were also much shorter, and the study cannot tell which of the two matters. One author works for the seller of the measure. ([cost of unhealthy code](../../sources/papers/2610.21914.md))
- Agents are worst at keeping dependencies in order: 4.3% of such cases were solved. Of all results 13.3% passed every test and still broke the structure. ([structure that lasts](../../sources/papers/2603.27745.md))
- Large clean-ups over about eleven files are hard: the best model did 41.2% of them. ([large clean-ups of code](../../sources/papers/2608.09802.md))
- When agents act on a review comment about structure, 48.1% of the changes that pass all tests are turned down by at least one of three models that judge them. At least two of the three turn down 22.6%. Corrected on 2026-12-30: this line said that all of the 48.1% were not what the reviewer asked for. ([acting on review comments](../../sources/papers/2612.07307.md))
- Meta says, without a measurement, that it gained most by making the code simpler, and by letting the agent look at the real state of the app. ([Meta builds an app with agents](../../sources/articles/engineering.fb.com-2026-10-15-ml-applications-how-meta-built-forum-ai-native-eng-ec94dd.md))

### ACID and SOLID

- Models were poor at finding code that breaks SOLID rules, above all when the code was complex. The models tested are old. ([finding SOLID faults](../../sources/papers/doi.org-10.1109-ase63991.2025.00350-6d7bca.md))

## Approaches compared

| Approach | Good for | Avoid when |
|---|---|---|
| One program with strict modules | Most new applications | Parts need very different scaling, or separate teams must release alone |
| Several services | Several teams, or parts with very different load | One small team would run them all |
| Micro frontends | Large companies with many front-end teams | One team owns the page |
| Functions on events | Small, separate jobs | The logic is one connected whole |

The table is general knowledge, supported in part by the notes above.

Our own view on ACID, without a source: it is a promise of the database, so choosing PostgreSQL settles most of it. What remains is to put the right steps into one transaction, and that needs judgement and tests. See [databases](../cloud/databases.md).

## Best choice for each type of job

**A new business application.** Default: one program with strict modules, and design rules that the build enforces. Medium confidence, and lower for the claim that it suits agents.

| If this matters most | Change the default like this |
|---|---|
| Several teams that must release alone | Services along the borders of the teams |
| Build and test speed | Build and test only the modules that changed |
| Freedom to change later | Clear interfaces between modules, so that one can become a service |

## Practical examples

- The [nine-month build](../../sources/papers/doi.org-10.5281-zenodo.23134431-12cc38.md) turned rules of design into checks that explain the repair to the agent.

## Open questions

- Do agents work better on one program with modules, or on many services? They struggle to speed up many services, but no sound study compared the two. One [open test](../../sources/repos/vishalmysore--modulithbench.md) asks this question, but agents grade themselves in it.
- Which tools enforce the borders between modules best in each language?

## Where to look next

- [Microskill Architecture](https://arxiv.org/abs/2606.05720) is a proposal to split work for agents, not read yet.
- [Microservices, by Martin Fowler](https://martinfowler.com/microservices/) collects guides, with the advice to begin with one program.

## Sources

- [From Microservice to Monolith: A Multivocal Literature Review](../../sources/papers/doi.org-10.3390-electronics13081452-8a5d63.md), grade B
- [Modular Monolith: Is This the Trend in Software Architecture?](../../sources/papers/doi.org-10.1145-3643657.3643911-445620.md), grade A
- [Do AI Coding Agents Write Infrastructure as Code Like Humans? An Empirical Study of GitHub Pull Requests](../../sources/papers/2610.34613.md), grade B
- [From Prompts to Patterns: How Architectural Constraints Improve LLM-Generated Code](../../sources/papers/doi.org-10.32604-cmc.2026.086004-b40fba.md), grade A
- [Failure Modes of Autonomous Coding Agents: Architectural Drift, Rule Adherence, and 100B-Token Telemetry](../../sources/papers/doi.org-10.5281-zenodo.23134431-12cc38.md), grade C
- [The Patchwork Problem in LLM-Generated Code](../../sources/papers/2607.08981.md), grade B
- [CodeHealth Predicts the Token Cost of Agentic Code Review: A Pre-Registered Study of 465 Agent-Authored Pull Requests](../../sources/papers/2610.21914.md), grade B
- [Are We SOLID Yet? An Empirical Study on Prompting LLMs to Detect Design Principle Violations](../../sources/papers/doi.org-10.1109-ase63991.2025.00350-6d7bca.md), grade A
- [Needle in the Repo: A Benchmark for Maintainability in AI-Generated Repository Edits](../../sources/papers/2603.27745.md), grade B
- [How Meta Built Forum With AI-Native Engineering](../../sources/articles/engineering.fb.com-2026-10-15-ml-applications-how-meta-built-forum-ai-native-eng-ec94dd.md), grade C
- [Natural Language Summarization Enables Multi-Repository Bug Localization by LLMs in Microservice Architectures](../../sources/papers/2512.05908.md), grade B
- [SWE-Bench ProMax: Benchmarking Agents on Large-Scale Multilingual Code Refactoring](../../sources/papers/2608.09802.md), grade A
- [GoodCodeBench: Evaluating Repository-Level Maintainability Agents from Real Code Reviews](../../sources/papers/2612.07307.md), grade B
- [Benchmarking Coding Agents for System-Level Performance Optimization](../../sources/papers/2610.29695.md), grade B
