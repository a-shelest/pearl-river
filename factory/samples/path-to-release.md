---
status: waiting
tests: "[The central hypothesis](../../hypotheses/central-hypothesis.md), through line 2 of [the research agenda](../../research-agenda.md)"
designed: "2027-01-01"
validated: none
---
# Does a guided process get an agent from requirements to a tested release more reliably than one direct request?

This is sample 1 of [the first practical samples](../../docs/superpowers/specs/2026-12-27-first-samples.md). Nothing has been built. A person has to validate this design first.

**What a yes would allow:** writing the requirements and the hidden tests, and a pilot of six builds. The full experiment needs a second yes, because the pilot first has to show what it costs.

Everything down to "What each result means" is written before the first run and not changed afterwards. If it has to change, it becomes a new experiment.

## Hypothesis

With the same requirements, an agent that first writes a specification, a plan and small tasks releases an application that passes more hidden acceptance tests than an agent that gets one direct request.

**Null hypothesis:** there is no difference between the options.

## What changes

Only the way of working. Both options get the same text with the same requirements.

| Option | What the agent is told | Evidence |
|---|---|---|
| Guided process (control) | Use [OpenSpec](../../sources/repos/fission-ai--openspec.md): write the proposal, requirements, design and tasks, then do the tasks one by one and run the checks after each | Accepted 42 of 50 tasks in [one company's test](../../sources/articles/uvik.net-blog-spec-driven-development-benchmark-e6acdc.md), the most of four processes, which were too close to rank. Used mostly for new features ([specifications in practice](../../sources/papers/2608.25202.md)) |
| Direct request | Build this application and release it. Nothing about how to work | 36 of 50 in the same test, and 60% against 80 to 90% on features. The difference over all tasks could be chance |

The evidence disagrees. In 119 public projects, work with a specification had [no fewer bugs](../../sources/papers/doi.org-10.2139-ssrn.6515898-5c5fb6.md), but most of those specifications were only links to an issue. None of these studies followed a whole application up to its release.

OpenSpec was chosen because it was the quickest of the four processes in that test, and its licence is MIT. Superpowers was not in the test, and it asks a person questions, which nobody answers in these builds.

## Control

The guided process is the reference option for this comparison, as proposed in the sample list. Neither option includes a human team, so the experiment cannot establish which process works better for people or whether an advantage transfers from people to agents. The question about people stays in the queue under `gap:sample-1-people`.

## What is measured

**Main measure:** the share of hidden acceptance tests that the released application passes. The tests run against the container image that the build's own pipeline made, started on a clean machine with an empty database. An application that does not start gets 0.

Also recorded, only to raise new questions: tokens, time, number of repairs, whether the pipeline passes, results of the type and code checkers, and the share of tests passed after the five later changes.

Of [the cost over the whole life](../../mission.md#what-counts-as-better) this sees building and checking, and a little of changing. It does not see review by people, running cost or faults in use.

## What stays the same

| Part | Fixed to | Why |
|---|---|---|
| Application | The team task tracker of the sample list: sign-in, projects, tasks, comments, search, activity log, an API and a web page | One text of requirements, with the exact form of the API, so that the hidden tests fit every build |
| Agent and model | Claude Code with Claude Sonnet, one exact version of each, written down before the first build | The published comparison also used a Sonnet model, and it should use less of the plan than a larger one |
| Language | Python with a type checker: [FastAPI](https://fastapi.tiangolo.com/), [SQLAlchemy](https://docs.sqlalchemy.org), [mypy](https://mypy.readthedocs.io/en/stable/index.html) | [Default for a web API](../../practice/languages/web-apis.md), low confidence |
| Database | [PostgreSQL](https://www.postgresql.org/docs/) | [Default for a new service](../../practice/cloud/databases.md), low confidence |
| Structure | One program with strict modules, which [import-linter](https://import-linter.readthedocs.io/) enforces | [Default for a business application](../../practice/process/architecture.md), medium confidence |
| Checks | Tests with [pytest](https://docs.pytest.org/en/latest/), code checks with [ruff](https://docs.astral.sh/ruff/), at most three tries to repair a failed pipeline | [Default for releases](../../practice/process/ci-cd-and-release.md), medium confidence |
| Running it | Plain containers in GitHub Actions, removed afterwards | [Starting point without Kubernetes](../../practice/cloud/containers-and-kubernetes.md), low confidence |
| Limit | 90 minutes for each build, for both options. What is ready then is scored | Without the same limit, more time could explain a better result |
| People | Nobody answers questions or reviews a plan | In the published test a person reviewed the plan of the guided builds only, so that may explain part of its gain |

Every tool has official documentation and an open licence, checked on 2027-01-01: MIT for FastAPI, SQLAlchemy, mypy, pytest, ruff and OpenSpec, BSD for import-linter, and the PostgreSQL licence. Claude Code is a commercial product that the plan includes. Exact versions are fixed before the first build.

**To keep the comparison fair:**

- Each build starts in a new session with an empty folder outside this repository. Other skills, plugins and memory are off. Otherwise a process such as Superpowers would start by itself in the direct request too.
- This repository is public, so the hidden tests stay out of it until the last build is scored. Only their checksum is published before the first build, as proof that they did not change.
- A session that builds nothing writes the requirements and the hidden tests. Each test names the requirement it checks.
- No build sees the code of another one.

## Runs and analysis

**Pilot:** three builds for each option, in an order mixed at random. It shows whether the set-up works, how much results vary, and what a build costs. It decides nothing. After it, one build of each option gets the five later changes from a new agent, to try out that part.

**Full experiment, only after a second yes:** new builds, and those of the pilot are not counted.

- The smallest difference that would matter is 15 points. The published gap was 12 points over all tasks and 20 to 30 on features.
- The number of builds for each option is 16 × (spread ÷ 15)² + 1, at least 6 and at most 12. That finds a difference of 15 points in about four of five cases. The spread is the standard deviation within an option in the pilot.
- If the spread is above 12 points, the full experiment does not start in this form. A new design would then compare many features in an existing application.
- The test is an exact permutation test of the two averages, two-sided, with a limit of p below 0.05. The difference is given with its 95% range.

**Failed builds:** a build that breaks, runs out of time or does not start counts with its score. Only a fault outside the agent, such as an outage or a used-up plan, leads to a new build. The failed one is still reported.

**Expected usage, a rough estimate:** in [the records of this project](../../ledger/dry-run.md) about three hours of reading filled one five-hour allowance. At the normal rate that is about 28% of a week, so about 9% for each hour.

| Part | Time of the agent | Share of one weekly allowance |
|---|---|---|
| Requirements and hidden tests | 1 to 2 hours | 10 to 20% |
| Pilot, six builds | 9 hours at most | up to about 85% |
| Five changes on two builds | 2 to 3 hours | 20 to 30% |
| Full experiment, 12 to 24 builds | 18 to 36 hours at most | about 170 to 340% |

The daily schedule is [expected to take about 55%](../../docs/superpowers/plans/2026-12-28-first-snapshot.md) of each week. So the pilot with its preparation needs about three to five weeks beside it, with two or three builds a week. These numbers come from reading with a larger model and not from building, so the first two builds are measured and the pilot stops if they cost much more. GitHub Actions is [free for public repositories](https://docs.github.com/en/billing/concepts/product-billing/github-actions) on its standard machines.

## What each result means

| Result of the full experiment | What we would advise |
|---|---|
| The guided process is better | Prefer the guided process for the tested kind of application, agent, model, tool and budget. Report the size and uncertainty of the difference. No conclusion about human teams or larger applications follows |
| The direct request is better | Prefer the direct request for the tested conditions. The best process for larger work remains an open question |
| Not shown | Keep the existing default provisional, not validated by this experiment. Report the interval, the difference that may have been missed, and token and time cost. This does not show that the two options are equivalent |

These are conclusions about the discovery measure, not evidence that the knowledge base predicts outcomes on unseen kinds of work. A separate, independently scored evaluation would be needed to test that learning claim.

The pilot alone changes no advice. Whatever it shows, one of its builds becomes the application that the other samples start from, with its pipeline, release and logging. It is chosen by its score on the hidden tests.

## Results

Nothing yet.

## Conclusion

Nothing yet.

## Limits and next step

- It holds for one kind of application, one agent, one model and one process tool. Another tool or supplier is a separate test.
- Without a person who reads the plan, the guided process loses a part that may matter. This tests the process for an agent that works alone.
- The requirements are complete and clear. Real requests often leave things out, and there a process may help more.
- Three builds for each option give only a rough idea of the spread, so the number of builds may turn out too low or too high.
- The code of a sample can't be saved by a research run, which saves pages only. It needs a pull request of its own.

**Before a person validates this, look at:** the size of the pilot against the weekly allowance, OpenSpec as the guided process, builds without a person, and where the hidden tests are kept until the end.
