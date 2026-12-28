---
id: web:anthropic.com/engineering/claude-code-auto-mode
url: https://www.anthropic.com/engineering/claude-code-auto-mode
published: "2026-03-25"
read: "2026-12-28"
depth: main
grade: C
topics: [human-oversight,safety-and-security]
---
# How we built Claude Code auto mode

## What the source says

- Users approved 93% of the requests that Claude Code showed them, and paid less attention over time.
- In auto mode a model decides instead. One check looks at what the agent reads, another at what it does.
- On real traffic it wrongly stopped few harmless actions. On 52 real cases in which the agent went too far, it caught about 83%.

## What we conclude

A useful middle way, with a known hole: about one in six overreaching actions passes. Keep it inside an isolated space.

## Limits

The maker tests its own product, and 52 cases are few. We read parts of the article.
