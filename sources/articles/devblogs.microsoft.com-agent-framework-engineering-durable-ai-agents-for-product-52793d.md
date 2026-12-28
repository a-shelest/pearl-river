---
id: web:devblogs.microsoft.com/agent-framework/engineering-durable-ai-agents-for-production-design-decisions-behind-ga
url: https://devblogs.microsoft.com/agent-framework/engineering-durable-ai-agents-for-production-design-decisions-behind-ga/
published: "2026-12-01"
read: "2026-12-28"
depth: main
grade: C
topics: [workflows-and-orchestration,frameworks-and-platforms]
---
# Engineering Durable AI Agents for Production

## What the source says

- The history of a chat does not prove that a step was finished. Microsoft now keeps a small permanent receipt for each request, apart from the history.
- A repeated request with a receipt does not run again, even when the old messages were removed.
- If the failure comes after a tool acted and before the receipt is saved, the tool can still act twice. The tool itself must recognise a repeated request.

## What we conclude

- Give every action that changes something a request number that the receiving system checks.

## Limits

- Microsoft describes its own library for .NET and Python. The first part was read.
