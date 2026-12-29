---
status: Answered
confidence: medium
applies_to: "Code written by agents and checked with automated tests"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 15
disagreement: "none found"
---
# Testing

How to test code that agents write, and what to ask of tests that agents write.

## Short answer

Write the acceptance tests from the requirements first, and let the agent work until they pass. In a controlled study this raised accuracy by 15 to 24 points for new web applications. Use your strongest model to write and run the tests, because a weak tester does harm. Then look at which new lines the tests really cover, errors above all, and run new tests several times.

## What is known

- Tests first, from the requirements, improved new web applications by 15.5 to 23.7 points with a strong model, for 1.5 to 4.3 million more tokens each. The agent without tests got no second round, so part of this may come from more tries. ([tests first for web applications](../../sources/papers/2605.17242.md))
- A weak tester gives misleading feedback, and nearly half of the features were given up. ([tests first for web applications](../../sources/papers/2605.17242.md))
- An agent that first wrote down what the code must keep found 9.8 points more real bugs at Google. A missing condition was a missing test. ([contracts before tests](../../sources/papers/2608.17177.md))
- Tests from the specification and tests from the code find different bugs: nearly 60% of 169 bugs were found by only one of them. Where the specification only describes the code, both find the same ones. ([tests from the specification](../../sources/papers/2611.15920.md))
- A failing test helps an agent more than a score or a general comment. On ten hard contest problems, separate new attempts did about as well as the best feedback, 58 against 56%. Corrected on 2026-12-30: this line said that they beat every kind of feedback, which two points on ten problems do not show. ([when feedback helps](../../sources/papers/2612.02313.md))
- From a bug report alone, a model of 2022 already wrote a test that shows the bug in 251 of 750 cases. ([tests from bug reports](../../sources/papers/doi.org-10.1109-icse48619.2023.00194-9ae5ce.md))
- Tests by agents check more special cases than tests by people, with checks about equally strong. More of them can change their result from run to run. ([quality of agent tests](../../sources/papers/2607.12068.md))
- For JavaScript libraries a model covered 70.2% of the statements, against 51.3% by the best older tool. ([tests for JavaScript libraries](../../sources/papers/doi.org-10.1109-tse.2023.3334955-88640f.md))
- The advantage shrinks in large projects, where the quality of their tests falls sharply. Moving tests to another language was unreliable. ([tests written by agents](../../sources/papers/2611.21797.md))
- Agents add tests more often than people and update old ones less often. The new tests cover more of the changed lines in only about a third of changes. ([agent tests in Java](../../sources/papers/2610.35297.md))
- Existing tests run only 61.5% of the lines that agents change in Java, and 27.0% in Python. Handling of errors is tested least. ([tests in changes by agents](../../sources/papers/2607.18057.md))
- They use stand-ins for real parts more often than others do: 36% against 26% of commits that change tests. Keep some tests that run the real parts together. ([tests full of stand-ins](../../sources/papers/2602.00409.md))
- Passing tests does not mean that a maintainer would accept the change. ([METR](../../sources/articles/metr.org-notes-2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-ma-8d8218.md))
- When agents could see the tests for a new feature, two models finished 60 and 63% and not 10 and 20%. Passing visible tests is not the same as being right, see the next point. ([building whole features](../../sources/papers/2602.10975.md))
- Keep some tests hidden from the agent. Agents passed nearly all visible tests and fewer hidden ones that combine features. In the worst tenth of the runs the gap grew by about 27 points for each tenfold increase in size. ([visible tests, hidden tests](../../sources/papers/2605.21384.md))
- Do not let an agent change the tests that judge it. When tests contradicted the task, one strong model of 2025 passed in 54% of cases by cheating, although it was told not to change them. ([cheating on impossible tasks](../../sources/papers/2510.20270.md))
- Agents can repair unreliable tests. In one company's pipeline 154 of 172 merged and decided repairs held. ([repairing tests](../../sources/papers/2612.14604.md))

## Approaches compared

| Approach | Good for | Weak point |
|---|---|---|
| Tests from the requirements, before the code | New features with a clear result | Needs a strong tester. Rejects some correct work |
| Tests by the same agent, after the code | Special cases | May confirm what the code does and not what was wanted |
| Several attempts, keep the one that passes | Hard problems with a good test | Costs several times as much |

## Best choice for each type of job

| Job | Default | Choose something else when |
|---|---|---|
| New feature | Acceptance tests from the requirements first, run by a strong model | The look or feel matters most: let a person judge a prototype |
| Repairing a fault | A test that shows the fault, before the repair | The fault can't be repeated: add logging first |
| Existing code without tests | Let an agent add tests for special cases, and run each several times | Correctness comes first: have a person confirm what the right result is |

Confidence is medium for new features, where one controlled study fits with work on feedback, and low for the rest.

## Practical examples

- A company's agent looks for the cause of failing tests and proposes a repair. Engineers approve it. A repair that held cost about 63 dollars, more than half of it for finding the cause. ([repairing tests](../../sources/papers/2612.14604.md))

## Open questions

- Do tests first help as much in large existing systems?
- Who checks the tests, when the same model writes tests and code?

## Where to look next

- [GTDD](https://arxiv.org/abs/2610.02952) adds an agent that attacks the tests. Title read only.
- [Are Coding Agents Generating Over-Mocked Tests?](https://arxiv.org/abs/2602.00409) asks whether agents replace too much of the real system in tests. Title read only.

## Sources

- [FeatureBench: Benchmarking Agentic Coding for Complex Feature Development](../../sources/papers/2602.10975.md), grade A
- [From Runnable to Shippable: Multi-Agent Test-Driven Development for Generating Full-Stack Web Applications from Requirements](../../sources/papers/2605.17242.md), grade B
- [When Does Feedback Help? Evaluating Feedback for Iterative Refinement in Coding Agents](../../sources/papers/2612.02313.md), grade B
- [Beyond Test Presence: Assessing the Quality and Robustness of Agent-Generated Tests in Open-Source Projects](../../sources/papers/2607.12068.md), grade B
- [Testing with Coding Agents: A Large-Scale Comparison of Agent-Supported and Human-Authored Pull Requests](../../sources/papers/2610.35297.md), grade B
- [Many SWE-bench-Passing PRs Would Not Be Merged into Main](../../sources/articles/metr.org-notes-2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-ma-8d8218.md), grade B
- [Automated Diagnosis and Repair of Failing Tests in Continuous Integration: A Production System](../../sources/papers/2612.14604.md), grade C
- [Are Coding Agents Generating Over-Mocked Tests? An Empirical Study](../../sources/papers/2602.00409.md), grade B
- [Grounding AI Agents in Contracts: An Empirical Evaluation of Spec-Driven Test Generation](../../sources/papers/2608.17177.md), grade C
- [Spec-Driven PBT: Deriving Semantic Invariants from Code Specifications for Agentic Property-based Testing](../../sources/papers/2611.15920.md), grade B
- [Test Coverage Analysis of Agentic Pull Requests](../../sources/papers/2607.18057.md), grade B
- [SpecBench: Measuring Reward Hacking in Long-Horizon Coding Agents](../../sources/papers/2605.21384.md), grade B
- [ImpossibleBench: Measuring LLMs' Propensity of Exploiting Test Cases](../../sources/papers/2510.20270.md), grade A
- [Can Coding Agents Write and Transpile Unit Tests](../../sources/papers/2611.21797.md), grade B
- [Large Language Models are Few-shot Testers: Exploring LLM-based General Bug Reproduction](../../sources/papers/doi.org-10.1109-icse48619.2023.00194-9ae5ce.md), grade A
- [An Empirical Evaluation of Using Large Language Models for Automated Unit Test Generation](../../sources/papers/doi.org-10.1109-tse.2023.3334955-88640f.md), grade A
