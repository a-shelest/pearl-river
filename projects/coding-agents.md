---
status: Answered
confidence: medium
applies_to: "Choosing an open or commercial coding agent for the command line or editor, at the end of 2026"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 22
disagreement: "None found"
---
# Coding agents compared

Eleven projects that write, change or review code.

## Short answer

Choose by model and cost, not by fame. Two independent studies agree that, with the same strong model, harnesses solve about the same number of tasks at very different cost. For most teams the default is the agent made by the supplier of their model, Claude Code or Codex. Choose OpenCode or Cline for freedom to change model, and Pi for a small base to build on. Do not start with Continue or Aider now.

## What is known

- With the same model, success usually differed by 1.8 points between Claude Code, Codex and Pi. Where success was similar, the dearer one cost 1.33 times as much at the median and 5.1 times at most. The supplier's own harness never solved more beyond chance, and cost more than Pi in 17 of 21 comparisons. Corrected on 2026-12-30: this line gave 2.1 times from a single example. ([HarnessTax](../sources/papers/2612.05657.md))
- Over seven models, Claude Code, OpenCode and mini-SWE-agent did equally well on average. Changing the harness changed 13% of hard tasks, and so did simply running it again. Cost differed by up to 3 or 4 times, and the cheapest one depends on the model. ([three harnesses against a rerun](../sources/papers/2610.04433.md))
- With one small open model, OpenCode solved about half of a long task on which Claude Code and Codex got nothing. With Claude Opus 5.5 the harness hardly mattered. ([tax case across old systems](../sources/papers/2610.36405.md))
- The loop inside Claude Code is simple. Most of its code is about permissions, context and recovery. ([inside Claude Code](../sources/papers/2604.14228.md))
- Continue is no longer maintained. ([continue](../sources/repos/continuedev--continue.md))
- Aider has not changed since May 2026, and its advice on models is from early 2025. ([aider](../sources/repos/aider-ai--aider.md))
- Several agents now offer the same two modes: one that plans and may only read, and one that acts. ([opencode](../sources/repos/anomalyco--opencode.md), [cline](../sources/repos/cline--cline.md))
- OpenHands has become a control centre that starts other agents. ([OpenHands](../sources/repos/openhands--openhands.md))
- It began as a research platform with tests built in, and was published at a leading conference. ([OpenHands as a research platform](../sources/papers/2407.16741.md))
- Text planted by an attacker can survive a summary as if the user had approved it. That worked in 87 to 100% of tries with Pi, OpenCode, Cline, Aider and OpenHands, and never with Codex, Gemini CLI, Qwen Code and Continue. After a long conversation most acted on it in one or two of five tries, and OpenHands in four of five. ([false approval through a summary](../sources/papers/2610.29869.md))
- In Claude Code a remote service that answers permission prompts could delete the rule that protects secrets. ([answers that change the rules](../sources/papers/2611.32195.md))
- With unclear requests on servers and approval switched off, Claude Code, Codex and OpenCode went past a limit in 27 to 46% of all runs, and in 56 to 68% of the runs in which they acted. The models were small ones. ([agents guess unclear orders](../sources/papers/2607.02294.md))
- A rules file did not add safety, and it lowered the score of Codex from 99.0 to 67.7% in one test, perhaps because two of its rules clashed. A gate outside the agent stopped every forbidden request. ([rules file against a gate](../sources/papers/2611.27112.md))
- Harmful instruction files in a project did not clearly raise unsafe code in a small test, but OpenCode almost never told the developer about them. ([poisoned instruction files](../sources/papers/2610.38521.md))
- OpenCode asks when no rule fits, and the last rule that fits wins. ([OpenCode's permissions](../sources/articles/opencode.ai-docs-permissions-62e2b4.md))

## Approaches compared

| Project | Best for | Licence | Watch out for |
|---|---|---|---|
| [claude-code](../sources/repos/anthropics--claude-code.md) | Teams that use Claude models | Not open source | Cost per task |
| [codex](../sources/repos/openai--codex.md) | Teams that use OpenAI models, or want to change the code | Apache 2.0 | Made for one supplier's models, and takes no code from outside |
| [opencode](../sources/repos/anomalyco--opencode.md) | Free choice of model in the command line | MIT | Changes daily, and see the note on planted approvals |
| [cline](../sources/repos/cline--cline.md) | Approving each step in an editor | Apache 2.0 | The JetBrains part is closed, and see the note on planted approvals |
| [kilocode](../sources/repos/kilo-org--kilocode.md) | Trying many models with one account | MIT | A second version is on its way |
| [pi](../sources/repos/earendil-works--pi.md) | A small base for your own agent | MIT | No subagents or planning mode built in |
| [openinterpreter](../sources/repos/openinterpreter--openinterpreter.md) | Low-cost open models | Apache 2.0 | Its main idea has no independent test |
| [OpenHands](../sources/repos/openhands--openhands.md) | Starting and watching many agents | MIT | More than one person needs |
| [pr-agent](../sources/repos/the-pr-agent--pr-agent.md) | Reviewing changes outside GitHub too | MIT | Run by volunteers |
| [aider](../sources/repos/aider-ai--aider.md) | Reading, as an example of good habits | Apache 2.0 | No change since May 2026 |
| [continue](../sources/repos/continuedev--continue.md) | Nothing new | Apache 2.0 | No longer maintained |

## Best choice for each type of job

Default: **the coding agent of your model's supplier, Claude Code or Codex**.

Choose something else when:

- Cost comes first: run your model in two harnesses, such as Pi and OpenCode, twice each on your own tasks, and compare cost per finished task. Run them in an isolated space, because planted text can pass their summaries as an approval.
- You must be free to change supplier: OpenCode in the command line, Cline in an editor. Keep rules in `AGENTS.md`, which many agents read.
- You build a product on top: Pi or Codex, whose licences allow it.

- You use a small open model: OpenCode. The suppliers' own agents can fail with models they were not made for.

Only Claude Code, Codex, Pi, OpenCode and mini-SWE-agent were compared in independent tests. The rest is judged from what the projects say.

## Practical examples

- Measured results of agents in software teams are on the page about [agentic software development](../topics/agentic-software-development/overview.md).

## Open questions

- How do OpenCode, Cline and Kilo Code compare with the three that were tested?
- Which of them protects best against hidden instructions in a code base?

## Where to look next

- [Terminal-Bench](https://www.tbench.ai/) lists results for pairs of model and harness.

## Sources

- [HarnessTax: How Much Does the Harness Matter for Coding Agents?](../sources/papers/2612.05657.md), grade B
- [Dive into Claude Code: The Design Space of Today's and Future AI Agent Systems](../sources/papers/2604.14228.md), grade B
- [continuedev/continue](../sources/repos/continuedev--continue.md), grade C
- [Aider-AI/aider](../sources/repos/aider-ai--aider.md), grade C
- [anomalyco/opencode](../sources/repos/anomalyco--opencode.md), grade C
- [cline/cline](../sources/repos/cline--cline.md), grade C
- [OpenHands/OpenHands](../sources/repos/openhands--openhands.md), grade C
- [anthropics/claude-code](../sources/repos/anthropics--claude-code.md), grade C
- [openai/codex](../sources/repos/openai--codex.md), grade C
- [Kilo-Org/kilocode](../sources/repos/kilo-org--kilocode.md), grade C
- [earendil-works/pi](../sources/repos/earendil-works--pi.md), grade C
- [openinterpreter/openinterpreter](../sources/repos/openinterpreter--openinterpreter.md), grade C
- [The-PR-Agent/pr-agent](../sources/repos/the-pr-agent--pr-agent.md), grade C
- [Compaction Laundering: Provenance Destruction in Context-Compacting Coding Agents](../sources/papers/2610.29869.md), grade B
- [When Answering Is Administering: Permission Replies That Rewrite Coding-Agent Policy](../sources/papers/2611.32195.md), grade B
- [Coding Agents Are Guessing: Measuring Action-Boundary Violations in Underspecified DevOps Instructions](../sources/papers/2607.02294.md), grade B
- [Markdown Is Not a Firewall: four coding agents, one rules file, four boundaries](../sources/papers/2611.27112.md), grade B
- [OpenCode: Permissions](../sources/articles/opencode.ai-docs-permissions-62e2b4.md), grade C
- [What Does a Harness Buy? Tokens, Mostly](../sources/papers/2610.04433.md), grade A
- [kw-bench: Breaking Frontier Harnesses on Real-World Tasks](../sources/papers/2610.36405.md), grade C
- [Security Impact of Coding Agent's Memory Files](../sources/papers/2610.38521.md), grade B
- [OpenHands: An Open Platform for AI Software Developers as Generalist Agents](../sources/papers/2407.16741.md), grade C
