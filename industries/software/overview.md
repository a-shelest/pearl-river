---
status: Partial
confidence: medium
applies_to: "Companies that build or run software, up to the end of 2026"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 12
disagreement: "None found"
---
# Software and IT

Real uses of agents in building and running software, with a result that somebody measured. How to work this way is described in [agentic software development](../../topics/agentic-software-development/overview.md) and the [process pages](../../practice/process/coding-and-quality.md).

## Short answer

This is the field where agents are used most, and where most is measured. Agents raise the amount of code, while review and quality become the tight spots. The clearest gains in controlled trials come from work with many similar cases, such as sorting alarms, but the trials were run by the seller. Expect good results for small, checked tasks, and little evidence yet for whole products.

## What is known

### Building software

- Of 363,624 tasks given to GitHub's cloud agent, 77% of the finished pull requests were merged. In 29% of the tasks the developer had to ask for corrections. ([Copilot cost](../../sources/papers/2612.28460.md))
- An insurance platform rebuilt with agents was finished about twelve months before its first plan, by the team's own count. ([insurance platform](../../sources/papers/2612.15607.md))
- One engineer with agents did a project planned for four people in half the planned time, in a single case that this engineer helped to report. The authors name knowledge of the company as the limit. ([one-person team](../../sources/papers/2605.18461.md))
- A company repairs failing tests with agents in daily use. ([repair of failing tests](../../sources/papers/2612.14604.md))
- One large build over nine months needed checks in the build to stop agents from breaking its design. ([nine-month build](../../sources/papers/doi.org-10.5281-zenodo.23134431-12cc38.md))

### Running software

- In a trial with chance assignment, administrators with an agent for access rules were 48% more accurate and 43% faster. The seller ran the trial. ([access rules trial](../../sources/papers/2511.13865.md))
- In another trial, analysts with an agent found up to 6.5 times as many harmful emails per minute. The seller ran this one too. ([phishing trial](../../sources/papers/2511.13860.md))
- Amazon's agents write the rules that approve safe changes to warehouse networks. Two engineers approve each rule. An agent could not replace them, and nobody counted wrong approvals. ([network rules](../../sources/papers/2612.20439.md))

### What went wrong

- AI tools added problems to 7.5 to 14.8% of commits, and 22.7% of these problems were still in the latest version. ([debt behind the AI boom](../../sources/papers/2603.28592.md))
- An agent without approval stopped the work of others at a computing centre. ([unapproved agent](../../sources/papers/2612.13458.md))
- Users of coding agents often notice a wrong action only after the damage. ([control that failed](../../sources/papers/2611.40089.md))
- In projects that began to use Cursor, the gain in speed was gone after two months, while warnings and complexity stayed higher. ([Cursor and speed over time](../../sources/papers/doi.org-10.1145-3793302.3793349-fd4ef4.md))

## Approaches compared

| Use | Evidence | State |
|---|---|---|
| Small code changes with review | Large independent studies | In wide use |
| Repair of failing tests | One company's report | In use |
| Sorting alarms and messages | Trials by the seller | In use |
| Rules for safe changes | One company's report | In use, people approve |
| Whole products by one person or a small team | Single reports by the teams | Early |

## Best choice for each type of job

A good first project is a frequent, small job with a clear check, such as repairs of failing tests or sorting reported emails. This is our judgement from the cases above. For tools see [coding agents](../../projects/coding-agents.md).

## Practical examples

- [Repair of failing tests](../../sources/papers/2612.14604.md) describes its design and results.
- [Insurance platform](../../sources/papers/2612.15607.md) describes a full change in the way of working.

## Open questions

- Does the gain in sorting alarms hold when someone other than the seller measures it?
- What happens to the number of failures in use when agents write most of the code?

## Where to look next

- [LLM-based root cause analysis at Ericsson](https://spectrum.library.concordia.ca/id/eprint/997596/1/Wen_MA_F2026.pdf) is a thesis on agents for failures in telecoms, not read yet.
- [Testing with Coding Agents](https://arxiv.org/abs/2610.35297) compares tests by agents and people.

## Sources

- ["Fix This, Please": The Price of Delegating Tasks to the GitHub Copilot Cloud Agent](../../sources/papers/2612.28460.md), grade B
- [Rebuilding an Enterprise Software Development Lifecycle Around Coding Agents: An Industrial Experience Report from the London Specialty Insurance Market](../../sources/papers/2612.15607.md), grade C
- [One Developer Is All You Need: A Case Study of an AI-Augmented One-Person Squad in a Brownfield Enterprise](../../sources/papers/2605.18461.md), grade C
- [Automated Diagnosis and Repair of Failing Tests in Continuous Integration: A Production System](../../sources/papers/2612.14604.md), grade C
- [Failure Modes of Autonomous Coding Agents: Architectural Drift, Rule Adherence, and 100B-Token Telemetry](../../sources/papers/doi.org-10.5281-zenodo.23134431-12cc38.md), grade C
- [Randomized Controlled Trials for Conditional Access Optimization Agent](../../sources/papers/2511.13865.md), grade C
- [Randomized Controlled Trials for Phishing Triage Agent](../../sources/papers/2511.13860.md), grade C
- [Scaling Fleet-Wide Network Configuration Review with a Deployed Multi-Agent LLM Rule-Authoring System](../../sources/papers/2612.20439.md), grade C
- [Debt Behind the AI Boom: A Large-Scale Empirical Study of AI-Generated Code in the Wild](../../sources/papers/2603.28592.md), grade B
- [Shadows Bypassing the Perimeter: An Empirical Study of an Unauthorized LLM Agent Deployment and Privilege Abuse in AI4Science HPC](../../sources/papers/2612.13458.md), grade B
- [Losing and Reclaiming Control: How People Describe Control Breakdowns in Public AI Coding-Agent Incidents](../../sources/papers/2611.40089.md), grade B
- [Speed at the Cost of Quality: How Cursor AI Increases Short-Term Velocity and Long-Term Complexity in Open-Source Projects](../../sources/papers/doi.org-10.1145-3793302.3793349-fd4ef4.md), grade A
