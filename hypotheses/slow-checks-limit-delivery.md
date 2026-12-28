---
status: open
job: Choosing tools and tests for a project where agents write most of the code
opened: "2026-12-28"
result_expires: none
---
# When agents write the code, the time and reliability of automatic checks affect delivery more than the time to write code

Part of the [central hypothesis](central-hypothesis.md). An agent runs the build and the tests many times for each change, so slow or unreliable checks may cost more than before.

## What would disprove it

Written before looking for more evidence. Any one of these makes it wrong:

- In at least two independent data sets of work by agents, waiting for builds and tests is a smaller share of the time to a finished change than the agent's own writing and thinking.
- Making the checks clearly faster, for example twice as fast, does not shorten the time to a finished change or raise the number of changes that pass.
- Tests that sometimes fail without a reason do not cost agents more extra attempts than reliable ones.

## Evidence it came from

- [Agents in automatic checks](../sources/papers/doi.org-10.1145-3793302.3793585-e75463.md) suggested that failed checks and their repair are a large part of agents' work. This does not count as proof.

## Evidence for

Nothing yet.

## Evidence against

Nothing yet.

## History

- 2026-12-28: opened. It does not cover the time for human review, which has [its own hypothesis](human-review-limits-delivery.md).
