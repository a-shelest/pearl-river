# Learning loop

## Purpose

Go once through the whole learning process on a small scale: collect, classify, compare, write, question, and leave the next run a better queue. Used for the dry run.

## Minutes

60. The limits below matter more than the time. If they are reached early, finish early.

## Steps

1. Read the rules for research runs in [AGENTS.md](../AGENTS.md).
2. `python3 scripts/run.py start --task learning-loop --minutes 60 --items 2 --only topic`
3. **Sources.** Pick five sources in [the registry](../sources/registry.md) that matter for these two topics and were never checked. Open each one. Write why we trust it and for what, its limits, and today's date.
4. **Collect.** Search for the two topics, for example `python3 scripts/run.py fetch arxiv "ti:agent AND abs:memory" --count 15 --sort relevance`. Tag the ten most relevant items with topics and importance. Tag the clearly irrelevant ones as skipped: `python3 scripts/run.py tag ITEM --status skipped`.
5. `python3 scripts/run.py save -m "Catalogue the first papers"`
6. **Read.** Choose the three that would change the topic pages most. Read each in full, write its note, and tag it: `python3 scripts/run.py tag ITEM --status read`. Save after each one.
7. **Compare and write.** Update the overview page of both topics from the notes. If the evidence only supports pointers, use the status "Pointers only" and say what each link answers.
8. **Question.** Open one hypothesis that these findings suggest. Write what would disprove it first.
9. **Gaps.** Record at least one thing that is missing, with the right reason.
10. Record both queue items as done, for example `python3 scripts/run.py done ITEM --result "Overview is Partial, two notes"`. Leave one open if it is not really done.
11. `python3 scripts/run.py check`, fix, then `python3 scripts/run.py finish`.

## What to write

Five registry rows, ten tagged catalogue items, three notes, two overview pages, one hypothesis, one gap, and glossary entries for new terms.

If `start` offers items that an interrupted run left, do those first and only what is missing from this list. Check what already exists before you write.

## When to stop

When the list above is complete, or when `time` says `close`.
