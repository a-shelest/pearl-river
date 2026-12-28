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

Times are Brisbane time. Nothing is scheduled yet. The dry run comes first.

| Task | When | Minutes |
|---|---|---|
| `learning-loop` | Dry run only | 60 |
| `news` | Daily, about 6am | 30 |
| `gap-research` | Four evenings a week | 60 to 90 |
| `software-practice` | Three evenings a week | 60 to 90 |
| `sample-check` | Daily, after the evening research | 5 to 30 |
| `trends` | Weekly | 60 |
| `learning-review` | Weekly | 60 |
| `factory-check` | Weekly | 60 |
| `source-check` | Monthly | 60 |
| `snapshot-burst` | First snapshot only | Set after the first burst is measured |

## Runtime

This is the only part that depends on who runs the tasks.

- Runs use Claude cloud sessions on a Claude Pro plan, started by scheduled tasks in the pearl-river project.
- Tagging the catalogue uses Sonnet. Reading in depth and writing topic pages use Opus.
- The plan has a five-hour limit and a weekly limit. Usage credits are off.
