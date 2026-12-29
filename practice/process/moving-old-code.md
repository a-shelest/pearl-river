---
status: Partial
confidence: medium
applies_to: "Agents that move old programs to a new language, framework or version, up to the end of 2026"
disagreement: "None found. Results differ a lot by the size and age of the program"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 13
---
# Moving old code

How to use agents to move a program to another language, framework or version, for example from COBOL to Java, or many projects to a new library.

## Short answer

Keep the old program as the judge. Run the old and the new version with the same inputs and compare the results, part by part. Let ordinary code decide the order of the steps, and let the model translate and repair. Start with the simple parts and keep people for the complex rules.

Do not hand over a whole program and wait. The best model passed about half of the hidden tests when it worked alone. Equal results in many tests are also not enough: one careful set of tests missed every planted mistake in rounding.

When many teams are involved, the slow part is not writing the changes. It is getting them reviewed, tested and released.

## What is known

### How good agents are

- Alone, the best of 23 models passed 55.1% of the hidden tests after moving 40 programs. On COBOL to Java three models shared the lead with 70.0%. ([moving programs to another language](../../sources/papers/2612.40054.md))
- From Visual Basic 6 to C# one try kept 92% of the behaviour of simple functions and 47% of complex ones, for about 2 to 10 dollars each. ([from Visual Basic 6 to C#](../../sources/papers/2608.28972.md))
- A climate model of 140,000 lines moved from Fortran to C++ with an agent and human review. 100 runs of each agreed statistically. ([a climate model from Fortran](../../sources/papers/2610.41313.md))
- At Google three developers made 39 moves in a year. A model started 74% of the changes, and people corrected about half of those. The developers guess that it halved the time. ([moves at Google, measured](../../sources/papers/2504.09691.md))
- Prices differ far more than results. Among the four best models one program cost about 6 to 112 dollars. ([moving programs to another language](../../sources/papers/2612.40054.md))

### What works

- Fixed steps varied less and used up to 3.5 times fewer tokens than steps chosen by the model, and passed about as many tests on average. But programs that were right in every test were more frequent when the model chose: 91 to 94%, against 87 to 91%. ([fixed steps for COBOL](../../sources/papers/2605.09894.md))
- Where an exact translator exists, start from its result and let the model improve it piece by piece, with tests after each piece. In a study from C to Rust the result passed the old tests, but only about a quarter of the unsafe parts were gone, and about 14% of the unsafe lines in the functions that these tests run. The tests reached at most 35% of the functions, so write more of them first. ([exact tool first, then safer Rust](../../sources/papers/doi.org-10.1109-tse.2025.3641486-62dce3.md))
- Messages from the compiler and differences in behaviour go back to the model until they are gone. This removed 99.4% of the unsafe lines in C programs of up to about 3,000 lines. One of 12,256 lines failed after 1,451 dollars, and the model began to simplify code to pass the tests. ([repeating C to Rust with feedback](../../sources/papers/doi.org-10.1145-3744916.3773259-7c6ae5.md))
- An agent can search for inputs that reach new parts of the old program. It reached 91.90% of the branches of a company-like one. ([tests that open closed paths](../../sources/papers/2607.28271.md))
- An explanation in plain words, written first, improved about half of the weak translations of company code. ([describe COBOL in words first](../../sources/papers/doi.org-10.1109-saner67736.2026.00050-f41f17.md))
- For library updates give the agent the supplier's guide. ([agents for library updates](../../sources/papers/doi.org-10.1109-asew67777.2025.00016-f49572.md))
- Microsoft moved 350 projects by grouping 4,036 edits into 11 kinds, so that people reviewed the kinds. After the first round 81% passed their tests, and all after three. In ten old moves all checks passed, but four results were not complete at the first try. There was no comparison with a fixed rewrite program. ([one plan for 350 projects](../../sources/papers/2612.06202.md))

### What goes wrong

- 849 tests agreed between the old and the new program. They still caught only 47.6% of 450 planted mistakes: all deleted steps in code that they ran, about half of the changed comparisons, and none in rounding or precision. ([what the tests of a COBOL move miss](../../sources/papers/2610.27272.md))
- At Bloomberg only 34.2% of the changes in one move and 10.5% in another were merged. Most of the rest got no answer. The first kind had been compiled and tested before a person saw it, but its projects were also more alike, so the cause is not proven. ([two large moves at Bloomberg](../../sources/papers/2611.05457.md))
- The source code does not show everything. Records of what really runs showed which parts and versions were in use. The team calls them essential and did not measure the gain. ([two large moves at Bloomberg](../../sources/papers/2611.05457.md))

## Approaches compared

| Approach | Strong | Weak |
|---|---|---|
| Old and new side by side, part by part, with fixed steps | Each part is proven before the next. Cheap in tokens | Needs a way to run the old program and to replace outside systems |
| One agent moves the whole program | Quick to try | About half of the behaviour is wrong or missing |
| An exact translator, then a model | The program works at every step | Exists only for some pairs of languages, and the first result is hard to read |
| Rules written down first, then a new program | A chance to drop what nobody needs | Only small trials so far. Hidden rules get lost |

## Best choice for each type of job

**Moving an old program to a new language.** Default: old and new side by side, part by part, with fixed steps and an agent for translation, repair and new test inputs. Medium confidence: the parts were tested in separate studies, and not together.

| If this matters most | Change the default like this |
|---|---|
| Money, tax or measurements | Add tests of rounding and precision by hand, and a person who knows the rules |
| A complete result at the first try | Let the model choose the steps. It needs up to 3.5 times the tokens, and the worst cases are worse |
| Low cost | Try a cheap model on a sample first. In one test it came within ten points of the best for about a seventeenth of the price |
| The old program cannot run any more | Write its rules down first, and let people who know the business fill the gaps |
| The old program works and rarely changes | Leave it, and put a clean interface in front of it |

**Changing many projects in the same way.** Default: sort the projects into kinds, write one recipe for each kind, build and test every change before a person sees it, and agree on review time with the teams first. Medium confidence, from the reports of three large companies. For a kind with about 20 projects or fewer, give the team a first draft and let it finish by hand.

## Practical examples

- [Bloomberg's report](https://arxiv.org/abs/2611.05457) shows the steps, the numbers and the lessons of two large moves.
- [IBM's product for COBOL](https://doi.org/10.1145/3786583.3786915) works out the design with exact tools first and translates afterwards.

## Open questions

- How many mistakes show up in the first year after a move by agents?
- How much time is saved in total, with tests and release, when somebody else measures it?
- Do the newest models of December 2026 change the results for whole programs?

## Where to look next

- [How Google moves code](../../sources/papers/2501.06972.md) describes four kinds of moves. Fixed tools find the places and check the result, the model writes, and review by people sets the pace.
- [First write down what the old system does](../../sources/papers/2605.18684.md) describes a free tool for reading old systems.
- For new Rust from old C or C++, see [languages for systems](../languages/systems.md).

## Sources

- [Code Migration Benchmark: Evaluating AI Models' Autonomous Code Migration Performance](../../sources/papers/2612.40054.md), grade B
- [Legacy System Modernization with Coding Agents: A Case Study](../../sources/papers/2608.28972.md), grade B
- [Migrating a Legacy Scientific Application with an AI Coding Agent: NICAM from Fortran to Kokkos](../../sources/papers/2610.41313.md), grade B
- [Migrating Code At Scale With LLMs At Google](../../sources/papers/2504.09691.md), grade B
- [Deterministic vs. LLM-Controlled Orchestration for COBOL-to-Python Modernization](../../sources/papers/2605.09894.md), grade B
- [C2SaferRust: Transforming C Projects Into Safer Rust With NeuroSymbolic Techniques](../../sources/papers/doi.org-10.1109-tse.2025.3641486-62dce3.md), grade A
- [SmartC2Rust: Iterative, Feedback-Driven C-to-Rust Translation via Large Language Models for Safety and Equivalence](../../sources/papers/doi.org-10.1145-3744916.3773259-7c6ae5.md), grade A
- [Agentic Method for Deterministic Validation of Legacy Code Migration](../../sources/papers/2607.28271.md), grade B
- [Refining LLM-Based Cobol-to-Java Translation via Natural Language Summary Augmentation](../../sources/papers/doi.org-10.1109-saner67736.2026.00050-f41f17.md), grade A
- [LLM Agents for Automated Dependency Upgrades](../../sources/papers/doi.org-10.1109-asew67777.2025.00016-f49572.md), grade B
- [Compose: Orchestrating Coding Agents for Large-Scale Multi-Repository Code Migrations](../../sources/papers/2612.06202.md), grade C
- [Certifying Repeatable Entry-Replay Witnesses for COBOL-to-Java Migration](../../sources/papers/2610.27272.md), grade B
- [Hybrid LLM-Deterministic Pipelines for Enterprise-Scale Code Migration at Bloomberg](../../sources/papers/2611.05457.md), grade C
