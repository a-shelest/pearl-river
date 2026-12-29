# Snapshot reading

## Purpose

Review critically the sources that the conclusions here rest on. Most notes are at level L1 or L2. This task takes them to L3, corrects them, and checks whether the pages still say the right thing.

## Minutes

60. A burst is up to three of these runs, one after the other.

## Steps

1. Read the rules for research runs in [AGENTS.md](../AGENTS.md), with the reading levels, and [the claim check](../templates/claim-check.md).
2. `python3 scripts/run.py start --task snapshot-reading --minutes 60 --items 6 --only read`. Items of reason 1 may come with them. Do those first only if they take a few minutes.
3. Take the sources that the items name. Then, and when there are no items, `python3 scripts/run.py pick --count 10` offers notes: first those that were just audited ("part of the baseline"), then those behind default choices, and every fifth by chance. Do not skip the ones picked by chance. For the baseline, do not open [the record of audits](../ledger/audits.md) before the note is reviewed and saved, and leave `ledger/` out of every search. The same note is compared again later, and knowing what the audit found would spoil that.
4. **Read the parts that decide:** what was compared with what, how it was measured, the main results with their tables, and the limitations. Open the paper itself, for example `https://arxiv.org/pdf/2601.00001`, and save the download outside this repository. About a third of a paper is usually enough. Reference lists and proofs are not.
5. **Answer the claim check** in the note, in short lines from the paper, with the exact place of every number that matters and not from the old note. Then compare the rest of the note with your answers and correct it. Change the grade if the method deserves another one. Set `depth` to `L3` and `read` to today's date.
6. If you did not read the method, the results and the limits, the note is not L3. Leave `depth` as it is, or lower it if even that is too much. If the paper cannot be opened, look for a free copy with `python3 scripts/run.py look https://doi.org/10.1145/3793302.3793585`. If there is none, set `blocked` to today's date.
7. **Judge the page.** Do the short answer, the default choice and its confidence still hold? Change them if not, with a dated line that says why. Update the row in [best-fit.md](../best-fit.md) too. For lines of [the research agenda](../research-agenda.md), update what it says so far.
8. **Confirm** a finding behind a default choice only if other notes at L3, from independent sources, found the same. Then add the section "Confirmed findings" to the note, as [AGENTS.md](../AGENTS.md) says, and set `depth` to `L4`.
9. Save after every few notes, at least every ten minutes: `python3 scripts/run.py save -m "Review five papers on memory"`
10. Record finished items of the queue together, from a file outside this repository with lines such as `read:memory | Read 5 papers. One number corrected`: `python3 scripts/run.py done --file /tmp/done.txt`
11. `python3 scripts/run.py check`, fix, then `python3 scripts/run.py finish`.

## What to write

Reviewed notes and corrected pages. In the final message, give these numbers: notes taken to L3, how many of those were misleading and how many of them had been picked by chance, papers that did not open, default choices that changed, and pages that became "Answered" or stopped being it.

## When to stop

When `time` says `close`. One careful review is worth more than ten quick ones, so do not rush to raise the count.
