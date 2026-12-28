---
id: web:doi.org/10.1145/3832783.3834378
url: https://doi.org/10.1145/3832783.3834378
published: "2026-10-07"
read: "2026-12-29"
depth: main
grade: A
topics: [frameworks-and-platforms]
---
# Understanding Bugs in Modern Agentic Frameworks

## What the source says

- Studies 409 fixed bugs in five agent frameworks, among them CrewAI and AutoGen.
- New kinds of fault appear: steps run in an unexpected order, user settings are ignored, and the record of a run is wrong or incomplete.
- The part that connects to models has the most bugs, yet only 47% of its fixes came with a test. Bugs look alike across frameworks.

## What we conclude

Test the order of steps, your settings and the run record after every framework upgrade. No framework studied is clearly safer.

## Limits

Peer reviewed (ASE 2026), read in its open version. Fixed bugs do not show what remains. For LangChain only a part of the bugs was drawn, so the numbers do not say which framework has more.
