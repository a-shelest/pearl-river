---
id: web:doi.org/10.1145/3793302.3793349
url: https://doi.org/10.1145/3793302.3793349
published: "2026-04-13"
read: "2026-12-30"
depth: L3
grade: A
topics: [agentic-software-development,practice]
---
# Speed at the Cost of Quality: How Cursor AI Increases Short-Term Velocity and Long-Term Complexity in Open-Source Projects

## What the source says

- 806 projects on GitHub that began to use Cursor were compared with similar ones that did not. In the first month they added 3.8 times as many lines, and in the second 1.5 times. After that there was no gain that could be told from chance.
- Over the whole time after the start, warnings from code checks were 30% higher and complexity 42%, and both stayed high.
- Most of this comes with the larger amount of code. At equal size and speed, warnings were not higher, and complexity was 9% higher.
- More complexity and more warnings were followed by fewer new lines. The authors say that this alone is too small to explain the lost gain. They think that many people also stopped using the tool.

## What we conclude

- Checks and clean-up have to grow with the amount of code. Set limits on complexity and warnings from the first day.

## Limits

- Open source projects, mostly in TypeScript, Python and JavaScript, from 2024 to August 2025.
- Use was seen only by a settings file in the project. Whether people went on using the tool is unknown, and the other projects may have used AI too.
- Lines are not finished work. The number of saved changes rose only in the first two months.
- Corrected on 2026-12-30: this note gave the poorer quality as the only cause of the lost gain.

## Claim check

- **Measured:** Saved changes and new lines each month, and warnings, repeated lines and complexity counted by a checking program.
- **Compared with:** Three similar projects for each one, by language, age and activity, and the same project before.
- **Size of the effect:** Changes against what was expected without Cursor: lines +281% in the first month, +48% in the second and +29% on average. The introduction rounds the first to three to five times.
- **Typical or best:** Averages over all projects. In very active ones the effects were weaker.
- **Sample and chance:** 806 projects, and tests for chance. Repeated lines showed no clear change.
- **Costs:** The price of the tool is not counted.
- **End result:** Partly. Nothing on features delivered, faults or users.
- **Holds for:** Open projects, where nobody has to keep using a tool. The authors expect other results in companies.
- **Cause or link:** A comparison over time with matched projects, which is stronger than plain records but is not an experiment.
- **Version:** Published at MSR 2026. The numbers were read in version 3 on arXiv, 2511.04427, of 26 January 2026.
- **Where:** averages: Table 2, p. 7; first months, equal size and later slowing: Table 3, p. 8; checks: p. 9; why the gain went: p. 10; three to five times: p. 2.
