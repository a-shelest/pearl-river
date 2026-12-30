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

## First reading burst

Three runs of up to 60 minutes on 2026-12-29: [0100](runs/2026-12-29-0100-snapshot-reading-841a.md), [0210](runs/2026-12-29-0210-snapshot-reading-914c.md) and [0320](runs/2026-12-29-0320-snapshot-reading-9e1e.md). All three finished, and nothing was lost.

| Measure | Result |
|---|---|
| Five-hour window | 34% after the first run, 64% after the second, 99% after the third. So three runs of an hour fill it |
| Weekly allowance | 32% after the first run, 40% after the third, still at half the normal rate |
| Read beyond the summary | 257 papers by the first run. The plan asked for 60 |
| Raised to `main` by the second run | About 630 notes, but mostly from the summary, the stated limits and passages around key numbers |
| Checked again by the third run | About 330 of those notes, about 180 of them in method, results and limits |
| Notes corrected | About 130 in all three runs |
| Default choices | 7 replaced, 3 made more exact |

### Is it any good?

- **The five fixed questions:** 5 of 5 answered with sources, by a run that wrote none of the pages. The day before it was 0 of 5. The [scores](../evaluation/scores.md) name a weak spot in each answer.
- **A new sample:** 12 notes drawn at random, four from each run, were compared with the papers by a session that did not write them. Every number that was checked was right. Twelve are too few to prove much: with one wrong note in six, a sample of four finds none about half the time.
- **The first check was too kind.** It compared 16 notes with the summaries of their papers and found no fault. Reading the papers themselves found a wrong or misleading statement in about one note in six. Most had the right number with the wrong meaning.
- **Hand-over between runs works.** Each run started from what the last one had saved. But the reading list ran out during the second run, so the third got a new task shortly before it started: check the notes of the second.

### What follows

Both conditions for the second burst are met, so it runs on 30 December. The reading list is empty, so it checks the notes from the second run that nobody has checked yet, about 300, and then fills gaps.

### Added later that day

The words `summary`, `main` and `full` were replaced by the reading levels L1 to L4. All 1,184 notes marked `main` or `full` became L2, and none became L3, because no note recorded a critical review. The second burst therefore starts with an audit of 45 minutes, in a random order that is fixed beforehand, and then reviews the notes behind default choices. The [lessons](lessons.md) say how we will know whether that helps.

## Second reading burst

Three runs on 2026-12-30: [0100](runs/2026-12-30-0100-snapshot-reading-e2a1.md), [0210](runs/2026-12-30-0210-snapshot-reading-ef58.md) and [0320](runs/2026-12-30-0320-snapshot-reading-4e16.md). All three finished, and nothing was lost.

| Measure | Result |
|---|---|
| Random audit of notes at level L2, the baseline of [L-001](lessons.md) | 9 of 60 misleading, 15%, with a 95% interval from 8 to 26%. 19 more had loose wording |
| Notes reviewed critically (L3) | 277 of 1,268: 20 by the first run, 141 by the second and 116 by the third. All 60 audited notes are among them |
| Misleading before their review, by the reviewers' own judgement | About 42 of 277, or 15% |
| Default choices | None replaced. One lost confidence: PostgreSQL that also holds the vectors went from medium to low, because no test compared it with a separate vector database |
| Defaults with a source at L3 | 54 of 66. The other 12 describe their evidence in words and link no note, so nobody can check it from there. That is the next reading item |
| Five-hour window | 25% after the first run, 58% after the second, 99% after the third |
| Weekly allowance | 49%, 53% and 58%, at half the normal rate |
| Saving through the gate | All 74 commits went through the one branch `claude/save-1`. No other branch was added |

### Is it any good?

- **A new sample:** 15 notes at L3 were drawn at random and compared with their sources by a session that did not write them, ten papers and five web pages. None was misleading. One had loose wording and is corrected. With 15 notes, up to about one in five could still be misleading.
- **The nine misleading notes:** a first look shows that the review repaired the fault in most of them, but not in all. The audits of the next weeks measure it properly.
- **The comparison of the same notes is weaker than planned.** The audit corrected pages with a dated line, as the instructions said, and the reviewer then read those pages. Two outcomes were seen outright and eleven were hinted at. [L-027](lessons.md) closes that hole.
- **The audit was faster than expected:** 60 notes in about 19 minutes and not in 45. The outcomes name the table or section in the source, so the sources were read, but a slower look may find more.

### What follows

The daily schedule in [the settings](../config.md) starts on 2026-12-31. The first weekly audit is on 2027-01-03.
