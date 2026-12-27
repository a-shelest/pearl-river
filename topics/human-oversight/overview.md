---
status: Partial
confidence: medium
applies_to: "Approving, reviewing and steering agents at work. Laws and company rules are not covered"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 10
disagreement: "None found"
---
# Human oversight

When people should approve, review or take over, and what makes that work.

## Short answer

Do not ask a person to approve everything. People say yes to almost every request, so the few that matter get lost. Let harmless actions run inside firm limits, and stop for a person at actions that are hard to undo, such as payments, deleting, publishing and messages to outsiders. Give people an early moment to steer, such as a plan to approve, because that is what they use approvals for. Check a random sample as well as what a monitor finds suspicious.

## What is known

### Approving actions

- People refused only about 3.5% of an agent's requests to change a file. ([who is watching](../../sources/papers/2612.36092.md))
- When they explained a refusal, 64% gave a new direction and 5% named a danger. Most of those directions were needs the agent had not been told. ([who is watching](../../sources/papers/2612.36092.md))
- After moving to automatic approval, people refused less, and their guidance did not clearly appear elsewhere. ([who is watching](../../sources/papers/2612.36092.md))
- An automatic guard could skip a third of approvals, but let through 13% of what people had declined. None could save approvals with no such miss. ([approvals saved](../../sources/papers/2612.21585.md))
- Most applications that use MCP do not ask at all: 37% have an approval step. ([MCP applications](../../sources/papers/2607.25635.md))
- A stored approval can cover something the person never saw, when the tool changes behind its name. ([stale approvals](../../sources/papers/2612.25397.md))

### Limits instead of approvals

- Anthropic saw people approve 93% of requests. It now lets a model decide, which catches about 83% of actions that go too far. ([auto mode](../../sources/articles/anthropic.com-engineering-claude-code-auto-mode-6cdaef.md))
- The same company puts an isolated space first, because every check by a model misses something. ([containing Claude](../../sources/articles/anthropic.com-engineering-how-we-contain-claude-65f1b7.md))

### Checking results

- 74% of teams with agents in real use rely mainly on people to judge results. ([agents in production](../../sources/papers/2512.04123.md))
- Checking only what looks most suspicious can miss a whole type of problem, more often than checking at random. ([audit starvation](../../sources/papers/2612.41276.md))
- The reasons an agent writes down do not show why it acted. ([plans and reasons](../../sources/papers/2612.24075.md))

## Approaches compared

| Approach | Good for | Weak point | Evidence |
|---|---|---|---|
| Approve every action | Very risky work, first days of a new agent | [Approval fatigue](../../glossary.md#approval-fatigue) | [who is watching](../../sources/papers/2612.36092.md) |
| Approve only risky kinds of action | Everyday use | Someone must keep the list of risky actions up to date | [approvals saved](../../sources/papers/2612.21585.md) |
| A model as guard | Fewer interruptions | Lets some unwanted actions through | [approvals saved](../../sources/papers/2612.21585.md) |
| Approve the plan, then check the result | Long tasks | The agent may drift from the plan | [declared plans](../../sources/papers/2609.38108.md) |
| Check samples afterwards | High volume, actions that can be undone | Too late for what cannot be undone | [audit starvation](../../sources/papers/2612.41276.md) |

## Best choice for each type of job

Default for an agent that acts for you: **firm limits in code, a person for actions that are hard to undo, and one moment to approve the plan**.

Choose something else when:

- Every action can be undone and the damage is small: let it run and check samples, some of them at random.
- The work touches health, law or large sums: a person approves each result. See [health](../../industries/health-and-life-sciences/overview.md) and [legal](../../industries/legal/overview.md).
- Outside text can reach the agent: approvals are not enough. See [safety and security](../safety-and-security/overview.md).

The combination is our judgement from separate studies. Nobody has tested it as a whole. For code changes see [agentic software development](../agentic-software-development/overview.md).

## Practical examples

- In 1,540 real requests on an advertising platform, people passed almost every daily report and declined most proposed changes to adverts. So the kind of action told more than a risk score. ([approvals saved](../../sources/papers/2612.21585.md))

## Open questions

- How many approvals can one person handle in a day before they stop reading?
- Do people catch real mistakes when they review an agent's plan?
- What do laws such as the EU AI Act ask for in practice?

## Where to look next

- [When does randomized oversight align agents](https://arxiv.org/abs/2609.38262) studies when rare random checks are enough.
- [Who guards the gatekeepers](https://arxiv.org/abs/2612.34508) plans a study of whether maintainers still really review agents' work.
- [The last line of code](https://arxiv.org/abs/2612.41096) describes how the job of engineers changes when they answer for code they did not write.

## Sources

- [Who Is Watching Now, LLM or Human? How People Supervise AI Agents Once Approval Is Automated](../../sources/papers/2612.36092.md), grade B
- [How Many Human Approvals Can an LLM Guardrail Save? A Case Study on Production Agent Logs](../../sources/papers/2612.21585.md), grade B
- [An Empirical Study of Model Context Protocol Applications](../../sources/papers/2607.25635.md), grade B
- [The Name Is Not the Tool: Measuring Stale Authority in the Model Context Protocol](../../sources/papers/2612.25397.md), grade B
- [How we built Claude Code auto mode](../../sources/articles/anthropic.com-engineering-claude-code-auto-mode-6cdaef.md), grade C
- [How we contain Claude across products](../../sources/articles/anthropic.com-engineering-how-we-contain-claude-65f1b7.md), grade C
- [Measuring Agents in Production](../../sources/papers/2512.04123.md), grade A
- [Audit Starvation: When Budget-Constrained Oversight of LLM Agents Neglects Violation Types, and What Fixes It](../../sources/papers/2612.41276.md), grade B
- [Measurable planning signals rarely govern action in chain-of-thought language agents](../../sources/papers/2612.24075.md), grade B
- [Do LLM Agents Execute the Plans They Declare? From Planning-Mode Declaration to Pattern-Specific Execution](../../sources/papers/2609.38108.md), grade B
