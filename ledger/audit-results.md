# Results of the audits

Built by `scripts/run.py audit` on 2026-12-30 from [the record](audits.md). Do not edit.

How to read the numbers:

- **Share** is the misleading notes among those compared. It is an estimate from a sample.
- **95% interval** is a confidence interval. If many such samples were drawn and an interval worked out from each, about 95% of them would contain the true share. It is not a 95% chance that the true share lies in this one.
- It covers chance only, and only notes that could be drawn. It does not cover faults that the auditor missed (the same kind of model wrote the notes), nor a bias from notes that were closed or unfinished. Look at those two numbers before you trust the share.
- Do not compare two intervals by eye. They can overlap although the difference is larger than chance. The interval of the difference answers that.

## All audits

What the audits found at the time, whatever happened to the notes later. Many of the misleading ones have been corrected since, so this is not the state of the notes today.

| level | drawn | compared | misleading | share | 95% interval | wording | closed | unfinished | not reached |
|---|---|---|---|---|---|---|---|---|---|
| L2 | 60 | 24 | 6 | 25% | 12 to 45% | 4 | 0 | 0 | 36 |

## Recent work

How good new work is: audits of the last 90 days, only of notes that had been read in the 30 days before their audit.

| level | drawn | compared | misleading | share | 95% interval | wording | closed | unfinished | not reached |
|---|---|---|---|---|---|---|---|---|---|
| L2 | 24 | 24 | 6 | 25% | 12 to 45% | 4 | 0 | 0 | 0 |

## Effect of the claim check (L-001)

Before: notes last read before 2026-12-30. After: notes reviewed critically (L3 or L4) from that day on. This compares two groups and is no experiment. Reviewed notes were chosen because they matter, and most had been read once before. Some notes are in both groups. [The lesson](lessons.md) says when it is judged.

| notes | compared | misleading | share | 95% interval |
|---|---|---|---|---|
| Before | 24 | 6 | 25% | 12 to 45% |
| After | 0 | 0 |  |  |

Nothing to compare yet.

**The same notes twice.** Notes that were compared at level L2, then reviewed by another run that was not told the outcome, and then compared again. The audit leaves such a note as it is, and one that its auditor corrected is not counted here. So a change comes from the review and not from the audit, and important notes are not compared with others.

| notes compared twice | misleading only before | misleading only after | both times | never |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
