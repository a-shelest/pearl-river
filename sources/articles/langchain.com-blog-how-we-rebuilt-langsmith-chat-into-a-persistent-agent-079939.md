---
id: web:langchain.com/blog/how-we-rebuilt-langsmith-chat-into-a-persistent-agent
url: https://www.langchain.com/blog/how-we-rebuilt-langsmith-chat-into-a-persistent-agent
published: "2026-12-14"
read: "2026-12-30"
depth: L3
grade: C
topics: [evaluation,frameworks-and-platforms,tools-and-protocols]
---
# How we rebuilt LangSmith Chat into a persistent agent

## What the source says

- A team rewrote its agent in another language in under a month, by its own account without harm to users. It relied on 61 test tasks, mostly taken from real use, each run against a frozen copy of the system.
- Every check had to pass a right answer and fail a plausible wrong one before it was used. The checks look at the result and at the steps, so describing an action is not enough.
- Loading about 100 tool descriptions would add some 20,000 tokens to each call, so the agent searches for the tools that it needs.
- In a shared channel the agent acts with the rights of the person who asks, and never with its own. Each person has a separate conversation underneath.
- A simple limit, such as "tell me above 10%", becomes a fixed alarm and not a task for the agent.

## What we conclude

- Test the tests first, with one right and one plausible wrong answer.
- Give an agent in a group the rights of the person who asks.

## Limits

- The company describes its own product, sells every part that it recommends, and gives no scores.

## Claim check

- **Measured:** Nothing that others could check. The number of tasks and tokens is stated without a method.
- **Compared with:** The old and the new version ran the same tasks. No result is given.
- **Size of the effect:** Only "nearly three times as many tools" and 24,700 lines of code removed.
- **Typical or best:** One team, one product.
- **Sample and chance:** 61 tasks. The number of runs is not stated.
- **Costs:** Not stated, apart from the tokens for tool descriptions.
- **End result:** "Without negative user impact" is said without a number.
- **Holds for:** A chat agent with about 100 tools and many tests.
- **Cause or link:** Neither is shown.
- **Version:** Blog post of 14 December 2026, read on 30 December 2026.
- **Where:** tests: section "Build evals from real usage, then change with confidence"; tools: section "Give your agent scalable tool access"; rights: section "Act as the person asking"; alarms: section "Turn a question into ongoing work".
