---
status: Answered
confidence: medium
applies_to: "Agents that propose experiments, run laboratory instruments or analyse data"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 35
disagreement: "The makers of the AI Scientist and outside testers judged its papers very differently"
---
# Scientific research

Where agents have a measured result in scientific research.

## Short answer

Let the agent propose and let something outside it decide: an experiment, a proof checker or a second data set. Agents have found useful ideas in biology, solved hard contest problems in mathematics and run real instruments. They do not add controls by themselves, some call old ideas new, and leading models of 2025 struggled with basic laboratory tasks. Do not trust a finished paper by an agent until someone has repeated it.

Confidence is medium for this way of working, which peer-reviewed studies support from both sides. It is low for how much time agents save.

## What is known

- Teams of agents proposed existing drugs for new diseases, and laboratory tests on cells confirmed some. For Co-Scientist, four of eight single drugs that specialists picked from its lists slowed blood cancer cells, but only one of the three new ideas. No drugs chosen without it were tested beside them. ([Robin](../../sources/papers/2505.13400.md), [Co-Scientist](../../sources/papers/2502.18864.md))
- A team of agents led by a person designed 92 small antibodies against new variants of the coronavirus, and two bound better in the laboratory. ([the Virtual Lab](../../sources/papers/doi.org-10.1038-s41586-025-09442-9-e0eefd.md)) Another agent planned gene edits in human cells that worked. ([CRISPR-GPT](../../sources/papers/doi.org-10.1038-s41551-025-01463-z-f49002.md))
- Running a microscope, leading models of 2025 struggled with basic tasks. Good answers about materials did not mean good laboratory work. ([agents on a microscope](../../sources/papers/doi.org-10.1038-s41467-025-64105-7-16e5b2.md))
- A team of agents ran a commercial hardness tester through its normal software. Fixed rules decided whether to go on, and the model never overruled them in 113 decisions. ([nanoindentation](../../sources/papers/2612.11787.md))
- An agent that learned from a million simulated samples measured 118 real thin layers as well as experts, in half the time. ([measuring thin layers](../../sources/papers/2612.40791.md))
- An agent that joins tools from 25 fields of biology worked on genes, drugs and rare diseases without special training. ([Biomni](../../sources/papers/doi.org-10.1126-science.adz4351-756517.md))
- An early chemistry agent with 18 tools carried out real syntheses. A general model as judge could not tell right from wrong answers, and experts could. ([ChemCrow](../../sources/papers/2304.05376.md))
- A model that proposes programs, with an exact checker, found new results for open problems in mathematics. ([FunSearch](../../sources/papers/doi.org-10.1038-s41586-023-06924-6-876400.md))
- Over 100 researchers judged ideas by a model more novel than those of experts, and about as practicable. That difference could be chance, and so could the one in the mark over all. The model judged ideas badly. ([research ideas by models and people](../../sources/papers/2409.04109.md))
- Feedback by a person at each stage raised reports by agents from 3.8 to 4.4 of 10. Accepted papers get about 5.9. ([Agent Laboratory](../../sources/papers/2501.04227.md))
- Coding agents could repeat most results of studies in social science from their data and code. Claude Code repeated 78% of the papers completely, and Codex 36%. The wording of the request could push them towards a wanted result. ([repeating studies in social science](../../sources/papers/2606.11447.md))
- Experts had agents write a complete chemistry program in a few months. It ran faster than other open programs in the authors' own tests. When the agents first worked alone, the code was bloated and wrong. ([chemistry program by agents](../../sources/papers/2612.15591.md))
- On a shared research computer agents asked the scheduler 18 times as often as people and searched the storage 41 times as often. ([load from agents](../../sources/papers/2612.22614.md))
- In physics and mathematics a design that asks more models only when the first ones disagree matched the best single model for 33 to 61% of the cost. ([teams in physics](../../sources/papers/2612.38051.md))
- An early system wrote whole papers for under 15 dollars each. At first only its makers' own program judged them. In a later version one paper passed the first review of a workshop that accepts 70% of papers. ([the AI Scientist](../../sources/papers/2408.06292.md))
- The second version sent three papers to a workshop, and one got marks above the average limit. ([AI Scientist, second version](../../sources/papers/2504.08066.md))
- A coding agent by Google worked on 67 open problems in mathematics. It mostly found the best known answer, and a better one for several. Advice from an expert in the prompt helped a lot. ([AlphaEvolve on 67 problems](../../sources/papers/doi.org-10.1073-pnas.2536158123-ef748a.md))
- The same kind of agent found better ways to plan work in Google's data centres and proven new algorithms. It needs a program that scores each try. ([AlphaEvolve](../../sources/papers/2506.13131.md))
- A paper can be turned into tools that an agent calls. In case studies such tools repeated the results of three papers. On questions about one paper they gave 99 to 100% right answers, against 79 to 83% with only the paper's code. ([papers that answer questions](../../sources/papers/doi.org-10.1038-s41586-026-11044-y-34106d.md))
- An outside test of that system found that 5 of 12 experiments failed, that known ideas were called new, and that 4 of the 7 finished papers had wrong or invented numbers. A paper cost 6 to 15 dollars and 3.5 hours of a person's time. ([outside test of the AI Scientist](../../sources/papers/doi.org-10.1145-3769733.3769747-9e2f50.md))
- Agents that must reach a known finding by their own experiments stayed under 50 of 100 points. They did well where the steps were given, and badly where they had to design a fair comparison. ([finding known results again](../../sources/papers/2602.02905.md)) The best agent could add an experiment to a published study in about 33% of cases. ([extending published research](../../sources/papers/doi.org-10.18653-v1-2026.acl-long.745-7d3152.md))
- Typical failures: drifting from the plan, forgetting, choosing weak experiments, and calling a failure a success. ([four tries at automatic research](../../sources/papers/2601.03315.md))
- At the end of 2026 agents could repeat published AI experiments properly in 23.9% of 423 runs. The best pair of model and agent program reached 53.2%, and the same model in another program 10.6%. ([agents that repeat AI research](../../sources/papers/2612.03381.md))
- Of 24 systems that do research by themselves, none showed an outside check of its results. ([checking AI scientists](../../sources/papers/2608.05179.md))
- On real data four coding agents did the analysis well but mostly left out controls and tests of robustness. ([agents that look for findings](../../sources/papers/2609.05079.md))
- In mathematics a plain agent with a proof checker solved all 12 problems of a hard contest for 1.28 dollars each with the best model. A model of a year before solved none for 5 dollars, and the answers may have been in the training data. ([proofs with a plain agent](../../sources/papers/2610.17331.md))
- In chemistry a plain agent on a strong model beat one special program by 16 to 29 points at a quarter of the cost, when both planned how to make new molecules. A second special program was level with it on the strongest model. ([simple agent plans chemistry](../../sources/papers/2612.38860.md))
- Saved solutions can be used again. A small model rose from 72.8 to 96.6% on tasks in chemistry and materials when it could read what a strong one had saved. These were confirmed answers to the same test, so nothing is known about new tasks. ([skills that build up](../../sources/papers/doi.org-10.1038-s42256-026-01350-5-d6386d.md))
- Passing the proof checker is not enough. People had to correct what some statements meant in proofs made from 20 papers. ([papers to checked proofs](../../sources/papers/2611.26272.md))
- Models are poor stand-ins for people in studies. In one well-known game nearly all setups failed to answer as people do. ([models in place of people](../../sources/papers/doi.org-10.1073-pnas.2501660122-c3f448.md))
- An agent passed 99.8% of the checks that online surveys use to find robots. ([robots that answer surveys](../../sources/papers/doi.org-10.1073-pnas.2518075122-933b6d.md))
- An agent wrote working plans for simulated automatic laboratories at the first try in 97% of cases. ([setting up laboratory runs](../../sources/papers/2605.16552.md))

## Approaches compared

| What decides | Field | Result so far |
|---|---|---|
| A laboratory test | Biology, materials | Some ideas confirmed in cells, and instruments run safely behind fixed rules |
| A proof checker | Mathematics | Strong results, if a person reads what is being proved |
| Real data with a fixed question | Data analysis | Sound work, weak on controls |
| The agent's own judgement | Whole papers | Failed an outside test |

The table sums up the lines above.

## Best choice for each type of job

| Job | Default | Choose something else when |
|---|---|---|
| Finding ideas to test | An agent that searches the literature and ranks ideas, with a scientist who picks | The laboratory test is expensive: have experts rank the ideas first |
| Proving a statement in mathematics | A plain coding agent with a proof checker, and a person who reads the statement | The statement is hard to write down for the checker: work on paper first |
| Analysing data | An agent that must add controls and try to disprove its own claim | The result decides something important: a second person repeats it |
| Running instruments | An agent with a list of allowed commands and a fixed rule for stopping | The instrument has a programming interface and the steps are known: write a normal program |

Confidence is low for each single row, which rests on one to three studies.

## Practical examples

- Robin's drug for an eye disease came from three steps: reading, a test in cells, and a second round based on the result. ([Robin](../../sources/papers/2505.13400.md))

## Open questions

- Do agents find better ideas than scientists do in the same time?
- How often are the ideas really new?
- Covered only thinly: physics, chemistry and social science.

## Where to look next

- [A review of large language models and autonomous agents in chemistry](https://doi.org/10.1039/d4sc03921a) maps the use of agents in chemistry. Abstract read only.
- [Do AI Scientists Know What's New?](https://arxiv.org/abs/2610.36511) tests whether agents recognise new ideas. Title read only.
- [A Survey of AI Scientists](https://arxiv.org/abs/2510.23045) lists systems for each step of research. Title read only.

## Sources

- [Robin: A multi-agent system for automating scientific discovery](../../sources/papers/2505.13400.md), grade A
- [Towards an AI co-scientist](../../sources/papers/2502.18864.md), grade A
- [Evaluating large language model agents for automation of atomic force microscopy](../../sources/papers/doi.org-10.1038-s41467-025-64105-7-16e5b2.md), grade A
- [Governed Autonomous Nanoindentation on a Commercial Instrument with Large Language Model Agents](../../sources/papers/2612.11787.md), grade B
- [A fully autonomous ellipsometry AI scientist capable of scientific decision-making](../../sources/papers/2612.40791.md), grade B
- [When the Code Writes Itself: AI Agents Are Reshaping the Development of Complex Software in Quantum Chemistry](../../sources/papers/2612.15591.md), grade C
- [AgentTax: Understanding AI Coding Agents as an Emerged Systems Workload](../../sources/papers/2612.22614.md), grade B
- [Are Multiple AI Agents Smarter than One? Benchmarking Multi-Agent Systems in Theoretical Physics and Mathematics](../../sources/papers/2612.38051.md), grade B
- [The AI Scientist: Towards Fully Automated Open-Ended Scientific Discovery](../../sources/papers/2408.06292.md), grade A
- [Evaluating Sakana's AI Scientist: Bold Claims, Mixed Results, and a Promising Future?](../../sources/papers/doi.org-10.1145-3769733.3769747-9e2f50.md), grade A
- [Autonomous Research Agents: A Survey of AI Scientists and the Verification Gap](../../sources/papers/2608.05179.md), grade B
- [TruthInsightBench: An Evidence-Grounded Benchmark for Automated Evaluation of Open-Ended Scientific Discovery Agents](../../sources/papers/2609.05079.md), grade B
- [Do Theorem Provers Need Theorem-Proving Agents? mini-Lean-agent: A Coding-Agent Baseline for Lean](../../sources/papers/2610.17331.md), grade B
- [Paper2Lean: Agentic Autoformalization of Mathematical Research Papers at Scale](../../sources/papers/2611.26272.md), grade B
- [Take caution in using LLMs as human surrogates](../../sources/papers/doi.org-10.1073-pnas.2501660122-c3f448.md), grade A
- [From Prompts to Protocols: An AI Agent for Laboratory Automation](../../sources/papers/2605.16552.md), grade B
- [ReproBoundary: How Reliably Can Coding Agents Reproduce AI Research Papers?](../../sources/papers/2612.03381.md), grade B
- [The Bitter Lesson in Retrosynthesis: Minimal Agent Shells vs. Specialized LLM Harnesses](../../sources/papers/2612.38860.md), grade B
- [Mathematical discovery and exploration can be done at scale](../../sources/papers/doi.org-10.1073-pnas.2536158123-ef748a.md), grade A
- [Reimagining research papers as interactive and reliable AI agents](../../sources/papers/doi.org-10.1038-s41586-026-11044-y-34106d.md), grade A
- [The potential existential threat of large language models to online survey research](../../sources/papers/doi.org-10.1073-pnas.2518075122-933b6d.md), grade A
- [The Virtual Lab of AI agents designs new SARS-CoV-2 nanobodies](../../sources/papers/doi.org-10.1038-s41586-025-09442-9-e0eefd.md), grade A
- [CRISPR-GPT for agentic automation of gene-editing experiments](../../sources/papers/doi.org-10.1038-s41551-025-01463-z-f49002.md), grade A
- [AlphaEvolve: A coding agent for scientific and algorithmic discovery](../../sources/papers/2506.13131.md), grade C
- [FIRE-Bench: Evaluating AI Agents on the Rediscovery of Scientific Insights](../../sources/papers/2602.02905.md), grade A
- [RExBench: Can coding agents autonomously implement AI research extensions?](../../sources/papers/doi.org-10.18653-v1-2026.acl-long.745-7d3152.md), grade A
- [Why LLMs Aren't Scientists Yet: Lessons from Four Autonomous Research Attempts](../../sources/papers/2601.03315.md), grade B
- [Cumulative agentic skill creation through autonomous development and evolution](../../sources/papers/doi.org-10.1038-s42256-026-01350-5-d6386d.md), grade A
- [Autonomous biomedical research with an artificial intelligence agent](../../sources/papers/doi.org-10.1126-science.adz4351-756517.md), grade A
- [ChemCrow: Augmenting large-language models with chemistry tools](../../sources/papers/2304.05376.md), grade A
- [Can LLMs Generate Novel Research Ideas? A Large-Scale Human Study with 100+ NLP Researchers](../../sources/papers/2409.04109.md), grade A
- [Agent Laboratory: Using LLM Agents as Research Assistants](../../sources/papers/2501.04227.md), grade A
- [The AI Scientist-v2: Workshop-Level Automated Scientific Discovery via Agentic Tree Search](../../sources/papers/2504.08066.md), grade B
- [Mathematical discoveries from program search with large language models](../../sources/papers/doi.org-10.1038-s41586-023-06924-6-876400.md), grade A
- [AI Coding Agents Can Reproduce Social Science Findings](../../sources/papers/2606.11447.md), grade B
