---
id: web:developers.googleblog.com/evaluating-sandbox-agents-with-harbor-on-gemini-platform
url: https://developers.googleblog.com/evaluating-sandbox-agents-with-harbor-on-gemini-platform/
published: "2026-12-16"
read: "2026-12-28"
depth: main
grade: C
topics: [evaluation]
---
# Evaluating sandbox agents with Harbor on Gemini platform

## What the source says

- When an agent changes files or data, neither its answer nor the record of its steps proves that the result is right. A script must check the end state, and a judge can grade the way there.
- Harbor is an open format for such tests: a folder with the task, the starting environment and the check. Google now runs it as a service in public preview.

## What we conclude

- Keep agent tests in an open format, so that you can change supplier.

## Limits

- Google describes its own service. The first part was read.
