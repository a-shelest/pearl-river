---
status: Partial
confidence: medium
applies_to: "Code by agents in public projects, checked with automatic tools"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 8
disagreement: "none found"
---
# Coding and code quality

What happens to code quality when agents write, and what automatic checks catch. For who should review, see [agentic software development](../../topics/agentic-software-development/overview.md).

## Short answer

Expect more code, more complex code and more warnings. Run a code checker on every change and refuse changes that add a new problem. It finds something in about one of eleven commits by AI tools, mostly in style and structure, and it does not replace tests. When an agent repeats a mistake, turn the lesson into an automatic check.

## What is known

- Code checkers found at least one new problem in 7.5 to 14.8% of commits by five AI tools. 89% of the problems were about style and structure, and the tools added about 1.5 times as many security problems as they fixed. ([debt behind the AI boom](../../sources/papers/2603.28592.md))
- About a quarter of those problems were never removed. ([debt behind the AI boom](../../sources/papers/2603.28592.md))
- After agents arrived, warnings rose by about 18% and complexity by about 39%, also in projects where the extra speed soon faded. ([impact of coding agents](../../sources/papers/2601.13597.md))
- Projects with written rules for their AI tools saw about half the growth in complexity. ([a few pages of Markdown](../../sources/papers/2608.25241.md))
- One expert kept a very large build under control by turning each repeated failure into a permanent check. The checks and tests became larger than the product. ([cheap code, costly judgment](../../sources/papers/2607.01087.md))
- With strong models, simple software around the model is enough: a command line, a plan and simple rules for dropping old output. ([harness design](../../sources/papers/2609.20804.md))
- Agents do not stop by themselves when asked to improve code, and may rewrite it many times over. Name one problem and a point to stop. ([endless tidying](../../sources/papers/2610.36346.md))
- Writing a part anew from its tests is possible, but nobody has shown that doing so again and again is safe or cheap. ([disposable code](../../sources/papers/2611.04383.md))

## Approaches compared

| Check | Catches | Misses |
|---|---|---|
| Code checker (static analysis) | Style, structure, some errors and security problems | Wrong behaviour |
| Types and schemas | Mismatched data | Wrong decisions with correct data |
| Tests | Wrong behaviour that somebody thought of | What nobody thought of |
| Review by an agent or a person | Unclear design, missing cases | See the review section of [agentic software development](../../topics/agentic-software-development/overview.md) |

The first row rests on [debt behind the AI boom](../../sources/papers/2603.28592.md). The others are general knowledge of the field and not taken from a source here.

## Best choice for each type of job

| Job | Default | Choose something else when |
|---|---|---|
| Any project where agents write code | A code checker on each change, which stops new problems but accepts old ones | Correctness and security come first: add a security scanner and a review by a person |
| Rules for agents | Prefer an automatic check to a written rule | It can't be checked by a tool: write it in the instruction file |

## Practical examples

- The insurance platform in [requirements and planning](requirements-and-planning.md) used types, schemas, a rules engine and tests as its main check. ([insurance platform](../../sources/papers/2612.15607.md))

## Open questions

- Which code checker suits which language, and how many warnings are false?
- Does stopping new problems slow a team down?

## Where to look next

- [Over-Compliant Refactoring in AI Coding Agents](https://arxiv.org/abs/2610.36346) is about agents that restructure code only because they were asked. Title read only.
- [Disposable Implementations](https://arxiv.org/abs/2611.04383) asks when writing code again is cheaper than maintaining it, and finds no proof yet that it is safe. Abstract read only.

## Sources

- [Debt Behind the AI Boom: A Large-Scale Empirical Study of AI-Generated Code in the Wild](../../sources/papers/2603.28592.md), grade B
- [AI IDEs or Autonomous Agents? Measuring the Impact of Coding Agents on Software Development](../../sources/papers/2601.13597.md), grade B
- [A Few Pages of Markdown: Committed AI Configuration and Lower Quality Cost after Coding-Agent Adoption](../../sources/papers/2608.25241.md), grade B
- [Cheap Code, Costly Judgment: A Case Study on Governable Agentic Software Engineering](../../sources/papers/2607.01087.md), grade C
- [An Empirical Study of Harness Design for Coding Agents](../../sources/papers/2609.20804.md), grade B
- [Rebuilding an Enterprise Software Development Lifecycle Around Coding Agents: An Industrial Experience Report from the London Specialty Insurance Market](../../sources/papers/2612.15607.md), grade C
- [Your Wish Is My Commit: Over-Compliant Refactoring in AI Coding Agents](../../sources/papers/2610.36346.md), grade B
- [Disposable Implementations: What Is Software Engineering For?](../../sources/papers/2611.04383.md), grade D
