# Software practice

## Purpose

Research the software development process, cloud services and programming languages: the best choice for each job, when it changes, and real examples.

## Minutes

60

## Steps

1. Read the rules for research runs in [AGENTS.md](../AGENTS.md).
2. `python3 scripts/run.py start --task software-practice --minutes 60 --items 1 --only practice`
3. Organise by the job to be done, not by product. Pages live in `practice/process/`, `practice/cloud/` and `practice/languages/`.
4. For cloud jobs, compare AWS and Azure first, then Alibaba Cloud and Google Cloud, with open source options beside them. If time is short, finish AWS and Azure and record the other two as a gap.
5. For a practice that people have used for years, find out why it exists before you judge whether agents change it. That is the [central hypothesis](../hypotheses/central-hypothesis.md), so say on the page whether the best choice differs for agents, and why. "Yes, it still helps" is a good answer.
6. Each comparison says: the default choice and what would change it, when to avoid each option, one real application with its source, how pricing works, the main limits, how hard it is to leave, and how well agents can work with it.
7. Prices and limits change often. Explain how they work and link to the official page for the numbers.
8. Record the item and save: `python3 scripts/run.py done ITEM --result "Compared four services for running containers"`, then `python3 scripts/run.py save -m "Compare container services"`.
9. `python3 scripts/run.py check`, fix, then `python3 scripts/run.py finish`.

## What to write

One comparison page for the job, notes for its sources, a line in [best-fit.md](../best-fit.md) when the evidence supports a choice, and gaps for the rest. If only suppliers' own guides support the choice, its confidence is low and the line says so.

## When to stop

When `time` says `close`, or when the page lets a reader make the choice.
