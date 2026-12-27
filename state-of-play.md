# State of play

Where agentic AI is going, updated once a week. What is measured is kept apart from what is only popular.

First edition, 2026-12-28. It rests on eleven notes, most of them about coding agents, so it is not yet a picture of the whole field. All catalogue entries were collected on one day, so there are no earlier weeks to compare with and no trend can be claimed.

## Research

**Measured**

- Checking the work is becoming the hard part. At one company output about doubled and so did the load on each reviewer. ([enterprise study](sources/papers/2607.01904.md))
- Agent code in public projects needed more fixes after the merge than code by people. ([after the merge](sources/papers/2607.09902.md))
- Most public pull requests by agents got no visible review, but nearly the same was true of those by people. ([public pull requests](sources/papers/2612.33959.md))
- Automated scores can be far too high, because tests accept work that people refuse or because the grader itself is wrong. ([METR](sources/articles/metr.org-notes-2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-ma-8d8218.md), [faulty graders](sources/papers/2610.16067.md))

**Only popular**

- Of the 149 papers in the [catalogue](sources/catalogue/index.md) that were not skipped, about half have a title about code or software, and 44 mention a benchmark or an evaluation. Much of this comes from what we searched for, so it says little about the field.

## Industry

- Kubernetes is common among organizations that use containers: 82% ran it in production in 2025, by the count of the foundation that looks after it. ([CNCF survey](sources/articles/cncf.io-reports-the-cncf-annual-cloud-native-survey-9a047b.md))

No company or industry page exists yet, and no use of agents outside software has been read.

## Open source

Nothing yet. The [39 projects in the catalogue](sources/catalogue/repos-undated.md) were chosen by the owner and have not been studied.

## Changes to protected files this week

The rules, task files, settings and scripts were all written this week. Three pull requests changed them, all merged on 2026-12-28.

| Pull request | What changed |
|---|---|
| [1](https://github.com/a-shelest/pearl-river/pull/1) | Added the design, the rules in `AGENTS.md`, `CLAUDE.md`, the settings, the task files, the scripts and the checks on GitHub |
| [2](https://github.com/a-shelest/pearl-river/pull/2) | `AGENTS.md`, two task files and three scripts: titles first when fetching, sorting by relevance, and keeping a burst working |
| [3](https://github.com/a-shelest/pearl-river/pull/3) | `scripts/run.py`: list only the pages a run changed itself, and say what to do when a task has no queued items |
