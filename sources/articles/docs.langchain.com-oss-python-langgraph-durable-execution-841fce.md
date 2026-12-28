---
id: web:docs.langchain.com/oss/python/langgraph/durable-execution
url: https://docs.langchain.com/oss/python/langgraph/durable-execution
published: "unknown"
read: "2026-12-28"
depth: main
grade: C
topics: [frameworks-and-platforms, memory]
---
# LangGraph: Persistence

## What the source says

LangGraph saves the state of a conversation after steps, and long-term facts in a separate store. The simple store in memory loses everything at a restart. The one for PostgreSQL lasts, and its records grow without limit unless you delete old ones.

## What we conclude

In real use take the PostgreSQL store from the first day, and plan to delete old states.

## Limits

The maker's own guide. Most of the page was read.
