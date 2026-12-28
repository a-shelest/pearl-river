---
id: web:doi.org/10.2139/ssrn.6515898
url: https://doi.org/10.2139/ssrn.6515898
published: "2026-01-01"
read: "2026-12-29"
depth: main
grade: A
topics: [practice-requirements,projects-guided]
---
# Does Spec-Driven Development Reduce Defects? An Empirical Test of Industry Claims Across 119 Open-Source Repositories

## What the source says

- In 88,052 pull requests of 119 open projects, none of five claims that sellers make for written specifications held.
- Work by the same person with a specification had to be redone more often, by 1.2 points (a difference beyond chance). Among tasks of equal risk the difference was 0.5 points and could be chance. Bugs were 1.4 points more frequent at first, and about equal among tasks of equal risk.
- How good the specification was made no difference. In 5,989 changes marked as made with AI there was no effect either way.

## What we conclude

- Do not adopt specifications to get fewer bugs. They were written for harder tasks, which explains nearly all of the difference. This does not show that they harm.

## Limits

- "Specification" mostly means a link to an issue or ticket. No project in the sample used one of the new specification tools, so those remain untested. Most of the work was done without agents.
- Not a trial. Public projects only. The method to trace bugs is often wrong. A model graded the quality of the texts and agreed only moderately with people.
- Published at ESEM 2026, in the track for practice. That open version was read.
- Corrected on 2026-12-29: this note gave 100,247 changes and 5 points more rework, from the summary of an earlier draft. The published version excludes bots and finds about 1 point, which disappears among equal tasks.
