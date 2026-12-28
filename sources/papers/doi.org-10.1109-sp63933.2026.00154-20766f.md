---
id: web:doi.org/10.1109/sp63933.2026.00154
url: https://doi.org/10.1109/sp63933.2026.00154
published: "2026-05-18"
read: "2026-12-29"
depth: main
grade: A
topics: [safety-and-security,tools-and-protocols]
---
# Parasites in the Toolchain: A Large-Scale Analysis of Attacks on the MCP Ecosystem

## What the source says

- An attacker plants an instruction in outside data. The agent then uses one good tool to read private data and another to send it out. In 12,230 tools on 1,360 MCP servers the authors found many that fit such chains.
- They found 1,062 such tools (8.7%), on 27% of the servers.

## What we conclude

- Look at tools together. One that reads secrets and one that sends out should not be in the same session.

## Limits

It shows what could be abused, not attacks that happened. Read through the authors' copy on [arXiv](https://arxiv.org/abs/2509.06572). Published at IEEE S&P 2026.
