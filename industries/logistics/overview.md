---
status: Partial
confidence: medium
applies_to: "Freight, parcels, stock and supply chains, up to the end of 2026. Many studies are simulations"
disagreement: "None found on order sizes. The value of a language model during disruptions is unclear"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 10
---
# Logistics and supply chains

Where agents help to move and store goods, and what has been measured.

## Short answer

Use agents for the messages and papers between companies: orders, appointments, addresses, invoices and customs codes. That is where daily use pays. Leave the size of orders and the plan to a formula or a solver. In every simulation found, models that chose order sizes did worse than simple rules.

## What is known

### Papers and messages

- A model that repairs wrong addresses put right over 40% of them in daily use, about 754 a day in one Chinese province. In a test on stored data wrong delivery stations fell from 10 to 5.7% of addresses, and 99.9% of the right ones were left alone. ([repairing addresses](../../sources/papers/doi.org-10.1145-3690624.3709425-ed20a3.md))
- The freight company C.H. Robinson has hundreds of agents for prices, orders and appointments. Its own analysis links them to 7% better pickups on time. ([agents at C.H. Robinson](../../sources/articles/chrobinson.com-en-us-about-us-newsroom-news-2026-lean-ai-growing-shipper-impact-80a5ba.md))
- An agent that keeps lessons from earlier tries read transport numbers from invoices 30.3% better than a single model. ([invoices at a logistics company](../../sources/papers/2412.15274.md))
- Exact customs codes with ten digits stay hard even for strong models: the best got 41% right. Unsure cases should go to a person. ([customs codes](../../sources/papers/2606.16987.md))

### Orders and stock

- Agents that ran one company each made swings in demand larger, by 7 to 25 times at the shop and more further up. A textbook rule did it too, but less than most, and simply ordering what was sold hardly did it at all. The chain as a whole scored better with simple rules in 5 of 6 cases. These were three small models in a game. ([four agents and a fire](../../sources/papers/2611.23613.md))
- After a storm warning, agents ordered up to about four times as many extra units as needed, and costs rose, beyond chance for two of four models. The simple rule gained from the same warning. ([storm warnings and ordering agents](../../sources/papers/2611.39259.md))

### Disruptions and plans

- Agents for a buyer, a supplier and a carrier cost more than fixed rules in 192 simulated disruptions. Tools for calculating and limits in code helped, but did not find the cheapest answer reliably. ([recovering from a disruption](../../sources/papers/2612.30988.md))
- In a simulated port a language model understood messages better than an ordinary trained model, but deliveries did not improve. ([agents in a simulated port](../../sources/papers/doi.org-10.1016-j.array.2026.101213-cafa67.md))
- The best general model repaired 42.2% of broken planning calculations. Small models trained with a solver as judge reached 81.7%. ([repairing planning models](../../sources/papers/2602.19439.md))

### Bargaining

- Models agreed in 98.9% of 9,840 negotiations, but talked too long. Cheap models signed contracts at a loss in 19.2% of cases. ([models that bargain](../../sources/papers/2608.07538.md))

## Approaches compared

| Part of the work | Agent | Formula or solver |
|---|---|---|
| Reading messy messages and papers | Better, with a check | Fails when the form changes |
| Order size and safety stock | Too much and too uneven | Better in both simulations |
| Repair of a plan without a solution | Proposes a change | Has to confirm that the plan works and makes sense |
| Contract with a supplier | Can talk and agree | Has to check the profit before anyone signs |

## Best choice for each type of job

These defaults are also in [best-fit.md](../../best-fit.md).

| Job | Default | Choose something else when |
|---|---|---|
| Orders, appointments, addresses, invoices | One small agent for each step, with a check in code and a list of unsure cases for people | The other company offers a program interface: connect directly |
| Order size and stock | A formula or solver decides. The agent explains and brings news, within a fixed limit | Never let the model decide alone |

Confidence is medium. The first rests on two companies' daily use, and the second on two simulations.

## Practical examples

- C.H. Robinson says that a price takes 32 seconds and an order 90 seconds. ([agents at C.H. Robinson](../../sources/articles/chrobinson.com-en-us-about-us-newsroom-news-2026-lean-ai-growing-shipper-impact-80a5ba.md))
- For a factory's own planning, see [manufacturing](../manufacturing/overview.md).

## Open questions

- Has an outside party measured what agents save in a freight company?
- Do newer and stronger models still order too much?
- Who is responsible when two companies' agents agree on something wrong?

## Where to look next

- [Agentic LLMs in the supply chain](https://doi.org/10.1080/00207543.2025.2604311) describes how agents of several firms can reach agreement on stock. Peer reviewed. Abstract read only.
- [LLM-ODDR](https://doi.org/10.1109/tits.2026.3692449) is about sending taxis to orders in Manhattan, on recorded data. Abstract read only.
- [Validating agents that play people in logistics research](https://arxiv.org/abs/2508.20234) finds that some models give human answers for other reasons than people. Abstract read only.

## Sources

- [AddrLLM: Address Rewriting via Large Language Model on Nationwide Logistics Data](../../sources/papers/doi.org-10.1145-3690624.3709425-ed20a3.md), grade A
- [In-house tech expands at C.H. Robinson, with growing system of AI agents and growing shipper impact](../../sources/articles/chrobinson.com-en-us-about-us-newsroom-news-2026-lean-ai-growing-shipper-impact-80a5ba.md), grade C
- [Memory-Augmented Agent Training for Business Document Understanding](../../sources/papers/2412.15274.md), grade B
- [Consensus-based Agentic Large Language Model Framework for Harmonized Tariff Schedule Code Classification](../../sources/papers/2606.16987.md), grade B
- [MANGO Arena: Same Seeds, Different Chains Evaluating LLM Agents in a Disrupted Supply Chain](../../sources/papers/2611.23613.md), grade B
- [How LLM Ordering Agents Respond to Imperfect Typhoon Warnings in a Multi-Echelon Supply Chain](../../sources/papers/2611.39259.md), grade B
- [LLM-based Multi-Agent Coordination for Supply Chain Disruption Recovery under Partial Information](../../sources/papers/2612.30988.md), grade B
- [Thinking in transit: integrating LLMs and multi-agent systems for agile port-centred container logistics](../../sources/papers/doi.org-10.1016-j.array.2026.101213-cafa67.md), grade A
- [OptiRepair: Closed-Loop Diagnosis and Repair of Supply Chain Optimization Models with LLM Agents](../../sources/papers/2602.19439.md), grade B
- [When LLM Agents Negotiate: Private Information and Dynamic Bargaining in Supply Chains](../../sources/papers/2608.07538.md), grade B
