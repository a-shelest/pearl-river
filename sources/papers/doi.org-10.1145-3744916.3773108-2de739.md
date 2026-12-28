---
id: web:doi.org/10.1145/3744916.3773108
url: https://doi.org/10.1145/3744916.3773108
published: "2026-04-12"
read: "2026-12-29"
depth: main
grade: A
topics: [practice, evaluation]
---
# Evaluating and Improving Automated Repository-Level Rust Issue Resolution with LLM-based Agents

## What the source says

500 real tasks from 34 Rust projects. Common agents solved up to 21.2%. A design that can repeat the fault and watch the program run solved 28.6%. Agents struggled with the layout of the whole repository, and with Rust's strict rules on types.

## What we conclude

Agents can repair Rust, but the strict rules cost them attempts. A way to repeat the fault helped.

## Limits

Four agents with four models, the best of them Claude Sonnet 3.7, which is old. No other language was compared, so it does not show that Rust is harder than others. The better design is the authors' own. Peer reviewed, read in its open version.
