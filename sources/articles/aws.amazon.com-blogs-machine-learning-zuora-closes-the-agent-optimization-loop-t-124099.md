---
id: web:aws.amazon.com/blogs/machine-learning/zuora-closes-the-agent-optimization-loop-turning-production-traces-for-agentic-rl-with-amazon-bedrock-agentcore-and-amazon-sagemaker-ai
url: https://aws.amazon.com/blogs/machine-learning/zuora-closes-the-agent-optimization-loop-turning-production-traces-for-agentic-rl-with-amazon-bedrock-agentcore-and-amazon-sagemaker-ai/
published: "2026-12-22"
read: "2026-12-30"
depth: L3
grade: C
topics: [models-for-agents,evaluation]
---
# Zuora closes the agent optimization loop

## What the source says

- An agent that sorts alarms runs on a large model. A copy on an open model with 27 billion parameters got the same alarms, without anyone acting on its answers. It first flagged 45% of the serious cases that the large model found, and 93% after training and a better prompt.
- A better prompt alone brought 60%, and training alone 90%.
- The key step was a copy of the systems built from records of real runs, so that past cases could be played again. It used 3,098 past cases for training.

## What we conclude

- For one repeated job with records of thousands of runs, a small trained model can come close to a large one. Count false alarms too before you switch.

## Limits

- The measure is agreement with the old agent, not the truth. A serious case counts as found even when the small model gave it a lower level.
- No number for false alarms is given. A model that raises more alarms scores better on this measure.
- The text does not say that the small model has replaced the large one.
- AWS sells the service and wrote the text with the customer.
- Corrected on 2026-12-30: this note left out that false alarms are not reported.

## Claim check

- **Measured:** Of the most serious incidents found by the large model, the share that the small one flagged at any level.
- **Compared with:** The large model as the reference, and the small model before training.
- **Size of the effect:** From 45.3 to 93.3% on live alarms, and from 55.6 to 95.7% on 1,000 past ones.
- **Typical or best:** One agent of one company.
- **Sample and chance:** 80 to 100 alarms a day. The number of serious ones is not stated. No test for chance.
- **Costs:** Neither the training cost nor the saving is stated.
- **End result:** No. Whether incidents were handled better was not measured.
- **Holds for:** An agent that only reads and gives one of four answers.
- **Cause or link:** Four settings on the same alarms, so a fair comparison of the settings.
- **Version:** Post of 22 December 2026, read on 30 December 2026.
- **Where:** shares: section "Results"; how it is measured: section "Zuora's CRE agent and the challenge of improving it"; training cases: section "Step 3: Train the model with multi-turn RL in SageMaker AI".
