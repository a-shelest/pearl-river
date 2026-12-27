---
status: open
job: Delivering software in a team where agents write most of the code
opened: "2026-12-28"
result_expires: none
---
# When agents write most of a team's code, human review limits delivery more than writing does

## What would disprove it

Written before looking for evidence. Any one of these makes it wrong:

- In at least two other teams or companies where agents write most changes, the time a change waits for or spends in human review is not a larger share of its total time than before.
- Adding review capacity, or letting low-risk changes skip human review, does not shorten the time from first commit to merge.
- Something else, such as unclear requirements, slow tests or release steps, takes a larger share of that time in most teams measured.

If teams only keep pace by dropping human review, and defects then rise, that supports the hypothesis. If defects do not rise after at least six months, human review was a habit and not a real limit, and the hypothesis needs rewriting.

## Evidence it came from

- [AI Writes Faster Than Humans Can Review](../sources/papers/2607.01904.md) suggested it: one company, where the load on each reviewer doubled. This does not count as proof.
- [Many SWE-bench-Passing PRs Would Not Be Merged into Main](../sources/articles/metr.org-notes-2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-ma-8d8218.md) suggested that tests cannot simply replace the reviewer. This does not count as proof.

## Evidence for

- [Meta's report on low-risk changes](../sources/papers/2605.30208.md), grade C. The share of changes reviewed within 24 hours fell while agents raised output. Low-risk changes that skipped a person spent 35% less time in review at the median. This is weak support: they were chosen for being simple, and the paper does not say what share of the total time review takes.

## Evidence against

Nothing yet.

## History

- 2026-12-28: opened. The abstract of [a study of public pull requests by agents](https://arxiv.org/abs/2612.33959) had already been seen. It says most of them get no visible review, so it is a good first test.
- 2026-12-28: read [that study](../sources/papers/2612.33959.md). It counts for neither side, because it does not measure waiting time and cannot say why review was missing.
- 2026-12-28: read [Roblox's report](../sources/papers/2612.17494.md). Its authors believe that waiting for approval is the limit, but they give no times, so it does not count as evidence.
- 2026-12-28, weekly review: stays open. The one piece of evidence added since it was opened is weak and comes from a single company about itself. The test needs times from at least two other teams, or the share of time that review takes, and neither was found.
