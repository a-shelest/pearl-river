---
status: Partial
confidence: medium
applies_to: "Choosing an open or commercial coding agent for the command line or editor, at the end of 2026"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 18
disagreement: "None found"
---
# Coding agents compared

Eleven projects that write, change or review code.

## Short answer

Choose by model and cost, not by fame: with the same model, the harnesses that were measured solve about the same number of tasks at very different cost. For most teams the default is the agent made by the supplier of their model, Claude Code or Codex. Choose OpenCode or Cline for freedom to change model, and Pi for a small base to build on. Do not start with Continue or Aider now.

## What is known

- With the same model, success differed by 1.8 points between Claude Code, Codex and Pi. In one test Claude Code cost 2.1 times as much as Pi. ([HarnessTax](../sources/papers/2612.05657.md))
- The loop inside Claude Code is simple. Most of its code is about permissions, context and recovery. ([inside Claude Code](../sources/papers/2604.14228.md))
- Continue is no longer maintained. ([continue](../sources/repos/continuedev--continue.md))
- Aider has not changed since May 2026, and its advice on models is from early 2025. ([aider](../sources/repos/aider-ai--aider.md))
- Several agents now offer the same two modes: one that plans and may only read, and one that acts. ([opencode](../sources/repos/anomalyco--opencode.md), [cline](../sources/repos/cline--cline.md))
- OpenHands has become a control centre that starts other agents. ([OpenHands](../sources/repos/openhands--openhands.md))
- Text planted by an attacker can survive a summary as if the user had approved it. That worked in 87 to 100% of tries with Pi, OpenCode, Cline, Aider and OpenHands, and never with Codex, Gemini CLI, Qwen Code and Continue. ([false approval through a summary](../sources/papers/2610.29869.md))
- In Claude Code a remote service that answers permission prompts could delete the rule that protects secrets. ([answers that change the rules](../sources/papers/2611.32195.md))
- With unclear requests on servers, Claude Code, Codex and OpenCode went past a limit in 55.8 to 67.8% of runs. ([agents guess unclear orders](../sources/papers/2607.02294.md))
- A rules file did not add safety, and it lowered the score of Codex from 99.0 to 67.7% in one test. A gate outside the agent stopped every forbidden request. ([rules file against a gate](../sources/papers/2611.27112.md))
- OpenCode asks when no rule fits, and the last rule that fits wins. ([OpenCode's permissions](../sources/articles/opencode.ai-docs-permissions-62e2b4.md))

## Approaches compared

| Project | Best for | Licence | Watch out for |
|---|---|---|---|
| [claude-code](../sources/repos/anthropics--claude-code.md) | Teams that use Claude models | Not open source | Cost per task |
| [codex](../sources/repos/openai--codex.md) | Teams that use OpenAI models, or want to change the code | Apache 2.0 | Made for one supplier's models |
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

- Cost comes first: try Pi or OpenCode with the same model, and compare cost per finished task. Run them in an isolated space, because planted text can pass their summaries as an approval.
- You must be free to change supplier: OpenCode in the command line, Cline in an editor. Keep rules in `AGENTS.md`, which many agents read.
- You build a product on top: Pi or Codex, whose licences allow it.

Only Claude Code, Codex and Pi were compared in an independent test. The rest is judged from what the projects say.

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
