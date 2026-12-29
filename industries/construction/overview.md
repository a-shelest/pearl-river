---
status: Partial
confidence: low
applies_to: "Design and construction of buildings, up to the end of 2026. Nothing on work on site"
disagreement: "None found"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 8
---
# Construction and building design

Where agents help to design and build, and what has been measured.

## Short answer

Start with questions about documents and existing building models. That works well and is easy to check. Let an agent turn building rules into small programs that find mistakes early, but not give the final approval: a test shows about one wrong or incomplete answer in five. Agents cannot yet make a building model that engineers can use without repair.

## What is known

### Finding and checking

- An agent answered about 96% of 30 questions about each of three building models correctly, with a table store for properties and a graph for positions. Two open models that run on your own machines did as well as a small paid one. ([asking a building model](../../sources/papers/2605.13236.md))
- On 679 questions about fire rules a system scored 84.3%, and 80.7% on whether a part of the building meets the rule. One agent with good tools reached 75.7%. ([fire rules in building models](../../sources/papers/2606.12065.md))
- Models that write small checking programs found broken rules in a house and an office project, with 12 rules. A person had to run and repair the programs, and the gain in time was not properly measured. ([checking building rules](../../sources/papers/doi.org-10.3390-electronics14112146-1c5e0b.md))
- The builder Haskell cut a check of suppliers' documents from a week to ten minutes, according to the seller of the software. The week includes waiting, and nothing is said about missed faults. ([document checks at Haskell](../../sources/articles/procore.com-casestudies-haskell-83059d.md))

### Making models

- From laser scans the best agent fitted 96% of the surface, but none passed all engineering checks in more than 38% of 128 places. ([from a scan to a building model](../../sources/papers/2611.28197.md))
- An agent that used design software through the screen finished 32% of 25 building models, and general agents none. ([drawing buildings on the screen](../../sources/papers/2506.07217.md))
- On 85 real engineering projects, with folders of files and building codes, the best agents met 51.5% at the end of 2026. ([professional work in December 2026](../../sources/articles/mercor.com-apex-dbfcb7.md))
- For the heating of a building, agents with only data and a check had about 20% less error than agents with an expert's toolkit, and cost five times as much. ([agents that model a building's heat](../../sources/papers/2612.04629.md))

## Approaches compared

| Way to work with a building model | Result |
|---|---|
| Ask it through a table store and a graph | 96% right on 30 questions |
| Read a rule and check it | 84% right on 679 questions |
| Build it through the screen | 32% of steps finished |
| Build it with code from a scan | Looks right, but fails engineering checks in most places |

The rows come from different tests and cannot be compared exactly.

## Best choice for each type of job

This default is also in [best-fit.md](../../best-fit.md).

| Job | Default | Choose something else when |
|---|---|---|
| Finding facts and early mistakes in plans | An agent that searches the project's data and shows the place it used. Rules become programs that people can read | An official approval: a qualified person decides |

Confidence is low. Most tests are small and by the makers.

## Practical examples

- Haskell first put its project data into one standard form, then added agents. ([document checks at Haskell](../../sources/articles/procore.com-casestudies-haskell-83059d.md))

## Open questions

- Do agents lower mistakes, delay or cost in a real building project? No independent measurement was found.
- What can agents do on site, for safety or daily reports?

## Where to look next

- [Text2BIM](https://arxiv.org/abs/2408.08054) makes building models from a description, with a program that checks them. Abstract read only.
- [Test with multiple-choice questions on building models](https://arxiv.org/abs/2610.30533) can be made from your own files. Abstract read only.
- [Procore's page on its agents](https://www.procore.com/ai) lists what a large supplier sells. It was not read in full.

## Sources

- [IfcLLM: Natural Language Querying of IFC Models through Complementary Relational and Graph Representations](../../sources/papers/2605.13236.md), grade B
- [Automating Geometry-Intensive Compliance Checking in BIM: Graph-Based Semantic Reasoning Framework](../../sources/papers/2606.12065.md), grade B
- [Large Language Model-Driven Code Compliance Checking in Building Information Modeling](../../sources/papers/doi.org-10.3390-electronics14112146-1c5e0b.md), grade B
- [Procore customer story: Haskell](../../sources/articles/procore.com-casestudies-haskell-83059d.md), grade C
- [From Point Clouds to Engineering Models: Benchmarking Agentic 3D Reconstruction in the Built Environment](../../sources/papers/2611.28197.md), grade B
- [BIMgent: Towards Autonomous Building Modeling via Computer-use Agents](../../sources/papers/2506.07217.md), grade B
- [Agentic System Identification for Buildings: Two Approaches](../../sources/papers/2612.04629.md), grade B
- [APEX Benchmarks: AI Productivity Index Leaderboards](../../sources/articles/mercor.com-apex-dbfcb7.md), grade B
