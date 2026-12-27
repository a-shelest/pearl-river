---
status: Partial
confidence: medium
applies_to: "Agents and assistants built on language models, in primary care, visit preparation and early drug research"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 6
disagreement: "One study by the makers found fewer errors. A later randomised trial of the same tool found no clear benefit for patients"
---
# Health and life sciences

Where agents have a measured result in health and life sciences.

## Short answer

Use agents to prepare work that a clinician or scientist then decides on: taking a history before a visit, warning about possible mistakes, or proposing laboratory experiments. These uses have been measured. Better work quality has been shown several times. Healthier patients have not: the only large randomised trial read here found no clear effect. No source read so far supports an agent that treats patients alone.

## What is known

- **Warning clinicians in Kenya.** In a randomised trial with 9,691 patients, treatment failed for 2.2% with the tool and 2.0% without it. It was safe, and any benefit is probably small. Universities and the clinics ran it. ([trial in Nature Medicine](../../sources/papers/doi.org-10.1038-s41591-026-04503-6-5ae0c4.md))
- **The same tool, measured by its makers.** OpenAI and the clinic group had reported 16% fewer diagnostic errors and 13% fewer treatment errors in 39,849 visits. ([Penda and OpenAI](../../sources/papers/2507.16947.md))
- **Taking a history before a visit.** Google's AMIE talked with 100 patients in Boston. No conversation had to be stopped. The right diagnosis was in its list in 90% of cases, but clinicians made more practical plans. There was no comparison group. ([AMIE](../../sources/papers/2603.08448.md))
- **Preparing for a visit.** In a randomised study of 802 adults by Google, 73.8% felt prepared with a guided agent and 57.0% with a plain chatbot on the same model. ([visit preparation](../../sources/papers/2610.41437.md))
- **Finding new uses for drugs.** Two systems proposed existing drugs that then worked on cells in the laboratory: Robin for an eye disease, and Google's Co-Scientist for a blood cancer. Neither has been tested on patients for this. The makers wrote both papers. ([Robin](../../sources/papers/2505.13400.md), [Co-Scientist](../../sources/papers/2502.18864.md))

## Approaches compared

| Use | Who measured it | Result | How strong |
|---|---|---|---|
| Warnings during a visit | Independent and clinic researchers | No clear effect on patients | Randomised, peer reviewed |
| Warnings during a visit | The makers | 13 to 16% fewer errors | Not randomised by patient |
| History taking before a visit | Google and a hospital | Safe in 100 patients | No comparison group |
| Visit preparation | Google | More people feel prepared | Randomised, but measures feelings |
| New uses for drugs | The makers | Effects in cells | Early laboratory work |

The evidence for each row is under What is known.

## Best choice for each type of job

| Job | Default | Choose something else when |
|---|---|---|
| Clinical work with patients | An agent that prepares or warns, with a clinician who decides | Nothing in the evidence so far supports leaving out the clinician |
| Early drug research | An agent that proposes, and a laboratory that tests every round | No laboratory is available: treat the output as a reading list |

## Practical examples

The studies above are the examples. The Kenyan one also shows that the tool did little until people were trained to use it. ([Penda and OpenAI](../../sources/papers/2507.16947.md))

## Open questions

- Does any agent improve how patients do, and not only the quality of the work?
- How safe are agents that act alone, for example in booking or triage?
- Not covered yet: hospital documentation, medical coding, insurance, and clinical trial operations.

## Where to look next

- [Analysis of 8,532 registered AI trials](https://arxiv.org/abs/2607.22607) shows which AI tools are being tested on patients now. Abstract not read.
- [Audit of model judges in medical agent tests](https://arxiv.org/abs/2612.27710) asks if a model can stand in for an expert. Title read only.
- [HealthBench Professional results for one agent](https://arxiv.org/abs/2612.35713) covers a common test of medical answers. Title read only.

## Sources

- [Generative AI-enabled clinical decision support system in primary care: a pragmatic, cluster-randomized trial](../../sources/papers/doi.org-10.1038-s41591-026-04503-6-5ae0c4.md), grade A
- [AI-based Clinical Decision Support for Primary Care: A Real-World Study](../../sources/papers/2507.16947.md), grade C
- [A prospective clinical feasibility study of a conversational diagnostic AI in an ambulatory primary care clinic](../../sources/papers/2603.08448.md), grade C
- [A prospective randomized study of patient-centered AI for clinical visit preparation](../../sources/papers/2610.41437.md), grade C
- [Robin: A multi-agent system for automating scientific discovery](../../sources/papers/2505.13400.md), grade C
- [Towards an AI co-scientist](../../sources/papers/2502.18864.md), grade C
