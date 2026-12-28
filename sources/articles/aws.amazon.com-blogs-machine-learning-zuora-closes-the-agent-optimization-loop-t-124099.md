---
id: web:aws.amazon.com/blogs/machine-learning/zuora-closes-the-agent-optimization-loop-turning-production-traces-for-agentic-rl-with-amazon-bedrock-agentcore-and-amazon-sagemaker-ai
url: https://aws.amazon.com/blogs/machine-learning/zuora-closes-the-agent-optimization-loop-turning-production-traces-for-agentic-rl-with-amazon-bedrock-agentcore-and-amazon-sagemaker-ai/
published: "2026-12-28"
read: "2026-12-28"
depth: main
grade: C
topics: [models-for-agents,evaluation]
---
# Zuora closes the agent optimization loop

## What the source says

- An agent that sorts alarms moved from a large model to an open one with 27 billion parameters. It first found 45% of the serious cases that the large model found, and 93% after training.
- A better prompt alone brought 60%, and training alone 90%.
- The key step was a copy of the systems built from records of real runs, so that past cases could be played again.

## What we conclude

- For one repeated job with records of thousands of runs, a small trained model can come close to a large one.

## Limits

- The measure is agreement with the old agent, not the truth. AWS sells the service and wrote the text with the customer. The publication day was not found, so the date is the day of reading.
