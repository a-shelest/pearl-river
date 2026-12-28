---
id: web:uvik.net/blog/spec-driven-development-benchmark
url: https://uvik.net/blog/spec-driven-development-benchmark
published: "2026-12-13"
read: "2026-12-29"
depth: main
grade: B
topics: [agentic-software-development]
---
# Spec-Driven Development Benchmark 2026: Spec Kit vs Kiro vs BMAD vs OpenSpec vs No Spec

## What the source says

- A software company gave 50 real tasks in Python from its customers to Claude Sonnet 5 in five ways: with one of four guided processes, or with the same text as a direct request. The order was drawn by chance. Reviewers did not know which way was used.
- Accepted: OpenSpec 42 of 50, Kiro and BMAD 41, Spec Kit 40, direct request 36.
- On features and on data pipelines the processes reached 80 to 90%, and the direct request 60%. On tasks with six or more files it was 80 against 50%. On repairs, on tidying and on small tasks there was no gain.
- Reviewers found 0.39 to 0.57 faults for each accepted task with a process, and 0.86 without.
- A process took 36 to 55 minutes for each task, against 29. An accepted task cost 2.35 to 4.23 dollars, against 2.43.

## What we conclude

A guided process pays for new features and for changes to three or more files. Which of the four is chosen matters little.

## Limits

The authors call differences below 10 points noise, so the four processes can't be ranked. They give no test for chance: 42 against 36 of 50 could be chance by our own calculation (p about 0.23), and the results for each kind of task rest on ten tasks. One team, one model, one language. The process added a review of the specification by a person, which the direct request did not get. The company sells development work, not these tools, which it says it had used before. The code is private.
