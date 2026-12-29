---
id: web:doi.org/10.1109/tse.2026.3667895
url: https://doi.org/10.1109/tse.2026.3667895
published: "2026-02-25"
read: "2026-12-30"
depth: L3
grade: A
topics: [industry-manufacturing,multi-agent-systems]
---
# Agents4PLC: Automating Closed-Loop PLC Code Generation and Verification in Industrial Control Systems Using LLM-Based Agents

## What the source says

- A team of agents writes control programs for machines, checks them against formal rules and repairs them.
- With the best model, GPT-4o, 68% of the 16 easy programs could be checked and 50% passed. On the 7 harder ones it was 43 and 29%. An older tool reached at most 12.5% on the easy ones.
- Nearly all programs could be compiled, so compiling says little about being right.

## What we conclude

- For machines, let a proof tool check the program before a person does.

## Limits

- By the makers, on 23 small problems with models of 2024. One easy problem is 6 points.
- When parts of the design were left out, a setup without one of them did as well or better on some measures, so which part helps is not clear.
- The names of the measures are mixed up between the text and one table. Published in a journal of the IEEE. The authors' copy on [arXiv](https://arxiv.org/abs/2410.14209) was read, which may differ from the journal.

## Claim check

- **Measured:** programs that compile, that a proof tool can check, and that meet at least 80% of the rules.
- **Compared with:** an older tool for the same job and a general team of agents.
- **Size of the effect:** 50 against 12.5% passed on easy problems.
- **Typical or best:** the best of four models.
- **Sample and chance:** 23 problems. No repeat or test for chance found.
- **Costs:** number of tries is given, no price.
- **End result:** programs that a proof tool accepts. No machine was run in the test.
- **Holds for:** small programs in one language for machines.
- **Cause or link:** an experiment with whole systems.
- **Version:** journal 2026, read as arXiv 2410.14209.
- **Where:** shares: section on RQ1 and the table before it. Number of problems: section on the benchmark. Parts left out: table with "Designs on Coding and Fixing Agents".
