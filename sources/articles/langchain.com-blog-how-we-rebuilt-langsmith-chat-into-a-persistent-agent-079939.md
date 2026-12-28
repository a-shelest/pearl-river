---
id: web:langchain.com/blog/how-we-rebuilt-langsmith-chat-into-a-persistent-agent
url: https://www.langchain.com/blog/how-we-rebuilt-langsmith-chat-into-a-persistent-agent
published: "2026-12-14"
read: "2026-12-28"
depth: main
grade: C
topics: [evaluation,frameworks-and-platforms,tools-and-protocols]
---
# How we rebuilt LangSmith Chat into a persistent agent

## What the source says

- A team rewrote its agent in another language in under a month. It relied on 61 test tasks taken from real use, each run against a frozen copy of the system.
- Every test had to pass a right answer and fail a plausible wrong one before it was used.
- Loading about 100 tool descriptions would add 20,000 tokens to each call, so the agent searches for the tools that it needs.
- In a shared channel the agent acts with the rights of the person who asks, and never with its own.

## What we conclude

- Test the tests first, with one right and one plausible wrong answer.

## Limits

- The company describes its own product and gives no scores.
