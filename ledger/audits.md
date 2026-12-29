# Record of audits

A later run draws notes by chance and compares each with its source. This is the record, and `scripts/run.py audit` writes it. It only grows: a commit that changes an earlier line is refused. What it shows is in [the results](audit-results.md).

- **Drawn:** the notes in their random order, written down before the first one is opened. An audit follows the order until its time is over, so the notes at the end may have no outcome.
- **Right**, **wording** (a reader would decide the same) or **misleading** (a reader could decide something else): the outcome. The first one counts for ever.
- **Closed:** the source could not be opened. **Unfinished:** it was opened, and the time or the text was not enough to judge.
- **Corrected**, **verified** or **disputed:** what a run did or found later. It never changes the outcome.
- **Version:** the note as it was audited. `git show VERSION` prints it.

| date | run | item | event | level | read | version | what |
|---|---|---|---|---|---|---|---|
