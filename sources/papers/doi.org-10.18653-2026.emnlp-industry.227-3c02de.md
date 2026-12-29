---
id: web:doi.org/10.18653/2026.emnlp-industry.227
url: https://doi.org/10.18653/2026.emnlp-industry.227
published: "2026-01-01"
read: "2026-12-30"
depth: L3
grade: A
topics: [industry-finance,industry-customer-service,tools-and-protocols]
---
# Deploying LLM Agents for Auditable Complaint Investigation in Banking

## What the source says

- One agent with 16 tools that only read gathers the facts for a complaint at a large British bank. It writes a summary with a source for every event, and a person checks it.
- In 187 cases experts rated the agent's summary as better in 25%, equal in 66% and worse in about 10%, for being true to the facts. Three other qualities came out much the same.
- Over 1,234 cases in use the agent needed 23 seconds in the middle case, and people about 30 minutes for the same step.
- Each day results are measured against fixed limits, with checks by people from time to time. The bank measures how much people still change.

## What we conclude

- A model for other offices: one agent, read-only tools with strict forms, a source for each fact, and a person who signs.

## Limits

- The bank reports on its own system. The 23 seconds are those of the agent, without the check by a person, so the time really saved is not known.
- The experts worked at the bank, and one expert rated each case. The text does not say in the parts read whether they knew which summary came from the agent.
- It did worse on complaints that were badly described or needed many systems. The data are not public. Peer reviewed.

## Claim check

- **Measured:** rating by experts in four qualities, and time.
- **Compared with:** the summary that a person had written earlier for the same complaint.
- **Size of the effect:** 24.6% better, 65.8% equal.
- **Typical or best:** the middle time. The slowest 5% took over 95 seconds.
- **Sample and chance:** 187 cases drawn by chance, 18 experts, ranges given. Between 18 and 31% were better.
- **Costs:** not found in the parts read.
- **End result:** a summary that a person then uses. The outcome for customers is not in the parts read.
- **Holds for:** one bank, with GPT-4.1.
- **Cause or link:** a paired comparison.
- **Version:** EMNLP 2026, industry track.
- **Where:** ratings: section 5.1 and its table. Time: section after 5.3, Figure 3. Tools: section 4.1. Limits: section 7.
