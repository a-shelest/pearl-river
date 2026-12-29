---
status: Partial
confidence: medium
applies_to: "Teams that release web software and use coding agents"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 22
disagreement: "None found"
---
# Build, test and release

How to check every change automatically, and how often to release.

## Short answer

Keep changes small and always be ready to release. Every change goes through the same automatic checks, whoever wrote it. Let the agent repair its own failed checks, with a limit of two or three tries, and then call a person. Cap the size of changes and the number that are open, because review is the tight spot. Release behind a switch, so that a fault can be turned off.

## What is known

- In surveys, teams that can release at any time also have better stability. This does not mean that every change must be released at once. ([DORA](../../sources/articles/dora.dev-capabilities-continuous-delivery-6a600d.md))
- Google's report for 2025 says that AI makes strong teams stronger and weak teams weaker. ([DORA 2025](../../sources/papers/dora.dev-research-2025-dora-report-2f33ca.md))
- Agents caused 79% of failed automatic checks in a sample where they wrote about two thirds of the changes. They made 61% of the repairs, and were about four times faster at it than people. ([agents in CI](../../sources/papers/doi.org-10.1145-3793302.3793585-e75463.md))
- Once review is the tight spot, writing faster adds nothing. In a simulation, limits on size, checks before review and a limit on open work kept a team stable. That checks before review halve the effort was assumed. The limit on open work cost about 10% of the output. ([review bottleneck](../../sources/papers/doi.org-10.5281-zenodo.24935905-76a5eb.md))
- Changes of about ten files had the lowest risk of later bugs in 330,343 changes. Each further file lowered the chance of any comment by 8.7%. ([order and size of a change](../../sources/papers/2609.22610.md))
- The release step can be the longest one of all: 16 to 106 hours in teams of the second best group, by a supplier's records. ([LinearB on delivery times](../../sources/articles/linearb.io-library-software-delivery-c81e2f.md))
- A large clean-up by an agent flooded the build machines and reviewers with small changes. Grouping them by folder helped. ([cleaning up with an agent](../../sources/papers/2609.29172.md))
- A large company uses agents to repair failing tests in its pipeline. ([repair of failing tests](../../sources/papers/2612.14604.md))
- Microsoft changed 350 repositories with agents. 285 passed at the first try, and people reviewed 11 groups in place of 4,036 single edits. ([changes across 350 repositories](../../sources/papers/2612.06202.md))
- Occasional contributors more often merge agent changes without running the checks. So let the system require them. ([who checks agent changes](../../sources/papers/2601.20106.md))
- Few projects have replaced pull requests. Most add tools or limit who may send them. ([what replaces pull requests](../../sources/papers/2610.34933.md))
- A pipeline is also a target. Give it the least access, fix outside actions to an exact version, and sign in to the cloud without stored keys. ([GitHub Actions security](../../sources/articles/docs.github.com-en-actions-reference-security-secure-use-03b05e.md), [GitHub sign-in to clouds](../../sources/articles/docs.github.com-en-actions-concepts-security-openid-connect-44d818.md))
- Tie each approval to one exact version. In one small company a new commit makes the old approval lapse. ([five loops side by side](../../sources/papers/2611.18571.md))
- Build on a clean machine. Only 68.3% of 300 small projects by agents started with the packages that the agent had named. ([does the project start?](../../sources/papers/2512.22387.md))
- Look at a change again after the next restart and planned jobs. In a simulated test, 76% of the changes that agents called finished scored under half after that, over 39 models. For the three best models it was 26 to 44%. Corrected on 2026-12-30: this line left out that weak models are in the 76%. ([work on running systems](../../sources/papers/2612.37838.md))
- In 37,623 public changes, those by one agent were reverted about half as often as those by people, 6.1 against 11.5%, and those by another more often, 14.5%. So count reverted changes for your own agent. ([agents compared after the merge](../../sources/papers/2609.17598.md))
- In a simulation agents that repair the pipeline by themselves could hide defects. About 50 teams are needed to see an effect on stability. ([simulated teams with agents](../../sources/papers/2609.32414.md))
- Google offers automatic repairs when tests fail before a merge. Developers used about one in ten of the repairs shown, and one in 100 changes with failing tests got one that was used. In a check by hand 67% were right, although all of them passed the tests. Some switched a test off or took back the change, so reject those by program. ([Google repairs failed tests](../../sources/papers/2610.07289.md))
- Comments by strangers could take over agents in 4,174 GitHub workflows, for example to steal passwords. ([comments that hijack workflows](../../sources/papers/2605.11229.md))
- A second scan found 496 workflows that strangers could take over. Only 6.4% of the workflows at risk had a working guard of their own. ([strangers' text in agent workflows](../../sources/papers/2605.07135.md))
- Changes to the pipeline or its rights are the risky ones. Of those by agents that were merged, 63.6% went in within five minutes or in spite of failed checks, so probably nobody looked closely. ([agents that change their own limits](../../sources/papers/2611.23251.md))

## Approaches compared

| Approach | Good for | Avoid when |
|---|---|---|
| Always ready, a person presses release | Most teams, and where rules are strict | Nobody trusts the tests yet |
| Every change released automatically | Web services with strong tests and a quick way back | Phone applications, devices, or weak tests |
| Large releases on fixed dates | Customers who must prepare for each version | You can choose, because faults are harder to find in a large batch |

The table is partly our reading of the notes above.

## Best choice for each type of job

**A web service with agents that write code.** Default: small changes, the same automatic checks for all, two or three tries for the agent, and a person who presses release. Medium confidence.

| If this matters most | Change the default like this |
|---|---|
| Delivery speed | Release small changes with little risk automatically, after the checks have proved themselves |
| Correctness and security | A second person for changes to data, sign-in, payments and the pipeline itself |
| Running cost | Run quick checks first, and long tests only when these pass |

The service to run this on is chosen on the page about [delivery pipelines](../cloud/delivery-pipelines.md).

## Practical examples

- A company's [repair of failing tests](../../sources/papers/2612.14604.md) describes a system in daily use.

## Open questions

- Do teams with agents have more failures after release? Reverted changes differ by product, and no study of real failures in companies was read.
- What size of change can a person still review well? One large study points to about ten files.
- How many tries should an agent get before a person steps in?

## Where to look next

- [DORA's guide to continuous delivery](https://dora.dev/capabilities/continuous-delivery/) lists the practices behind it.
- [The Verification Bottleneck](https://doi.org/10.5281/zenodo.24935905) has the calculation, with code to repeat it.

## Sources

- [Continuous delivery](../../sources/articles/dora.dev-capabilities-continuous-delivery-6a600d.md), grade C
- [DORA Research 2025: State of AI-assisted Software Development](../../sources/papers/dora.dev-research-2025-dora-report-2f33ca.md), grade C
- [On the Reliability of Agentic AI in Continuous Integration Pipelines](../../sources/papers/doi.org-10.1145-3793302.3793585-e75463.md), grade A
- [The Verification Bottleneck in AI-Assisted Software Delivery](../../sources/papers/doi.org-10.5281-zenodo.24935905-76a5eb.md), grade B
- [Automated Diagnosis and Repair of Failing Tests in Continuous Integration: A Production System](../../sources/papers/2612.14604.md), grade C
- [Secure use reference for GitHub Actions](../../sources/articles/docs.github.com-en-actions-reference-security-secure-use-03b05e.md), grade C
- [OpenID Connect in GitHub Actions](../../sources/articles/docs.github.com-en-actions-concepts-security-openid-connect-44d818.md), grade C
- [Compose: Orchestrating Coding Agents for Large-Scale Multi-Repository Code Migrations](../../sources/papers/2612.06202.md), grade C
- [Are We All Using Agents the Same Way? An Empirical Study of Core and Peripheral Developers Use of Coding Agents](../../sources/papers/2601.20106.md), grade B
- [What Will Replace Pull Requests? Rethinking Software Collaboration for AI Agents](../../sources/papers/2610.34933.md), grade B
- [Software delivery: find the phase where work stops](../../sources/articles/linearb.io-library-software-delivery-c81e2f.md), grade C
- [Orchestrating AI-Assisted Code Remediation: Socio-Technical Bottlenecks in a Large Industrial Repository](../../sources/papers/2609.29172.md), grade B
- [Comment and Control: Hijacking Agentic Workflows via Context-Grounded Evolution](../../sources/papers/2605.11229.md), grade A
- [Catching Developers in the Flow: Low-Latency Agentic Program Repair at Google Scale](../../sources/papers/2610.07289.md), grade C
- [AI-Generated Code Is Not Reproducible (Yet): An Empirical Study of Dependency Gaps in LLM-Based Coding Agents](../../sources/papers/2512.22387.md), grade B
- [Production Engineering Benchmark (PEB): Grading AI Agents on Live Production Systems](../../sources/papers/2612.37838.md), grade B
- [Who Changed the AI Agent's Rules? Measuring How AI Coding Agents Escalate Authority in CI/CD Pipelines](../../sources/papers/2611.23251.md), grade B
- [Demystifying and Detecting Agentic Workflow Injection Vulnerabilities in GitHub Actions](../../sources/papers/2605.07135.md), grade B
- [Loop Engineering: Version-Bound, Evidence-Gated Coordination for Production Coding Agents](../../sources/papers/2611.18571.md), grade B
- [Does Order Matter? An Empirical Investigation into the Impact of File Ordering on Code Review Effectiveness](../../sources/papers/2609.22610.md), grade B
- [Not All Agents Are Equal: Code Quality and Post-Merge Maintenance Across Five Autonomous Coding Agents in the Wild](../../sources/papers/2609.17598.md), grade B
- [How AI Changes DevOps Performance: A Mechanism-Based Simulation](../../sources/papers/2609.32414.md), grade B
