---
status: open
job: Developing software when agents do a large share of the work
opened: "2026-12-28"
result_expires: none
---
# What was best for software built by people may no longer be best when agents do much of the work

This is the central hypothesis of the repository, from the user requirements. It guides the research on software, the samples and later the factory. It is a question to investigate and is **not proven**. Traditional methods and technologies stay candidates wherever the evidence supports them.

## The idea

Software engineering methods, architectures, programming languages and tools were shaped by the limits of people: communication, coding speed, how much one person can keep in mind, coordination of teams, and special knowledge. Agents that work alone or with some supervision change those limits. Writing code becomes cheaper and faster, and other limits may matter more.

## Its parts

The whole statement is too broad to test at once, so each limit has its own test. The result of this page follows from its parts.

| Limit that may matter more | Tested by | State |
|---|---|---|
| Managing context, and clear requirements | [A full specification at the start](full-specification-first.md), and sample 1 | Open |
| Speed of verification and testing | [Slow checks limit delivery](slow-checks-limit-delivery.md) | Open |
| Delivering units of work independently | [Small separate changes](small-separate-changes.md), and sample 3 | Open |
| Firm feedback from compilers and tools | [Strict languages](strict-languages-help-agents.md), and sample 2 | Open |
| Integration and merge conflicts | [Small separate changes](small-separate-changes.md), and sample 3 | Open |
| Consistent architecture | Sample 5. No hypothesis yet, because no study read so far compares the options with agents | Waiting for evidence |
| Security and correctness | [Changes without review need more fixes](unreviewed-agent-changes-need-more-fixes.md), and sample 4 | Open |
| Effort of human approval | [Human review limits delivery](human-review-limits-delivery.md), [harm or size](judging-harm-beats-size.md) | Open |
| Cost of running agents | Every sample records it. No hypothesis yet | Waiting for evidence |

The samples are described in [first practical samples](../docs/superpowers/specs/2026-12-27-first-samples.md). None has been built.

## What would disprove it

- For most of the parts that are decided, the choice that is best for teams of people is also the best with agents.
- Or the choices differ only in small ways that do not change what a team should do.

At least six of the nine limits need a result before the whole can be called supported or rejected. A part that is rejected is as useful as one that is supported, because it says which established practice to keep.

## Evidence it came from

- The user requirements suggested it. This does not count as proof.

## Evidence for

Nothing yet.

## Evidence against

Nothing yet.

## History

- 2026-12-28: opened as the central hypothesis. The idea was already in the [design](../docs/superpowers/specs/2026-12-27-agentic-ai-knowledge-base-design.md) as a list of questions about old habits.
