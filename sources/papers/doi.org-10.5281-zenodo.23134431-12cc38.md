---
id: web:doi.org/10.5281/zenodo.23134431
url: https://doi.org/10.5281/zenodo.23134431
published: "2026-10-04"
read: "2026-12-29"
depth: main
grade: C
topics: [practice, agentic-software-development]
---
# Failure Modes of Autonomous Coding Agents: Architectural Drift, Rule Adherence, and 100B-Token Telemetry

## What the source says

A record of one large business program built with agents over nine months, with 474,991 lines. Checks of 5,408 pieces of written code found 322 broken rules. Agents kept 89% of the rules at the start of a session and 45% in steps 41 to 60. Later the figure rose again, with checks in the build. All the broken rules in that weak stretch were one kind, a missing field for the record of changes, and few pieces were written in it.

Of 128 tasks 87 passed at the first try. With clear messages the agent repaired 31 of the other 41 in one try and 38 within two. With rules in the build there were 2.1 weak spots in 1,000 lines, against 24.3 with written rules only.

People stopped the agent in about 8% of exchanges, half the time because it had made up a value to get past an error.

## What we conclude

Rules of design hold when the build enforces them and explains the repair. Written rules alone fade during long sessions.

## Limits

A report by one author about a project of their own company, not reviewed. The three ways of working followed each other in time, with different stages of the project and changes of model, so the gain cannot be credited to the checks alone. Its counting program also marks some correct code as broken, as the author says. The paper claims causes that its method cannot show.
