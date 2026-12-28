---
id: web:doi.org/10.1609/aaaiss.v7i1.36899
url: https://doi.org/10.1609/aaaiss.v7i1.36899
published: "2025-11-23"
read: "2026-12-29"
depth: main
grade: B
topics: [safety-and-security]
---
# EchoLeak: The First Real-World Zero-Click Prompt Injection Exploit in a Production LLM System

## What the source says

- Researchers showed in 2025 that one e-mail could make Microsoft 365 Copilot send out company data, without any click by the user. It passed a filter for planted instructions, a filter for links and a rule about addresses.
- Microsoft closed the hole before it became public, and said that there was no sign of real attacks.

Corrected on 2026-12-29: an earlier version read as if data had been stolen.

## What we conclude

- Several filters in a row can all be passed. Keep outside mail and inside data apart.

## Limits

A study of one case, which has the public number CVE-2025-32711. The authors used public reports and did not repeat the attack. Read through the authors' copy on [arXiv](https://arxiv.org/abs/2509.10540). Published by AAAI.
