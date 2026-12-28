# Snapshot reading

## Purpose

Read the sources that the conclusions here rest on. After the first burst most notes rest on a summary. This task reads further, corrects the notes, and checks whether the pages still say the right thing.

## Minutes

60. A burst is three of these runs, one after the other.

## Steps

1. Read the rules for research runs in [AGENTS.md](../AGENTS.md).
2. `python3 scripts/run.py start --task snapshot-reading --minutes 60 --items 6 --only read`. Items of reason 1 may come with them. Do those first only if they take a few minutes.
3. Take one item at a time. For each source it names, open the paper itself, for example `https://arxiv.org/pdf/2601.00001`. Save the download outside this repository.
4. **Read the parts that decide:** what was compared with what, how it was measured, the main results with their tables, and the limitations. About a third of a paper is usually enough. Reference lists and proofs are not.
5. **Correct the note.** Check every number against the paper. Add the control, the number of runs and whether chance was tested, or say under "Limits" that they are missing. Set `depth` to `main`, or to `full` if you read all of it. Change the grade if the method deserves another one. Never set `depth` further than you read.
6. **Judge the page.** Do the short answer, the default choice and its confidence still hold? Change them if not, with a dated line that says why. Update the row in [best-fit.md](../best-fit.md) too. For lines of [the research agenda](../research-agenda.md), update what it says so far.
7. A page may become "Answered" when it meets the rule in [AGENTS.md](../AGENTS.md). The check tells you if it does not.
8. Record finished items together, from a file outside this repository with lines such as `read:1-01-memory | Read 5 papers. One number corrected`: `python3 scripts/run.py done --file /tmp/done.txt`
9. Save after each item, at least every ten minutes: `python3 scripts/run.py save -m "Read five papers on memory"`
10. When the items are done, take more with `python3 scripts/run.py next --items 3 --only read`. When no `read` items are left, use `--only gap`: look for studies on teams of people as well as on agents.
11. `python3 scripts/run.py check`, fix, then `python3 scripts/run.py finish`.

If a source cannot be opened, leave its `depth` as it is, name it in the result of the item, and go on.

## What to write

Corrected notes and pages. In the final message, give these numbers: papers read beyond the summary, notes where a number or conclusion was wrong, default choices that changed, and pages that became "Answered" or stopped being it.

## When to stop

When `time` says `close`. A corrected conclusion is worth more than ten papers that change nothing, so do not rush to raise the count.
