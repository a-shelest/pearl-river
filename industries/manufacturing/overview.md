---
status: Partial
confidence: low
applies_to: "Agents that read monitoring data to support maintenance and quality decisions"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 10
disagreement: "none found"
---
# Manufacturing

Where agents have a measured result in manufacturing.

## Short answer

An agent can answer maintenance questions from an existing monitoring system, if you use a model with a reasoning mode and check how it used its tools. Let ordinary code turn the sensor data into facts first. IBM reports use of such a helper on about 1,500 machines, but no independent result from a running factory was found. A review of 164 studies found only two in a real plant, and neither let an agent act alone.

## What is known

- Models with a reasoning mode answered 99% of the questions about a welding line correctly, and two older ones without it 53%. ([manufacturing decision support](../../sources/papers/2611.41691.md))
- Of 88 systems with agents in industry published until September 2025, 9.1% showed signs of real use. 75% were prototypes or early trials. ([how far agents in industry are](../../sources/papers/2605.02592.md))
- A second review found the same in 164 studies: two took place in a real plant, and only 35% checked whether a result could be carried out. ([164 studies on factories](../../sources/papers/doi.org-10.3390-make8120414-063ec3.md))
- IBM's maintenance helper ran on about 1,500 machines at 14 sites. Turning raw sensor data into facts with ordinary code cut unsupported claims from 21.4 to 0.3%. It only advises. ([IBM's maintenance helper](../../sources/papers/aclanthology.org-2026.acl-industry.50.pdf-0f1db4.md))
- All failures came from how the agent used its tools, such as leaving out some of the data. ([manufacturing decision support](../../sources/papers/2611.41691.md))
- Agents that name the exact machine, sensor and period for each question reached 93.6% right answers on 78 questions of a public test, against 78% for the starting system of the test. One agent with such a map got 91%, and beat teams without it. ([names for machines and times](../../sources/papers/2612.18004.md))
- On 182 made-up faults in chip production, an agent plus a second agent with statistical tests named the right machine in 95.6%, and the same model alone in 94.5%. For the right sensor it was 94.0% against 87.9%. The model alone had no tools, so the gain may come from the statistics and not from the second agent. Added on 2026-12-30: the result of the model alone. ([faults in chip making](../../sources/papers/2612.19555.md))
- In a simulated aerospace plant, exact planning software that acts on facts stated by the agent did better than an agent that only asks it for advice. ([solver in control](../../sources/papers/2612.23805.md))
- At Amazon's warehouses, agents write fixed rules for network changes and people approve them. New rules per week more than tripled. Amazon measured this itself, and did not count how many changes the rules approved wrongly. ([Amazon network rules](../../sources/papers/2612.20439.md))
- Tata Steel says that more than 300 agents went to work in nine months and that complaints are answered in half the time. The seller tells this in one line, and nothing is said about output or faults. ([Google's customers in 2026](../../sources/articles/cloud.google.com-blog-products-ai-machine-learning-welcome-to-gemini-at-work-202-f695b4.md))
- For control programs of machines, a team of agents can write the program, check it against formal rules and repair it. But only half of 16 easy programs passed in a test with models of 2024. ([control programs with proof](../../sources/papers/doi.org-10.1109-tse.2026.3667895-d2c90a.md))

## Approaches compared

Nothing yet.

## Best choice for each type of job

The evidence is too thin to name a default.

## Practical examples

- The Amazon system above is in daily use for its warehouse network. ([Amazon network rules](../../sources/papers/2612.20439.md))

## Open questions

- Which factories use agents, and what changed in output, faults or downtime?
- Can agents write to machine controllers safely?

## Where to look next

- [Robots](../../topics/robots/overview.md) covers agents that move things.
- [Scoping review of 164 studies on agents in manufacturing](https://doi.org/10.3390/make8120414) is the widest map found, from December 2026. Abstract read only.
- [Defending LLM Agents That Write to Industrial Controllers](https://arxiv.org/abs/2612.33286) is about safety. Title read only.

## Sources

- [Orchestration reliability and failure modes of tool-using LLM agents for manufacturing decision support](../../sources/papers/2611.41691.md), grade B
- [Scaling Fleet-Wide Network Configuration Review with a Deployed Multi-Agent LLM Rule-Authoring System](../../sources/papers/2612.20439.md), grade C
- [Ontology-Driven Agents for Industrial Asset Operations](../../sources/papers/2612.18004.md), grade C
- [A Multi-Agent Prover-Verifier Framework for Root Cause Analysis in Semiconductor Manufacturing](../../sources/papers/2612.19555.md), grade B
- [Advise, Execute, Verify: Pairing Industrial Agents with Exact Solvers Under Drift](../../sources/papers/2612.23805.md), grade B
- [Foundation-Model-Based Agents in Industrial Automation: Purposes, Capabilities, and Open Challenges](../../sources/papers/2605.02592.md), grade B
- [Evidence-Driven Reasoning for Industrial Maintenance Using Heterogeneous Data](../../sources/papers/aclanthology.org-2026.acl-industry.50.pdf-0f1db4.md), grade C
- [LLM-Based Agentic AI in Manufacturing: A Scoping Review of Applications, System Designs and Evaluation Practices](../../sources/papers/doi.org-10.3390-make8120414-063ec3.md), grade A
- [Agents4PLC: Automating Closed-Loop PLC Code Generation and Verification in Industrial Control Systems Using LLM-Based Agents](../../sources/papers/doi.org-10.1109-tse.2026.3667895-d2c90a.md), grade A
- [Gemini at Work 2026: Introducing Gemini agent](../../sources/articles/cloud.google.com-blog-products-ai-machine-learning-welcome-to-gemini-at-work-202-f695b4.md), grade C
