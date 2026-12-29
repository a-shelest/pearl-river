---
status: open
job: Delivering software in a team where agents write most of the code
opened: "2026-12-28"
result_expires: none
---
# When agents write most of a team's code, human review limits delivery more than writing does

## Null hypothesis

Human review takes the same share of delivery time, or less, when agents write most of the code.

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

- [LinearB on delivery times](../sources/articles/linearb.io-library-software-delivery-c81e2f.md), grade C. In 8.1 million changes, those by agents wait 17.6 hours for a reviewer against 3.4 for others, at the 75th percentile. It sells tools for measuring this, and does not give the share of the total time.
- [Faros on teams with much AI](../sources/articles/faros.ai-blog-ai-acceleration-whiplash-takeaways-b1b74b.md), grade C. Changes merged without any review rose 31.3% and incidents for each change more than tripled, as teams went from little to much use of AI. That fits teams that keep pace by dropping review. There is no control group.

- [A study of 655 firms](../sources/articles/fion.ac-jellyfish.pdf-f70c9b.md), grade B. After agents arrived, pull requests for each worker rose by 35.7% and finished tasks by 13.7%, which could be chance. Time from the request for review to the merge rose by 56.1%. The delay grew most in firms with many code projects, which fits review as the limit. This is the strongest support so far, and independent of any seller. It falls short in two ways: about a third of the developers used agents, not most, and the release step was not measured.
- [Writing and shipping code](../sources/articles/nber.org-papers-w35275-36a18d.md), grade B. Saved changes rose by 240% and releases by 30%. It fits, but does not say which step holds the work back.

## Evidence against

- [LinearB on delivery times](../sources/articles/linearb.io-library-software-delivery-c81e2f.md), grade C. In the same data the release step is the longest one: 16 to 106 hours in good teams, against 3 to 14 for review and 1 to 4 for waiting. This covers all changes, and not only teams where agents write most of the code.

## History

- 2026-12-28: opened. The abstract of [a study of public pull requests by agents](https://arxiv.org/abs/2612.33959) had already been seen. It says most of them get no visible review, so it is a good first test.
- 2026-12-28: read [that study](../sources/papers/2612.33959.md). It counts for neither side, because it does not measure waiting time and cannot say why review was missing.
- 2026-12-28: read [Roblox's report](../sources/papers/2612.17494.md). Its authors believe that waiting for approval is the limit, but they give no times, so it does not count as evidence.
- 2026-12-28, weekly review: stays open. The one piece of evidence added since it was opened is weak and comes from a single company about itself. The test needs times from at least two other teams, or the share of time that review takes, and neither was found.
- 2026-12-28, first snapshot: two sources added, for and against. The release step may be the larger limit in many teams, which is the third point of the test. What is still missing is the same split by step for teams where agents write most changes.
- 2026-12-30: the line on the 655 firms said that AI review tools did not remove the delay. The study did not test that, so the sentence was taken out. The result stays open.
- 2026-12-29: two academic studies added, both for. Stays open, because neither covers teams where agents write most of the code, and neither compares review with the release step.
