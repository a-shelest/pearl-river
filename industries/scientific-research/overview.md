---
status: Partial
confidence: low
applies_to: "Agents that propose experiments, run laboratory instruments or analyse data"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 4
disagreement: "none found"
---
# Scientific research

Where agents have a measured result in scientific research.

## Short answer

Let the agent propose and let the experiment decide. Agents have found useful ideas in biology and have run real instruments, but a peer-reviewed test found that leading models struggled with basic laboratory tasks and sometimes did things nobody asked for. Limit what they can do with fixed rules in code.

## What is known

- Teams of agents proposed existing drugs for new diseases, and laboratory tests on cells confirmed some. ([Robin](../../sources/papers/2505.13400.md), [Co-Scientist](../../sources/papers/2502.18864.md))
- Running a microscope, leading models of 2025 struggled with basic tasks. Good answers about materials did not mean good laboratory work. ([agents on a microscope](../../sources/papers/doi.org-10.1038-s41467-025-64105-7-16e5b2.md))
- A team of agents ran a commercial hardness tester through its normal software. Fixed rules decided whether to go on, and the model never overruled them in 113 decisions. ([nanoindentation](../../sources/papers/2612.11787.md))

## Approaches compared

Nothing yet.

## Best choice for each type of job

| Job | Default | Choose something else when |
|---|---|---|
| Finding ideas to test | An agent that searches the literature and ranks ideas, with a scientist who picks | The laboratory test is expensive: have experts rank the ideas first |
| Running instruments | An agent with a list of allowed commands and a fixed rule for stopping | The instrument has a programming interface and the steps are known: write a normal program |

Confidence is low. Each row rests on one or two systems described by their makers.

## Practical examples

- Robin's drug for an eye disease came from three steps: reading, a test in cells, and a second round based on the result. ([Robin](../../sources/papers/2505.13400.md))

## Open questions

- Do agents find better ideas than scientists do in the same time?
- How often are the ideas really new?
- Not covered yet: mathematics, physics, chemistry and social science.

## Where to look next

- [A review of large language models and autonomous agents in chemistry](https://doi.org/10.1039/d4sc03921a) maps the use of agents in chemistry. Abstract read only.
- [Do AI Scientists Know What's New?](https://arxiv.org/abs/2610.36511) tests whether agents recognise new ideas. Title read only.
- [A Survey of AI Scientists](https://arxiv.org/abs/2510.23045) lists systems for each step of research. Title read only.

## Sources

- [Robin: A multi-agent system for automating scientific discovery](../../sources/papers/2505.13400.md), grade C
- [Towards an AI co-scientist](../../sources/papers/2502.18864.md), grade C
- [Evaluating large language model agents for automation of atomic force microscopy](../../sources/papers/doi.org-10.1038-s41467-025-64105-7-16e5b2.md), grade A
- [Governed Autonomous Nanoindentation on a Commercial Instrument with Large Language Model Agents](../../sources/papers/2612.11787.md), grade B
