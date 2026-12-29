---
status: Answered
confidence: medium
applies_to: "Teams and single developers who let agents write code, in new and existing projects"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 33
disagreement: "One test favours handing over the full text at once and a later one favours portions with checks. A large study of public projects found no fewer bugs with specifications"
---
# Requirements, planning and dividing work

What to write down before an agent starts, and how much planning still helps.

## Short answer

Before a larger new feature, write the whole specification down, and keep it short: what is wanted, why, and how you will know it is done. Then hand it to the agent in a few portions, and check each one before the next. Do not make up the wish along the way: many small messages and changes of mind do harm, and what nobody wrote down is where agents fail most. Name the exact rules that must hold, because only what you name gets better. A specification alone does not lower the number of bugs. When plans change, write the current state out again in full. For small changes a clear request is enough. Put project rules in one short instruction file that a person writes. When a prototype costs less than estimating it, build the prototype. Whether agents make sprints unnecessary is not proven: one team dropped them and did well, by its own account.

## What is known

### Specifications

- Practitioners use specifications mostly for new features. They report more reliable agents, and more time for planning and review. ([specifications in practice](../../sources/papers/2608.25202.md))
- Most specification files are saved once and never updated, so they describe a change and not the system. ([specifications in practice](../../sources/papers/2608.25202.md))
- Among 114 open projects with specifications, the middle one of the best third spent 11.8% of commits on bug fixes, and of the worst third 20.4%. The better ones also had four times as many contributors, and a code checker found about as many bugs in both, so this does not show that better texts prevent bugs. ([what good specifications contain](../../sources/papers/2610.07534.md))
- Agents are weak at improving a design. The best of 23 got 0.447 of 1 on real proposals, and no agent saw 35.6% of the experts' points. ([agents that improve a design](../../sources/papers/2605.30314.md))
- Security rules written for the application lowered failed tests of a server from 50 to 36 of 221. ([security in specifications](../../sources/papers/2606.00167.md))
- Specifications go stale quietly. Where a test was edited later, models reported a contradiction in 10% of cases, and a check by hand suggests that about 6% are real. Around 70% of the contradicted points were not corrected. ([specifications that go stale](../../sources/papers/2612.40537.md))
- The largest comparison found no fewer bugs and no less rework. In 88,052 changes of 119 open projects, work with a specification was redone 1 point more often, and equally often among tasks of equal risk. Most of these specifications were links to an issue, and none came from the new specification tools. ([do specifications prevent bugs](../../sources/papers/doi.org-10.2139-ssrn.6515898-5c5fb6.md))
- Naming the exact rules works. With a frame of 267 words about money, time, retries and rights, breaches of the named rules fell from 148 to 23 in 250 answers from five models. The effect is clearest for money. With the strictest count, and without money, it was 29 to 22, which could be chance. A general security scanner showed no clear gain, and whether the programs worked was not tested. The tasks were small and single, not work in a repository. ([a short frame of rules before the task](../../sources/papers/2609.23270.md))
- Teams that build coding agents keep specifications under version control and define tests of the agent early. ([how teams build coding agents](../../sources/papers/2607.10856.md))
- When maintainers explain why they refuse a change by an agent, it is mostly because it does not do what was asked. ([why changes by agents are refused](../../sources/papers/doi.org-10.1109-access.2026.3696573-d90990.md))
- A full description at the start gave a result closer to the target than the same content bit by bit, on 30 of 40 builds. A file with the decisions so far closed most of the gap for one agent. ([full text at the start or bit by bit](../../sources/papers/2603.17104.md))
- A later test points the other way for features in existing projects. All requirements at once led to 40.3% finished tasks, the same in two to six portions to 51.6%, and portions with reports of faults to 64.1%. All 12 models did better with portions, which also gave them more turns. ([requests that change](../../sources/papers/2610.35488.md))
- First requests left out something needed in 56% of 100 real sessions. In a test built around such gaps eight models lost 53 to 67 points when they had to find the rest in the code, and planning mode did not help. ([requests that leave things out](../../sources/papers/2610.17757.md))
- Missing a requirement that nobody wrote down was the largest cause of failure in 163 repairs and features, in 24.5 to 46.0% of cases. ([where agents lose the requirement](../../sources/papers/2608.09072.md))
- The same final requirements reached through changes of mind failed in 35 of 100 cases that worked with the direct text. ([changed minds confuse agents](../../sources/papers/2608.09799.md))
- In 3,553 real sessions late requirements were followed by twice as much replaced code. In an experiment a late requirement only moved the work to a later round, so the extra cost is not proven. ([wishes that come late](../../sources/papers/2609.03028.md))
- Checking each step of a guided process against the code raised quality by only 0.15 on a scale of 1 to 5. ([Spec Kit with checks against the code](../../sources/papers/2604.05278.md))
- A question is worth asking when the answer changes what the program does. An agent with that rule chose better questions. ([asking only useful questions](../../sources/papers/2610.01769.md))
- Showing a person small example tests before writing code made the first answer right far more often. In a small trial people judged 84% of the code rightly when they said yes or no to such tests, and 40% without. ([tests to make the wish clear](../../sources/papers/doi.org-10.1109-tse.2024.3428972-086108.md))
- For strong models the form of a design hardly matters. Weaker models do much better with exact interfaces, such as OpenAPI or typed contracts. ([ways to write down a design](../../sources/papers/2608.21747.md))
- In ten applications fixed rules could make 68% of the code from a reviewed model, which leaves less for the agent and the reviewer. ([rules first, agent for the rest](../../sources/papers/2612.29338.md))

### Instruction files for agents

- On average, files such as AGENTS.md did not help agents solve more tasks, and raised cost by 20 to 23%. Files by people did better than files by a model. Descriptions of the project did not help. ([test of AGENTS.md](../../sources/papers/2602.11988.md))
- Projects with such files lost less code quality after agents arrived: complexity grew by 27% and not 53%. Careful teams may simply write more rules. ([a few pages of Markdown](../../sources/papers/2608.25241.md))
- When a project keeps several such files, one in six compared sections gives different guidance. ([instruction files](../../sources/papers/2611.02383.md))
- The form of a rules file made no measurable difference in 1,650 sessions. The longer the agent wrote, the more it forgot the rule. ([how to shape a rules file](../../sources/papers/2605.10039.md))
- Agents mostly read files written for them. Manuals were 10.6% of all uses of documents, and descriptions of interfaces 1.3%. ([what agents read](../../sources/papers/2608.20195.md))
- Agents opened old test files in up to 33% of runs, and a written ban kept only some away. They did worse than with correct tests, but better than with none. Correct such files, or remove them if they must not be used. ([old files mislead agents](../../sources/papers/2612.34047.md))

### Planning and dividing work

- A team building an insurance platform dropped sprints and estimates for a steady flow of work. It finished about twelve months before its original plan. It measured this itself. ([insurance platform](../../sources/papers/2612.15607.md))
- One engineer with agents did a project planned for four people in half the planned time, in a single case that this engineer helped to report. The authors name knowledge of the company as the limit. ([one-person team](../../sources/papers/2605.18461.md))
- Small changes get accepted. Rejected changes by agents were larger and touched more files, or nobody had asked for them. ([failed pull requests](../../sources/papers/2601.15195.md))
- Developers comment more on behaviour and on checks when the plan is an editable file with parts, and not text in a chat. ([plans that can be edited](../../sources/papers/2611.36197.md))
- Developers spent a third of the observed time writing requests and checking answers. ([a day of developers with agents](../../sources/papers/2610.33588.md))
- For strong models, a written plan inside the agent saves cost and hardly changes the result. For weaker models it helps to get it right. ([harness design](../../sources/papers/2609.20804.md))
- A bare user story in place of a full description cost 29.7% more tokens in a test with one model and five tasks, and up to 115% more on some tasks. ([cost of short requests](../../sources/papers/2608.25399.md))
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
| A larger new feature | A short, complete specification with a way to check each point, handed over in a few portions that are each checked. Let the agent list what it assumes first | The wish is unclear: build a throwaway prototype first |
| A small change or repair | A direct request with a failing test | A wrong change would do much harm: write down what must not change |
| Rules for the project | One short file by a person, with only what the agent can't find out | Several tools need their own file: let each point to the one file |

Confidence is medium for writing everything down first, and low for the portions and for how detailed or formal the text should be. The two tests of portions disagree: about 60 small messages for research code did harm, and two to six checked portions for features helped. Do not expect fewer bugs from the specification itself.

Changed on 2026-12-29: this page advised to hand over the full text at once. A test with 12 models found that a few checked portions work better.

Changed on 2026-12-28: this page said that nobody had measured whether specifications make software better. A study of 88,052 changes has now looked, and found no gain in public projects. Short exact rules did help in a separate test.

## Practical examples

- The insurance platform turned prototypes by business experts into descriptions of behaviour, and those into work for agents. ([insurance platform](../../sources/papers/2612.15607.md))

## Open questions

- Does a guided process with fixed steps give better results than one direct request with the same content? One company's test found a gain for features and larger changes, and none for repairs, but the numbers are small. ([four processes and a direct request](../../sources/articles/uvik.net-blog-spec-driven-development-benchmark-e6acdc.md))
- How should agent work be sized and forecast?
- What is the least project management that works for more than one team?

## Where to look next

- [Guided development processes compared](../../projects/guided-development.md) helps to choose between Spec Kit, OpenSpec, BMAD and Superpowers.

## Sources

- [Benchmarking Coding Agents under Evolving Requirements](../../sources/papers/2610.35488.md), grade B
- [Spec-Driven Development Benchmark 2026](../../sources/articles/uvik.net-blog-spec-driven-development-benchmark-e6acdc.md), grade B
- [Spec-Driven Development as Prescribed and as Practiced](../../sources/papers/2608.25202.md), grade B
- [Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?](../../sources/papers/2602.11988.md), grade B
- [A Few Pages of Markdown: Committed AI Configuration and Lower Quality Cost after Coding-Agent Adoption](../../sources/papers/2608.25241.md), grade A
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
- [When the Specification Emerges: Benchmarking Faithfulness Loss in Long-Horizon Coding Agents](../../sources/papers/2603.17104.md), grade B
- [Instructions Are Evidence, Not Objectives: Measuring Outcome Alignment of Agents](../../sources/papers/2610.17757.md), grade B
- [A Unified Issue Resolution Benchmark for Requirement Clarification, Planning, and Code Generation for Coding Agents](../../sources/papers/2608.09072.md), grade B
- [SpecPath: Testing Coding Agents Across Contract-Equivalent Specification Histories](../../sources/papers/2608.09799.md), grade B
- [Spec Kit Agents: Context-Grounded Agentic Workflows](../../sources/papers/2604.05278.md), grade B
- [CONTRA: Discovering and Qualifying Behavior-Changing Questions for Selective Clarification in LLM Code Generation](../../sources/papers/2610.01769.md), grade B
- [Waypoint: Collaborative Planning and Authorising with Coding Agents](../../sources/papers/2611.36197.md), grade B
- [Developers as Managers of AI Agents: A Workplace Shadowing Study](../../sources/papers/2610.33588.md), grade B
- [Requirements After the First Edit: Mining Late Requirement Emergence and Rework in Real-World Coding-Agent Sessions](../../sources/papers/2609.03028.md), grade B
- [The EPIC Framework for Spec-Driven Development](../../sources/papers/2610.07534.md), grade B
- [Specification-Driven Development Benchmark: Security Knowledge Transition](../../sources/papers/2606.00167.md), grade B
- [LLM-Based Test-Driven Interactive Code Generation: User Study and Empirical Evaluation](../../sources/papers/doi.org-10.1109-tse.2024.3428972-086108.md), grade A
- [The BESSER method: a Low-Code Workflow for Reliable Agentic Development](../../sources/papers/2612.29338.md), grade C
- [Does Spec-Driven Development Reduce Defects? An Empirical Test of Industry Claims Across 119 Open-Source Repositories](../../sources/papers/doi.org-10.2139-ssrn.6515898-5c5fb6.md), grade A
- [Specification Before Generation: A Pre-Registered, Five-Model Paired Evaluation of a Specification Frame for LLM-Generated Code in Money, Time, Idempotency, and Access Tasks](../../sources/papers/2609.23270.md), grade B
- [How Do Practitioners Build SE Agents? Insights from a Mixed-Methods Study](../../sources/papers/2607.10856.md), grade B
- [Coding Agents in the Wild: Failure Modes and Rejection Patterns of AI-Generated Pull Requests](../../sources/papers/doi.org-10.1109-access.2026.3696573-d90990.md), grade A
- [SLR-Eval: Benchmarking LLM Agents on Real-World Software Specification Design](../../sources/papers/2605.30314.md), grade B
