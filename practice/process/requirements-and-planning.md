---
status: Partial
confidence: low
applies_to: "Teams and single developers who let agents write code, in new and existing projects"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 14
disagreement: "none found"
---
# Requirements, planning and dividing work

What to write down before an agent starts, and how much planning still helps.

## Short answer

Before a larger new feature, write a short specification: what is wanted, why, and how you will know it is done. For small changes a clear request is enough. Put project rules in one short instruction file that a person writes. When a prototype costs less than estimating it, build the prototype. Whether agents make sprints unnecessary is not proven: one team dropped them and did well, by its own account.

## What is known

### Specifications

- Practitioners use specifications mostly for new features. They report more reliable agents, and more time for planning and review. ([specifications in practice](../../sources/papers/2608.25202.md))
- Most specification files are saved once and never updated, so they describe a change and not the system. ([specifications in practice](../../sources/papers/2608.25202.md))
- Specifications go stale quietly. About 10% of later test edits contradicted the specification, and around 70% of those specifications were never corrected. ([specifications that go stale](../../sources/papers/2612.40537.md))
- No study read here measured whether projects with specifications turn out better than projects without. ([specifications in practice](../../sources/papers/2608.25202.md))
- For strong models the form of a design hardly matters. Weaker models do much better with exact interfaces, such as OpenAPI or typed contracts. ([ways to write down a design](../../sources/papers/2608.21747.md))

### Instruction files for agents

- On average, files such as AGENTS.md did not help agents solve more tasks, and raised cost by 20 to 23%. Files by people did better than files by a model. Descriptions of the project did not help. ([test of AGENTS.md](../../sources/papers/2602.11988.md))
- Projects with such files lost less code quality after agents arrived: complexity grew by 27% and not 53%. Careful teams may simply write more rules. ([a few pages of Markdown](../../sources/papers/2608.25241.md))
- When a project keeps several such files, one in six compared sections gives different guidance. ([instruction files](../../sources/papers/2611.02383.md))
- The form of a rules file made no measurable difference in 1,650 sessions. The longer the agent wrote, the more it forgot the rule. ([how to shape a rules file](../../sources/papers/2605.10039.md))
- Agents mostly read files written for them. Manuals were 10.6% of all uses of documents, and descriptions of interfaces 1.3%. ([what agents read](../../sources/papers/2608.20195.md))
- Outdated files mislead. Agents opened old test files in up to 33% of tasks, and a written warning helped only some. Remove such files. ([old files mislead agents](../../sources/papers/2612.34047.md))

### Planning and dividing work

- A team building an insurance platform dropped sprints and estimates for a steady flow of work. It finished about twelve months before its original plan. It measured this itself. ([insurance platform](../../sources/papers/2612.15607.md))
- One engineer with agents did a project planned for four in half the time. Knowledge of the company was the limit. ([one-person team](../../sources/papers/2605.18461.md))
- Small changes get accepted. Rejected changes by agents were larger and touched more files, or nobody had asked for them. ([failed pull requests](../../sources/papers/2601.15195.md))
- For strong models, a written plan inside the agent saves cost and hardly changes the result. For weaker models it helps to get it right. ([harness design](../../sources/papers/2609.20804.md))
- A bare user story in place of a full description cost 29.7% more tokens in a test with one model, and up to 115% more on some tasks. ([cost of short requests](../../sources/papers/2608.25399.md))
- One cheap trial run forecast the cost of other settings of the same task within 36%. That is a better start than story points, which nobody has tested for agents in what we read. ([cost of short requests](../../sources/papers/2608.25399.md))

## Approaches compared

| Approach | Good for | Weak point |
|---|---|---|
| A direct request | Small, clear changes | The reason is lost when the chat ends |
| A short specification for each change | New features, and work that several people must agree on | More time before and after. Goes out of date |
| A specification kept as the main record | Not shown to work in what was read | Somebody must keep it in step with the code |
| A prototype first | Unclear wishes | Must be thrown away and not shipped |

## Best choice for each type of job

| Job | Default | Choose something else when |
|---|---|---|
| A larger new feature | A short specification with a way to check each point | The wish is unclear: build a throwaway prototype first |
| A small change or repair | A direct request with a failing test | A wrong change would do much harm: write down what must not change |
| Rules for the project | One short file by a person, with only what the agent can't find out | Several tools need their own file: let each point to the one file |

Confidence is low. The advice joins studies of parts and has not been tested as a whole.

## Practical examples

- The insurance platform turned prototypes by business experts into descriptions of behaviour, and those into work for agents. ([insurance platform](../../sources/papers/2612.15607.md))

## Open questions

- Does a guided process give better results than one direct request, for the same task and cost? No independent comparison was found.
- How should agent work be sized and forecast?
- What is the least project management that works for more than one team?

## Where to look next

- [Six frameworks compared](https://arxiv.org/abs/2606.04967) describes Spec Kit, OpenSpec, BMAD and three others in six dimensions. Its abstract says that a benchmark for the whole process is missing.
- [A Gated Spec-Driven Workflow](https://arxiv.org/abs/2611.05094) follows the records of one such process. Title read only.

## Sources

- [Spec-Driven Development as Prescribed and as Practiced](../../sources/papers/2608.25202.md), grade B
- [Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?](../../sources/papers/2602.11988.md), grade B
- [A Few Pages of Markdown: Committed AI Configuration and Lower Quality Cost after Coding-Agent Adoption](../../sources/papers/2608.25241.md), grade B
- [Toward an Evidence-Based Template for Agent Instruction Files: An Empirical Study of Adoption, Consistency, and Maintenance](../../sources/papers/2611.02383.md), grade B
- [Rebuilding an Enterprise Software Development Lifecycle Around Coding Agents: An Industrial Experience Report from the London Specialty Insurance Market](../../sources/papers/2612.15607.md), grade C
- [One Developer Is All You Need: A Case Study of an AI-Augmented One-Person Squad in a Brownfield Enterprise](../../sources/papers/2605.18461.md), grade C
- [Where Do AI Coding Agents Fail? An Empirical Study of Failed Agentic Pull Requests in GitHub](../../sources/papers/2601.15195.md), grade B
- [An Empirical Study of Harness Design for Coding Agents](../../sources/papers/2609.20804.md), grade B
- [Can your AI agent be cheaper? Investigating the effects of task specifications on token spend in agentic coding tasks](../../sources/papers/2608.25399.md), grade B
- [Spec Decay in OpenSpec: An Empirical Study of Spec-Code Contradictions](../../sources/papers/2612.40537.md), grade B
- [From Agent Behaviour to Agent-Friendly Documentation: An Empirical Study of How Coding Agents Discover, Read, and Write Technical Documentation](../../sources/papers/2608.20195.md), grade B
- [Do LLMs and Coding Agents Know What to Ignore? An Empirical Study of Restricted and Outdated Information](../../sources/papers/2612.34047.md), grade B
- [Architecture as Capability Equalizer for Coding Agents](../../sources/papers/2608.21747.md), grade B
- [Instruction Adherence in Coding Agent Configuration Files: A Factorial Study of Four File-Structure Variables](../../sources/papers/2605.10039.md), grade B
