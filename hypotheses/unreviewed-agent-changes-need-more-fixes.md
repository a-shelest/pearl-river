---
status: open
job: Deciding which agent changes may merge without review
opened: "2026-12-28"
result_expires: none
---
# Agent changes merged without any review need more bug fixes later than similar agent changes that were reviewed

## Null hypothesis

Similar changes by agents need the same number of later fixes, reviewed or not.

## What would disprove it

Written before looking for evidence. "Similar" means the same project, about the same size, and the same kind of work. Any one of these makes it wrong:

- In at least two independent studies or data sets that compare similar agent changes, those merged without review are not corrected more often within 180 days.
- The difference goes away once size, kind of work and project are taken into account.
- Projects that start to review agent changes see no fall in later bug fixes on them, over at least six months.

If only changes above a certain size or risk show the difference, the hypothesis is too broad and must be rewritten for those changes. Human and agent review should be counted separately, because one may help and the other not.

## Evidence it came from

- [Measuring the Post-Merge Fate of Agentic Code](../sources/papers/2607.09902.md) suggested it: projects that merge more without review have more upkeep of agent code. It compares whole projects and counts all upkeep, so it cannot show this for single changes. This does not count as proof.
- [Benchmarking Code Review Agents on Bug Detection](../sources/papers/2610.13668.md) suggested that review finds real bugs before the merge. This does not count as proof.

## Evidence for

Nothing yet.

## Evidence against

Nothing yet.

## History

- 2026-12-28: opened.
- 2026-12-28, weekly review: stays open, with no evidence on either side. [Meta's report](../sources/papers/2605.30208.md) has fewer reverts for changes that skipped a person, but most of them had an AI review and all were chosen for low risk, so they are not similar changes. [The study of public pull requests](../sources/papers/2612.33959.md) does not follow what happened after the merge.
- 2026-12-28, first snapshot: read [Faros on teams with much AI](../sources/articles/faros.ai-blog-ai-acceleration-whiplash-takeaways-b1b74b.md). Unreviewed changes and incidents rose together, but it does not compare similar changes, so it counts for neither side.
- 2026-12-28, first snapshot: read [how long agent code lives](../sources/papers/2601.16809.md). Lines from assistants that a developer starts and reviews were changed later than lines by people, and lines from an agent that works more alone were not. That fits the hypothesis, but the tools and tasks differ too, and the difference vanished when every line counted the same. It counts for neither side.
- 2026-12-29, reading: two studies of public pull requests, [who reviews](../sources/papers/2605.02273.md) and [why changes are turned down](../sources/papers/2605.22534.md), do not follow what happens after the merge. They count for neither side. The first shows that reviews by people and by programs must be counted apart.
