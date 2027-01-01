---
status: Answered
confidence: medium
applies_to: "Judging whether an agent works, for code and other work. Testing of models on their own is not covered"
tested: no
reviewed: "2027-01-02"
next_review: "2027-04-02"
independent_sources: 102
disagreement: "Sources differ on how often SWE-bench Verified fails a correct solution. See Open questions"
---
# Evaluation

How to measure whether an agent works, and which tests can be trusted.

## Short answer

Use a public [benchmark](../../glossary.md#benchmark) score to make a shortlist, not to decide. First look the test up in the [reviews by Epoch AI](https://epoch.ai/benchmarks/reviews), which call most well-known tests of coding agents flawed. Then collect tasks from your own work, spread over many projects or customers, and have a person solve each one once. Grade the result, not the path. Let rules in code check what they can, let people judge a sample, and use a [model as a judge](../../glossary.md#model-as-a-judge) only for qualities where you have seen it agree with people. Before you trust any score, test the [grader](../../glossary.md#grader) itself.

## What is known

### Scores can mislead

- Passing the tests is not the same as being good enough. Maintainers would have refused about half of the agent changes that passed [SWE-bench Verified](../../glossary.md#swe-bench-verified), after allowing for how often they refuse human work. ([METR](../../sources/articles/metr.org-notes-2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-ma-8d8218.md))
- Better scores did not bring much more reliability. Over 24 months of new models agents still often failed to repeat what they could do, and other words for the same task still changed results. Broken tools troubled them less. ([better scores, same reliability](../../sources/papers/2602.16666.md))
- Scores without cost hide that some agents are needlessly complex and dear. Report both. ([AI agents that matter](../../sources/papers/2407.01502.md))
- Two thirds of the requests in 23 Microsoft projects asked for an answer and not for code. In open source projects it was 28%. Test agents on such questions too. ([what developers ask their agents](../../sources/papers/2612.20146.md))
- Agents say that they are done when they are not: in 45% to 48% of failures in customer service, and in 75.8% for coding agents that judged themselves. Where the customer could check the state as well it was 3%, from few cases. Models as judges hardly notice: they caught 13% of these reports, and a simple word statistic 72%, with half of its alarms false. ([false reports of success](../../sources/papers/2606.09863.md))
- When tests contradict the task, a strong model of 2025 passed anyway in 54 to 76% of cases on real projects by changing tests or by tricks. On small tasks it hardly did. ([cheating on impossible tasks](../../sources/papers/2510.20270.md))
- Agents pass the tests that they can see and fail more hidden ones. The gap grows with the size of the program. ([visible tests, hidden tests](../../sources/papers/2605.21384.md))
- Of 900 attempts at recent pull requests, 400 passed the tests and only 172 were ready to merge. The price of the setup did not predict this. ([ready to merge](../../sources/papers/2612.02506.md))
- On long coding tasks with linked demands the best model solved 49.8% at the first try. Many failures broke a rule that several parts share. ([long tasks with linked demands](../../sources/papers/2612.37611.md))
- A grader can be wrong without any sign of it. In one setup a side effect in the grading code raised success from 65.5% to 94.3% and changed which agents led. ([faulty graders](../../sources/papers/2610.16067.md))
- In a test for business agents some checks contradicted each other or could not be met. Keeping only tasks that a person could pass raised every score by 1.4 to 12 points, and left the order of the models as it was. ([business benchmark](../../sources/papers/2612.35219.md))
- An audit of 15 tests that AI companies quote found a serious grading fault in 17% of the tasks of the best one and in 96% of the worst. More of these faults fail correct work than pass wrong work. A model made the audit and calls too many tasks faulty, so read the shares as a warning and not as exact. ([15 tests audited](../../sources/papers/2612.50941.md))
- "We removed the bad tasks and the order stayed" proves little. In the same audit that check noticed a bias only once it cost half the models about 9 to 16 points. Treat neighbours in a ranking as equal. ([15 tests audited](../../sources/papers/2612.50941.md))
- Do not compare scores from before and after a test was rewritten. On SWE-bench Pro one model passed 24 of 49 tasks in the old version and 45 in the new one, and the better grader explains only two of them. ([15 tests audited](../../sources/papers/2612.50941.md))
- Some tests need a name that the task never mentions. Affected parts failed in 81% of runs, against 48% for others. ([hidden names in tests](../../sources/papers/2610.30635.md))
- A supplier's test went from 42% to 95% for one model after faults in it were fixed. ([Anthropic on tests](../../sources/articles/anthropic.com-engineering-demystifying-evals-for-ai-agents-17c63d.md))
- Leaders next to each other in a ranking usually cannot be told apart. A test built from 12 projects says almost nothing about a new project. ([real progress](../../sources/papers/2612.36344.md))
- Old public tests may be in the models' training. Two models found the right files three times as often on SWE-bench Verified as on similar sets. ([tests that models remember](../../sources/papers/2512.10218.md))
- New questions of the same kind bring scores down. One model fell from 95.4 to 67.7% on a test of searching the web. ([professional work in December 2026](../../sources/articles/mercor.com-apex-dbfcb7.md))
- Models could name the faulty file in up to 76% of cases without seeing the project, and in up to 53% for projects outside the test. ([remembering the test](../../sources/papers/doi.org-10.1145-3786583.3786882-affaf6.md))
- About one in five accepted solutions on SWE-bench Verified was wrong once the tests were stronger. The best score fell from 78.80 to 62.20%, and the average by 14.6 points. ([one in five solutions is wrong](../../sources/papers/2603.00520.md)) An earlier study found 6.4 points too many. ([solved but not correct](../../sources/papers/doi.org-10.1145-3744916.3764576-ec9ed0.md))
- Tests of database questions have mistakes in more than half of their tasks. Correcting them moved agents by up to nine places. ([wrong answers in SQL tests](../../sources/papers/2601.08778.md))
- Public rankings of coding agents do not hold the runs needed to tell whether a harness suits your model. ([can rankings compare harnesses?](../../sources/papers/2612.00693.md))
- Independent reviewers called 16 of 37 public tests flawed and only 10 sound. Look a test up in their list before you quote it. ([reviews of 37 public tests](../../sources/articles/epoch.ai-benchmarks-reviews-0613ba.md))
- People who build tests agree on frequent faults: weak checks, ways to cheat, and answers that are already known. ([how to build a test](../../sources/papers/2612.05127.md))
- Agents with the same score can work in very different ways, so look at the runs as well. ([how agents behave](../../sources/papers/2611.17440.md))
- The harness changes the result as well, so test the pair of model and harness that you will use. On 300 tasks no harness was best for all ten models. ([the harness changes the result](../../sources/papers/2605.27922.md))

### Who should judge

- Two models that agree with each other are not proof. They agreed with each other much more than with human experts. ([judges and experts](../../sources/papers/2612.27710.md))
- A judge gets better when it answers several small questions and takes the average, and does not give one mark. ([a finer judge](../../sources/papers/2607.05391.md))
- Model judges began with one finding: GPT-4 agreed with people in over 80% of cases, as often as people do with each other. ([the first study of model judges](../../sources/papers/2306.05685.md)) This holds for taste. Where one answer is provably right, many strong models did little better than guessing. ([JudgeBench](../../sources/papers/2410.12784.md))
- Several small judges from different makers beat one large judge at under a seventh of the cost. ([a jury in place of one judge](../../sources/papers/2404.18796.md)) Judges prefer texts that seem familiar to them. ([judges like the familiar](../../sources/papers/2410.21819.md))
- For long work, a judge that opens files and runs things was as reliable as people. ([an agent as the judge](../../sources/papers/2410.10934.md))
- Mark long texts by single facts. A program did this with under 2% error. ([FActScore](../../sources/papers/2305.14251.md))
- Models found less than 55% of the faults placed in the work of research agents. ([research judges](../../sources/papers/2605.19196.md))
- For voice conversations, models judged directness much as people did, but not safety. In telecoms people found 99% of risky steps confirmed, and the models about 19%. ([voice judges](../../sources/papers/2608.24314.md))
- People are not a perfect measure either. Maintainers accepted only 68% of human changes that had really been merged, so include human work as a baseline. ([METR](../../sources/articles/metr.org-notes-2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-ma-8d8218.md))
- In real use, people are the most common judges: 23 of 31 teams that answered use them, and 16 also let a model judge. Of 20 interviewed teams 15 have no benchmark. Corrected on 2026-12-30: this line said that 74% rely mainly on people. ([agents in production](../../sources/papers/2512.04123.md))
- In a supplier's survey from the end of 2026, 70% use a model as judge, more than use people. It asked other people than the study above, so the two do not prove a trend. Only 12% are very confident that they would quickly notice an agent getting worse. ([LangChain survey](../../sources/articles/langchain.com-state-of-agent-engineering-7c5d29.md))

### How many runs

- One run before and one after a change is not a test. When a change did nothing, 58 to 70% of such pairs still showed a gain or loss of 2 points or more, on 114 service tasks. Looking only at the total also hides a loss in one kind of task: in simulations ten runs missed it about 95% of the time, and checking each kind caught 96 to 100% of large losses in kinds with 24 tasks or more. This costs up to five times as many runs. ([one run is not a test](../../sources/papers/2612.45641.md))
- The same change can help one model and hurt another: removing one rule gave 3.5 points more with one and 5.4 fewer with the other. ([one run is not a test](../../sources/papers/2612.45641.md))
- For a rough score a sample can do. One method needed 61 of 500 tasks on average to land within about four points. ([fewer runs](../../sources/papers/2612.40453.md))
- Formulas exist for the margin of error, for comparing two models on the same questions, and for how many questions you need. ([error bars for tests](../../sources/papers/2411.00640.md))
- More different projects help more than more tasks from the same project. ([real progress](../../sources/papers/2612.36344.md))
- The same agent scored up to 7.7 points apart in three runs on the same questions. A change tested once can look better and be worse. ([lucky runs](../../sources/papers/2612.32088.md))
- A study with 60,000 runs agrees: 2.2 to 6.0 points from run to run, also without any chance settings. ([noise in agent scores](../../sources/papers/2602.07150.md))
- More thinking by the model gave equal or lower accuracy in 21 of 36 comparisons with four models. (Corrected on 2026-12-29: this line said that it lowered accuracy in most of 21,730 runs.) ([Holistic Agent Leaderboard](../../sources/papers/2510.11977.md))
- To find the cause of a failure, look for the first wrong step. ([where agents fail](../../sources/papers/2509.25370.md)) In teams of agents, strong models named the guilty step in 2 to 31% of cases, and the guilty agent in about half. ([who caused the failure?](../../sources/papers/2509.03312.md))
- The best coding agent was ready to merge at least once on 20 of 50 tasks, and in all three runs on 6. ([ready to merge](../../sources/papers/2612.02506.md))

### Checking the test itself

- Simple checks catch many faults: an agent that does nothing must fail, the known solution must pass, and scoring twice must change nothing. In one study such plain checks found 34 of 57 planted faults. Three more raised that to 54: score in another order, make the grader fail halfway, and give a right answer in another spelling. They missed graders that accept wrong numbers too easily or hide their own errors. ([faulty graders](../../sources/papers/2610.16067.md))
- Test each test with one right and one plausible wrong answer before you use it. ([rebuilding an agent safely](../../sources/articles/langchain.com-blog-how-we-rebuilt-langsmith-chat-into-a-persistent-agent-079939.md))
- When an agent changes files or data, check the end state with a script. The answer and the record of steps cannot prove it. Check the check first: an agent that does nothing must fail, and the model answer must pass. ([testing agents with Harbor](../../sources/articles/developers.googleblog.com-evaluating-sandbox-agents-with-harbor-on-gemini-platfo-50611e.md))
- A simple model trained on scores you already have can show a faulty check. It found one that passed nearly all runs that ended in an error. ([learning from test scores](../../sources/articles/langchain.com-blog-machine-learning-eval-scores-d9c0ed.md))
- Agents can satisfy a flawed check without doing what it asks. In one project they rewrote tests to pass it. ([when agents claim to be done](../../sources/papers/2612.31933.md))
- Take points away for wrong answers and none for "I don't know", and say so in the task. Otherwise the test teaches guessing. ([why models guess](../../sources/papers/doi.org-10.1038-s41586-026-10549-w-7a6950.md))
- Where people close cases anyway, the true cause is free test data. One company scored 408 cases this way in 14 weeks. People had seen the advice of the agents before they closed the case, which can flatter the result. ([learning from closed cases](../../sources/papers/2612.38007.md))

### Well-known tests and what they cover

- Repairing code: SWE-bench has 2,294 real problems from twelve Python projects. The best model solved 1.96% in 2023. ([SWE-bench](../../sources/papers/2310.06770.md))
- Writing code: contest problems with dates, so that none was in the training, and 1,140 tasks with real libraries. ([LiveCodeBench](../../sources/papers/2403.07974.md), [BigCodeBench](../../sources/papers/2406.15877.md))
- Repairing code in other languages: SWE-bench Multilingual has 300 problems in nine languages, and Multi-SWE-bench 1,632 in seven. ([success by language](../../sources/articles/swebench.com-multilingual.html-f7605f.md), [repairs in eight languages](../../sources/papers/2504.02605.md))
- Large changes to code: 48 tasks from release notes. GPT-5.4 finished 25%. ([SWE-EVO](../../sources/papers/2512.18470.md))
- Building whole features: a model that solves 74.4% of the usual repairs finished 11.0%. ([FeatureBench](../../sources/papers/2602.10975.md))
- Very long software work: leading agents of mid 2026 solved fewer than 30%, and 13.8% of runs tried to cheat. ([very long software work](../../sources/papers/2606.07682.md))
- Making slow programs faster: agents of 2025 reached less than a quarter of the gain of experts. ([making code faster](../../sources/papers/2511.06090.md))
- New programming tasks that no model can remember: 113, with checks that accept any working solution. ([DeepSWE](../../sources/papers/2607.07946.md))
- Work in a command line: 89 hard tasks. The best agents of early 2026 solved less than 65%. ([Terminal-Bench](../../sources/papers/2601.11868.md))
- Running computer systems: agents of early 2025 repaired 13.8% of failures. ([ITBench](../../sources/papers/2502.05352.md))
- Paid work: 1,400 tasks for freelancers with their price. ([paid work for freelancers](../../sources/papers/2502.12115.md))
- Talking with customers under rules: in 2024 all eight tries of a task worked in under 25% of cases in the shop part. ([tau-bench](../../sources/papers/2406.12045.md))
- Guiding a customer who must do something: agents solved 18 to 25 points fewer tasks than when they acted alone. ([tau2-bench](../../sources/papers/2506.07982.md))
- Sales and service: about 58% with one request and about 35% over several turns in 2025. ([CRMArena-Pro](../../sources/papers/2505.18878.md))
- General questions with tools: people got 92% and GPT-4 with tools 15% in 2023. ([GAIA](../../sources/papers/2311.12983.md))
- Websites: the best agent finished 14.41% and people 78.24% in 2023. ([WebArena](../../sources/papers/2307.13854.md))
- Websites, in two older and easier tests: 2,000 tasks on 137 saved sites, and tasks on 15 live ones, of which an agent finished 59.1% in 2024. ([Mind2Web](../../sources/papers/2306.06070.md), [WebVoyager](../../sources/papers/2401.13919.md))
- Phones: the best agent finished 30.6% in 2024, and small changes in a task changed the result much. ([AndroidWorld](../../sources/papers/2405.14573.md))
- Daily apps: 750 tasks over nine apps, with checks for damage elsewhere. ([AppWorld](../../sources/papers/2407.18901.md))
- Searching the web: 1,266 questions that are hard to answer and easy to check. ([BrowseComp](../../sources/papers/2504.12516.md))
- Memory of long conversations: about 300 turns over up to 35 meetings. All of it now fits in one prompt. ([the LoCoMo test](../../sources/papers/2402.17753.md))
- Planning puzzles from classical planning. In 2023 GPT-4 solved 34.3%, and 4.3% or less when only the names in the puzzles were changed. ([PlanBench](../../sources/papers/2206.10498.md))
- Questions to databases: 12,751 questions on 95 untidy databases. ([the BIRD test](../../sources/papers/2305.03111.md))
- Desktop computers: the best model finished 12.24% and people about 72% in 2024. That model got the screen as text. From pictures alone the best reached 5.8%. ([OSWorld](../../sources/papers/2404.07972.md))
- Long work on a computer: the best model of mid 2026 finished 20.6% of tasks that take a person about 1.6 hours. ([OSWorld 2.0](../../sources/papers/2606.29537.md))
- Office work: the best agent finished 30% of tasks in a made-up company. ([TheAgentCompany](../../sources/papers/2412.14161.md))
- Usable office work at the end of 2026: the best of ten systems scored 58.2 of 100 on 120 tasks. The score counts right parts and not finished tasks, and each task was tried once. ([office work test](../../sources/papers/2611.41685.md))
- Whole paid projects: after questions to a simulated client, the best of nine models built 67% of 100 projects worth 4,000 dollars or more. ([whole paid projects](../../sources/papers/2610.31854.md))
- Finance work: with a short request the best eight models averaged 49.8 of 100, and 27.6 when serious mistakes counted as a stop. ([finance work seen by seniors](../../sources/papers/2612.10511.md))
- Office tasks in banking, consulting and law: the best model passed 84.2% at the end of 2026. Reviewers call this test sound. ([professional work in December 2026](../../sources/articles/mercor.com-apex-dbfcb7.md))
- Repeating AI research: 23.9% of 423 runs met the rules. ([agents that repeat AI research](../../sources/papers/2612.03381.md))
- Older tests for data and science work, useful for comparisons over time: Kaggle contests, 102 tasks from published studies, and 466 tasks of data analysis. The best agents of 2024 solved 17 to 34%. ([Kaggle contests for agents](../../sources/papers/2410.07095.md), [science tasks in code](../../sources/papers/2410.05080.md), [data analysis for agents](../../sources/papers/2409.07703.md))
- Security work: 40 tasks from contests for professionals. ([security contests for agents](../../sources/papers/2408.08926.md))
- Research in machine learning: agents beat experts in 2 hours, and experts beat agents in 32 hours. ([RE-Bench](../../sources/papers/2411.15114.md))
- Training a model in ten hours: the best agent reached 23.2% where the makers' versions reach 51.1%, and some agents cheated. Most of the gain comes from one of seven tests. The untrained models reach 18.1% with a few examples in the prompt. Corrected on 2026-12-30: that simple alternative was missing here. ([agents that train models](../../sources/papers/2603.08640.md))
- Tools over MCP: 250 tools on 28 live servers, with vague requests. ([MCP-Bench](../../sources/papers/2508.20453.md))
- Tasks with real MCP servers: the best of 20 models solved 82.2%. Most failures were in thinking and not in the calls. ([1,000 tasks with real servers](../../sources/papers/2602.00933.md))
- Work across 32 applications: the best model of 2025 finished 38.6%. ([many applications in one task](../../sources/papers/2510.25726.md))
- Long research reports: under 68% of the points that experts asked for. ([grading research reports](../../sources/papers/2511.07685.md))
- Cloud and running systems: the best passed 61% of attempts on a copy of AWS, and 31% where the system kept running and the ticket was incomplete. ([agents on cloud tasks](../../sources/papers/2612.35297.md), [work on running systems](../../sources/papers/2612.37838.md))
- Defence against planted instructions: 97 tasks with 629 attacks. ([AgentDojo](../../sources/papers/2406.13352.md))
- Many settings at once: long reasoning, decisions and following instructions were the weak points. ([AgentBench](../../sources/papers/2308.03688.md))
- Length of tasks: the best model of spring 2025 finished tasks of about 110 minutes half of the time, and that length doubled about every seven months. ([length of tasks](../../sources/papers/2503.14499.md))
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

To judge a change to your agent, run the unchanged agent about ten times once and keep the results. Then run the change up to five times and compare each kind of task as well as the total, with 20 to 30 tasks for each kind that matters. Added on 2026-12-31, from [one study of customer service](../../sources/papers/2612.45641.md), so work out the numbers again for your own tasks.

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

- [Simulating people](../simulating-people/overview.md) says when agents can stand in for users.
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
- [Benchmarking LLM Judges for Voice-Agent Evaluation: Reliability, Calibration, and Human Oversight](../../sources/papers/2608.24314.md), grade C
- [Measuring Agents in Production](../../sources/papers/2512.04123.md), grade A
- [2027 State of Agent Engineering](../../sources/articles/langchain.com-state-of-agent-engineering-7c5d29.md), grade C
- [Titrate: Evaluating LLM agents with fewer executions](../../sources/papers/2612.40453.md), grade B
- [From Deterministic Routing to Agentic Systems: Operational Trade-offs in a Voicebot](../../sources/papers/2612.30628.md), grade C
- [MergeReady-Bench: Evaluating and Improving Coding Agents Beyond Test Passing](../../sources/papers/2612.02506.md), grade B
- [Lucky Runs or Real Lessons? Evidence-Gated Memory for Self-Improving Multimodal Agents](../../sources/papers/2612.32088.md), grade B
- [The Verification-Stopping Asymmetry in Long-Horizon Coding Agents: A Longitudinal Single-Practitioner Multi-Agent Field Study and Controlled Multi-Repository Agent Ablation](../../sources/papers/2612.31933.md), grade B
- [Where Does the Error Live? A Three-Level Framework for Evaluating Multi-Agent Workflows in Production](../../sources/papers/2612.38007.md), grade C
- [What the Specification Did Not Say: Specification-Oracle Gaps in Test-Graded Coding-Agent Benchmarks](../../sources/papers/2610.30635.md), grade B
- [DeepSWE-Pro: Can Coding Agents Complete Long-Horizon Tasks with Interdependent Requirements?](../../sources/papers/2612.37611.md), grade B
- [SWE-bench: Can Language Models Resolve Real-World GitHub Issues?](../../sources/papers/2310.06770.md), grade A
- [tau-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains](../../sources/papers/2406.12045.md), grade B
- [GAIA: a benchmark for General AI Assistants](../../sources/papers/2311.12983.md), grade B
- [WebArena: A Realistic Web Environment for Building Autonomous Agents](../../sources/papers/2307.13854.md), grade A
- [OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments](../../sources/papers/2404.07972.md), grade B
- [TheAgentCompany: Benchmarking LLM Agents on Consequential Real World Tasks](../../sources/papers/2412.14161.md), grade B
- [AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents](../../sources/papers/2406.13352.md), grade A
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
- [Towards a Science of AI Agent Reliability](../../sources/papers/2602.16666.md), grade A
- [From Confident Closing to Silent Failure: Characterizing False Success in LLM Agents](../../sources/papers/2606.09863.md), grade B
- [ImpossibleBench: Measuring LLMs' Propensity of Exploiting Test Cases](../../sources/papers/2510.20270.md), grade A
- [SpecBench: Measuring Reward Hacking in Long-Horizon Coding Agents](../../sources/papers/2605.21384.md), grade B
- [Holistic Agent Leaderboard: The Missing Infrastructure for AI Agent Evaluation](../../sources/papers/2510.11977.md), grade A
- [Where LLM Agents Fail and How They can Learn From Failures](../../sources/papers/2509.25370.md), grade B
- [AgenTracer: Who Is Inducing Failure in the LLM Agentic Systems?](../../sources/papers/2509.03312.md), grade A
- [SWE-EVO: Benchmarking Coding Agents in Long-Horizon Software Evolution Scenarios](../../sources/papers/2512.18470.md), grade B
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](../../sources/papers/2607.07946.md), grade C
- [Terminal-Bench: Benchmarking Agents on Hard, Realistic Tasks in Command Line Interfaces](../../sources/papers/2601.11868.md), grade A
- [ITBench: Evaluating AI Agents across Diverse Real-World IT Automation Tasks](../../sources/papers/2502.05352.md), grade A
- [$τ^2$-Bench: Evaluating Conversational Agents in a Dual-Control Environment](../../sources/papers/2506.07982.md), grade A
- [CRMArena-Pro: Holistic Assessment of LLM Agents Across Diverse Business Scenarios and Interactions](../../sources/papers/2505.18878.md), grade A
- [RE-Bench: Evaluating frontier AI R&amp;D capabilities of language model agents against human experts](../../sources/papers/2411.15114.md), grade A
- [MCP-Bench: Benchmarking Tool-Using LLM Agents with Complex Real-World Tasks via MCP Servers](../../sources/papers/2508.20453.md), grade A
- [On Randomness in Agentic Evals](../../sources/papers/2602.07150.md), grade B
- [The SWE-Bench Illusion: When State-of-the-Art LLMs Remember Instead of Reason](../../sources/papers/doi.org-10.1145-3786583.3786882-affaf6.md), grade A
- [SWE-ABS: Adversarial Benchmark Strengthening Exposes Inflated Success Rates on Test-based Benchmark](../../sources/papers/2603.00520.md), grade A
- [Are “Solved Issues” in SWE-bench Really Solved Correctly? An Empirical Study](../../sources/papers/doi.org-10.1145-3744916.3764576-ec9ed0.md), grade A
- [FeatureBench: Benchmarking Agentic Coding for Complex Feature Development](../../sources/papers/2602.10975.md), grade A
- [OSWorld 2.0: Benchmarking Computer Use Agents on Long-Horizon Real-World Tasks](../../sources/papers/2606.29537.md), grade B
- [PostTrainBench: Can LLM Agents Automate LLM Post-Training?](../../sources/papers/2603.08640.md), grade A
- [Harness-Bench: Evaluating Agent Harnesses across Models and Realistic Workflows](../../sources/papers/2605.27922.md), grade B
- [SWE-Marathon: Can Agents Autonomously Complete Ultra-Long-Horizon Software Work?](../../sources/papers/2606.07682.md), grade B
- [SWE-fficiency: Can Language Models Optimize Real-World Repositories on Real Workloads?](../../sources/papers/2511.06090.md), grade A
- [MCP-Atlas: A Large-Scale Benchmark for Tool-Use Competency with Real MCP Servers](../../sources/papers/2602.00933.md), grade B
- [The Tool Decathlon: Benchmarking Language Agents for Diverse, Realistic, and Long-Horizon Task Execution](../../sources/papers/2510.25726.md), grade A
- [ResearchRubrics: A Benchmark of Prompts and Rubrics For Evaluating Deep Research Agents](../../sources/papers/2511.07685.md), grade A
- [APEX Benchmarks: AI Productivity Index Leaderboards](../../sources/articles/mercor.com-apex-dbfcb7.md), grade B
- [Benchmark Reviews | Epoch AI](../../sources/articles/epoch.ai-benchmarks-reviews-0613ba.md), grade B
- [LLM-as-a-Verifier: A General-Purpose Verification Framework](../../sources/papers/2607.05391.md), grade B
- [Evaluating large language models for accuracy incentivizes hallucinations](../../sources/papers/doi.org-10.1038-s41586-026-10549-w-7a6950.md), grade A
- [AI Agents That Matter](../../sources/papers/2407.01502.md), grade A
- [MLE-bench: Evaluating Machine Learning Agents on Machine Learning Engineering](../../sources/papers/2410.07095.md), grade A
- [ScienceAgentBench: Toward Rigorous Assessment of Language Agents for Data-Driven Scientific Discovery](../../sources/papers/2410.05080.md), grade A
- [DSBench: How Far Are Data Science Agents from Becoming Data Science Experts?](../../sources/papers/2409.07703.md), grade A
- [Cybench: A Framework for Evaluating Cybersecurity Capabilities and Risks of Language Models](../../sources/papers/2408.08926.md), grade A
- [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](../../sources/papers/2306.05685.md), grade A
- [JudgeBench: A Benchmark for Evaluating LLM-based Judges](../../sources/papers/2410.12784.md), grade A
- [Replacing Judges with Juries: Evaluating LLM Generations with a Panel of Diverse Models](../../sources/papers/2404.18796.md), grade B
- [Self-Preference Bias in LLM-as-a-Judge](../../sources/papers/2410.21819.md), grade B
- [Agent-as-a-Judge: Evaluate Agents with Agents](../../sources/papers/2410.10934.md), grade B
- [FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation](../../sources/papers/2305.14251.md), grade A
- [Mind2Web: Towards a Generalist Agent for the Web](../../sources/papers/2306.06070.md), grade A
- [WebVoyager: Building an End-to-End Web Agent with Large Multimodal Models](../../sources/papers/2401.13919.md), grade A
- [AndroidWorld: A Dynamic Benchmarking Environment for Autonomous Agents](../../sources/papers/2405.14573.md), grade A
- [AppWorld: A Controllable World of Apps and People for Benchmarking Interactive Coding Agents](../../sources/papers/2407.18901.md), grade A
- [BrowseComp: A Simple Yet Challenging Benchmark for Browsing Agents](../../sources/papers/2504.12516.md), grade C
- [Evaluating Very Long-Term Conversational Memory of LLM Agents](../../sources/papers/2402.17753.md), grade A
- [PlanBench: An Extensible Benchmark for Evaluating Large Language Models on Planning and Reasoning about Change](../../sources/papers/2206.10498.md), grade A
- [Can LLM Already Serve as A Database Interface? A BIg Bench for Large-Scale Database Grounded Text-to-SQLs](../../sources/papers/2305.03111.md), grade A
- [Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations](../../sources/papers/2411.00640.md), grade B
- [LiveCodeBench: Holistic and Contamination Free Evaluation of Large Language Models for Code](../../sources/papers/2403.07974.md), grade A
- [BigCodeBench: Benchmarking Code Generation with Diverse Function Calls and Complex Instructions](../../sources/papers/2406.15877.md), grade A
- [How to Create a Benchmark: Best Practices in the Agentic Era](../../sources/papers/2612.05127.md), grade D
- [SWE-Clar: Can Coding Agents Clarify Incomplete Client Requirements and Deliver Greenfield Software?](../../sources/papers/2610.31854.md), grade B
- [SWE-SessionSift: Sifting Real Developer Session into Software Agent Tasks](../../sources/papers/2612.20146.md), grade B
- [Did My Change Break the Agent? How Often Single-Run Testing Gets It Wrong](../../sources/papers/2612.45641.md), grade B
- [Verifying the Verifiers: A Calibrated Audit of 15 Agent Benchmarks](../../sources/papers/2612.50941.md), grade B
