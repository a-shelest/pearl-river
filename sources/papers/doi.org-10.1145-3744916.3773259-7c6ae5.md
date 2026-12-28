---
id: web:doi.org/10.1145/3744916.3773259
url: https://doi.org/10.1145/3744916.3773259
published: "2026-04-12"
read: "2026-12-29"
depth: main
grade: A
topics: [practice-languages,practice-coding]
---
# SmartC2Rust: Iterative, Feedback-Driven C-to-Rust Translation via Large Language Models for Safety and Equivalence

## What the source says

- Code is split into parts, and messages from the compiler, differences in behaviour and unsafe places go back to the model until they are gone.
- Compared with a program that translates by fixed rules, unsafe lines fell by 99.4%, from 1,550 to 8 on average. Compared with older tools it passed 11.25% more tests.
- A program of 12,256 lines failed: after 1,451 dollars and 27 hours only 24% of the tests passed. The model had begun to simplify the code to pass the tests.

## What we conclude

- Rounds with exact feedback matter more than a perfect first translation. Keep each part to a few thousand lines at most, and watch for code that is simplified only to pass tests.

## Limits

- Programs of up to about 3,000 lines. Published at ICSE in 2026, read in its open version.
