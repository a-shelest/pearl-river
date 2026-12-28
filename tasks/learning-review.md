# Learning review

## Purpose

Once a week, judge the open hypotheses, explain what was learned, and look at how well the system itself is learning.

## Minutes

60

## Steps

1. Read the rules for research runs in [AGENTS.md](../AGENTS.md).
2. `python3 scripts/run.py start --task learning-review --minutes 60 --items 1 --only hypothesis`. It normally offers no items, because the hypotheses are files and not in the queue.
3. **Judge first.** For each open hypothesis, weigh the evidence that was added after it was opened. Mark it supported or rejected if its own test is met, otherwise leave it open. Write why under "History". A rejected one stays on record.
4. Reopen supported results that have expired.
5. **Explain.** Update the pages that relied on each result, with a dated line when a conclusion changes.
6. **Then add.** Open new hypotheses from [the research agenda](../research-agenda.md) and the week's findings, up to ten open in total. Update what the agenda says so far, and reword or split its lines when the evidence asks for it. Prefer the ones whose answer would change advice, above all those that say why the best choice differs between agents and people. List those on [the central hypothesis](../hypotheses/central-hypothesis.md).
7. Check that nothing in `factory/feedback/` is stuck between a result and the advice it affects.
8. **Review the system.** From the run files, find which sources led to useful findings, which runs were cut off or wasted, and which questions keep failing. Write it in [lessons](../ledger/lessons.md).
9. The queue order and how often a source is read can change now. Changes to instructions, scripts, settings, run times or grading are only proposed there, with what each should improve. Check whether earlier approved changes worked.
10. `python3 scripts/run.py save -m "Judge open hypotheses"`
11. `python3 scripts/run.py check`, fix, then `python3 scripts/run.py finish`.

## What to write

A result or a reason for every open hypothesis, updated pages, and one dated entry in the lessons.

## When to stop

When every open hypothesis was looked at, or when `time` says `close`.
