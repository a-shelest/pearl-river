# Learning review

## Purpose

Once a week, judge the open hypotheses, explain what was learned, and look at how well the system itself is learning.

## Minutes

30

## Steps

1. Read the rules for research runs in [AGENTS.md](../AGENTS.md).
2. `python3 scripts/run.py start --task learning-review --minutes 30 --items 1 --only hypothesis`. It normally offers no items, because the hypotheses are files and not in the queue.
3. **Audit** for 15 minutes: `python3 scripts/run.py audit --minutes 15 --level L3`. Use `--level L2` instead while [the results](../ledger/audit-results.md) show fewer compared notes at L2 than at L3, so that there is always something to compare with. It shows one note at a time, in a random order that was fixed beforehand. For each one, read the source with care, and only then the note. Write the outcome before you change anything: `python3 scripts/run.py audit --result misleading --what "Table 2: 42 points, not 42%"`. Then correct a note at L3, and add `python3 scripts/run.py audit --after arxiv:2601.00001 --result corrected --what "Now says points"`. Leave a note at L2 as it is: `pick` offers it to the next reading run, and the same note is compared again after that. If it misleads on a page, correct the page now, with a dated line that does not mention the audit. Two careful comparisons are better than six quick ones. When the time is up, finish the note you have begun and stop. A hard one is not skipped: record it as `closed` or `unfinished` if you cannot judge it. When there are notes at L4, audit one of them with `--minutes 5 --level L4`: open the sources under "Confirmed findings" and check that each found the same and is independent. If not, the note is misleading.
4. **Judge.** For each open hypothesis, weigh the evidence that was added after it was opened. Mark it supported or rejected if its own test is met, otherwise leave it open. Write why under "History". A rejected one stays on record.
5. Reopen supported results that have expired.
6. **Explain.** Update the pages that relied on each result, with a dated line when a conclusion changes.
7. **Then add.** Open new hypotheses from [the research agenda](../research-agenda.md) and the week's findings, up to ten open in total. Update what the agenda says so far, and reword or split its lines when the evidence asks for it. Prefer the ones whose answer would change advice, above all those that say why the best choice differs between agents and people. List those on [the central hypothesis](../hypotheses/central-hypothesis.md).
8. Check that nothing in `factory/feedback/` is stuck between a result and the advice it affects.
9. **Review the system.** From the run files, find which sources led to useful findings, which runs were cut off or wasted, and which questions keep failing. Write it in [lessons](../ledger/lessons.md). For each lesson with the status Testing, compare the result with its success criterion, using [the results of the audits](../ledger/audit-results.md). Call it Validated or Rejected only if its own test says so, and otherwise say what is still missing. Propose to take out a change that did not help, and to merge rules that say the same.
10. The queue order and how often a source is read can change now. Changes to instructions, scripts, settings, run times or grading are only proposed there, from [the lesson template](../templates/lesson.md). Propose longer or shorter runs from what the week showed: notes that were reviewed, against how often a run was cut off.
11. `python3 scripts/run.py save -m "Judge open hypotheses"`
12. `python3 scripts/run.py check`, fix, then `python3 scripts/run.py finish`.

## What to write

A result or a reason for every open hypothesis, updated pages, the audited notes, and one dated entry in the lessons.

## When to stop

When the audit is recorded and every open hypothesis was looked at, or when `time` says `close`.
