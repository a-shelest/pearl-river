---
status: Partial
confidence: medium
applies_to: "Agents that stand in for people in surveys, experiments and tests of products, up to the end of 2026"
disagreement: "Averages and directions of effects are often predicted well, and single people badly. Studies differ in which of the two they measure"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 13
---
# Simulating people

When agents can stand in for people, for example in a survey, an experiment or a test of a website.

## Short answer

Use simulated people to prepare: to find unclear questions, to choose which version to test first, and to try out software before real users see it. Do not use them in place of people when you need to know how many will do something, what one person will do, or what a small group thinks.

Averages often look right. That proves little, because the simulated people are too alike, too typical and too positive.

## What is known

### What works

- In 70 American experiments a model predicted which effect would be larger about as well as many human forecasters. This also held for studies it could not know. It always guessed the effects as too large. ([predicting experiments with simulated people](../../sources/papers/doi.org-10.1038-s41586-026-10742-x-15302a.md))
- Agents built from two-hour interviews answered 69.4% of later questions like the person, and agents built from earlier survey answers 69.3%. With only age, sex and similar facts it was 60.4%. People repeat their own answers in 79.5%. A simple statistical model trained on other people's answers reached 72.6%. ([two hours of interview for each person](../../sources/papers/2411.10109.md))
- 25 agents with a diary behaved believably in a small town. Believable is not the same as right. ([agents in a small town](../../sources/papers/2304.03442.md))
- Researchers liked simulated visitors of a website for improving the plan of a test. ([simulated visitors of a website](../../sources/papers/2504.09407.md))

### What does not work

- Digital twins with over 500 known answers for each person went only weakly together with new answers, 0.20 on average over 19 studies. With only age, sex and the like it was 0.15. ([digital twins in 19 studies](../../sources/papers/2509.19088.md))
- Simulated Europeans followed the average of their group and not the person. They had about half as much variety as real people, and asking again did not add much. ([the average in place of the person](../../sources/papers/2611.27449.md))
- For farmers a simple random draw from known shares looked more real than any model. ([the average farmer](../../sources/papers/2609.15038.md))
- In two trials on vaccination models were up to 75 points wrong about what people did. After training on a first sample the shares were right, but the effects were no better than a guess without a model. An ordinary formula with four answers did as well. ([simulated people in two vaccination trials](../../sources/papers/2611.38608.md))
- Simulated people liked nearly all art and music. ([the taste of simulated people](../../sources/papers/2606.30085.md))
- The result depends on the set-up. Sensible choices moved the match with people from 0.23 to 0.84. ([settings that change the answer](../../sources/papers/2509.13397.md))
- A copy that matches the averages can still be wrong about single answers and decisions. ([a privacy study repeated with agents](../../sources/papers/2612.06451.md))
- A review of 182 studies finds only modest gains from clever prompts. ([182 studies of simulated people](../../sources/papers/doi.org-10.21203-rs.3.rs-9057643-v1-5f4612.md))

### A risk for real surveys

- An agent passed 99.8% of the checks that keep robots out of online surveys. One survey cost it about 5 cents. So answers bought online may not come from people. ([robots that answer surveys](../../sources/papers/doi.org-10.1073-pnas.2518075122-933b6d.md))

## Approaches compared

| Approach | Strong | Weak |
|---|---|---|
| Age, sex and place in the prompt | Cheap | Stereotypes, and too little variety |
| Long interviews or earlier answers of real people | Best match with the person | Dear, private data, and still weak for actions |
| A model trained on a first sample of your own study | Right shares | Did not predict effects in the two trials read here |
| A simple statistic of known data | Cheap and honest | Says nothing about new questions |

## Best choice for each type of job

**Choosing what to test with people.** Default: let simulated people rank the versions, drop the clearly weak ones, and test the rest with real people. Medium confidence, mainly from one large study in Nature.

| If this matters most | Change the default like this |
|---|---|
| How many will buy, vote or take part | Real people only |
| A small or rarely heard group | Real people only. The model knows them least |
| Testing software for faults before release | Simulated users are fine, since a fault is a fault. See [customer service](../../industries/customer-service/overview.md) for simulated customers |
| Training staff in difficult talks | Simulated people are useful, and somebody should check that they are not too kind |

## Practical examples

- [Simulated customers at a bank](../../industries/finance/overview.md) gave marks that moved together with those of real customers.

## Open questions

- Do simulated people help with products and prices, where companies already sell them?
- How well does this work outside the USA and Europe?

## Where to look next

- [The user who is not there](../../sources/papers/2611.30674.md) reviews simulated users in tests of websites.

## Sources

- [Large language models can predict the results of social science experiments](../../sources/papers/doi.org-10.1038-s41586-026-10742-x-15302a.md), grade A
- [AI Simulations Grounded in Rich Self-Reports Increase Accuracy and Reduce Distortion](../../sources/papers/2411.10109.md), grade B
- [Generative Agents: Interactive Simulacra of Human Behavior](../../sources/papers/2304.03442.md), grade B
- [UXAgent: A System for Simulating Usability Testing of Web Design with LLM Agents](../../sources/papers/2504.09407.md), grade B
- [Digital Twins as Funhouse Mirrors: Five Key Distortions](../../sources/papers/2509.19088.md), grade B
- [Answering the persona, not the person: Over-determination in the construction of synthetic respondents](../../sources/papers/2611.27449.md), grade B
- [The average-farmer illusion in language-model simulations of agricultural decisions](../../sources/papers/2609.15038.md), grade B
- [Synthetic Participants for Real Interventions: The Limits of Augmenting Behavioral RCTs with Fine-Tuned LLMs](../../sources/papers/2611.38608.md), grade B
- [Tastes without distinction: silicon samples and the synthetic construction of tastes](../../sources/papers/2606.30085.md), grade B
- [The threat of analytic flexibility in using large language models to simulate human data](../../sources/papers/2509.13397.md), grade A
- [Understanding the Divergence Between Human and Synthetic Participants in Privacy Research](../../sources/papers/2612.06451.md), grade B
- [Synthetic Participants Generated by Large Language Models: A Systematic Literature Review](../../sources/papers/doi.org-10.21203-rs.3.rs-9057643-v1-5f4612.md), grade B
- [The potential existential threat of large language models to online survey research](../../sources/papers/doi.org-10.1073-pnas.2518075122-933b6d.md), grade A
