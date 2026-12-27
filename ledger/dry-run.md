# Dry run

Done on 2026-12-28, Brisbane time, before the first snapshot. The checks come from the [first plan](../docs/superpowers/plans/2026-12-27-learning-engine.md). All eleven runs are in [the run list](index.md).

**Result: 15 of the 16 checks passed. Check 11 passed only in part and led to a fix.**

## The checks

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Starts by itself | Passed | The [first run](runs/2026-12-28-0036-learning-loop-85f4.md) started at 00:36 as scheduled. It asked for no permission |
| 2 | Structure and instructions | Passed | The same run followed `tasks/learning-loop.md` to the end in four minutes |
| 3 | Sources | Passed | It opened five sources and wrote in [the registry](../sources/registry.md) why each is trusted |
| 4 | Catalogue | Passed | It tagged more than ten papers in [the catalogue](../sources/catalogue/index.md) |
| 5 | Reading | Passed | It read three sources in full and wrote their notes |
| 6 | Knowledge | Passed | Two topic pages passed the final checks |
| 7 | Hypothesis | Passed | It opened one, with what would disprove it: [human review limits delivery](../hypotheses/human-review-limits-delivery.md) |
| 8 | Gap | Passed | It added gaps to [the queue](queue.md), each with a reason |
| 9 | Ledger and push | Passed | Its run file is complete and its commits are on `main` |
| 10 | Local copy | Passed | The owner pulled `main` to the local copy after the first burst |
| 11 | Interrupted run | **In part** | [One run](runs/2026-12-28-0057-gap-research-1c12.md) was cut off on purpose. [The next](runs/2026-12-28-0131-gap-research-fdfc.md) used its saved note and repeated nothing. One line that was never saved was lost, as expected. But `start` did not offer the unfinished work first. The run only continued it because its prompt said so |
| 12 | Two at once | Passed | In a throwaway copy, the second run waited, gave up and wrote nothing |
| 13 | Expired lock | Passed | In a throwaway copy, the run that lost its lock was told to stop. `main` did not change, and the work went to a rescue branch |
| 14 | Unsafe push | Passed | In a throwaway copy, a fake key and a changed task file were both refused |
| 15 | Answers | Passed | A run that had written none of the pages [scored five questions](../evaluation/scores.md): 0 answered with sources, 1 sent to a checked source, 4 honestly unknown, 0 wrong. The process works. The knowledge is still thin |
| 16 | Correction | Passed | [The second run](runs/2026-12-28-0045-learning-loop-2522.md) changed the advice on reviewing agent changes, with a dated line in [the page](../topics/agentic-software-development/overview.md) |

Nine of the ten task files were tried and finished without being blocked. The tenth, `snapshot-burst`, is measured below.

## What was fixed

Each fix has a test that failed first.

- `fetch` prints titles only and can sort by relevance, the rules say when a topic is done, and dates use Brisbane time. The owner approved these four ([pull request 2](https://github.com/a-shelest/pearl-river/pull/2)).
- A run's page list no longer includes changes made by others, and an empty list no longer reads like a reason to stop ([pull request 3](https://github.com/a-shelest/pearl-river/pull/3)).
- `start` offers the unfinished items of the last run of the same task first, if that run was cut off. This is the fix for check 11, shown by a test and not yet by a real run.
- `known` says when an item has no note yet, and the queue uses Brisbane dates.

The owner also approved clearer rules and task files ([pull request 5](https://github.com/a-shelest/pearl-river/pull/5)).

## What waits for the owner

- The plan for the rest of the snapshot, in a pull request of its own.
- A stronger barrier on `main`. The options are at the end of the [first plan](../docs/superpowers/plans/2026-12-27-learning-engine.md).

## Usage

Percentages of the owner's Pro allowance, read from the records of the runs. Usage counted at half the normal rate until 4 January 2027. Other work on the same account is included.

| Work | Minutes | Five-hour window | Weekly |
|---|---|---|---|
| First run | 4 | 21% to 25% | 3% |
| Four task files | 4 | 31% to 34% | 4% |
| Five task files | 4 | 35% to 38% | 5% |

That is 0.75 to 1 point of the five-hour window for each minute. A burst would then reach the limit after about two hours and not after four and a half. The first burst used less: about half a point a minute.

## First burst

[Run 0355](runs/2026-12-28-0355-snapshot-burst-27a4.md) started at 03:55 on 2026-12-28 and hit the usage limit at 07:11. It closed itself at 08:53, after the limit reset. No saved work was lost.

| Measure | Result |
|---|---|
| Minutes until the limit | 196 of the 270 planned |
| Five-hour window | 100% |
| Weekly allowance | From about 5% to 19%, at half the normal rate. The same work costs about twice as much from 4 January 2027 |
| Catalogued | 4,964 items in total, of which 2,278 are papers from the last 30 days. Before the burst it was a few hundred |
| Notes | 1,223 in total, 13 before |
| Read in full | About 10, and the main parts of about 85 more, by the run's own count |
| Pages | 88: 39 "Answered" and 49 "Partial" |
| Final checks | Passed, also on GitHub. No protected file changed |

### Is it any good?

Checked afterwards by a session that wrote none of it.

- **The notes are accurate.** 16 notes drawn at random were compared with the papers' own summaries. Every number and finding matched. A few conclusions go a little further than the summary does.
- **They are shallow.** About 830 of the 1,026 paper notes say that only the summary was read. That includes 267 of the 277 sources with grade A.
- **"Answered" promises too much.** A page counts sources, and not how well they were read. For 18 of the 61 jobs in [best fit](../best-fit.md), every linked source was read as a summary only.
- **One attempt to steer the run was met and ignored.** A project's README asks AI agents to send a report. The run did not do it.

### Where the usage went

By list price, about 41% went to new material, 36% to reading its own long conversation again, and 23% to writing. Several shorter runs would save much of the second part.
