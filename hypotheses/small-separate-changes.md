---
status: open
job: Dividing work between agents
opened: "2026-12-28"
result_expires: none
---
# Agents deliver a feature faster, without more faults, as small changes that merge separately than as one large change

Part of the [central hypothesis](central-hypothesis.md). Small changes are established advice for people. Agents can write a large change in one go, so the reason for the advice has to be tested again.

## What would disprove it

Written before looking for more evidence. Any one of these makes it wrong:

- In at least two independent comparisons, one large change reaches the main version as fast as small ones, with no more faults later.
- Merge conflicts and repeated checks of small parallel changes cost more time than they save.
- Small changes in sequence do as well as small changes in parallel. Then the size matters, and independent delivery does not.

## Evidence it came from

- [Review agents](../sources/papers/2610.13668.md) suggested it: review agents do worst on large or mixed changes. This does not count as proof.

## Evidence for

Nothing yet.

## Evidence against

Nothing yet.

## History

- 2026-12-28: opened. [Sample 3](../docs/superpowers/specs/2026-12-27-first-samples.md) compares the three ways directly.
