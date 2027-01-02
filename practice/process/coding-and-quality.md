---
status: Answered
confidence: medium
applies_to: "Code by agents in public projects, checked with automatic tools"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 27
disagreement: "none found"
---
# Coding and code quality

What happens to code quality when agents write, and what automatic checks catch. For who should review, see [agentic software development](../../topics/agentic-software-development/overview.md).

## Short answer

Expect more code, more complex code and more warnings. Run a code checker on every change and refuse changes that add a new problem. It finds something in about one of eleven commits by AI tools, mostly in style and structure, and it does not replace tests. When an agent repeats a mistake, turn the lesson into an automatic check.

## What is known

- Code checkers found at least one new problem in 7.5 to 14.8% of commits by five AI tools. 89% of the problems were about style and structure, and the tools removed as many of these as they added. They added about 1.5 times as many security problems as they fixed. There was no comparison with people. ([debt behind the AI boom](../../sources/papers/2603.28592.md))
- 22.7% of those problems were still in the latest version. Corrected on 2026-12-30: this line said that they were never removed, but about half of all problems were less than three months old. ([debt behind the AI boom](../../sources/papers/2603.28592.md))
- After agents arrived, warnings rose by about 18%, and complexity by 35 to 43%, also in projects where the extra speed soon faded. In those projects the rise in warnings could be chance. ([impact of coding agents](../../sources/papers/2601.13597.md))
- A second comparison of projects finds the same: warnings up by 30% and complexity by 42%, mostly because there was more code. Both were followed by slower work, but the authors think that people giving up the tool also played a part. ([Cursor and speed over time](../../sources/papers/doi.org-10.1145-3793302.3793349-fd4ef4.md))
- Asking for quality at the start does not stop decay. The structure of programs that agents extended step by step got worse in 77% of runs. ([code that gets worse](../../sources/papers/2603.24755.md))
- Agents solved up to 13.1% fewer follow-up tasks on top of code by an agent than on top of code by a person, though both had passed the same tests. Length and complexity did not explain it. Changed checks of input and changed handling of errors did. ([building on agents' code](../../sources/papers/2606.21804.md))
- Of 403 changes by agents that should make code easier to read, 56.1% made the measure for easy maintenance worse. ([changes for readability](../../sources/papers/2603.13723.md))
- Projects with written rules for their AI tools saw about half the growth in complexity. The rules may not be the reason, because most were added with the agent or later. ([a few pages of Markdown](../../sources/papers/2608.25241.md))
- One expert kept a very large build under control by turning each repeated failure into a permanent check. The checks and tests became larger than the product. ([cheap code, costly judgment](../../sources/papers/2607.01087.md))
- With strong models, keep the software around the model simple: a plan and simple rules for dropping old output. The largest of four models also did better with only a command line, but another strong one then solved 23 of 100 fewer repairs. ([harness design](../../sources/papers/2609.20804.md))
- Agents do not stop by themselves when asked to improve code, and may rewrite it many times over. Name one problem and a point to stop. ([endless tidying](../../sources/papers/2610.36346.md))
- Agents rarely say that nothing needs to change. They changed code in 35 to 65% of cases where the problem had already been fixed. ([agents that act when nothing is needed](../../sources/papers/2605.07769.md))
- They also believe what they are told. Codex and a DeepSeek harness acted on 96 to 100% of false claims about the code, though the proof was mostly on their screen. One instruction to check the claim first repaired this, but after vague messages the agents then also held back on 10 to 26% of true claims. ([agents that believe false claims](../../sources/papers/2612.01056.md))
- About 11% of the code in small repairs and up to 20% in larger features was not needed by the tests. In the small repairs most of it changed what the program does. Changes by people were about the same. ([edits nobody needed](../../sources/papers/2611.34875.md))
- Cutting failed attempts out of the final change made the surplus 18 to 33% smaller with almost no loss. ([smallest change that works](../../sources/papers/2607.18161.md))
- Reports from a tool that measures quality led to 21 to 26 points more useful repairs of structure, for three to five times the tokens. In the least healthy files they broke more programs. ([repairs guided by measures](../../sources/papers/2610.33343.md))
- The style of code by agents is simple: over 90% uses only basic parts of Python. ([is agent code hard to read](../../sources/papers/2604.00299.md))
- Applications from one request need tidying. In nine that were checked, one tool repeated about 60% of its lines. ([code from builders of applications](../../sources/papers/2608.16302.md))
- Good results on single functions did not carry over to whole classes. ([code for whole classes](../../sources/papers/doi.org-10.1145-3597503.3639219-f18956.md))
- Two thirds of wrong patches came from a false belief about the code or the task, and correcting it repaired the linked fault in 89% of cases. Only about 12% of the tasks then passed, because other faults remained. Look for the wrong assumption before you ask for another try, and expect more than one. ([wrong beliefs behind wrong patches](../../sources/papers/2610.32338.md))
- Of 30 merged speed improvements by agents, 18 kept their promise when tested again. Only 11% came with a speed test. ([speed fixes tested again](../../sources/papers/2609.37985.md), [speed claims without numbers](../../sources/papers/2610.03969.md))
- Agents ignored clear requests about log messages in 67% of cases. A rule in the build works better than words. ([agents and log messages](../../sources/papers/2604.09409.md))
- Detailed messages from a type checker helped agents to repair mistakes, more than failing tests alone. ([long error messages help agents](../../sources/papers/2606.01522.md))
- Of 433 alarms from a code checker at Tencent 328 were false, at 10 to 20 minutes each. A model joined with normal program analysis removed 94 to 98% of the false ones. ([false alarms at Tencent](../../sources/papers/doi.org-10.1145-3786583.3786910-a4773d.md))
- One platform turned each accepted review comment into a written rule. In 11 sessions those mistakes did not come back, but nothing was compared. ([review comments that become rules](../../sources/papers/2607.13091.md))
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

- [Disposable Implementations](https://arxiv.org/abs/2611.04383) asks when writing code again is cheaper than maintaining it, and finds no proof yet that it is safe. Abstract read only.

## Sources

- [Debt Behind the AI Boom: A Large-Scale Empirical Study of AI-Generated Code in the Wild](../../sources/papers/2603.28592.md), grade B
- [AI IDEs or Autonomous Agents? Measuring the Impact of Coding Agents on Software Development](../../sources/papers/2601.13597.md), grade A
- [A Few Pages of Markdown: Committed AI Configuration and Lower Quality Cost after Coding-Agent Adoption](../../sources/papers/2608.25241.md), grade A
- [Cheap Code, Costly Judgment: A Case Study on Governable Agentic Software Engineering](../../sources/papers/2607.01087.md), grade C
- [An Empirical Study of Harness Design for Coding Agents](../../sources/papers/2609.20804.md), grade B
- [Rebuilding an Enterprise Software Development Lifecycle Around Coding Agents: An Industrial Experience Report from the London Specialty Insurance Market](../../sources/papers/2612.15607.md), grade C
- [Your Wish Is My Commit: Over-Compliant Refactoring in AI Coding Agents](../../sources/papers/2610.36346.md), grade B
- [Disposable Implementations: What Is Software Engineering For?](../../sources/papers/2611.04383.md), grade D
- [How Much Do Coding Agents Over-Edit, and Why? An Empirical Study of Unneeded Edits in Repository-Level Agent Patches](../../sources/papers/2611.34875.md), grade B
- [Merged, Not Measured: An Empirical Study of Performance Issues Fixed by Coding Agents](../../sources/papers/2609.37985.md), grade B
- [How Do Coding Agents Optimize Software and Report Performance Validation? A Large-Scale Empirical Study of Open-Source Pull Requests](../../sources/papers/2610.03969.md), grade B
- [Do AI Coding Agents Log Like Humans? An Empirical Study](../../sources/papers/2604.09409.md), grade B
- [From Faulty Claims to Incorrect Patches: An Empirical Study of Task-Grounded Reasoning in Coding Agents](../../sources/papers/2610.32338.md), grade B
- [Coding Agents Don't Know When to Act](../../sources/papers/2605.07769.md), grade B
- [Proceeding After Seeing: When Coding Agents Act on Users' False Claims About the Code](../../sources/papers/2612.01056.md), grade B
- [Type-Error Ablation and AI Coding Agents](../../sources/papers/2606.01522.md), grade B
- [Self-Improving AI Coding Agents Through Accumulated Behavioral Rules: A Closed-Loop Framework](../../sources/papers/2607.13091.md), grade B
- [Speed at the Cost of Quality: How Cursor AI Increases Short-Term Velocity and Long-Term Complexity in Open-Source Projects](../../sources/papers/doi.org-10.1145-3793302.3793349-fd4ef4.md), grade A
- [SlopCodeBench: Benchmarking How Coding Agents Degrade Over Long-Horizon Iterative Tasks](../../sources/papers/2603.24755.md), grade B
- [Reducing False Positives in Static Bug Detection with LLMs: An Empirical Study in Industry](../../sources/papers/doi.org-10.1145-3786583.3786910-a4773d.md), grade A
- [Evaluating Large Language Models in Class-Level Code Generation](../../sources/papers/doi.org-10.1145-3597503.3639219-f18956.md), grade A
- [TRIM: Reducing AI-Generated CodeSlop via Agent Trajectory Minimization](../../sources/papers/2607.18161.md), grade B
- [From Cosmetic to Structural: A Paired Experiment on Metric-Guided Agentic Refactoring](../../sources/papers/2610.33343.md), grade B
- [When is Generated Code Difficult to Comprehend? Assessing AI Agent Python Code Proficiency in the Wild](../../sources/papers/2604.00299.md), grade B
- [Comparing the Quality of Code Generated by Vibe Coding Tools](../../sources/papers/2608.16302.md), grade B
- [Is Agent Code Less Maintainable Than Human Code?](../../sources/papers/2606.21804.md), grade B
- [Do AI Agents Really Improve Code Readability?](../../sources/papers/2603.13723.md), grade B
