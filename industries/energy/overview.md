---
status: Partial
confidence: low
applies_to: "Power grids and homes, up to the end of 2026. Mostly tests on digital copies"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 10
disagreement: "None found"
---
# Energy

Where agents help to run power systems, and what has been measured.

## Short answer

Let an agent read, check and prepare, and let approved tools and people act. One grid operator uses agents every night to review requests to switch off equipment, according to the supplier. Nearly everything else found so far is a test on a digital copy or in a laboratory. Those tests show clearly that the limits must be in code outside the model.

## What is known

- At the operator of California's grid, agents check more than 500 requests each night in under eight minutes, and operators decide. This is the supplier's claim, without a measure of quality. ([outage review in California](../../sources/articles/oati.com-p-2793-ad08c5.md))
- On a digital copy of the Greek grid, rules outside the model held in all 1,416 runs. Without them the same model carried out all 45 actions that needed approval. With the same rules a normal program solved 77.4% of ordinary tasks and the model 92.5%. In about 3.5% the model read a wrong table, day or hour. ([rules for a control room](../../sources/papers/2609.22476.md))
- In a simulated nuclear plant 24 and 38% of fresh attacks by messages made a team of agents lose a safety function, depending on the model. Of recorded attacks 9 to 12% worked. ([attacks on agents in a control room](../../sources/papers/2606.20408.md))
- A review of 199 works finds that agents can run the usual calculations, and that no complete test in real operation exists. ([review of helpers for power grids](../../sources/papers/doi.org-10.1016-j.nexus.2026.100870-3a96e8.md))
- For liquid cooling an agent did best when it started with little information and got all of it after failing its own check, 71.5 against 65.2% right. Little information alone gave no gain. For power grids everything from the start was best. ([giving agents less to see](../../sources/papers/2608.17433.md))
- Many home agents that follow the same price can create a new peak. Choosing by chance among similar hours lowered the peak by 13 to 31% in a simulation. ([homes that all charge at once](../../sources/papers/2612.37185.md))
- For questions about transformers, planning first raised quality and took longer. MCP added waiting time without better results. ([test for transformer care](../../sources/papers/2612.00963.md))
- Agents planned experiments that people approved, and so corrected a digital copy of a pumped loop. Repairs held only for the conditions that were tested. ([repairing a digital copy](../../sources/papers/2612.11456.md))
- An agent with engineering programs builds grid models from a plain request, with a check of each result. ([grid models from a request](../../sources/papers/2612.09039.md))
- In a laboratory one language model held a tiny generator on target for 54 minutes. ([one model for three machines](../../sources/papers/2611.39146.md))

## Approaches compared

| Who allows an action | Result in the Greek test |
|---|---|
| The model alone | All 45 actions without approval were carried out |
| A layer in code around the model | None were, for about 15 thousandths of a second each time |

Changed on 2026-12-29: a line on wind forecasts by an agent was removed, because its authors withdrew the paper.

## Best choice for each type of job

| Job | Default | Choose something else when |
|---|---|---|
| Support in a control room | An agent that chooses from approved tools, with numbers filled in by code and a person who approves | The check is always the same: a normal program |

This rests on one test and one supplier's report, so confidence is low.

## Practical examples

- California's operator is the only daily use found. ([outage review in California](../../sources/articles/oati.com-p-2793-ad08c5.md))

## Open questions

- Has anybody measured how often an agent in a real control room is wrong?
- What happens when many homes and companies let agents trade energy?

## Where to look next

- [Operating smart grids by customizing large model agents](https://doi.org/10.1038/s44172-026-00709-1) is a review from June 2026 on how to introduce agents step by step. Abstract read only.
- [Grid-Agent](https://arxiv.org/abs/2508.05702) uses several agents to remove faults in a simulated grid. Abstract read only.
- [Review of language models in power systems](https://doi.org/10.35833/mpce.2025.000760) covers uses and limits up to early 2026. Abstract read only.

## Sources

- [OATI and California ISO: from AI pilot to production in the control room](../../sources/articles/oati.com-p-2793-ad08c5.md), grade C
- [A Governance-Aware Large Language Model Orchestrated Agentic Digital Twin for Transmission System Operator Control Room Decision Support](../../sources/papers/2609.22476.md), grade B
- [Guardrails against herding and oscillation of large language model home energy agents in IoT demand response](../../sources/papers/2612.37185.md), grade B
- [SmartGridBench: MCP-Based Industrial Agent Benchmarking for Smart Grid Transformer Operations](../../sources/papers/2612.00963.md), grade B
- [Trustworthy large language models (LLMs) for power-system operations: From Grid Copilots to verifiable decision support](../../sources/papers/doi.org-10.1016-j.nexus.2026.100870-3a96e8.md), grade A
- [Task-Aware Harness Provisioning for LLM Agents in Mission-Critical Infrastructure Operations](../../sources/papers/2608.17433.md), grade B
- [Valid only where tested: language-model agents revising a pumped-loop digital twin for energy systems](../../sources/papers/2612.11456.md), grade B
- [A Training-Free LLM-based Agentic System for Natural-Language-Guided Customized Power Grid Model Generation](../../sources/papers/2612.09039.md), grade B
- [A multi-domain physical AI agent for operating energy systems](../../sources/papers/2611.39146.md), grade B
- [NRT-Bench: Benchmarking Multi-Turn Red-Teaming of LLM Operator Agents in Safety-Critical Control Rooms](../../sources/papers/2606.20408.md), grade B
