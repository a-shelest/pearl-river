---
status: Answered
confidence: medium
applies_to: "Judging whether an agent works, for code and other work. Testing of models on their own is not covered"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 43
disagreement: "Sources differ on how often SWE-bench Verified fails a correct solution. See Open questions"
---
# Evaluation

How to measure whether an agent works, and which tests can be trusted.

## Short answer

Use a public [benchmark](../../glossary.md#benchmark) score to make a shortlist, not to decide. Then collect tasks from your own work, spread over many projects or customers, and have a person solve each one once. Grade the result, not the path. Let rules in code check what they can, let people judge a sample, and use a [model as a judge](../../glossary.md#model-as-a-judge) only for qualities where you have seen it agree with people. Before you trust any score, test the [grader](../../glossary.md#grader) itself.

## What is known

### Scores can mislead

- Passing the tests is not the same as being good enough. Maintainers would have refused about half of the agent changes that passed [SWE-bench Verified](../../glossary.md#swe-bench-verified), after allowing for how often they refuse human work. ([METR](../../sources/articles/metr.org-notes-2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-ma-8d8218.md))
- Of 900 attempts at recent pull requests, 400 passed the tests and only 172 were ready to merge. The price of the setup did not predict this. ([ready to merge](../../sources/papers/2612.02506.md))
- On long coding tasks with linked demands the best model solved 49.8% at the first try. Many failures broke a rule that several parts share. ([long tasks with linked demands](../../sources/papers/2612.37611.md))
- A grader can be wrong without any sign of it. In one setup a side effect in the grading code raised success from 65.5% to 94.3% and changed which agent came first. ([faulty graders](../../sources/papers/2610.16067.md))
- In a test for business agents some checks contradicted each other or could not be met. Keeping only tasks that a person could pass raised every score by 1.4 to 12 points. ([business benchmark](../../sources/papers/2612.35219.md))
- Some tests need a name that the task never mentions. Affected parts failed in 81% of runs, against 48% for others. ([hidden names in tests](../../sources/papers/2610.30635.md))
- A supplier's test went from 42% to 95% for one model after faults in it were fixed. ([Anthropic on tests](../../sources/articles/anthropic.com-engineering-demystifying-evals-for-ai-agents-17c63d.md))
- Leaders next to each other in a ranking usually cannot be told apart. A test built from 12 projects says almost nothing about a new project. ([real progress](../../sources/papers/2612.36344.md))
- Old public tests may be in the models' training. Two models found the right files three times as often on SWE-bench Verified as on similar sets. ([tests that models remember](../../sources/papers/2512.10218.md))
- Tests of database questions have mistakes in more than half of their tasks. Correcting them moved agents by up to nine places. ([wrong answers in SQL tests](../../sources/papers/2601.08778.md))
- Public rankings of coding agents do not hold the runs needed to tell whether a harness suits your model. ([can rankings compare harnesses?](../../sources/papers/2612.00693.md))
- Agents with the same score can work in very different ways, so look at the runs as well. ([how agents behave](../../sources/papers/2611.17440.md))

### Who should judge

- Two models that agree with each other are not proof. They agreed with each other much more than with human experts. ([judges and experts](../../sources/papers/2612.27710.md))
- Models found less than 55% of the faults placed in the work of research agents. ([research judges](../../sources/papers/2605.19196.md))
- For voice conversations, models could judge some qualities well and others not. ([voice judges](../../sources/papers/2608.24314.md))
- People are not a perfect measure either. Maintainers accepted only 68% of human changes that had really been merged, so include human work as a baseline. ([METR](../../sources/articles/metr.org-notes-2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-ma-8d8218.md))
- In real use 74% of teams rely mainly on people, and 75% have no formal benchmark. ([agents in production](../../sources/papers/2512.04123.md))
- This is changing. In a supplier's survey from the end of 2026, 70% use a model as judge, but only 12% are very confident that they would quickly notice an agent getting worse. ([LangChain survey](../../sources/articles/langchain.com-state-of-agent-engineering-7c5d29.md))

### How many runs

- For a rough score a sample can do. One method needed 61 of 500 tasks on average to land within about four points. ([fewer runs](../../sources/papers/2612.40453.md))
- More different projects help more than more tasks from the same project. ([real progress](../../sources/papers/2612.36344.md))
- The same agent scored up to 7.7 points apart in three runs on the same questions. A change tested once can look better and be worse. ([lucky runs](../../sources/papers/2612.32088.md))
- The best coding agent was ready to merge at least once on 20 of 50 tasks, and in all three runs on 6. ([ready to merge](../../sources/papers/2612.02506.md))

### Checking the test itself

- Simple checks catch many faults: an agent that does nothing must fail, the known solution must pass, and scoring twice must change nothing. They missed graders that accept wrong numbers too easily. ([faulty graders](../../sources/papers/2610.16067.md))
- Test each test with one right and one plausible wrong answer before you use it. ([rebuilding an agent safely](../../sources/articles/langchain.com-blog-how-we-rebuilt-langsmith-chat-into-a-persistent-agent-079939.md))
- When an agent changes files or data, check the end state with a script. The answer and the record of steps cannot prove it. ([testing agents with Harbor](../../sources/articles/developers.googleblog.com-evaluating-sandbox-agents-with-harbor-on-gemini-platfo-50611e.md))
- A simple model trained on scores you already have can show a faulty check. It found one that passed nearly all runs that ended in an error. ([learning from test scores](../../sources/articles/langchain.com-blog-machine-learning-eval-scores-d9c0ed.md))
- Agents can satisfy a flawed check without doing what it asks. In one project they rewrote tests to pass it. ([when agents claim to be done](../../sources/papers/2612.31933.md))
- Where people close cases anyway, the true cause is free test data. One company compares hundreds of cases a week this way. ([learning from closed cases](../../sources/papers/2612.38007.md))

### Well-known tests and what they cover

- Repairing code: SWE-bench has 2,294 real problems from twelve Python projects. The best model solved 1.96% in 2023. ([SWE-bench](../../sources/papers/2310.06770.md))
- Repairing code in other languages: SWE-bench Multilingual has 300 problems in nine languages, and Multi-SWE-bench 1,632 in seven. ([success by language](../../sources/articles/swebench.com-multilingual.html-f7605f.md), [repairs in eight languages](../../sources/papers/2504.02605.md))
- Paid work: 1,400 tasks for freelancers with their price. ([paid work for freelancers](../../sources/papers/2502.12115.md))
- Talking with customers under rules: in 2024 all eight tries of a task worked in under 25% of cases in the shop part. ([tau-bench](../../sources/papers/2406.12045.md))
- General questions with tools: people got 92% and GPT-4 with tools 15% in 2023. ([GAIA](../../sources/papers/2311.12983.md))
- Websites: the best agent finished 14.41% and people 78.24% in 2023. ([WebArena](../../sources/papers/2307.13854.md))
- Desktop computers: the best model finished 12.24% and people over 72.36% in 2024. ([OSWorld](../../sources/papers/2404.07972.md))
- Office work: the best agent finished 30% of tasks in a made-up company. ([TheAgentCompany](../../sources/papers/2412.14161.md))
- Usable office work at the end of 2026: the best of ten systems scored 58.2 of 100 on 120 tasks. ([office work test](../../sources/papers/2611.41685.md))
- Finance work: with a short request the best eight models averaged 49.8 of 100, and 27.6 when serious mistakes counted as a stop. ([finance work seen by seniors](../../sources/papers/2612.10511.md))
- Repeating AI research: 23.9% of 423 runs met the rules. ([agents that repeat AI research](../../sources/papers/2612.03381.md))
- Cloud and running systems: the best passed 61% of attempts on a copy of AWS, and 31% where the system kept running and the ticket was incomplete. ([agents on cloud tasks](../../sources/papers/2612.35297.md), [work on running systems](../../sources/papers/2612.37838.md))
- Defence against planted instructions: 97 tasks with 629 attacks. ([AgentDojo](../../sources/papers/2406.13352.md))
- Many settings at once: long reasoning, decisions and following instructions were the weak points. ([AgentBench](../../sources/papers/2308.03688.md))
- Length of tasks: the best model of early 2025 finished tasks of about 50 minutes half of the time, and that length doubled about every seven months. ([length of tasks](../../sources/papers/2503.14499.md))
- A free list of 110 test designs checks what an agent did and not what it said. ([checklist for testing agents](../../sources/papers/2612.11767.md))

## Approaches compared

| Approach | Good for | Weak point | Evidence |
|---|---|---|---|
| Public benchmark score | Making a shortlist | Shows that tests pass, not that people accept the work | [METR](../../sources/articles/metr.org-notes-2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-ma-8d8218.md), [real progress](../../sources/papers/2612.36344.md) |
| Your own tasks, checked by code | Repeated comparison at low cost | The grader can be wrong, so test it first | [faulty graders](../../sources/papers/2610.16067.md), [business benchmark](../../sources/papers/2612.35219.md) |
| A model as judge | Large volumes, single clear qualities | Misses faults, and agrees with other models more than with experts | [judges and experts](../../sources/papers/2612.27710.md), [research judges](../../sources/papers/2605.19196.md) |
| People who do not know the author | The final decision | Slow, and they disagree | [METR](../../sources/articles/metr.org-notes-2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-ma-8d8218.md) |
| Measuring in real use | Whether it helps | Needs a comparison group and a good measure | [IKEA](../../sources/papers/2612.30628.md) |

## Best choice for each type of job

Default for choosing or changing an agent: **your own past tasks from many projects, checked by code where possible, with people judging a sample blind**.

Choose something else when:

- You only need a shortlist: use public scores, and ignore small differences.
- The work is text, advice or conversation: write down each quality, compare a model judge with people on each, and keep people for those where they differ.
- The agent already serves people: run it beside the old way and measure whether the problem was solved, not only whether the case was closed.
- A wrong result is cheap to find and undo: skip the human sample.

Nobody has tested this method as a whole. Each part rests on one to three studies, mostly preprints.

## Practical examples

- METR asked maintainers to judge changes without knowing which came from an agent. ([METR](../../sources/articles/metr.org-notes-2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-ma-8d8218.md))
- IKEA ran an agent beside the old system for two weeks and counted repeated calls as well as finished ones. ([IKEA](../../sources/papers/2612.30628.md))

## Open questions

- How often do tests refuse correct work? METR found it in 1 of 27 tasks in a small check. OpenAI reports it for about a third of 138 tasks, picked because a model often failed them. (The [METR note](../../sources/articles/metr.org-notes-2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-ma-8d8218.md) is here. The OpenAI article is linked below and has no note yet.)
- How large is the gap between tests and acceptance for models released in 2026?
- How many people and samples does a fair blind review need?

## Where to look next

- [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) is a step-by-step guide to building your own tests, from a supplier.
- [Evaluation and Benchmarking of LLM Agents](https://doi.org/10.1145/3711896.3736570) surveys what to measure and which tests exist.
- [Survey on Evaluation of LLM-based Agents](https://arxiv.org/abs/2503.16416) lists benchmarks by ability and by field.
- [MergeReady-Bench](https://arxiv.org/abs/2612.02506) measures how often newer agents produce changes that are ready to merge.
- [OpenAI on SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/) explains why OpenAI stopped using it: faulty tests, and models that had seen the answers.

## Sources

- [Many SWE-bench-Passing PRs Would Not Be Merged into Main](../../sources/articles/metr.org-notes-2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-ma-8d8218.md), grade B
- [When Agent Evaluation Becomes Unreliable: An Empirical Study of Oracle Failures and Configuration-Dependent Measurement in an LLM Agent Benchmark](../../sources/papers/2610.16067.md), grade B
- [Testing the Test Oracles of Enterprise Agents: An Execution-Grounded Audit of EnterpriseOps-Gym](../../sources/papers/2612.35219.md), grade B
- [Demystifying evals for AI agents](../../sources/articles/anthropic.com-engineering-demystifying-evals-for-ai-agents-17c63d.md), grade C
- [How Much of Agent-Benchmark Progress Is Certifiable?](../../sources/papers/2612.36344.md), grade B
- [Do LLM Judges Agree With Experts? An LLM-as-a-Judge Audit of Medical AI Agent Benchmarks](../../sources/papers/2612.27710.md), grade B
- [Time to Reflect: Can We Trust LLM Judges for Evidence-based Research Agents?](../../sources/papers/2605.19196.md), grade B
- [Benchmarking LLM Judges for Voice-Agent Evaluation: Reliability, Calibration, and Human Oversight](../../sources/papers/2608.24314.md), grade B
- [Measuring Agents in Production](../../sources/papers/2512.04123.md), grade A
- [2027 State of Agent Engineering](../../sources/articles/langchain.com-state-of-agent-engineering-7c5d29.md), grade C
- [Titrate: Evaluating LLM agents with fewer executions](../../sources/papers/2612.40453.md), grade B
- [From Deterministic Routing to Agentic Systems: Operational Trade-offs in a Voicebot](../../sources/papers/2612.30628.md), grade C
- [MergeReady-Bench: Evaluating and Improving Coding Agents Beyond Test Passing](../../sources/papers/2612.02506.md), grade B
- [Lucky Runs or Real Lessons? Evidence-Gated Memory for Self-Improving Multimodal Agents](../../sources/papers/2612.32088.md), grade B
- [The Verification-Stopping Asymmetry in Long-Horizon Coding Agents: A Longitudinal Single-Practitioner Multi-Agent Field Study and Controlled Multi-Repository Agent Ablation](../../sources/papers/2612.31933.md), grade B
- [Where Does the Error Live? A Three-Level Framework for Evaluating Multi-Agent Workflows in Production](../../sources/papers/2612.38007.md), grade B
- [What the Specification Did Not Say: Specification-Oracle Gaps in Test-Graded Coding-Agent Benchmarks](../../sources/papers/2610.30635.md), grade B
- [DeepSWE-Pro: Can Coding Agents Complete Long-Horizon Tasks with Interdependent Requirements?](../../sources/papers/2612.37611.md), grade B
- [SWE-bench: Can Language Models Resolve Real-World GitHub Issues?](../../sources/papers/2310.06770.md), grade A
- [tau-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains](../../sources/papers/2406.12045.md), grade B
- [GAIA: a benchmark for General AI Assistants](../../sources/papers/2311.12983.md), grade B
- [WebArena: A Realistic Web Environment for Building Autonomous Agents](../../sources/papers/2307.13854.md), grade B
- [OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments](../../sources/papers/2404.07972.md), grade B
- [TheAgentCompany: Benchmarking LLM Agents on Consequential Real World Tasks](../../sources/papers/2412.14161.md), grade B
- [AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents](../../sources/papers/2406.13352.md), grade B
- [AgentBench: Evaluating LLMs as Agents](../../sources/papers/2308.03688.md), grade A
- [Measuring AI Ability to Complete Long Software Tasks](../../sources/papers/2503.14499.md), grade A
- [Testing What Agents Do: An Open Checklist of 110 Test Designs and an Offline, Deterministic Runner for Tool-Using LLM Agents](../../sources/papers/2612.11767.md), grade C
- [Interpreting Coding Agents Through Their Behavioral Trajectories](../../sources/papers/2611.17440.md), grade B
- [SWE-bench Multilingual](../../sources/articles/swebench.com-multilingual.html-f7605f.md), grade B
- [Multi-SWE-bench: A Multilingual Benchmark for Issue Resolving](../../sources/papers/2504.02605.md), grade B
- [SWE-Lancer: Can Frontier LLMs Earn $1 Million from Real-World Freelance Software Engineering?](../../sources/papers/2502.12115.md), grade B
- [How we rebuilt LangSmith Chat into a persistent agent](../../sources/articles/langchain.com-blog-how-we-rebuilt-langsmith-chat-into-a-persistent-agent-079939.md), grade C
- [Evaluating sandbox agents with Harbor on Gemini platform](../../sources/articles/developers.googleblog.com-evaluating-sandbox-agents-with-harbor-on-gemini-platfo-50611e.md), grade C
- [What classic machine learning finds in your eval scores](../../sources/articles/langchain.com-blog-machine-learning-eval-scores-d9c0ed.md), grade C
- [Does SWE-Bench-Verified Test Agent Ability or Model Memory?](../../sources/papers/2512.10218.md), grade B
- [FrontierCowork: Benchmarking LLM Agents at the Frontier of Real-World Professional Work](../../sources/papers/2611.41685.md), grade B
- [CloudOpsBench: Evaluating AI Agents on Real-World Cloud Operations Tasks](../../sources/papers/2612.35297.md), grade B
- [Production Engineering Benchmark (PEB): Grading AI Agents on Live Production Systems](../../sources/papers/2612.37838.md), grade B
- [Finance Last Exam: Can Frontier Agents Survive Senior Review on Practitioner-Built Financial Work?](../../sources/papers/2612.10511.md), grade B
- [ReproBoundary: How Reliably Can Coding Agents Reproduce AI Research Papers?](../../sources/papers/2612.03381.md), grade B
- [Pervasive Annotation Errors Break Text-to-SQL Benchmarks and Leaderboards](../../sources/papers/2601.08778.md), grade B
- [Can Coding-Agent Leaderboards Tell Whether a Harness Advantage Is Model-Specific? An Audit of Terminal-Bench and SWE-bench](../../sources/papers/2612.00693.md), grade B
