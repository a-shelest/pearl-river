---
status: open
job: Choosing a programming language when agents write most of the code
opened: "2026-12-28"
result_expires: none
---
# Agents build software that is more correct in languages and set-ups that catch mistakes before the program runs

Part of the [central hypothesis](central-hypothesis.md). People often choose languages that are quick to write. If writing is cheap, firm feedback from a compiler or a type checker may be worth more.

## What would disprove it

Written before looking for more evidence. Any one of these makes it wrong:

- In at least two independent comparisons on software that is changed several times, a language without strict checks passes as many hidden tests as strict ones, for no more cost.
- Adding a strict type checker to the same language does not lower the number of faults.
- How much of a language the models have seen explains the results better than how strict it is.

## Evidence it came from

- [Compiler inside the agent](../sources/papers/2605.15238.md) suggested it: checking with the compiler gave up to 11% more passed tests. This does not count as proof.
- [Types that guide the model](../sources/papers/2504.09246.md) suggested that types prevent compile faults. This does not count as proof.

## Evidence for

Nothing yet.

## Evidence against

Nothing yet.

## History

- 2026-12-28: opened. What was read before points partly the other way. In [tests in eight languages](../sources/papers/2609.34752.md) agents did best in Python, where types are optional, and were weak in Go. [Languages and tokens](../sources/papers/2607.22807.md) found Python the cheapest. Both use short or repair tasks and not software that is changed over time, so they were not counted.
