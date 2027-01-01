---
status: Partial
confidence: low
applies_to: "Agents that control robots, up to the end of 2026"
disagreement: "Simulated tests look almost solved, while tests on real robots do not"
tested: no
reviewed: "2027-01-01"
next_review: "2027-04-01"
independent_sources: 10
---
# Robots

What agents and large models can do with robots in the real world.

## Short answer

Not enough is known here to recommend a robot with an agent for daily work. For trials, use a ready-made robot model and train it on your own robot and task. Let agents write and improve the control program, and let fixed software keep speed, force and distance within limits.

Do not let an agent that reads web pages or emails move a robot near people.

## What is known

### Two ways to use large models

- One trained model turns pictures and words directly into movement. After more training such a model could fold laundry and clear a table, but got only a little more than half of the points on hard tasks. ([one model for many robots](../../sources/papers/doi.org-10.15607-rss.2025.xxi.010-360a54.md)) Google's learned new short tasks from about 100 examples, in its own report. ([Gemini for robots](../../sources/papers/2503.20020.md))
- An agent writes programs that move the robot. This works well with ready-made building blocks and worse without them. With several tries the best set-up matched experts' programs, which had one try, on 4 of 7 simple simulated tasks. On 30 tasks with changed positions or orders it finished only 12 to 26%. Describing in words what changed helped it, while raw pictures did harm. ([robots steered by written code](../../sources/papers/2603.22435.md))

### How well it works

- An open model on one workstation finished 30 of 45 new toy tasks, in 3.4 to 67.5 minutes. ([a local model drives a robot arm](../../sources/papers/2609.26499.md))
- On a cheap real arm the best model finished 56% of the trials, from 10 to 95% depending on the task. A bad grip and repeating the same movement were each seen in more than 90% of the failed trials. Each task had 20 trials. ([robot models on a cheap arm](../../sources/papers/2606.08881.md))
- Nearly 100% in a well-known simulated test says little, because that test always starts from a tidy scene. Starting after a mistake, two good models finished only 18 and 21% of the tasks. ([robots that recover from a mistake](../../sources/papers/2609.05178.md))
- Agents that trained and tested by themselves on real robots reached 99% on a few hard tasks in a laboratory, with up to eight tries each. People had first built the safety limits and the automatic check. ([agents that train a robot](../../sources/papers/2606.19980.md))
- Solutions by agents in a simulation became examples for a model that then took a lamp apart on a real robot, in 2 of 10 tries. Without them it never got past the first step. Corrected on 2026-12-30: this line left out the failed tries. ([examples made by agents](../../sources/papers/2609.27308.md))
- Several agents for one robot saved 28.2% of the time, counting a fixed loss for each failure. ([one agent for each arm](../../sources/papers/2611.31205.md))

### Safety

- Agents that control an arm reached an unsafe state in 72 to 94% of 36 risky tests, with five strong models of late 2026. Hidden instructions in emails and web pages worked in 82 to 91%. ([coding agents with arms](../../sources/papers/2611.11438.md))

## Approaches compared

| Approach | Strong | Weak |
|---|---|---|
| A trained robot model | Fast and smooth | Needs examples from your robot |
| An agent that writes code live | New tasks without training | Slow, and fails about one time in three in the trial above |
| An agent that prepares, a trained model that acts | Little human work, fast in use | Shown only in laboratories |

## Best choice for each type of job

No default for real work: the evidence is too thin. For a trial, see the short answer.

## Practical examples

- [Manufacturing](../../industries/manufacturing/overview.md) covers agents in factories without robots.

## Open questions

- Which companies use robots with such models every day, and how often do people step in?
- Which safety rules apply to a robot whose program changes by itself?

## Where to look next

- [Robotics: Science and Systems](https://roboticsconference.org/) publishes strong work in this field.

## Sources

- [π₀: A Vision-Language-Action Flow Model for General Robot Control](../../sources/papers/doi.org-10.15607-rss.2025.xxi.010-360a54.md), grade A
- [Gemini Robotics: Bringing AI into the Physical World](../../sources/papers/2503.20020.md), grade C
- [CaP-X: A Framework for Benchmarking and Improving Coding Agents for Robot Manipulation](../../sources/papers/2603.22435.md), grade A
- [Generalizing Manipulation Skills with a Local Coding Agent](../../sources/papers/2609.26499.md), grade B
- [Benchmarking Vision-Language-Action Models on SO-101: Failure and Recovery Analysis](../../sources/papers/2606.08881.md), grade B
- [LIBERO-RECOVER: Beyond Task Success Towards Failure Recovery in Robotic Manipulation Models](../../sources/papers/2609.05178.md), grade B
- [ENPIRE: Agentic Robot Policy Self-Improvement in the Real World](../../sources/papers/2606.19980.md), grade B
- [EmbodiedSWE: Coding Agents for Long Horizon Dexterous Robotics](../../sources/papers/2609.27308.md), grade B
- [ACAP: Asynchronous Coding Agents for Efficient Robot Control](../../sources/papers/2611.31205.md), grade B
- [When Coding Agents Get Arms: Safety Risks Across the Digital-Physical Boundary](../../sources/papers/2611.11438.md), grade B
