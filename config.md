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

Times are Brisbane time. The daily schedule is the one in the approved snapshot plan in `docs/superpowers/plans/`, about 400 minutes a week. It starts on 2026-12-31. The learning review can propose changes after a real week.

The weekly allowance starts again on Sunday at 7 pm, so the weekly tasks run just after that. Runs keep some distance, because only one can write at a time.

| Task | When | Minutes |
|---|---|---|
| `news` | Daily, 5:56 am | 15 |
| `snapshot-reading`, until every default choice in `best-fit.md` has a source at level L3 | Monday, Wednesday and Friday, 7:42 pm | 60 |
| `gap-research` and `software-practice`, in turn, after that | The same evenings | 60 |
| `sample-check` | The same evenings, 9:12 pm | 5, or 15 if something relevant changed |
| `trends` | Sunday, 7:12 pm | 35 |
| `learning-review` | Sunday, 8:12 pm | 30 |
| `factory-check` | Sunday, 9:12 pm | 20 |
| `source-check` | On the 2nd of each month, 1:12 pm | 60 |
| `learning-loop`, `snapshot-burst`, and two bursts of `snapshot-reading` | Done by 2026-12-30 | |

Checking comes before collecting: until the sources behind the default choices are reviewed and the first audits show whether the new checks help, only `news` adds new papers, and it stays small.

How long a run may be depends on the work, so these numbers are a start and not a rule. A run cannot see how much of the usage allowance is left. So every run saves early and often, keeps its closing time free, and loses at most a few minutes if it is cut off. Three hours of reading filled one five-hour allowance on 2026-12-28 and on 2026-12-29, and two and a half hours did on 2026-12-30.

## Runtime

This is the only part that depends on who runs the tasks.

- Runs use Claude cloud sessions on a Claude Pro plan, started by scheduled tasks in the pearl-river project.
- Tagging the catalogue uses Sonnet. Reading in depth and writing topic pages use Opus.
- The plan has a five-hour limit and a weekly limit. Usage credits are off.
