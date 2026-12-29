---
status: Partial
confidence: low
applies_to: "Web services that agents mostly write. The evidence comes from small exercises and one kind of program, not from maintained web services"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 14
disagreement: "none found"
---
# Language for a web API written by agents

## Short answer

Choose Python with type hints and a type checker, or TypeScript with strict types if you also write the browser part. In the tests found, agents did best in Python and well in TypeScript, and they were weakest in Go. Those tests are about repairing and testing existing code, and not about writing a new service, so confidence is low. The language that your reviewers read best still matters more than these differences.

Changed on 2026-12-28: before, TypeScript came first by judgement alone. Then tests with results for each language were found, and Python leads in them.

## What is known

- The same small problems cost GPT-5.5 about 1.3 times the tokens in Java, and 1.36 times in Rust, compared with Python. ([languages and tokens](../../sources/papers/2607.22807.md))
- One agent wrote the same small program 20 times in each language. Python cost 0.38 dollars, JavaScript 0.39, Go and Java 0.50, Rust 0.54 and TypeScript 0.62, and nearly all runs passed. A strict type checker for Python raised the cost to 0.57. ([one program in 15 set-ups](../../sources/repos/mame--ai-coding-lang-bench.md))
- In five languages the best methods got 31.0% of whole projects right, against more than 70% of single functions. ([functions, files and projects](../../sources/papers/2610.11618.md))
- Small new projects by three agents of 2025 started on a clean machine in 89.2% of cases in Python, 61.9% in JavaScript and 44.0% in Java. The projects differed between the languages. ([does the project start?](../../sources/papers/2512.22387.md))
- Agents built a working chess engine in each of 17 languages. The language still shaped the result, but the authors say that no ranking is possible. ([chess engines](../../sources/papers/2606.13763.md))
- In OCaml, which models have seen little of, 92% of one small model's failed versions did not compile. The share of solved problems hardly changed with the language for the other four models. ([languages and tokens](../../sources/papers/2607.22807.md))
- A team that relied on types, schemas and tests as its main check reports good results. It did not compare languages. ([insurance platform](../../sources/papers/2612.15607.md))
- In a test of 340 cases, agents did better in Python than on average in all twelve setups. TypeScript was best or second best with most newer agents. Go stayed below the average in all twelve. ([tests in eight languages](../../sources/papers/2609.34752.md))
- In records of thirteen models, by our own sums, Go was lowest for twelve of them, at 52.9% on average. Rust, Java, PHP, C and JavaScript with TypeScript lay between 65 and 71%, which is too close to call. ([success by language](../../sources/articles/swebench.com-multilingual.html-f7605f.md))
- In early 2025 the best agents solved about half of the Python problems in one test, against 5% in JavaScript to 23% in Java. Part of that came from harder problems. In Amazon's test of that time the lead of Python was smaller, at 20 to 24% against 5 to 16%. ([repairs in eight languages](../../sources/papers/2504.02605.md), [Amazon's test in four languages](../../sources/papers/2504.08703.md))
- In C# the same agents and models of 2025 solved 40% of tasks, against 70% of a known Python set. The tasks may differ in difficulty. ([repairs in C#](../../sources/papers/2511.02352.md))
- On 85 small tasks in C# four leading models of 2026 were right in 96.4 to 98.5%. That says nothing about whole projects. ([four models in C#](../../sources/papers/2608.22529.md))
- Checking with the compiler while the agent writes gave 3 to 11% more passed tests in C, C++ and TypeScript, most for the weakest model. Fully solved tasks did not clearly rise. ([compiler inside the agent](../../sources/papers/2605.15238.md))
- A method that only allows fitting types halved compile faults in TypeScript. ([types that guide the model](../../sources/papers/2504.09246.md))

## Approaches compared

| Language | For | Against |
|---|---|---|
| Python | Fewest tokens, best results in tests of repair | Types are optional, so more mistakes show up only when it runs, unless a type checker is part of the build |
| TypeScript | Types catch mismatched data before it runs, and one language for server and browser. Close to Python with newer agents | Few projects in the tests |
| Java | Types, mature tools for services, results close to the others | About a third more tokens in small exercises |
| Go | Simple and quick to compile. Every run of one small new program passed | Lowest results in two tests, perhaps because of harder projects |
| C# | Types, mature tools for services. Leading models got nearly all small tasks right | Agents solved 40% of real repairs, against 70% of a known Python set. The tasks may differ in difficulty |
| Rust | Strictest checks, fast | About 7 to 57% more tokens, and fewer people who can review it |

The token figures and test results are measured. The rest is general knowledge of the languages.

## Best choice for each type of job

| If this matters most | Choose |
|---|---|
| No special need | Python with a type checker in the build |
| One language for server and browser | TypeScript with strict types |
| People who can review the code | The language they read best. Review is the tight spot, see [agentic software development](../../topics/agentic-software-development/overview.md) |
| Low running cost and speed under load | Rust or Java, before Go and C#, because agents did worse in those two on repairs of real projects. None of the studies measured how fast or cheap the services run, so measure your own first |

Confidence is low. This choice should be tested in a sample, with the same service in two or three languages.

## Practical examples

Nothing yet.

## Open questions

- Does strict typing reduce faults in services written by agents?
- How do languages compare on maintenance after months of changes by agents?
- How does C# compare with other languages on tasks of the same difficulty? The one study of real projects set it only against a different set of Python tasks.
- Is Go really harder for agents, or are the projects in the tests harder?

## Where to look next

- [FeatureLoop](https://arxiv.org/abs/2610.35488) tests agents on changing requirements in five languages. Its abstract does not say how the languages compare.

## Sources

- [The Best Programming Language for Tokenmaxxing: An Investigation of Coding Agent Behavior Across Programming Languages](../../sources/papers/2607.22807.md), grade B
- [Do programming languages still matter to your AI coding agent teammate? Evidence at scale from chess engines](../../sources/papers/2606.13763.md), grade C
- [Rebuilding an Enterprise Software Development Lifecycle Around Coding Agents: An Industrial Experience Report from the London Specialty Insurance Market](../../sources/papers/2612.15607.md), grade C
- [Multi-SWT-Bench: A Multilingual Benchmark for Reproduction Test Generation](../../sources/papers/2609.34752.md), grade B
- [SWE-bench Multilingual](../../sources/articles/swebench.com-multilingual.html-f7605f.md), grade B
- [Multi-SWE-bench: A Multilingual Benchmark for Issue Resolving](../../sources/papers/2504.02605.md), grade B
- [SWE-PolyBench: A multi-language benchmark for repository level evaluation of coding agents](../../sources/papers/2504.08703.md), grade B
- [Trellis: Bringing Compiler-Guided Repair into Agentic Code Generation](../../sources/papers/2605.15238.md), grade B
- [Type-Constrained Code Generation with Language Models](../../sources/papers/2504.09246.md), grade B
- [SWE-Sharp-Bench: A Reproducible Benchmark for C# Software Engineering Tasks](../../sources/papers/2511.02352.md), grade B
- [AI-Generated Code Is Not Reproducible (Yet): An Empirical Study of Dependency Gaps in LLM-Based Coding Agents](../../sources/papers/2512.22387.md), grade B
- [Which Programming Language Is Best for AI Coding Agents?](../../sources/repos/mame--ai-coding-lang-bench.md), grade B
- [PolyCodeEval: Benchmarking Multilingual Code Generation from Functions to Repositories](../../sources/papers/2610.11618.md), grade B
- [Benchmarking the Titans: A Multi-Dimensional Empirical Evaluation of LLM Code Generation Quality in the .NET Ecosystem](../../sources/papers/2608.22529.md), grade B
