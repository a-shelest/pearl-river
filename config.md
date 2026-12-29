---
writer_lock_minutes: 30
busy_wait_minutes: 10
push_every_minutes: 10
closing_minutes: 5
push_retries: 4
max_open_hypotheses: 10
protected: [AGENTS.md, CLAUDE.md, tasks/, config.md, scripts/, .github/, docs/superpowers/]
writable: [README.md, state-of-play.md, research-agenda.md, coverage.md, glossary.md, best-fit.md, topics/, hypotheses/, practice/, industries/, projects/, companies/, sources/, ledger/, evaluation/, factory/]
---
# Settings

The values at the top are read by `scripts/run.py`. Runs do not change this file. The owner approves every change.

| Setting | Meaning |
|---|---|
| `writer_lock_minutes` | How long a run may write without pushing before another run may take over |
| `busy_wait_minutes` | How long a run waits for another one to finish before it stops |
| `push_every_minutes` | The longest time between pushes |
| `closing_minutes` | Time kept at the end for checking and saving. Long runs keep a tenth of their time if that is more |
| `push_retries` | How often a failed push is tried again |
| `max_open_hypotheses` | How many hypotheses may be open at once |
| `protected` | Files that only change through a pull request |
| `writable` | The only places a run may write. Anything else is refused, so a downloaded file or an agent setting is never published |

## Run times

Times are Brisbane time. The daily schedule is the one in the approved snapshot plan in `docs/superpowers/plans/`, about 400 minutes a week. It starts on 2026-12-31, once the gate on `main` is switched on. The learning review can propose changes after a real week.

| Task | When | Minutes |
|---|---|---|
| `news` | Daily, about 6 am | 15 |
| `snapshot-reading`, until every default choice in `best-fit.md` has a source at level L3 | Monday, Wednesday and Friday evening | 60 |
| `gap-research` and `software-practice`, in turn, after that | The same evenings | 60 |
| `sample-check` | The same evenings, after that run | 5, or 15 if something relevant changed |
| `trends` | Sunday | 35 |
| `learning-review` | Sunday, after `trends` | 30 |
| `factory-check` | Sunday, after `learning-review` | 20 |
| `source-check` | First Saturday of the month | 60 |
| `learning-loop`, `snapshot-burst` | Done on 2026-12-28 | |
| `snapshot-reading` | 29 and 30 December at 1:00, 2:10 and 3:20 am | 3 x 60 |

Checking comes before collecting: until the sources behind the default choices are reviewed and the first audits show whether the new checks help, only `news` adds new papers, and it stays small.

How long a run may be depends on the work, so these numbers are a start and not a rule. A run cannot see how much of the usage allowance is left. So every run saves early and often, keeps its closing time free, and loses at most a few minutes if it is cut off. Three hours of reading filled one five-hour allowance on 2026-12-28 and on 2026-12-29.

## Runtime

This is the only part that depends on who runs the tasks.

- Runs use Claude cloud sessions on a Claude Pro plan, started by scheduled tasks in the pearl-river project.
- Tagging the catalogue uses Sonnet. Reading in depth and writing topic pages use Opus.
- The plan has a five-hour limit and a weekly limit. Usage credits are off.
