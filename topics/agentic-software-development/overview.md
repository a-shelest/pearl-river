---
status: Partial
confidence: low
applies_to: Teams whose agents open changes that people review before merging. Languages, databases, architecture, CI/CD and release are not covered yet
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 2
disagreement: Studies disagree on whether AI tools speed developers up. See What is known
---
# Agentic software development

How methods, languages, databases, architecture, quality gates, merging, CI/CD, testing and release change when agents write the code.

## Short answer

Plan for review before you plan for more code. In the one company studied in depth, output about doubled in ten months, the load on each reviewer doubled too, and the share of changes that no person reviewed rose from 11% to 32%. Treat passing tests as the first gate and not the last one, and decide in advance which changes may merge without a person reading them.

This page covers output, review and merging. It says nothing yet about languages, databases, architecture or release.

## What is known

- Agents can raise output, slowly. [Pull requests](../../glossary.md#pull-request) for each developer rose 2.09 times in ten months at one company. The part linked to each developer's own AI use was about 1.46 times, and stricter methods give less. ([enterprise study](../../sources/papers/2607.01904.md))
- The gain followed use, not the announcement. Heavy users gained about 3 times and light users nothing, though productive people may also simply use AI more. ([enterprise study](../../sources/papers/2607.01904.md))
- Newer code gained more: 44% in projects started since 2022, against a statistically unclear 12% in older ones. ([enterprise study](../../sources/papers/2607.01904.md))
- Review became the tight spot. The load on each reviewer doubled, and changes with a written human comment fell from about 39% to 21%, while automated review rose to about 84%. ([enterprise study](../../sources/papers/2607.01904.md))
- No sudden drop in quality showed up in reverted changes or quick fixes. Those measures miss defects, incidents and code that gets harder to maintain. ([enterprise study](../../sources/papers/2607.01904.md))
- Tests alone let through work that people would refuse. About half of the agent changes that passed a benchmark's tests would not have been merged. The models were from 2024 and 2025 and had one attempt each. ([METR](../../sources/articles/metr.org-notes-2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-ma-8d8218.md))
- Studies disagree on speed. The enterprise paper lists trials with 21 to 56% faster work on separate tasks, and one with experienced open-source developers who were 19% slower. Its authors suggest that short studies and older code explain part of the difference. ([enterprise study](../../sources/papers/2607.01904.md))

## Approaches compared

Nothing yet.

## Best choice for each type of job

The evidence is too thin to name a default in [best-fit.md](../../best-fit.md). One company and one benchmark study show where the problem is, but not which way of handling review works best. No source read so far compares review by people, by agents and by risk level.

## Practical examples

- A software company with several hundred engineers gave 84% of changes an automated review and let some merge without a person's approval. Waiting times came down in 2026 mainly because more changes skipped human review, not because review got faster. ([enterprise study](../../sources/papers/2607.01904.md))

## Open questions

- Is human review also the limit in other companies? This is [an open hypothesis](../../hypotheses/human-review-limits-delivery.md).
- Which changes can safely skip a human review?
- What happens to defects and maintenance after a year of code written by agents?
- Which languages, architectures and test methods help agents most?

## Where to look next

Only the abstracts of these papers were read.

- [Measuring the Impact of Early-2025 AI](https://arxiv.org/abs/2507.09089) is the original trial in which experienced open-source developers were slower with AI.
- [Rebuilding an Enterprise Software Development Lifecycle](https://arxiv.org/abs/2612.15607) describes one team that dropped sprints and estimates, and what it did instead.
- [Characterizing Human-Agent Dynamics](https://arxiv.org/abs/2612.33959) shows how 325,523 public pull requests by agents were reviewed, or not.
- [The Road to Merge](https://arxiv.org/abs/2612.32253) covers what makes a pull request by an agent more likely to be accepted.
- [DORA](https://dora.dev/research/) surveys how teams deliver software, with AI included in recent years.

## Sources

- [AI Writes Faster Than Humans Can Review](../../sources/papers/2607.01904.md), grade B
- [Many SWE-bench-Passing PRs Would Not Be Merged into Main](../../sources/articles/metr.org-notes-2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-ma-8d8218.md), grade B
