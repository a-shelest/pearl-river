# Trends and coverage

## Purpose

Once a week, step back: say where the field is going, clean up what has grown, and test whether the repository answers real questions.

## Minutes

35

## Steps

1. Read the rules for research runs in [AGENTS.md](../AGENTS.md).
2. `python3 scripts/run.py start --task trends --minutes 35 --items 1 --only trends`
3. **Test first**, before changing any page. Answer every question in [evaluation](../evaluation/fixed.md) using only the .md files. Score each one in [scores](../evaluation/scores.md): answered with sources, sent to a checked source, honestly unknown, or wrong. A link counts as a checked source only if a run opened it and the page says which part of the question it answers. If its note is at level L1, the abstract itself has to answer the question. Name the lowest level that each answer rests on. Report the four numbers separately, for each set of questions.
4. Each wrong or honestly unknown answer goes to the queue: `python3 scripts/run.py gap --reason 2 --id gap:test-f2 --what "F2 failed: no page says when one agent is enough"`.
5. On the first run of a month, replace the questions in [the new set](../evaluation/new.md).
6. **Trends.** Compare this week's catalogue with earlier weeks. Update [the state of play](../state-of-play.md) for research, industry and open source. Link the evidence, and separate what is measured from what is only popular.
7. **Tidy.** `python3 scripts/run.py check` warns when two pages rest on mostly the same notes. That is only a sign: two pages may draw different conclusions from them. Merge pages that say the same thing. Shorten long ones. Merge duplicate glossary entries and update their labels.
8. Put pages past their review date in the queue: `python3 scripts/run.py gap --reason 5 --id gap:review-memory --what "Memory page is past its review date"`.
9. List every change to a protected file this week, with its pull request, in the state of play. If the folder does not hold a full week of history, run `git fetch --unshallow` first.
10. Save after each step: `python3 scripts/run.py save -m "Weekly question test"`
11. `python3 scripts/run.py check`, fix, then `python3 scripts/run.py finish`.

## What to write

A row in the scores, the scores in [README.md](../README.md), an updated state of play, and gaps for what failed.

## When to stop

When the steps are done, or when `time` says `close`. The question test is never skipped.
