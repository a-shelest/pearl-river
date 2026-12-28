---
id: github:mame/ai-coding-lang-bench
url: https://github.com/mame/ai-coding-lang-bench
published: "unknown"
read: "2026-12-28"
depth: summary
grade: B
topics: [languages,agentic-software-development]
---
# Which Programming Language Is Best for AI Coding Agents?

## What the source says

- Claude Code with Opus 4.6 wrote a small copy of Git, 20 times in each of 15 set-ups. Average cost: Ruby 0.36 dollars, Python 0.38, JavaScript 0.39, Go 0.50, Java 0.50, Rust 0.54, TypeScript 0.62, C 0.74.
- Only 3 of 600 runs failed: two in Rust and one in Haskell.
- Checking types raised the time: Python with a strict type checker took 1.6 to 1.7 times as long as plain Python.

## What we conclude

- For a small new program the languages without fixed types were cheapest, and nearly every language worked. The differences are cents, so they matter only when you repeat the work very often.

## Limits

- One small program without libraries, one agent and one model. The author helps to develop Ruby and warns the reader about that. The passed tests do not show hidden type mistakes. Data and code are public. The project page was read.
