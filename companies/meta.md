---
status: Partial
confidence: low
applies_to: "What Meta offers and publishes about agents, at the end of 2026"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 6
disagreement: "None found"
---
# Meta

The company behind the Llama and Muse models. It publishes how it uses agents in its own work.

## Short answer

Read Meta for its engineering reports, and not for a product to build on. Its reports agree on one point: put routing, rules and checks in code, and give each agent only the knowledge it needs. Its strongest models, called Muse Spark, are closed. Since August 2026 a smaller one, Muse Glimmer, is open and can run on your own computer. The figures are Meta's own, except where a trial is named.

## What is known

### Agents at work inside Meta

- A program that only routes work to 14 specialised agents replaced one agent that knew everything and mixed up its rules. Preparing a data column fell from about a day to under an hour. ([Meta's thin orchestrator](../sources/articles/engineering.fb.com-2026-10-19-ml-applications-thin-orchestrator-ai-agent-archite-5a55e9.md))
- In real use about 30% of the runs of a coding agent went wrong. A second program that watches and gives hints lowered tool failures and interventions by about 4% each in a live trial. ([putting agents back on track](../sources/papers/2602.17037.md))
- A small team built an app with agents that test their own work. In eight weeks it could do the main things of an existing product. In Meta's own view the largest gains came from simpler code and better tools, not from prompts. ([Meta builds an app with agents](../sources/articles/engineering.fb.com-2026-10-15-ml-applications-how-meta-built-forum-ai-native-eng-ec94dd.md))
- Expert corrections become changes to knowledge files, which must pass all older cases before a person approves them. ([Meta's second brain](../sources/articles/engineering.fb.com-2026-09-02-ml-applications-organizational-second-brain-ai-lea-39ccb4.md))
- Investigating slow code can take about 30 minutes in place of ten hours, with shared tools and skills written by experts. Meta does not say how often the result is right. ([Meta's efficiency agents](../sources/articles/engineering.fb.com-2026-04-16-developer-tools-capacity-efficiency-at-meta-how-un-44a040.md))
- Agents turn privacy rules into exact ones and search the code for places that break them. This is still an experiment. ([Meta tests privacy rules](../sources/articles/engineering.fb.com-2026-12-14-security-exploring-ai-assisted-privacy-vulnerabili-eee8a1.md))
- A trial with random groups showed that suggested repairs slowed reviewers by 5%, until only authors saw them. ([repairs for review comments at Meta](../sources/papers/2507.13499.md))
- Agents that look for unneeded servers brought about two thirds of one service's savings target in four months. Engineers approve every change. ([Meta's capacity agent](../sources/articles/engineering.fb.com-2026-12-07-ml-applications-from-domain-expertise-to-ai-agents-2a0492.md))
- Agents do over 60% of the work of carrying improvements from one ranking model to others, on top of shared templates that came first. ([Meta spreads improvements](../sources/articles/engineering.fb.com-2026-11-18-ml-applications-ai-agents-to-scale-ml-innovations-28ddfb.md))
- Chosen low-risk changes merge without a person. They spent 35% less time in review and were undone at a third of the usual rate. ([merging without a person](../sources/papers/2605.30208.md))

### Models

- Muse Spark of April 2026 is closed, unlike Llama. Meta said open models would follow. ([Muse Spark is closed](../sources/articles/rits.shanghai.nyu.edu-ai-meta-hasnt-given-up-on-open-source-muse-spark-launches-315661.md))
- In August 2026 Meta released an open model again. Muse Glimmer has 30 billion parameters, the free Apache 2.0 licence, and fits on one graphics card. It uses tools well for its size, but often makes up facts. ([Meta opens a model again](../sources/articles/artificialanalysis.ai-articles-muse-glimmer-a640b2.md))

## Approaches compared

See [several agents or one](../topics/multi-agent-systems/overview.md) for how Meta's design fits with independent tests.

## Best choice for each type of job

No default is named on a company page. See [models for agents](../topics/models-for-agents/overview.md).

## Practical examples

- The five steps of the [privacy search](../sources/articles/engineering.fb.com-2026-12-14-security-exploring-ai-assisted-privacy-vulnerabili-eee8a1.md) come with example prompts that you can adapt.

## Open questions

- Which of its models are still open, and how do they do as agents?
- How often do its agents' changes cause problems later?

## Where to look next

- [Engineering at Meta](https://engineering.fb.com/) has the reports, often several on agents each month.
- [AI at Meta blog](https://ai.meta.com/blog/) announces models and research.
- [Safely unleashing agents at Meta](https://atscaleconference.com/videos/our-journey-to-safely-unleash-agents-at-meta-scale/) is a talk of July 2026 on limits for agents.

## Sources

- [The Thin Orchestrator: How We Made Our AI Agents More Reliable by Giving the Router Less to Do](../sources/articles/engineering.fb.com-2026-10-19-ml-applications-thin-orchestrator-ai-agent-archite-5a55e9.md), grade C
- [Wink: Recovering from Misbehaviors in Coding Agents](../sources/papers/2602.17037.md), grade B
- [How Meta Built Forum With AI-Native Engineering](../sources/articles/engineering.fb.com-2026-10-15-ml-applications-how-meta-built-forum-ai-native-eng-ec94dd.md), grade C
- [An Organizational Second Brain: Building an AI That Learns From Experts](../sources/articles/engineering.fb.com-2026-09-02-ml-applications-organizational-second-brain-ai-lea-39ccb4.md), grade C
- [Capacity Efficiency at Meta: How Unified AI Agents Optimize Performance at Hyperscale](../sources/articles/engineering.fb.com-2026-04-16-developer-tools-capacity-efficiency-at-meta-how-un-44a040.md), grade C
- [Exploring AI-Assisted Privacy Vulnerability Discovery](../sources/articles/engineering.fb.com-2026-12-14-security-exploring-ai-assisted-privacy-vulnerabili-eee8a1.md), grade C
- [Automating Low-Risk Code Review at Meta: RADAR, Risk Calibration, and Review Efficiency](../sources/papers/2605.30208.md), grade C
- [Meta Hasn't Given Up on Open Source: Muse Spark Launches as Open-Weight Plans Continue](../sources/articles/rits.shanghai.nyu.edu-ai-meta-hasnt-given-up-on-open-source-muse-spark-launches-315661.md), grade D
- [From Domain Expertise to AI Agents: Scaling Ads Inference Fleet Optimization at Meta](../sources/articles/engineering.fb.com-2026-12-07-ml-applications-from-domain-expertise-to-ai-agents-2a0492.md), grade C
- [How Meta Uses AI Agents to Scale ML Innovations Across Ads Ranking Models](../sources/articles/engineering.fb.com-2026-11-18-ml-applications-ai-agents-to-scale-ml-innovations-28ddfb.md), grade C
- [AI-Assisted Fixes to Code Review Comments at Scale](../sources/papers/2507.13499.md), grade C
- [Muse Glimmer: Benchmarks and Analysis](../sources/articles/artificialanalysis.ai-articles-muse-glimmer-a640b2.md), grade B
