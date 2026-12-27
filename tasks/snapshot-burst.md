# Snapshot burst

## Purpose

Build the first snapshot as fast as one usage allowance permits, so that every topic has at least pointers and about 300 of the most important papers have been read. It covers what was published up to the cutoff date: the day of the first `snapshot-burst` run in [the run list](../ledger/index.md).

## Minutes

270, or until the usage allowance ends.

## Steps

1. Read the rules for research runs in [AGENTS.md](../AGENTS.md).
2. `python3 scripts/run.py start --task snapshot-burst --minutes 270 --items 10 --only topic,github,practice,question,company,industry,gap`
3. **Catalogue** what is missing, for example `python3 scripts/run.py fetch arxiv "ti:agent" --start 200 --count 100`. Tag from the titles, and read summaries only for the ones you cannot place. Save after each page of results.
4. **Tag** items in batches of about 50 with topics and importance. One `tag` command can take many items that share the same values. Importance considers how directly the item is about agents, the strength of its evidence, citations or real use, and whether it fills a gap.
5. **Give every topic pointers** before going deep on any of them.
6. **Read** the most important items in full, best first, and write their notes.
7. **Update the pages** after each batch of about five notes, not at the end.
8. Save at least every ten minutes: `python3 scripts/run.py save -m "Tag 50 papers"`. The allowance can end without warning, and unsaved work is lost.
9. When the list is done, take more with `python3 scripts/run.py next --items 5 --only topic,github,practice,question,company,industry,gap` and go on from step 6. Finishing a list is not a reason to stop.
10. `python3 scripts/run.py check`, fix, then `python3 scripts/run.py finish`.

## What to write

Catalogue lines, notes and pages. In the final message, count items catalogued, items tagged, notes, full reads and pages changed.

## When to stop

Only when `time` says `close`, or when the queue is empty and the snapshot is complete. A burst exists to use the whole allowance, so do not end early because the work so far looks good. If the allowance ends first, nothing is needed: the next run continues from the last save. Anything published after the cutoff goes to the normal queue.
