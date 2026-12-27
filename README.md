# pearl-river

A knowledge base on agentic AI, open to anybody. Ask it a question and it gives you the answer, or sends you to a trusted source that has it.

It covers academic research, industry practice and open source work, in every field and not only software. Scheduled AI agents do the research. They keep a public record of what they read, what they concluded and what they still do not know.

**Where we are:** the first snapshot was taken on 2026-12-28. It has 88 pages on topics, industries, companies, projects and software practice, built on about 1,200 notes. 39 pages answer their main questions, and 49 answer some of them. Most notes rest on summaries and not on the full text. [Coverage](coverage.md) says how far each one is.

## Find something

| You want to know | Go to |
|---|---|
| What is covered, and how well | [Coverage](coverage.md) |
| What to use for a job | [Best choice for each job](best-fit.md) |
| What a word means | [Glossary](glossary.md) |
| Where the field is going | [State of play](state-of-play.md) |
| Everything on one subject | [Topics](topics/index.md), [software practice](practice/index.md), [industries](industries/index.md) |
| Who is building what | [Projects](projects/index.md), [companies](companies/index.md) |
| Which sources we trust, and why | [Source registry](sources/registry.md) |

AI agents should start with [AGENTS.md](AGENTS.md).

## Does it answer real questions?

Once a week, a run answers a set of real questions using only this repository. The full history is in [the scores](evaluation/scores.md).

First test, 2026-12-28, five fixed questions:

| Answered with sources | Sent to a checked source | Honestly unknown | Wrong or missed |
|---|---|---|---|
| 0 | 1 | 4 | 0 |

## How it works

1. A scheduled run takes the next items from [the queue](ledger/queue.md).
2. It finds sources, skips what is already known, grades the evidence and writes a note for each source worth one.
3. It updates the topic pages. Every claim links to its note, and every note to its source.
4. It tests [hypotheses](hypotheses/index.md) against new evidence, and later in small practical samples.
5. It records new gaps, so the next run knows what to do.

[The run list](ledger/index.md) shows what each run did. The [design](docs/superpowers/specs/2026-12-27-agentic-ai-knowledge-base-design.md) explains why it works this way.

## What comes later

A guided way to build software with AI agents, based on what is found here. It waits for enough evidence. [Readiness](factory/readiness.md) shows how far that is.

## Licence

[MIT](LICENSE). Sources keep their own licences, so most are linked and not copied.
