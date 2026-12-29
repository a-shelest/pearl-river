---
status: Partial
confidence: medium
applies_to: "Fast or low-level software: engines, network services, code close to the hardware"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 8
disagreement: "None found"
---
# Language for systems software

What to write software in when speed and memory matter.

## Short answer

Rust for new work, when the team can review it. Its compiler finds whole classes of mistakes that a person would have to find in C or C++, and its messages help an agent to correct itself. Go is the easier choice for network services that do not need the last bit of speed. Expect more attempts, and check that the compiler's messages reach the agent.

## What is known

- Checking with the compiler and handing back its messages cut the average rate of Rust code that did not compile from 65.9% to 20.7%. ([compiler feedback](../../sources/papers/2607.13921.md))
- Agents solved up to 21.2% of real tasks in 34 Rust projects, and 28.6% with help to repeat each fault. An old model was used. ([Rust tasks](../../sources/papers/doi.org-10.1145-3744916.3773108-2de739.md))
- Small problems in Rust took 7 to 57% more written tokens than in Python, depending on the model, and about as many were solved. ([languages and tokens](../../sources/papers/2607.22807.md))
- On real problems Rust was not behind. By our own sums of thirteen models it had the highest average, 70.8%, and Go the lowest, 52.9%, with a margin of about ten points. ([success by language](../../sources/articles/swebench.com-multilingual.html-f7605f.md))
- Agents can move whole programs from C to Rust. In one study all 24 compiled and 91.7% passed their tests, with a build after each part. ([whole C programs to Rust](../../sources/papers/2604.12048.md))
- Passing the known tests is not enough. Six moved programs passed all of those, but only 62 to 92% of new ones. ([interpreters from C to safe Rust](../../sources/papers/2606.27122.md))
- A translation can be slower, by up to 62.2%. Written rules and a check of speed after each change sped up 40 of 41 cases, more than a general coding agent did. ([Rust translations that got slower](../../sources/papers/2610.23044.md))
- Even so, a program that compiles can break in use, because no compiler checks settings and packages between files. ([patchwork faults](../../sources/papers/2607.08981.md))

## Approaches compared

| Language | For | Against |
|---|---|---|
| Rust | Memory mistakes are found before the program runs | More tokens and attempts, and fewer people can review it |
| Go | Simple, quick to compile, good for network services | Slower than Rust, and pauses to clear memory |
| C++ | Large amount of existing code | Memory mistakes reach real use |
| Zig | Small and simple | Young, and models have seen little of it |

The rows without a link are general knowledge of the languages, and nothing in them was measured for agents.

## Best choice for each type of job

Starting point: **Rust**, with the compiler in the agent's loop.

| If this matters most | Change the starting point like this |
|---|---|
| People who can review it | Go, if nobody on the team reads Rust well |
| A large C++ program exists | Stay, and move single parts to Rust |
| Time to the first version | Go, although agents did worst in it in two tests |

## Practical examples

Nothing yet.

## Open questions

- How do newer models do on the same Rust tasks?
- Does Rust written by agents avoid the escape hatch called unsafe?
- Our own sample in Rust and one other language, as planned

## Where to look next

- [Raw Pointers, Refined](https://arxiv.org/abs/2612.20917) is about agents that check unsafe Rust, not read yet.
- [Generative Compilation](https://arxiv.org/abs/2607.13921) explains why strict languages are hard for models.

## Sources

- [Generative Compilation: On-the-Fly Compiler Feedback as AI Generates Code](../../sources/papers/2607.13921.md), grade B
- [Evaluating and Improving Automated Repository-Level Rust Issue Resolution with LLM-based Agents](../../sources/papers/doi.org-10.1145-3744916.3773108-2de739.md), grade A
- [The Best Programming Language for Tokenmaxxing: An Investigation of Coding Agent Behavior Across Programming Languages](../../sources/papers/2607.22807.md), grade B
- [The Patchwork Problem in LLM-Generated Code](../../sources/papers/2607.08981.md), grade B
- [SWE-bench Multilingual](../../sources/articles/swebench.com-multilingual.html-f7605f.md), grade B
- [ORBIT: Guided Agentic Orchestration for Autonomous C-to-Rust Transpilation](../../sources/papers/2604.12048.md), grade B
- [Mostly Automatic Translation of Language Interpreters from C to Safe Rust](../../sources/papers/2606.27122.md), grade B
- [Where Does the Performance Go? Understanding and Recovering Performance Regressions in C-to-Rust Translation](../../sources/papers/2610.23044.md), grade B
