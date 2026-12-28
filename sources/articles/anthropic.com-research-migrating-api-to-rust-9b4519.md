---
id: web:anthropic.com/research/migrating-api-to-rust
url: https://www.anthropic.com/research/migrating-api-to-rust
published: "2026-11-25"
read: "2026-12-28"
depth: main
grade: C
topics: [agentic-software-development,practice,evaluation]
---
# Migrating our Messages API to Rust

## What the source says

- Agents wrote a first version in about a week. Proving that it behaved the same took from April to September 2026.
- The new version passed about 98% of the tests, yet only about a quarter of real requests gave the same model input as the old one.
- More than 100 checks in the tests had become weaker when agents ported them.
- The team ran both versions on real requests and compared each step, without storing the text. A coordinator gave each new kind of difference to one agent, and people reviewed every fix.
- The result uses about 70% less processor time for each request, and the first word comes about 20% sooner.

## What we conclude

- For a rewrite, spend the effort on comparing old and new on real traffic, not on writing the code.
- Do not let the agent that ports the code also change what the tests check.

## Limits

- One project at one company with unusual resources, told by itself.
