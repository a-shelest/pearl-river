---
status: Answered
confidence: medium
applies_to: "The cost and running of agents that call a model over the internet. Hosting your own models is only touched"
tested: no
reviewed: "2027-01-01"
next_review: "2027-04-01"
independent_sources: 40
disagreement: "None found"
---
# Operations and cost

What agents cost to run, how to lower it, and how to see what they do.

## Short answer

Measure cost per finished task, not per token. Most of the cost comes from sending the same text again with every call. So remove tools the agent does not need, limit the length of tool output, and only ever add to the end of the prompt so that the [cache](../../glossary.md#prompt-cache) keeps working. Set a limit on steps and money for each run. Record every step of every run from the first day.

## What is known

### Where the money goes

- For the same model and similar success, the dearer coding harness cost 1.33 times as much as the other at the median, and 5.1 times at most. Corrected on 2026-12-30: this line said up to 2.1 times. ([HarnessTax](../../sources/papers/2612.05657.md))
- Most of the cost of coding agents is text that they read. Two runs of the same task can differ by twice the cost, and paying more did not bring better results. Turning away tasks that an estimate called too dear avoided about 31% of the cost, but those tasks were not done. The study found failed runs no longer than good ones, and so advises against a fixed limit on tokens. ([how agents spend tokens](../../sources/papers/2604.22750.md))
- A very small harness with one tool used 79% fewer tokens than a large one, with the same four models and as many solved repairs (91.3 against 90.1%). It made half as many calls. The harnesses differ in many ways, so the cause is not proven. ([how agents spend tokens](../../sources/papers/2604.22750.md))
- Over seven models the dearest harness cost from under 10% more than the cheapest to 3 or 4 times as much, and which one was cheapest changed with the model. ([three harnesses against a rerun](../../sources/papers/2610.04433.md))
- A third study agrees: the harness hardly changes success, but can change the cost 2.6 times. Added savings cut up to 35% more, with a small loss of success. ([savings in the program around the model](../../sources/papers/2611.12122.md))
- Shorter skills do not lower the cost, because skills are a small and cached part of the text. ([shorter skills save nothing](../../sources/papers/2607.03048.md))
- Switching models inside a task loses the cache. One planned handoff from the strong to the cheap model saved about 42% with nearly the same success, in a test of mostly routine tasks. On complex ones it lost up to 8 points. ([strong model first, then one handoff](../../sources/papers/2612.10269.md))
- Subagents made one harness 3 times as dear on one test and 14 times on another, without better results that could be shown. ([HarnessTax](../../sources/papers/2612.05657.md))
- In a team of agents that builds software, the rounds of review used 59.4% of the tokens. ([where the tokens go](../../sources/papers/2601.14470.md))
- One framework used 11 to 18 times the tokens of another for the same simple tasks. ([framework benchmark](../../sources/papers/doi.org-10.5281-zenodo.21300359-23b27f.md))
- 29% of the coding tasks handed to GitHub's agent needed corrections. In those, the corrections produced 57% of the output. ([Copilot cost](../../sources/papers/2612.28460.md))
- In a simulation a bought platform was cheaper than 12 agents built inside in 74% of the draws, but still needed 44% of the staff days. ([build, buy or share](../../sources/papers/2612.31632.md))
- A lower price per token can mean a higher price per task, because weaker setups need more steps. ([energy per task](../../sources/papers/2610.32417.md))
- Removing tools that a job does not need lowered the cost of two coding agents by 23 to 49% with four models, with the same success. On new tasks it saved 7 to 15%, which could be chance. ([fewer tools](../../sources/papers/2612.08852.md))
- Inside one coding agent, a stable cache and shorter tool output cut a long session's cost by 28 to 51%. Medium effort in place of high cut 17 to 40%. Savings measured on single questions mostly vanished. ([costs inside a coding agent](../../sources/papers/2612.11850.md))
- A small model that hides useless lines of code cut the tokens of coding agents by 23 to 38% on repairs, without lower success. ([skipping lines of code](../../sources/papers/2601.16746.md))
- Another small model shortened prompts up to 20 times with little loss. ([LLMLingua](../../sources/papers/2310.05736.md))
- Trying a cheaper model may save more than any trick. On one coding test ten times the price bought between 0 and 11 points. ([price and success in DeepSWE](../../sources/articles/deepswe.datacurve.ai-38e36a.md))
- A limit at the number of steps that three quarters of runs stay under cut the cost by 24 to 68%. Solved tasks changed from 75 to 71%, 62 to 57% and 63 to 65%, with one run each. Starting lower and letting the agent ask for more once saved another 12 to 24%. Tell the agent how many steps are left: without that, fewer tasks would have been finished. ([limits on steps](../../sources/papers/2510.16786.md))
- A bare user story in place of a full description cost 29.7% more tokens in one test of five tasks. ([cost of short requests](../../sources/papers/2608.25399.md))

### Keeping the cache

- Text behind an unchanged start costs 10 to 50 times less. Every edit to old text loses that discount for what follows. ([clearing context](../../sources/papers/2612.28038.md))
- In GitHub Copilot the stored text was used again in 90% of cases inside a turn, 52% between turns and 6% after a change of model. ([how people use Copilot](../../sources/papers/2608.00101.md))
- Clearing old results after every step cost 2.35 times the best possible in one recorded session. One rare, large sweep came within 1%. ([clearing context](../../sources/papers/2612.28038.md))
- Counting tokens misleads. Without the discount for stored text the comparison had the wrong sign for three of six models, and one setting made the same work 3.4 times cheaper. ([six cost mistakes](../../sources/papers/2612.15434.md))
- Loading about 100 tool descriptions adds some 20,000 tokens to every call. Let the agent search for tools when there are many. ([rebuilding an agent safely](../../sources/articles/langchain.com-blog-how-we-rebuilt-langsmith-chat-into-a-persistent-agent-079939.md))
- Check a cost limit before each call. A check afterwards let six requests at once spend 21 times the limit. ([auditing test platforms](../../sources/papers/2612.29465.md))
- 63 confirmed cases show agents that spent more than allowed, some thousands of dollars in one loop. A counter of four lines is enough for one agent. With several, hand on a part of the budget and not a copy. ([63 bills out of control](../../sources/papers/2606.04056.md))
- Trimming old steps one by one left 30% of the text to compute again, against 4.8% without trimming. Trimming in groups of five steps cost far less, and as many tasks were solved. ([lost cache](../../sources/papers/2612.11419.md))
- Failed steps left in the history lower success later on. ([cost of failure](../../sources/papers/2611.35727.md))
- After a crash, a stored conversation with all tool results lets the agent go on as if nothing had happened. ([after a crash](../../sources/papers/2612.00477.md))

### Seeing what happened

- Checking simple rules on every recorded step found the step that caused a failure 75% more often than earlier methods. ([AgentRx](../../sources/papers/doi.org-10.18653-2026.findings-emnlp.598-0602f1.md))
- A framework's own record of a run can be wrong or incomplete, so keep your own log of tool calls. This was 12 of 409 fixed bugs. ([framework bugs](../../sources/papers/doi.org-10.1145-3832783.3834378-d9beca.md))
- An agent that searches for the cause of a failure does better with a map of which service depends on which. Simple statistics come close: 67% against 74% on planted failures. ([finding causes of failures](../../sources/papers/doi.org-10.1145-3832783.3834335-f67ed4.md))
- With all measures, logs and code, the best agent named the right cause in 25.3% of realistic incidents. Let a person confirm it. ([finding causes on call](../../sources/papers/2607.28545.md))
- Start the agent with the alarm. At WhatsApp an analysis that people had to ask for was rarely used, and one that starts by itself is read on a third of opened alarms. ([WhatsApp's operations agent](../../sources/papers/2612.21445.md))
- Tie each kind of alarm to the few sources that explain it. Giving the model every signal made it worse. ([Kuaishou's operations agent](../../sources/papers/2604.26805.md))
- Check a surprising result with a second, different tool. That raised solved tasks from 27 to 50% when tools gave wrong answers, and from 28 to 44% when they gave right ones. ([tools that lie](../../sources/papers/2603.02345.md))
- The agent's own record misses attacks that the operating system's record shows. The tools are in [tools to monitor agents](../../projects/agent-monitoring.md). ([attacks missing from the agent's log](../../sources/papers/2612.02513.md))
- Reliability is the problem that teams with agents in real use name first. ([agents in production](../../sources/papers/2512.04123.md))

## Approaches compared

| Way to save | Effect found | Watch out for | Evidence |
|---|---|---|---|
| Cap the length of tool output | 14 to 26% lower cost, no loss that could be shown | Very low caps may hide facts | [HarnessTax](../../sources/papers/2612.05657.md) |
| Only add to the end of the prompt | Most text at 10 to 50 times lower price | Tools listed in changing order break it | [lost cache](../../sources/papers/2612.11419.md), [MCP changes](../../sources/articles/modelcontextprotocol.io-specification-2026-07-28-changelog-3c3c45.md) |
| Clear old results rarely | Close to the best possible | Depends on the cache price | [clearing context](../../sources/papers/2612.28038.md) |
| Turn repeated jobs into workflows | 49 times cheaper than the agent on simple tasks, after 12 to 34 runs | Only for jobs that repeat | [compiled workflows](../../sources/papers/2611.36322.md) |
| A cheaper model | Only if it finishes the task | More steps can cost more | [energy per task](../../sources/papers/2610.32417.md), [routers](../../sources/papers/2612.09311.md) |

## Best choice for each type of job

Default for running an agent: **a stable prompt that only grows, few tools, capped tool output, a limit on steps and money, and a full record of each run**. Set the limit above what three quarters of your own good runs need, and let the agent ask for more. A tighter one stops good runs too.

Choose something else when:

- The same job runs many times a day: turn it into a workflow.
- The session is very long: summarise once, late, and not early. Shrinking the context very early lowered success. ([HarnessTax](../../sources/papers/2612.05657.md))
- You host the model yourself: look first at how long the server keeps the cache. ([lost cache](../../sources/papers/2612.11419.md))

## Practical examples

- IKEA's agent cost 40% less for a turn than a normal turn of its fixed flow, but about 1.8 times as much for a conversation, because it had 2.9 times as many turns. This is the model's cost only, from 12 replayed conversations. ([IKEA](../../sources/papers/2612.30628.md))

## Open questions

- What does a finished task cost in real services, including the time people spend?
- How much does each recording tool slow an agent down? The page on [tools to monitor agents](../../projects/agent-monitoring.md) compares licences and hosting only.
- How should alarms work for an agent that fails without an error?

## Where to look next

- [Context](../context/overview.md) covers what to leave out and when to clear old output.
- [OpenTelemetry conventions for generative AI](https://github.com/open-telemetry/semantic-conventions-genai) aim to be the common format for agent records. They were still marked as in development in August 2026.
- [Evidence tracing in agents](https://arxiv.org/abs/2606.04990) surveys how to record what an answer rests on.
- [AgentSight](https://doi.org/10.1145/3766882.3767169) watches an agent from the operating system.

## Sources

- [HarnessTax: How Much Does the Harness Matter for Coding Agents?](../../sources/papers/2612.05657.md), grade B
- [An Empirical Comparison of Agentic AI Frameworks Across Six Language Models](../../sources/papers/doi.org-10.5281-zenodo.21300359-23b27f.md), grade B
- ["Fix This, Please": The Price of Delegating Tasks to the GitHub Copilot Cloud Agent](../../sources/papers/2612.28460.md), grade B
- [Measuring the Energy Cost of Completing Tasks with Quantized Language-Model Agents](../../sources/papers/2610.32417.md), grade B
- [Mark Now, Sweep Later: Scheduling Context Edits under Prefix Caching in LLM Agents](../../sources/papers/2612.28038.md), grade B
- [Residency Is Not Enough: Where Agent Prompts Lose the Prefix Cache, and What the Serving Layer Can Recover](../../sources/papers/2612.11419.md), grade B
- [The Cost of Failure: Quantifying the Downstream Impact of Error Histories in LLM Agents](../../sources/papers/2611.35727.md), grade B
- [AgentRx: Diagnosing AI Agent Failures from Execution Trajectories](../../sources/papers/doi.org-10.18653-2026.findings-emnlp.598-0602f1.md), grade A
- [Understanding Bugs in Modern Agentic Frameworks](../../sources/papers/doi.org-10.1145-3832783.3834378-d9beca.md), grade A
- [Measuring Agents in Production](../../sources/papers/2512.04123.md), grade A
- [Model Context Protocol: key changes in 2026-07-28](../../sources/articles/modelcontextprotocol.io-specification-2026-07-28-changelog-3c3c45.md), grade C
- [Compiling Agent Traces into Typed Workflows for Cheaper and Faster Execution of Recurring Tasks](../../sources/papers/2611.36322.md), grade B
- [RouteMatrix: Do Routers Adapt to Different Model Pools in Agentic Coding?](../../sources/papers/2612.09311.md), grade B
- [From Deterministic Routing to Agentic Systems: Operational Trade-offs in a Voicebot](../../sources/papers/2612.30628.md), grade C
- [Specialize by Subtraction: Deployment-Specific Configuration of Coding Agents](../../sources/papers/2612.08852.md), grade B
- [Can your AI agent be cheaper? Investigating the effects of task specifications on token spend in agentic coding tasks](../../sources/papers/2608.25399.md), grade B
- [GALA: Graph-Augmented LLM Agents for Root Cause Analysis and Incident Response in Microservices](../../sources/papers/doi.org-10.1145-3832783.3834335-f67ed4.md), grade A
- [Six Pitfalls in Measuring the Cost of Coding Agents: Evidence from a Cross-provider Study of Code Mode](../../sources/papers/2612.15434.md), grade B
- [Measuring Session State Recovery for Crashed LLM Agents](../../sources/papers/2612.00477.md), grade B
- [ORCA-bench: How Ready Are Language Model Agents for Oncall?](../../sources/papers/2607.28545.md), grade B
- [Forensic Visibility of Malicious Model Context Protocol (MCP) Servers: An Empirical Study Across Agent and Kernel Trust Boundaries](../../sources/papers/2612.02513.md), grade B
- [What Does a Harness Buy? Tokens, Mostly](../../sources/papers/2610.04433.md), grade A
- [How we rebuilt LangSmith Chat into a persistent agent](../../sources/articles/langchain.com-blog-how-we-rebuilt-langsmith-chat-into-a-persistent-agent-079939.md), grade C
- [Beyond Coding Agents: Deploying LLM Agents for Production Operations at WhatsApp](../../sources/papers/2612.21445.md), grade C
- [Bian Que: An Agentic Framework with Flexible Skill Arrangement for Online System Operations](../../sources/papers/2604.26805.md), grade C
- [RIVA: Leveraging LLM Agents for Reliable Configuration Drift Detection](../../sources/papers/2603.02345.md), grade B
- [VeriOps: Evidence-First Evaluation of Cloud Operations Agents via Immutable Contracts and Fenced Distributed Control](../../sources/papers/2612.29465.md), grade C
- [Where the Tokens Go: Decision Models and Harness Optimizations in a Production Coding Agent](../../sources/papers/2612.11850.md), grade C
- [More with Less: An Empirical Study of Turn-Control Strategies for Efficient Coding Agents](../../sources/papers/2510.16786.md), grade A
- [System Optimizations for Cost-Efficient Agent Harnesses](../../sources/papers/2611.12122.md), grade B
- [Shortening agent skills leaves LLM agent cost unchanged](../../sources/papers/2607.03048.md), grade B
- [Relay-Router: A Model Routing System for Real-World Agents](../../sources/papers/2612.10269.md), grade B
- [How Do AI Agents Spend Your Money? Analyzing and Predicting Token Consumption in Agentic Coding Tasks](../../sources/papers/2604.22750.md), grade B
- [Agentic Coding in the Wild: Characterizing GitHub Copilot Traces at Production Scale](../../sources/papers/2608.00101.md), grade C
- [SWE-Pruner: Self-Adaptive Context Pruning for Coding Agents](../../sources/papers/2601.16746.md), grade B
- [DeepSWE leaderboard](../../sources/articles/deepswe.datacurve.ai-38e36a.md), grade B
- [Tokenomics: Quantifying Where Tokens Are Used in Agentic Software Engineering](../../sources/papers/2601.14470.md), grade B
- [LLMLingua: Compressing Prompts for Accelerated Inference of Large Language Models](../../sources/papers/2310.05736.md), grade A
- [Build, Buy or Share for Enterprise AI Agents: A Stochastic Framework for Cost, Value, Reuse and Rollout Timing](../../sources/papers/2612.31632.md), grade B
- [Token Budgets: An Empirical Catalog of 63 LLM-Agent Budget-Overrun Incidents, with an Affine-Typed Rust Mitigation as a Case Study](../../sources/papers/2606.04056.md), grade B
