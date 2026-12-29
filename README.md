# pearl-river

Pearl River is a continuously evolving, evidence-driven ecosystem for agentic software development. It learns from academia, industry and practical software engineering experience, and turns that knowledge into an increasingly effective way of building software.

It does not just collect knowledge. It is designed to apply it, measure how well it works, and learn from the results. There are two connected systems:

- **The research and learning system** continuously discovers, evaluates and maintains knowledge. It covers agentic AI in every field, not only software, and is open to anybody. Ask it a question and it gives you the answer, or sends you to a trusted source that has it.
- **The agentic software development factory** turns that knowledge into software engineering processes that can be run and reused.

The feedback loop between them is what makes the whole more valuable over time.

## The central hypothesis

> Software engineering methods, architectures, programming languages and tools that were best for development led by people may no longer be best when AI agents do a large share of the work.

Software engineering grew around human limits: communication, coding speed, how much one person can keep in mind, coordination of teams and special knowledge. Agents change those limits. Coding becomes cheaper and faster, and other things may matter more:

- managing context, and clear requirements
- speed of verification and testing
- delivering units of work independently
- firm feedback from compilers and tools
- integration and merge conflicts
- consistent architecture
- security and correctness
- the effort of human approval
- the cost of running agents

**This is a question to investigate, not a proven fact.** Traditional technologies and methods stay candidates wherever the evidence supports them. It guides the research on software, the samples and later the factory. We look for what is specific to agents: something that helps people just as much does not count as a difference. Research on other fields, such as health and science, goes on beside it.

**[Our mission](mission.md)** explains this in more detail: how software engineering itself should evolve, our principles, and what counts as better. **[The research agenda](research-agenda.md)** lists 22 hypotheses over the whole life of software, with what the evidence says so far. [The hypothesis page](hypotheses/central-hypothesis.md) says what would disprove it.

## How the parts fit together

![The overarching vision: sources feed the research engine, the knowledge repository, the factory and real projects, and feedback from those projects returns to the research engine](docs/images/vision.svg)

**What exists today:** the research system and the knowledge base, which is the main product. The parts with dashed borders are planned. The factory starts once there is enough evidence for it, and [readiness](factory/readiness.md) shows how far that is.

**Where we are:** the first snapshot was taken on 2026-12-28, and its papers were read further on 2026-12-29. It has 93 pages on topics, industries, companies, projects and software practice, built on about 1,270 notes. 31 pages answer their main questions, and 62 answer some of them. Most notes rest on the passages that matter in a source (level L2). None has been [reviewed critically](AGENTS.md#how-far-a-source-was-read) yet (level L3), which starts on 2026-12-30 with the notes behind the default choices. When a run checked about 330 notes, one in six was wrong or misleading. Those were corrected, and [audits](ledger/audit-results.md) now measure how many are left. [Coverage](coverage.md) says how far each one is.

## Find something

| You want to know | Go to |
|---|---|
| What is covered, and how well | [Coverage](coverage.md) |
| What we are trying to find out | [Our mission](mission.md), [research agenda](research-agenda.md) |
| What to use for a job | [Best choice for each job](best-fit.md) |
| What a word means | [Glossary](glossary.md) |
| Where the field is going | [State of play](state-of-play.md) |
| Everything on one subject | [Topics](topics/index.md), [software practice](practice/index.md), [industries](industries/index.md) |
| Who is building what | [Projects](projects/index.md), [companies](companies/index.md) |
| Which sources we trust, and why | [Source registry](sources/registry.md) |

AI agents should start with [AGENTS.md](AGENTS.md).

## Does it answer real questions?

Once a week, a run answers a set of real questions using only this repository. The full history is in [the scores](evaluation/scores.md).

The same five fixed questions, each time by a run that had written none of the pages:

| Date | Answered with sources | Sent to a checked source | Honestly unknown | Wrong or missed |
|---|---|---|---|---|
| 2026-12-28 | 0 | 1 | 4 | 0 |
| 2026-12-29 | 5 | 0 | 0 | 0 |

Answered does not mean certain. For the web API question the page itself says that its evidence is thin.

## How it learns

![The learning loop: discover evidence, form hypotheses, test alternatives, update knowledge, apply in practice, identify gaps, and start again](docs/images/learning-loop.svg)

Hypotheses are tested by experiments: one factor changes, everything else stays the same, and the result is compared with a control. A result supports a hypothesis or rejects it, and never proves it for good.

Research, validation and practical experience improve the knowledge base in a loop. Today the steps run on published evidence. Testing alternatives and applying them in our own practice start with small sample projects, and none has been built yet.

Scheduled AI agents do the work, and keep a public record of what they read, what they concluded and what they still do not know:

1. A scheduled run takes the next items from [the queue](ledger/queue.md).
2. It finds sources, skips what is already known, grades the evidence and writes a note for each source worth one.
3. It updates the topic pages. Every claim links to its note, and every note to its source.
4. It tests [hypotheses](hypotheses/index.md) against new evidence, and later in small practical samples.
5. It records new gaps, so the next run knows what to do.

[The run list](ledger/index.md) shows what each run did. The [design](docs/superpowers/specs/2026-12-27-agentic-ai-knowledge-base-design.md) explains why it works this way.

## Licence

[MIT](LICENSE). Sources keep their own licences, so most are linked and not copied.
