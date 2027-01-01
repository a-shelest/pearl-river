---
status: Answered
confidence: medium
applies_to: "How agents plan and act over many steps. How models are trained to reason is not covered"
tested: no
reviewed: "2027-01-01"
next_review: "2027-04-01"
independent_sources: 28
disagreement: "Enforcing a plan helped a lot in one study, while giving a plan rarely changed success in another. A new plan after every step was worse in one study and better on websites with a trained planner. See What is known"
---
# Reasoning and planning

How agents decide what to do next, and what makes their plans useful.

## Short answer

Plan once at the start and again when something important changes, not before every step. A written plan mostly helps people steer the agent. It does not make the agent succeed by itself, and agents often drift from it. If the order matters, let code enforce it. Judge an agent by what it did, not by the reasons it gives.

## What is known

### Planning

- Planning before every step cost more and did worse in two games than planning every few steps. Never planning was also worse. An untrained model could not choose the moment itself, so let the program around it ask for a new plan. A single plan at the start was not tested. Corrected on 2027-01-01: this line said that planning when needed was best, which held only for a trained model. ([plan or act](../../sources/papers/2509.03581.md))
- A live assistant that planned once and thought again only at surprises matched thinking at every step, in half the time. ([plan once, think at surprises](../../sources/papers/2612.06883.md))
- When something in an agreed trip was cancelled, a planning program that repaired only the broken part was about as good as planning everything again, and kept 93 against 65% of the plan. After several changes it reached 89%, and new plans 93, 86 and 84% with three models. A model that patched the plan by itself was weakest, 67 to 89%. Corrected on 2027-01-01: this line said that planning again works best after several changes, which was so with one model of three. ([plan again or repair](../../sources/papers/2609.19654.md))
- Where the rules are mostly known, a normal planning program with the model only for surprises used about a ninth of the tokens or less in several made-up worlds. The planner knew the rules from the start and the model did not, so the gain is not from the planner alone. ([planner first, model for surprises](../../sources/papers/2612.20708.md))
- Thinking briefly at every step hurts. A fixed medium length used 11 to 29% of the tokens of long thinking and lost 2 to 9 points in three tests, and won in a fourth. A small trained helper that chose the length for each step matched long thinking with 35 to 45% fewer tokens. It chose long thinking mostly after a wrong turn. ([thinking only when needed](../../sources/papers/2603.07915.md))
- More thinking can help more than a larger model, if the amount follows the difficulty. On the hardest questions it helps little. The study left out the cost of finding out how hard a question is. ([thinking longer or a larger model](../../sources/papers/2408.03314.md))
- Writing out steps helps mainly in mathematics and logic: from 45.5 to 56.9 on average in over 100 papers, against 56.1 to 56.8 for other tasks. A calculator or solver does better still. ([where writing out steps helps](../../sources/papers/2409.12183.md), [write a program and let the computer calculate](../../sources/papers/2211.10435.md))
- Asking several times and taking the most common answer raised older models by 4 to 18 points. ([asking several times and voting](../../sources/papers/2203.11171.md))
- On puzzles that grow step by step, thinking models broke down beyond a certain size, and on easy ones plain models did as well. Giving them the method did not help. ([the illusion of thinking](../../sources/papers/2506.06941.md))
- Training by reward makes the first try better. With many tries the untrained model finds even more right answers, so it seems to add no new kinds of reasoning. Learning from a stronger model did add some. ([does practice teach new reasoning](../../sources/papers/2504.13837.md))
- Agents are poor at finding the cheapest way. GPT-5 found it in fewer than 75% of the longest tasks, and in only 35% when prices also changed on the way. ([cheapest plan](../../sources/papers/2511.02734.md))
- Agents drift from their own plans. With three small open models only 12% to 45% of runs kept the plan's structure on three tests, though the check itself was rough. When code enforced the plan the agent had chosen, success rose by 13 to 41 points in a game and by 6 to 13 on real bug fixes. In two web tests one model gained and the others hardly. Agents chose the kind of plan no better than by chance. Corrected on 2026-12-30: the line gave the results of the best kind of plan, picked afterwards. How good a plan looked said little about success. ([declared plans](../../sources/papers/2609.38108.md))
- A given plan steers an agent strongly, but in another study it rarely changed whether the task succeeded, and it raised the tokens used. ([default trap](../../sources/papers/2609.36829.md))
- One model for the plan and one for the steps helped on websites only after both were trained. An untrained planner lowered success from 37 to 24%, and a trained one raised it to 44%. A new plan after every step brought it to 54%, but the authors call that slow. ([one plans and one acts](../../sources/papers/2503.09572.md))
- Agents lose track of time unless they look at a clock. With eight hours for a task, those that had not looked in the last 15 minutes thought they had 41 minutes less than they had, at the median, and some stopped hours too early. ([rebuilding whole programs](../../sources/papers/2612.33947.md))
- The order of a list works like a hidden instruction. Turning it round changed the agent's first choice by 63 to 98 points. ([default trap](../../sources/papers/2609.36829.md))

### Reasoning

- Stated reasons are not a reliable record. In a game, four open models mostly wrote down the rule that shows the right choice, but made that choice in only 24% to 45% of the cases where it differed from their habit. ([plans and reasons](../../sources/papers/2612.24075.md))
- Failed steps left in the history make later steps worse. In a controlled test three of them cost over 8 points of success. About two thirds of that came from the longer text and the rest from the failures. ([cost of failure](../../sources/papers/2611.35727.md))
- Asking an agent to check its work and try again is not sure to help. In one test on school mathematics one pass was as accurate and cheaper. ([checking loops](../../sources/papers/2612.35337.md))
- In mathematics a clear verdict with its size stopped more wrong answers than a bare score. In a second task it made little difference. ([how to show a verdict](../../sources/papers/2612.19424.md))
- On planning puzzles that one agent already solved, debate had nothing to add. Where a repair was needed, a program that checked it solved all six puzzles. ([repair beats debate](../../sources/papers/2612.19414.md))
- Without an outside signal, four models of 2023 ended worse after correcting themselves, on every test. A vote over several answers beat a debate with as many. ([no correction without feedback](../../sources/papers/2310.01798.md))
- One position paper argues that models should propose plans and an exact checker should accept them. ([plans need a checker](../../sources/papers/2402.01817.md))
- Measurements support it. GPT-4 alone made working plans in about 12% of classical tasks, and an outside checker helped. A model that only translates for a planning program is a second way. ([can models plan alone](../../sources/papers/2305.15771.md), [the model translates and a planner plans](../../sources/papers/2304.11477.md))

### Older methods that newer models partly do by themselves

- Trying several next steps and going back raised success on a number puzzle from 4 to 74%, with many more calls. ([Tree of Thoughts](../../sources/papers/2305.10601.md))
- The same idea with actions and feedback reached 92.7% on a coding test. ([tree search for agents](../../sources/papers/2310.04406.md))
- A model can also guess what each step would lead to and search through these guesses. ([reasoning with a guessed world](../../sources/papers/2305.14992.md))
- Asking for a plan first beat asking to think step by step, on ten sets of questions. ([plan first, then solve](../../sources/papers/2305.04091.md))

## Approaches compared

| Approach | Good for | Weak point | Evidence |
|---|---|---|---|
| Act step by step without a plan | Short tasks | Loses the thread on long ones | [plan or act](../../sources/papers/2509.03581.md) |
| Plan before every step | Websites whose content is not known before, with a trained planner | Costly, and worse on long tasks in another study | [plan or act](../../sources/papers/2509.03581.md), [one plans and one acts](../../sources/papers/2503.09572.md) |
| Plan at the start, then again on change | Long tasks | The agent may drift | [plan or act](../../sources/papers/2509.03581.md), [declared plans](../../sources/papers/2609.38108.md) |
| Repair only the broken part | An agreed plan whose rules a program can check | Weak when a model does it alone | [plan again or repair](../../sources/papers/2609.19654.md) |
| Planning program, model for surprises | Tasks whose rules are mostly known | Somebody must write the rules | [planner first, model for surprises](../../sources/papers/2612.20708.md) |
| Plan enforced by code | A known order of steps | Less flexible | [declared plans](../../sources/papers/2609.38108.md) |

## Best choice for each type of job

Default for a long task: **one plan at the start that a person can read and change, and a new one when something important changes, asked for by the program and not left to the model**. Low confidence: no study tested a single plan at the start.

Changed on 2027-01-01: the default told you to repair after one change and to plan again after several. The study behind it does not show that difference.

Choose something else when:

- The order of steps is a rule, for example for safety or law: put it in code. See [workflows](../workflows-and-orchestration/overview.md).
- A program can check the rules of the plan, as with trips or timetables: let it repair only the broken part, so that what was agreed stays.
- The task takes a few steps: skip the plan.
- The agent has failed several times: start again from a short summary of what was learned, not from the full history.

The evidence is from 2025 and 2026. Twelve of the sources are peer reviewed. Some tests used games and small models.

## Practical examples

- For planning software features, see [requirements and planning](../../practice/process/requirements-and-planning.md).

## Open questions

- How often should a strong model of 2026 plan again on real work?
- For which steps does longer thinking pay off, without a trained helper that decides? Steps back after a mistake are the best guess so far.
- Can an agent notice that it is on a wrong path early enough to save cost?

## Where to look next

- [Agentic large language models, a survey](https://arxiv.org/abs/2503.23037) covers research on reasoning, acting and working together.
- [Understanding the planning of LLM agents](https://arxiv.org/abs/2402.02716) sorts the older planning methods.

## Sources

- [Learning When to Plan: Efficiently Allocating Test-Time Compute for LLM Agents](../../sources/papers/2509.03581.md), grade B
- [Do LLM Agents Execute the Plans They Declare? From Planning-Mode Declaration to Pattern-Specific Execution](../../sources/papers/2609.38108.md), grade B
- [The Default Trap: Rethinking Plan Evaluation in Tool-Using LLM Agents](../../sources/papers/2609.36829.md), grade B
- [Measurable planning signals rarely govern action in chain-of-thought language agents](../../sources/papers/2612.24075.md), grade B
- [The Cost of Failure: Quantifying the Downstream Impact of Error Histories in LLM Agents](../../sources/papers/2611.35727.md), grade B
- [Verification Loops in Agentic Workflows: When They Help, When They Hurt, and Where to Place Them](../../sources/papers/2612.35337.md), grade C
- [Replan, Repair, or Edit? A Unified Empirical Evaluation of Travel Agents for Itinerary Revision under Resource Disruptions](../../sources/papers/2609.19654.md), grade B
- [Treating Reasoning as a Cost in Open-World Agentic Planning](../../sources/papers/2612.20708.md), grade B
- [Ares: Adaptive Reasoning Effort Selection for Efficient LLM Agents](../../sources/papers/2603.07915.md), grade B
- [CostBench: Evaluating Multi-Turn Cost-Optimal Planning and Adaptation in Dynamic Environments for LLM Tool-Use Agents](../../sources/papers/2511.02734.md), grade B
- [When Do Explicit Verifier Verdicts Help LLM Agents? Evidence Quality and Repair in Self-Correction](../../sources/papers/2612.19424.md), grade B
- [Where Does Multi-Agent Help? Ceiling Effects, Verified Repair, and a Safety-Refusal Confound](../../sources/papers/2612.19414.md), grade B
- [Large Language Models Cannot Self-Correct Reasoning Yet](../../sources/papers/2310.01798.md), grade A
- [LLMs Can't Plan, But Can Help Planning in LLM-Modulo Frameworks](../../sources/papers/2402.01817.md), grade B
- [Tree of Thoughts: Deliberate Problem Solving with Large Language Models](../../sources/papers/2305.10601.md), grade A
- [Language Agent Tree Search Unifies Reasoning Acting and Planning in Language Models](../../sources/papers/2310.04406.md), grade B
- [Plan-and-Solve Prompting: Improving Zero-Shot Chain-of-Thought Reasoning by Large Language Models](../../sources/papers/2305.04091.md), grade A
- [Reasoning on Demand for Production Multi-Agent Assistants](../../sources/papers/2612.06883.md), grade C
- [Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters](../../sources/papers/2408.03314.md), grade A
- [Plan-and-Act: Improving Planning of Agents for Long-Horizon Tasks](../../sources/papers/2503.09572.md), grade A
- [Reasoning with Language Model is Planning with World Model](../../sources/papers/2305.14992.md), grade A
- [Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model?](../../sources/papers/2504.13837.md), grade A
- [To CoT or not to CoT? Chain-of-thought helps mainly on math and symbolic reasoning](../../sources/papers/2409.12183.md), grade A
- [PAL: Program-aided Language Models](../../sources/papers/2211.10435.md), grade A
- [Self-Consistency Improves Chain of Thought Reasoning in Language Models](../../sources/papers/2203.11171.md), grade A
- [The Illusion of Thinking: Understanding the Strengths and Limitations of Reasoning Models via the Lens of Problem Complexity](../../sources/papers/2506.06941.md), grade A
- [On the Planning Abilities of Large Language Models : A Critical Investigation](../../sources/papers/2305.15771.md), grade A
- [LLM+P: Empowering Large Language Models with Optimal Planning Proficiency](../../sources/papers/2304.11477.md), grade B
