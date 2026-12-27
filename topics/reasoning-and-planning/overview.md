---
status: Partial
confidence: medium
applies_to: "How agents plan and act over many steps. How models are trained to reason is not covered"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 6
disagreement: "Enforcing a plan helped a lot in one study, while giving a plan rarely changed success in another. See What is known"
---
# Reasoning and planning

How agents decide what to do next, and what makes their plans useful.

## Short answer

Plan once at the start and again when something important changes, not before every step. A written plan mostly helps people steer the agent. It does not make the agent succeed by itself, and agents often drift from it. If the order matters, let code enforce it. Judge an agent by what it did, not by the reasons it gives.

## What is known

### Planning

- Planning before every step cost more and did worse on long tasks than planning when needed. Never planning was also worse. ([plan or act](../../sources/papers/2509.03581.md))
- Agents drift from their own plans. Only 22% to 45% of runs kept the plan's structure on three tests. When code enforced it, success rose from 0.48 to 0.92 in a game, but only from 0.36 to 0.44 on real bug fixes. ([declared plans](../../sources/papers/2609.38108.md))
- A given plan steers an agent strongly, but in another study it rarely changed whether the task succeeded, and it raised the tokens used. ([default trap](../../sources/papers/2609.36829.md))
- The order of a list works like a hidden instruction. Turning it round changed the agent's first choice by 63 to 98 points. ([default trap](../../sources/papers/2609.36829.md))

### Reasoning

- Stated reasons are not a reliable record. Four open models described the right plan in most cases but acted on it in 24% to 45% of the cases where it mattered. ([plans and reasons](../../sources/papers/2612.24075.md))
- Failed steps left in the history make later steps worse, beyond the effect of a longer text. ([cost of failure](../../sources/papers/2611.35727.md))
- Asking an agent to check its work helps for a few rounds only. ([checking loops](../../sources/papers/2612.35337.md))

## Approaches compared

| Approach | Good for | Weak point | Evidence |
|---|---|---|---|
| Act step by step without a plan | Short tasks | Loses the thread on long ones | [plan or act](../../sources/papers/2509.03581.md) |
| Plan before every step | Nothing found | Costly, and worse on long tasks | [plan or act](../../sources/papers/2509.03581.md) |
| Plan at the start, then again on change | Long tasks | The agent may drift | [plan or act](../../sources/papers/2509.03581.md), [declared plans](../../sources/papers/2609.38108.md) |
| Plan enforced by code | A known order of steps | Less flexible | [declared plans](../../sources/papers/2609.38108.md) |

## Best choice for each type of job

Default for a long task: **one plan at the start that a person can read and change, and a new plan when a step fails or the facts change**.

Choose something else when:

- The order of steps is a rule, for example for safety or law: put it in code. See [workflows](../workflows-and-orchestration/overview.md).
- The task takes a few steps: skip the plan.
- The agent has failed several times: start again from a short summary of what was learned, not from the full history.

The evidence is a handful of preprints from 2025 and 2026, some of them on games and small models.

## Practical examples

- For planning software features, see [requirements and planning](../../practice/process/requirements-and-planning.md).

## Open questions

- How often should a strong model of 2026 plan again on real work?
- Does letting a model think longer pay off in agents, and for which steps?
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
