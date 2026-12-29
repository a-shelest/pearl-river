---
status: Partial
confidence: low
applies_to: "Mobile and fixed networks, up to the end of 2026. The results in real use are the companies' own"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 8
disagreement: "None found"
---
# Telecoms

Which operators use agents on a live network, and with what result.

## Short answer

Start with agents that find the cause of a fault and suggest a repair. Large operators already use this and report much shorter times, but nobody independent has checked the numbers, and in public tests agents are weak at finding causes. Ask for the evidence. Let agents act alone only with a short list of known, limited actions that can be undone, and let the network confirm the result.

## What is known

- Deutsche Telekom's agents have prepared its German mobile network for large events since November 2025. They started more than 100 repairs by themselves in the first month. ([Deutsche Telekom's agents](../../sources/articles/telekom.com-en-newsroom-latest-updates-media-information-2026-2-mindr-ai-agents-cbffe8.md))
- NTT DOCOMO has used agents since February 2026 to find faults among alarms from more than a million devices. It reports less than half the time to respond to complex faults. People act on the advice. ([DOCOMO's agents](../../sources/articles/docomo.ne.jp-english-info-media_center-pr-2026-0225_01.html-6ca152.md))
- Nokia's agents for network operators are said to solve faults up to 80% faster, in one line by its supplier. No usual result is given. ([Google's customers in 2026](../../sources/articles/cloud.google.com-blog-products-ai-machine-learning-welcome-to-gemini-at-work-202-f695b4.md))
- On a test network, saving a point to return to and undoing bad changes made unsafe runs fewer. Still, 22 to 29% of the reports of success were wrong. ([undo in mobile networks](../../sources/papers/2612.11301.md))
- In a public test the best agent repaired 95 of 108 broken paths, against 104 by experts, and named 60 of 126 causes, against 102. Agents often gave a right answer without the evidence. More computing did not help. ([fault finding in phone networks](../../sources/papers/2608.12002.md))
- Agents understood network problems and still did not keep the ordered steps of a repair. ([steps in phone network repairs](../../sources/papers/2604.06209.md))
- On logs of 5G networks, a map of terms and a checked plan raised a small open model from 41.3% to 87.7% right answers. The strongest closed model did better without them. ([questions to network logs](../../sources/papers/2612.17584.md))
- In a test for contact centres of phone companies the best model solved 92.6% of requests with one written procedure, and 76.6% with several. Complaints and faults went worst. ([following the procedure on the phone](../../sources/papers/2612.15236.md))

## Approaches compared

| Who acts | Example | What is reported |
|---|---|---|
| The agent advises, engineers act | NTT DOCOMO | More than 50% less time to respond |
| The agent acts within limits | Deutsche Telekom | Preparing for an event in a minute and not in hours |

Both numbers come from the companies and measure different things, so they can't be compared.

## Best choice for each type of job

| Job | Default | Choose something else when |
|---|---|---|
| Finding the cause of faults | Agents with a map of the network that suggest a repair to engineers | The fault has a known procedure: normal automation |
| Questions to large logs | A strong model with SQL, or a small model in your own house with a map of terms and a checked plan | The question is always the same: a fixed report |
| Changing settings | A short list of allowed actions, each with a way back and an independent check | The change is critical: a person approves |

## Practical examples

- Deutsche Telekom uses one agent that finds events, one that judges the effect on the network and one that acts. ([Deutsche Telekom's agents](../../sources/articles/telekom.com-en-newsroom-latest-updates-media-information-2026-2-mindr-ai-agents-cbffe8.md))

## Open questions

- How often do the live systems make a wrong change?
- Has anybody independent measured shorter failures for customers?

## Where to look next

- [Deutsche Telekom's plans in October 2026](https://rcrwireless.com/20261021/carriers/deutsche-telekom-ai-ran) describes the next, wider system and which changes still need a person.
- [First field trial of an agent for optical networks](https://arxiv.org/abs/2409.14605) shows an agent adding connections and handling faults on a real fibre network. Abstract read only.
- [Survey of language models in network operations](https://doi.org/10.1002/nem.70029) maps the uses and the open problems. Abstract read only.

## Sources

- [Deutsche Telekom: MINDR and the RAN Guardian Agent](../../sources/articles/telekom.com-en-newsroom-latest-updates-media-information-2026-2-mindr-ai-agents-cbffe8.md), grade C
- [NTT DOCOMO: agentic AI system for network maintenance](../../sources/articles/docomo.ne.jp-english-info-media_center-pr-2026-0225_01.html-6ca152.md), grade C
- [Checkpoints and Rollbacks: Towards Operational Governance in Agentic AI Networking in 6G](../../sources/papers/2612.11301.md), grade B
- [CTBench: Evaluating Troubleshooting Capabilities of AI Agents in Realistic Telecom Network Operations](../../sources/papers/2608.12002.md), grade B
- [TelcoAgent-Bench: A Multilingual Benchmark for Telecom AI Agents](../../sources/papers/2604.06209.md), grade B
- [LENS: A Log-Evidence-Grounded Neuro-Symbolic Agent for Large-Scale Analytics over 5G Log Traces](../../sources/papers/2612.17584.md), grade B
- [CCVABench: Evaluating Virtual Agents in Telecom Contact Centers under Standard Operating Procedures](../../sources/papers/2612.15236.md), grade B
- [Gemini at Work 2026: Introducing Gemini agent](../../sources/articles/cloud.google.com-blog-products-ai-machine-learning-welcome-to-gemini-at-work-202-f695b4.md), grade C
