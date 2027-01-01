---
status: Answered
confidence: medium
applies_to: "Choosing a model for an agent. The page does not rank named models, because rankings change every few weeks"
tested: no
reviewed: "2027-01-01"
next_review: "2027-04-01"
independent_sources: 23
disagreement: "An independent test finds no gain from switching between models, and GitHub reports one for its own product. See What is known"
---
# Models for agents

Which kind of model to use for an agent, and when a small or local one is enough.

## Short answer

Start with one of the strongest models available and get the job working. The model decides whether an agent succeeds far more than the [harness](../../glossary.md#harness) does. Then try cheaper models on your own test tasks, and keep the cheapest one that still passes. In coding this can cut the price to a tenth for a few points less. Automatic switching between models has not been shown to pay by anyone independent. Use a small local model for narrow steps, or when data must not leave your computers.

## What is known

- The model matters most for success. Between harnesses success differed by 1.8 points, between models by 15.9. ([HarnessTax](../../sources/papers/2612.05657.md))
- A second study with seven models agrees: on average no harness led, and a change of harness moved about as many results as running the same one again. ([three harnesses against a rerun](../../sources/papers/2610.04433.md))
- Between frameworks no difference was found on three tiny tasks. They were too simple to show one, because five of six models scored the same too. Corrected on 2026-12-30: this line took the test as proof that only the model matters. ([framework benchmark](../../sources/papers/doi.org-10.5281-zenodo.21300359-23b27f.md))
- A further study with five designs and five models finds up to 12 points between designs, and more between models. General agents kept up with special ones on four of six tests. ([general agents compared](../../sources/papers/2602.22953.md))
- Teams with agents in real use mostly choose ready-made strong models. Of 20 interviewed teams 14 do no further training. ([agents in production](../../sources/papers/2512.04123.md))
- [Routers](../../glossary.md#model-router) solved about 3 to 5 fewer coding tasks of 100 than the best single model and were not cheaper. A perfect choice among one supplier's four models would more than halve the cost, so the idea may still pay later. ([routers](../../sources/papers/2612.09311.md))
- GitHub says that this has changed: its mix of models solved 71.2% of tasks at 6.02 dollars each, against 65.8% at 14.30 for the runner-up. This is the seller's own test, with models that check each other, and nobody has repeated it yet. ([Copilot Fusion](../../sources/articles/github.blog-ai-and-ml-github-copilot-how-github-copilot-fusion-can-save-energy-o-df54dd.md))
- A router did well in its makers' own test when it allowed one handoff only, after three steps by the strong model: 42% cheaper, and 0.5% less success on average. Most tasks were routine. On the complex ones alone it lost up to 8 points. ([strong model first, then one handoff](../../sources/papers/2612.10269.md))
- [Small models](../../glossary.md#small-language-model) gain from tools, but become less reliable as agents: finished runs fell from 99.7% to 79.9%. ([small models in finance](../../sources/papers/2604.19299.md))
- A small model trained on 100,000 internal documents raised useful results from 37 to 60% in one company's work on failures. ([trained small model in operations](../../sources/papers/2612.38017.md))
- Training by reward on the history of public projects made an open model solve 41.0% of SWE-bench Verified in early 2025, against 36.2% after training by examples. It needed 500 attempts for each problem. ([training on the history of software](../../sources/papers/2502.18449.md))
- A small open model came to flag 93% of the serious alarms that a large one found, from 45%, after training on 3,098 past cases and with a better prompt. The better prompt alone gave 60%. False alarms were not reported. ([Zuora trains a small model](../../sources/articles/aws.amazon.com-blogs-machine-learning-zuora-closes-the-agent-optimization-loop-t-124099.md))
- With strong models a minimal harness beat the makers' own in all 11 settings, for 45% less. With weaker models the makers' harness won. ([Freehand](../../sources/papers/2612.02442.md))
- New versions can break working code, as Anthropic says of its December 2026 models. Fix the version and test before you move. ([Claude release notes](../../sources/articles/platform.claude.com-docs-en-release-notes-overview-38b691.md))
- Good skills lift small models most. The newest strong models gain little from them. ([skills lost in a library](../../sources/papers/2612.10543.md))
- Fitting the instructions and tools to a small model closed the gap to a large one in 7 of 21 business cases. The best small model reached 80.2% on average against 89.7% for the large one, for 4% of the cost. It equalled the large one in four of seven tasks and stayed far behind in the other three. Corrected on 2026-12-30: this line took the score of the large model for the share reached. The more the jobs differ, the less this helps. ([small models with a fitted harness](../../sources/papers/2607.08938.md))
- Open models came close in coding by autumn 2026. On one test with the same harness GLM-5.3 solved 69% for 3.99 dollars a task, Claude Fable 5 70% for 13.41, and the best model 74%. In scientific work the distance stayed large, 13 against 63%. The numbers were collected by a company that lives from open models. ([open models in autumn 2026](../../sources/articles/huggingface.co-blog-huggingface-state-of-os-hf-fall-2026-721bf4.md))
- Price says little about success in coding. In September 2026 four models shared the top of one test at 73 to 74%, for 2.36 to 11.84 dollars a task. A cheap one solved 67% for 0.61 dollars, and a small open one 63% for 0.24. ([price and success in DeepSWE](../../sources/articles/deepswe.datacurve.ai-38e36a.md))
- In December 2026 the gap at the top was small again, and the gap in price large: 82.7% for 3.93 dollars each, 72.7% for 0.51 and 55.0% for 0.15. ([last SWE-rebench table](../../sources/articles/swe-rebench.com-4c981d.md))
- Many agents on a small open model beat one strong agent on rebuilding a known program, 53 against 35% of hidden tests. On three of seven tasks the strong agent stayed ahead. This needs a special harness. ([teams of small models](../../sources/papers/2612.31619.md))
- A model that fits one consumer graphics card fixed 57% of bugs that needed a change in one place, when it had several attempts, and 18% of those that needed several. ([small coding models](../../sources/papers/2612.30224.md))
- Storing a local model in fewer bits saves 6 to 16% of the energy per token, but not always per finished task. On average it was 8% less to 17% more, and in the worst task 3.5 times as much. ([energy per task](../../sources/papers/2610.32417.md))

## Approaches compared

| Approach | Good for | Weak point | Evidence |
|---|---|---|---|
| One strong commercial model | Getting it right, varied tasks | Price per token, data leaves your computers | [agents in production](../../sources/papers/2512.04123.md), [HarnessTax](../../sources/papers/2612.05657.md) |
| A router over several models | Nothing proven for coding yet | Fewer tasks solved at no lower cost | [routers](../../sources/papers/2612.09311.md) |
| A small local model | Narrow steps, private data | One run in five may not finish | [small models in finance](../../sources/papers/2604.19299.md), [small coding models](../../sources/papers/2612.30224.md) |

What 100 fresh problems from real projects showed in December 2026, with the same simple harness for each model ([last SWE-rebench table](../../sources/articles/swe-rebench.com-4c981d.md)):

| Model | Solved | Dollars for each task |
|---|---|---|
| Gemini 4 Neon | 82.7% | 3.93 |
| GPT-6.3 Astra | 79.3% | 1.87 |
| Claude Fable 5.2 | 78.0% | 6.83 |
| GPT-6.2 Sol | 72.7% | 0.51 |
| Claude Opus 5.5 | 68.3% | 1.31 |
| DeepSeek-V4.1 Flash, open | 55.0% | 0.15 |
| GLM-5.4, open | 48.7% | 2.58 |

The order depends on the kind of work. On whole web applications in the same month Claude Fable 5.2 (44%) and Opus 5.6 (42%) led, and GPT-6.3 Astra (19%) and Gemini 4 Neon (15%) followed ([tests by Next.js](../../sources/articles/nextjs.org-evals-a350c7.md)). In Kotlin Opus 5.5 led ([the Kotlin Benchmark](../../sources/articles/kotlinlang.org-benchmark-7fd3be.md)).

What one test of long coding tasks showed on 22 September 2026, with the same harness for each model ([price and success in DeepSWE](../../sources/articles/deepswe.datacurve.ai-38e36a.md)):

| Model | Solved | Dollars for each task |
|---|---|---|
| Gemini 3.8 Flash | 74% | 2.36 |
| GPT-6 Astra | 74% | 4.43 |
| Claude Opus 5 | 74% | 11.84 |
| Claude Fable 5 | 70% | 13.41 |
| GLM-5.3, open | 69% | 3.99 |
| GPT-5.6 Luna | 67% | 0.61 |
| GLM-5.3 Flash, open | 63% | 0.24 |

Differences of less than about 5 points mean nothing here. Independent reviewers found mistakes in at least 23 of the 113 tasks, which count some right answers as wrong ([reviews of 37 public tests](../../sources/articles/epoch.ai-benchmarks-reviews-0613ba.md)). Newer models have appeared since, so read the table for the spread of prices and not for a winner.

## Best choice for each type of job

Default for a new agent: **one strong model for everything, then a cheaper one where your own tests show no loss**.

Choose something else when:

- Data may not leave your computers: use the largest open model you can run, keep each task narrow, and check every result.
- Volume is high and the task is simple: use a small model for that step and pass failures to the strong one. This is our reasoning from the results above. No source here tested it.

Names change every few weeks, so no model is the default here. For coding in December 2026 a sensible short list to try is GPT-6.2 Sol for price, and Gemini 4 Neon, GPT-6.3 Astra and a leading Claude model for hard work. It rests on three tests with about 100 tasks or fewer each. Test on your own tasks before you choose.

## Practical examples

Nothing yet.

## Open questions

- Does the gain that GitHub reports from mixing models hold in an outside test?
- Which open models are good enough for which agent jobs now?
- At what number of calls does further training of a small model pay? See [training agents](../training-agents/overview.md).
- How much does changing the model break an agent that works? Teams report that it does. ([agents in production](../../sources/papers/2512.04123.md))

## Where to look next

- [Training agents](../training-agents/overview.md) says when to tune prompts and when to train a model.
- [Terminal-Bench](https://www.tbench.ai/) ranks models and harnesses on tasks in a command line.
- [SWE-bench](https://www.swebench.com/) ranks agents on real bug reports. Read [evaluation](../evaluation/overview.md) first.
- [Artificial Analysis](https://artificialanalysis.ai/) compares price, speed and test results of current models.
- [Berkeley Function Calling Leaderboard](https://gorilla.cs.berkeley.edu/leaderboard.html) compares how well models call tools.

## Sources

- [HarnessTax: How Much Does the Harness Matter for Coding Agents?](../../sources/papers/2612.05657.md), grade B
- [An Empirical Comparison of Agentic AI Frameworks Across Six Language Models](../../sources/papers/doi.org-10.5281-zenodo.21300359-23b27f.md), grade B
- [Measuring Agents in Production](../../sources/papers/2512.04123.md), grade A
- [RouteMatrix: Do Routers Adapt to Different Model Pools in Agentic Coding?](../../sources/papers/2612.09311.md), grade B
- [How GitHub Copilot Fusion can save energy on coding agent tasks](../../sources/articles/github.blog-ai-and-ml-github-copilot-how-github-copilot-fusion-can-save-energy-o-df54dd.md), grade C
- [Rethinking Scale: Deployment Trade-offs of Small Language Models under Agent Paradigms](../../sources/papers/2604.19299.md), grade B
- [Small Coding Agents Fail at the Edit, Not the Search: An Error Budget for Gemma 4 on Grader-Faithful Software Tasks](../../sources/papers/2612.30224.md), grade B
- [Measuring the Energy Cost of Completing Tasks with Quantized Language-Model Agents](../../sources/papers/2610.32417.md), grade B
- [Small Language Models as Autonomous Operational Agents](../../sources/papers/2612.38017.md), grade C
- [gwskills: Curated skills and low-cost Jev routing close the weak-to-frontier agent gap in gravitational-wave research](../../sources/papers/2612.10543.md), grade B
- [Scaling Up While Scaling Down: Enabling Coordination for Teams of Smaller Open-Weight Agents](../../sources/papers/2612.31619.md), grade B
- [What Does a Harness Buy? Tokens, Mostly](../../sources/papers/2610.04433.md), grade A
- [Zuora closes the agent optimization loop](../../sources/articles/aws.amazon.com-blogs-machine-learning-zuora-closes-the-agent-optimization-loop-t-124099.md), grade C
- [Freehand: The Bitter Lesson Comes to Agent Harnesses](../../sources/papers/2612.02442.md), grade B
- [Claude Platform release notes](../../sources/articles/platform.claude.com-docs-en-release-notes-overview-38b691.md), grade C
- [Relay-Router: A Model Routing System for Real-World Agents](../../sources/papers/2612.10269.md), grade B
- [General Agent Evaluation](../../sources/papers/2602.22953.md), grade A
- [Better Harnesses, Smaller Models: Building 90% Cheaper Agents via Automated Harness Adaptation](../../sources/papers/2607.08938.md), grade B
- [State of Open Source on Hugging Face: Fall 2026](../../sources/articles/huggingface.co-blog-huggingface-state-of-os-hf-fall-2026-721bf4.md), grade C
- [SWE-RL: Advancing LLM Reasoning via Reinforcement Learning on Open Software Evolution](../../sources/papers/2502.18449.md), grade A
- [SWE-rebench Leaderboard, final update](../../sources/articles/swe-rebench.com-4c981d.md), grade B
- [Next.js evals](../../sources/articles/nextjs.org-evals-a350c7.md), grade C
- [The Kotlin Benchmark](../../sources/articles/kotlinlang.org-benchmark-7fd3be.md), grade C
