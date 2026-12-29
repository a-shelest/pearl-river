---
id: web:kotlinlang.org/benchmark
url: https://kotlinlang.org/benchmark/
published: "2026-11-20"
read: "2026-12-30"
depth: L3
grade: C
topics: [practice-languages,models-for-agents,evaluation]
---
# The Kotlin Benchmark

## What the source says

- 100 tasks from real Kotlin projects, tested in November 2026. Claude Code with Opus 5.5 solved 75.3% for 0.84 dollars each. OpenCode with DeepSeek V4.1 Flash solved 67.7% for 0.08 dollars. The weakest of 13 setups solved 54.3%, for 0.02 dollars.
- Half of the tasks are for servers, 30 for Android, 10 for programs on several platforms and 10 for libraries. Most are repairs or changes of structure in several files.
- The agents had no network for the 70 open tasks, because some had looked up the answers in early runs.

## What we conclude

- Agents now do well in Kotlin, and cheap models come close to dear ones.

## Limits

- By JetBrains, the maker of Kotlin and of one of the agents, which came fifth.
- Results for Android alone are not given on the page. No other language was tested, so it does not show that Kotlin is as easy as others.
- Passing tests decides. Quality and safety of the code were not looked at.

## Claim check

- **Measured:** Share of tasks in which all the tests that should pass did pass.
- **Compared with:** 13 pairs of agent and model on the same tasks.
- **Size of the effect:** 21 points between first and last. The first eight are within 8 points.
- **Typical or best:** Mean of three runs for each task.
- **Sample and chance:** 100 tasks. No margins of error, so small differences in rank mean little.
- **Costs:** 0.02 to 3.13 dollars and 3 to 27 minutes for each task.
- **End result:** Tested repairs, without review by people.
- **Holds for:** Medium to hard tasks in Kotlin projects, 30 minutes at most.
- **Cause or link:** A comparison of whole setups. Agent and model change together.
- **Version:** Table of 20 November 2026, second edition of the test, read on 30 December 2026.
- **Where:** results: the table in section "The Kotlin Benchmark"; kinds of tasks: section "The dataset" of the page "Methodology"; runs: section "Evaluation design"; network: section "Reward-hacking prevention".
