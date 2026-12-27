# Best choice for each type of job

One default for each job, and the priorities that would change it: delivery speed, correctness and security, build and test speed, ease of change, running cost, freedom to move, and how much human time it needs.

A job is listed once the evidence supports a choice. Until then its topic page shows what is known.

| Job | Default choice | Choose something else when | Evidence | Reviewed |
|---|---|---|---|---|
| [Reviewing changes written by agents](topics/agentic-software-development/overview.md#best-choice-for-each-type-of-job) | One agent reviews every change, and a person approves all but small changes that would do little harm if wrong. Low confidence: only companies that built such systems have measured them | Correctness and security come first: a person approves every change. Running cost comes first: use a small model for simple changes | [Review agents](sources/papers/2610.13668.md), [code after the merge](sources/papers/2607.09902.md), [enterprise study](sources/papers/2607.01904.md), [Meta](sources/papers/2605.30208.md), [Roblox](sources/papers/2612.17494.md) | 2026-12-28 |
