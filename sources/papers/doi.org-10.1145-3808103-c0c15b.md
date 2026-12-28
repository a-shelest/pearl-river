---
id: web:doi.org/10.1145/3808103
url: https://doi.org/10.1145/3808103
published: "2026-06-30"
read: "2026-12-29"
depth: main
grade: A
topics: [safety-and-security,tools-and-protocols]
---
# AgentBound: Securing Execution Boundaries of AI Agents

## What the source says

- A layer around MCP servers, like the permissions of a phone, limits what each may reach, without changes to the server. A program wrote the right permissions for 296 popular servers with 80.9% accuracy, and the layer blocked most attacks by several bad servers at hardly any cost in time.

## What we conclude

- Give each server a list of what it may reach. Let a program draft the list and a person check it.

## Limits

By the makers. The 80.9% are lists that needed no change; the rest had to be corrected. The delay was 0.6 ms on average. Only a few bad servers were tried, and attacks that stay inside the allowed reach are not stopped. Published in an ACM journal. The free version on arXiv was read.
