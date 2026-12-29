---
id: web:doi.org/10.5281/zenodo.23134431
url: https://doi.org/10.5281/zenodo.23134431
published: "2026-10-04"
read: "2026-12-30"
depth: L3
grade: C
topics: [practice, agentic-software-development]
---
# Failure Modes of Autonomous Coding Agents: Architectural Drift, Rule Adherence, and 100B-Token Telemetry

## What the source says

A record of one large business program built with agents over nine months, with 474,991 lines. Checks of 5,408 pieces of written code found 322 broken rules. Agents kept 89% of the rules at the start of a session and 45% in steps 41 to 60. Later the figure rose again to 95%, with checks in the build. All the broken rules in that weak stretch were one kind, a missing field for the record of changes, and few pieces were written in it: 97% of all pieces came after step 100.

Of 128 tasks 87 passed at the first try. With clear messages the agent repaired 31 of the other 41 in one try and 38 within two. In a separate test on 32 cases, taking the detail out of the messages cut repairs at the first try from 24 to 7.

With rules in the build there were 2.1 weak spots in 1,000 lines, against 24.3 with written rules only.

People stopped the agent in about 8% of exchanges, half the time because it had made up a value to get past an error.

## What we conclude

Let the build enforce the rules of design, and let its messages say how to repair. That clear messages help is the best supported part. That written rules fade in long sessions rests on few cases here.

## Limits

A report by one author about a project of their own company, not reviewed. The three ways of working followed each other in time, with different stages of the project and changes of model, so the gain cannot be credited to the checks alone. Its counting program also marks some correct code as broken, as the author says. The paper claims causes that its method cannot show.

## Claim check

- **Measured:** broken rules, repairs after a failed build, and weak spots in the code.
- **Compared with:** earlier stages of the same project, and messages without detail.
- **Size of the effect:** 24.3 to 2.1 weak spots in 1,000 lines. 75.0 to 21.9% repaired at the first try.
- **Typical or best:** totals of one project.
- **Sample and chance:** one project, 465 sessions. No test for chance seen for the stages.
- **Costs:** about 18 days of work to write the rules, by the author's count.
- **End result:** code that passes the project's own rules.
- **Holds for:** one company's program for laboratories.
- **Cause or link:** a link for the stages, closer to a cause for the messages.
- **Version:** Zenodo record 23134432 of October 2026.
- **Where:** 89.3, 45.0 and 94.6%: section on compliance, Figure 1. 97%: Factor 2 in the same section. Weak spots: Table III. Repairs and messages: Table V and "Ablation Study". 8%: Probe P10.
