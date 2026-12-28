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

These limits may matter more with agents. They are places to look, and not findings:

- managing context, and clear requirements
- speed of verification and testing
- delivering units of work independently
- firm feedback from compilers and tools
- integration and merge conflicts
- consistent architecture
- security and correctness
- the effort of human approval
- the cost of running agents

## Smaller hypotheses

The whole statement is too broad to test at once. Smaller hypotheses are added when the research finds something specific, and not before.

**The rule:** a smaller hypothesis belongs here only if it says why the best choice is different for agents than for people. "Strict compilers reduce mistakes by agents" does not qualify, because they reduce the mistakes of people too. It would have to say that the best choice changes, and why.

| Hypothesis | Why it is specific to agents |
|---|---|
| [Human review limits delivery more than writing does](human-review-limits-delivery.md) | Agents may speed up writing far more than people can speed up review, so the limit would move |

The candidates are on [the research agenda](../research-agenda.md): 22 lines, each marked as specific to agents or as good practice for everybody.

Two other open hypotheses are about changes by agents, but do not belong here as they are worded, because the same may hold for people: [harm or size](judging-harm-beats-size.md) and [changes without review](unreviewed-agent-changes-need-more-fixes.md). They stay open because their answers change advice.

## What evidence is needed

Both sides: what works best for teams of people, and what works best with agents, for the same kind of job. A study of agents alone cannot show a difference. The [samples](../docs/superpowers/specs/2026-12-27-first-samples.md) test only the side of agents, so the side of people has to come from published research. What that research recommends is the control, and the samples show whether it is still the best with agents.

## Null hypothesis

For each kind of job, existing practice stays equally good or better when agents do much of the work.

## What would disprove it

- For the jobs with good evidence on both sides, the best choice with agents is nearly always the best choice for people too.
- Or the differences are too small to change what a team should do.

Either result would be useful, because it says which established practice to keep.

## Evidence it came from

- The user requirements suggested it. This does not count as proof.

## Evidence for

- [The project matters](../sources/papers/2606.28235.md), grade B. In the same 280 projects, how a project handles changes made 1.76 times as much difference for changes by agents as for those by people. Weak support: it shows that the conditions weigh more with agents, but not that the best choice is another one.

## Evidence against

Nothing yet.

## History

- 2026-12-28: opened as the central hypothesis. The idea was already in the [design](../docs/superpowers/specs/2026-12-27-agentic-ai-knowledge-base-design.md) as a list of questions about old habits.
- 2026-12-28: four smaller hypotheses written the same day were removed before any testing. They were on full specifications, fast checks, small changes and strict languages. As worded they could hold for people just as well, so they did not test this one.
- 2026-12-29: a [controlled study](../sources/papers/2606.21804.md) found that the usual measures of code that is easy to maintain do not explain when agents fail on it. It counts for neither side, because no person did the same second task. It does suggest a test: do these measures still help people and not agents?
