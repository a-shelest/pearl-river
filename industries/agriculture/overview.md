---
status: Partial
confidence: low
applies_to: "Advice for farmers, forecasts and farm data, up to the end of 2026"
disagreement: "Harvest rises in one survey, but not the overall productivity"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 8
---
# Agriculture

Where agents help farmers, and what has been measured.

## Short answer

A service that answers farmers by voice in their own language, from checked texts, is the best supported use. Farmers like it. Whether they earn more is not proven yet: one survey finds larger harvests but no higher productivity, and a trial in 600 villages ends in 2027. For watering or fertiliser, let a crop simulator check what the agent proposes.

## What is known

### Advice to farmers

- Among 977 households in China only about 42 used AI. They ran larger farms and harvested about 8 to 15% more from each field, but were not more productive for all their work and money. The number of users was added on 2026-12-30, and it makes this weak evidence. ([peanut farmers in China](../../sources/papers/doi.org-10.21203-rs.3.rs-10522514-v1-26600f.md))
- Five services in Kenya and India were liked by over 800 farmers, more than other digital services there, as their builders report. Half of those who did not follow the advice lacked money or supplies. A third found the answers not easy to understand. Speech, small languages and correct texts were the hard parts. ([five advice services for farmers](../../sources/papers/2601.11537.md))
- A prototype for Bangladesh answers by voice in Bengali with a small open model. Experts rated 72.7% of its answers as high quality, on a very small set of questions written by its makers. The shares fit 8 of 11 questions, by our own calculation. It was not measured with farmers. Corrected on 2026-12-30: the line read as if farmers had called it. ([farm advice by telephone](../../sources/papers/2510.18355.md))
- An assistant for cotton farmers joins guides with soil sensors and the weather forecast to advise on watering. Its makers give no result with farmers in their summary. ([CottonBot](../../sources/papers/doi.org-10.1016-j.atech.2025.101640-757a18.md))
- A trial that divides 600 villages in Kenya by chance runs until March 2027. ([trial in 600 villages](../../sources/articles/socialscienceregistry.org-trials-17035-6483ef.md))

### Decisions in the field

- Agents that set limits, with a search in a crop simulator that decides, beat the usual regional advice for maize over 11 years of weather data. No field was planted. ([crop advice checked by simulation](../../sources/papers/2610.31003.md))
- An agent that corrected normal forecasts lowered the average error by 20% for one strawberry farm, with a small open model. ([correcting harvest forecasts](../../sources/papers/2605.12375.md))

### Data

- Agents collected farm facts for 784 districts of India, and fixed checks decided what to keep. Only 2.6% of facts carried a date. ([farm facts with a source](../../sources/papers/2612.03395.md))

## Approaches compared

| Design | Good at | Weak at |
|---|---|---|
| Search in checked texts, answer by voice | Reaching many farmers cheaply | This season's weather, unless data is added |
| Agent with a crop simulator | Advice for one field and this season | Needs soil data, and is not tested on real fields |
| Agent that corrects a forecast | Farms with only simple records | Shown on two data sets |

## Best choice for each type of job

This default is also in [best-fit.md](../../best-fit.md).

| Job | Default | Choose something else when |
|---|---|---|
| Advice for many farmers | Search in checked local texts, answers by voice or chat, and a person to call | The advice is about amounts, such as fertiliser or poison: use fixed tables or a simulator, not the model's memory |

Confidence is low, because the strongest trial has no results yet.

## Practical examples

- Farmer.Chat by Digital Green is used in several countries. Its registered trial is the one to follow. ([trial in 600 villages](../../sources/articles/socialscienceregistry.org-trials-17035-6483ef.md))

## Open questions

- Does advice by AI raise farm income? Results are due in 2027.
- How often does a service give advice that does harm?
- Do agents that act by themselves, for example on watering, work on real fields?

## Where to look next

- [AgriGym](https://arxiv.org/abs/2611.36217) tests whether an agent asks for missing facts before it gives advice on sick plants. Abstract read only.
- [AgriWorld](https://arxiv.org/abs/2602.15325) lets agents calculate with maps, weather and growth models. Abstract read only.
- [Multi-modal models in agriculture](https://doi.org/10.1109/tase.2025.3612154) is a peer reviewed overview. Title and abstract read only.

## Sources

- [Generative AI and Agricultural Productivity: Evidence from Peanut Farmers in China](../../sources/papers/doi.org-10.21203-rs.3.rs-10522514-v1-26600f.md), grade B
- [Building AI-based advisory services for smallholder farmers: Technical learnings from the AIEP Initiative](../../sources/papers/2601.11537.md), grade C
- [KrishokBondhu: A Retrieval-Augmented Voice-Based Agricultural Advisory Call Center for Bengali Farmers](../../sources/papers/2510.18355.md), grade B
- [Improving smallholder agriculture with generative AI: The impact of Farmer.Chat in Kenya](../../sources/articles/socialscienceregistry.org-trials-17035-6483ef.md), grade C
- [Agri-SCHOLAR: Simulation-Grounded In-Season Rolling Advisories for Agricultural Crops Using LLM-Bounded Optimization](../../sources/papers/2610.31003.md), grade B
- [Agent-Based Post-Hoc Correction of Agricultural Yield Forecasts](../../sources/papers/2605.12375.md), grade B
- [Navigate, Don't Generate: Making AI Mediated Access to Public Agricultural Data Citizen-Auditable](../../sources/papers/2612.03395.md), grade B
- [CottonBot: An AI-driven cotton farming assistant and irrigation advisor using LLM-RAG and agentic AI tools](../../sources/papers/doi.org-10.1016-j.atech.2025.101640-757a18.md), grade A
