# Gap research

## Purpose

Work through the top of the queue in depth, so that weak pages become answers. Look for evidence for and against open hypotheses.

## Minutes

60

## Steps

1. Read the rules for research runs in [AGENTS.md](../AGENTS.md).
2. `python3 scripts/run.py start --task gap-research --minutes 60 --items 2 --only topic,gap,question,industry,company,github`
3. **Review first, for half of the time.** Until every row of [best-fit.md](../best-fit.md) has a source at level L3, take notes from `python3 scripts/run.py pick --count 5` and review them as steps 4 to 7 of [snapshot reading](snapshot-reading.md) say.
4. Once a week, on the first run after Sunday, spend a quarter of the time outside the queue in place of step 3. Look for something important that is on none of our lists, such as a new way of working or a job that readers ask about and no page covers. Look before you add a page: [coverage.md](../coverage.md) may have it. Add what is missing as a gap.
5. For each item, write down the questions a reader would bring to that page. Search for each question or hypothesis, not only for the subject. Start with the catalogue, then use at least two of the web, arXiv and OpenAlex, in the order that suits the question. Look for independent tests before vendor pages.
6. Read the best sources, write their notes, and update the page. A source that a default choice will rest on needs level L3.
7. For a project, write one note on how it is built, how it handles memory, tools, workflow, permissions and failures, what its users complain about, and what it teaches. Put the lessons on the topic pages.
8. For each open hypothesis that the reading touches, add the evidence for or against, whichever it is. For software, look first for evidence on [the central hypothesis](../hypotheses/central-hypothesis.md): where the best choice with agents differs from the best choice for people, and where it does not.
9. Record the item and save: `python3 scripts/run.py done ITEM --result "Now Answered, five notes"`, then `python3 scripts/run.py save -m "Answer how agents forget"`.
10. If time is left, take another: `python3 scripts/run.py next --items 1 --only topic,gap,question`
11. `python3 scripts/run.py check`, fix, then `python3 scripts/run.py finish`.

## What to write

Notes for what was read, reviews of the notes behind default choices, better pages for the items taken, evidence on open hypotheses, and new gaps.

## When to stop

When `time` says `close`. One finished page is worth more than three started ones.
