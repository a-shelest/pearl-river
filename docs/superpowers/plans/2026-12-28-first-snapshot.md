# First snapshot: the rest

Date: 2026-12-28. **Status: approved by the owner on 2026-12-28.** It replaces the snapshot schedule in the [design](../specs/2026-12-27-agentic-ai-knowledge-base-design.md), which was a guess made before the first burst. The measurements are in [the dry run](../../../ledger/dry-run.md#first-burst).

## Where we are

The snapshot is done when three things hold:

| Goal | State |
|---|---|
| Everything found up to the cutoff is catalogued | Nearly: 2,278 recent papers, against 2,336 counted on 27 December. Microsoft Learn and Claude Academy are missing |
| Every topic has at least pointers | Done |
| About 300 of the most important papers are read | About 95 |

So the next bursts read. They do not collect more.

## What changes

1. **Two more bursts, not four a day.** One burst takes about 14 points of the weekly allowance now, and would take about 28 from 4 January. Four a day would use up a week in less than two days.
2. **Each burst is three runs of 60 minutes, one after the other.** Each starts with an empty conversation, so less is spent on reading old text again. This also tests the hand-over between runs.
3. **Read the sources behind the default choices first.** Start with the 59 papers behind `best-fit.md` that were read only as a summary. Then read for the [research agenda](../../../research-agenda.md), on the side of agents and on the side of people, then for pages marked "Answered" with the least reading behind them, in every field.
4. **"Answered" has to be earned.** Every note says how far it was read: summary, main parts or full. A page is "Answered" only if at least three of its sources were read beyond the summary, and one of those is grade A or B. The script checks it. 13 of the 39 pages went back to "Partial" until they are read properly.
5. **Quicker commands.** `tag` and `done` accept a file with many lines, because single calls cost much of the time.

A full paper is about 20,000 tokens, so one burst should manage about 100. This is an estimate, and the first of the two bursts tests it.

## Steps

| Step | When (Brisbane) | What |
|---|---|---|
| 1 | 28 December | Build changes 4 and 5 with tests, in a pull request. Write [a task file for reading](../../../tasks/snapshot-reading.md) and put the reading list into the queue: 177 papers |
| 2 | 29 December, 1:00, 2:10 and 3:20 am | First reading burst |
| 3 | That morning | Repeat the five fixed questions with a run that wrote none of the pages. Compare a new random sample of notes with the full papers |
| 4 | 30 December, same times | Second reading burst, only if the first read at least 60 papers and the sample shows no wrong numbers |
| 5 | 31 December | Start the daily schedule below |

After both bursts the weekly bar should be near 50% on 30 December, plus any other use of the account. It resets on 3 January at 7 pm.

## Daily schedule afterwards

The schedule in the design is about 950 minutes a week. At the measured rate that is about 70% of the weekly allowance now, and more than all of it from 4 January. The start is therefore smaller, at about 390 minutes, or roughly 55% of the allowance from 4 January:

| Task | When | Minutes a week |
|---|---|---|
| News | Daily, 6 am | 7 x 15 |
| Gap research and software practice, in turn | Three evenings | 3 x 60 |
| Question test and state of play, learning review, factory check | Once a week each | 75 together |
| Sample check | Three evenings, after the research | 3 x 5 |
| Source check | Once a month | 60 a month |

The learning review can propose changes once a real week is measured.

## A stronger barrier on `main`

The [first plan](2026-12-27-learning-engine.md#decision-after-the-dry-run-a-stronger-barrier) lists three options. The recommendation is still option 1, a rule on `main` with a check. The first burst already met a project page with instructions for AI agents, so this is a real risk. It should be in place before the daily schedule starts on 31 December. Claude builds the check, and the owner switches on the rule in GitHub, for which Claude gives the exact steps. Both are in [the plan for the gate](2026-12-29-gate-on-main.md).

## Not in this plan

Samples and the factory. No sample is ready yet, and each one still needs its own design and approval.
