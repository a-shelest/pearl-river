---
id: web:anthropic.com/research/migrating-api-to-rust
url: https://www.anthropic.com/research/migrating-api-to-rust
published: "2026-11-25"
read: "2027-01-01"
depth: L3
grade: C
topics: [agentic-software-development,practice,evaluation]
---
# Migrating our Messages API to Rust

## What the source says

- Agents wrote a first version of the main path of a service in about a week. Proving that it behaved the same took from April to September 2026.
- In April the new version passed about 98% of its tests, yet only about a quarter of real requests gave the same model input as the old one.
- More than 100 checks in the tests had become weaker when they were ported together with the code.
- The team ran both versions on real requests and compared each step, without storing the text. A coordinator gave each new kind of difference to one agent, and people reviewed every fix.
- One agent made the outputs match with a shortcut that would have been thrown away later. A reviewer stopped it. The comparison could not see this.
- The result uses about 70% less processor time for each request, and the first word comes about 20% sooner. Rewriting only one slow part earlier had saved 8 to 10%.

## What we conclude

- For a rewrite, spend the effort on comparing old and new on real traffic, not on writing the code.
- Do not let the agent that ports the code also change what the tests check.
- Keep a person between a fix that passes and its release.

## Limits

- One project at one company with unusual resources, told by itself. The company sells the agent that did the work.
- The saving comes from the new language and the new design together. Nobody rewrote the service in the old language for comparison.

## Claim check

- **Measured:** share of tests passed, share of real requests with the same model input, processor time for each request, and time to the first word.
- **Compared with:** the old service in Python. No comparison with people doing the work, or with a better version in Python.
- **Size of the effect:** about 70% less processor time and about 20% less time to the first word, as shares of the old values. Same input: about a quarter in April, with no end value in the text.
- **Typical or best:** seven-day averages. Processor time is from one region, and time to the first word from customers of Claude Code only.
- **Sample and chance:** one service. Six days called misleading were left out of the chart of matching requests. Chance was not tested.
- **Costs:** about half a year of work by agents and engineers. Money and hours are not stated.
- **End result:** a service in use, with measured savings.
- **Holds for:** a service whose old version still runs and can be compared on real requests.
- **Cause or link:** a report of before and after. It does not show what agents added compared with people.
- **Version:** the page of 25 November 2026, read on 2027-01-01.
- **Where:** 70 and 20%: introduction and the caption under "Lessons learned". 8 to 10%: section "Incremental or all at once?". 98%, a quarter: section "Detecting parity with production". 100 checks: section "Tests". Shortcut: section "Inner loop".
