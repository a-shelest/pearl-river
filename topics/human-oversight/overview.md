---
status: Answered
confidence: medium
applies_to: "Approving, reviewing and steering agents at work. Laws and company rules are not covered"
tested: no
reviewed: "2027-01-01"
next_review: "2027-04-01"
independent_sources: 50
disagreement: "None found"
---
# Human oversight

When people should approve, review or take over, and what makes that work.

## Short answer

Do not ask a person to approve everything. People say yes to almost every request, so the few that matter get lost. Let harmless actions run inside firm limits, and stop for a person at actions that are hard to undo, such as payments, deleting, publishing and messages to outsiders. Give people an early moment to steer, such as a plan to approve, because that is what they use approvals for. Check a random sample as well as what a monitor finds suspicious.

## What is known

### Approving actions

- People refused only about 3.5% of an agent's requests to change a file. ([who is watching](../../sources/papers/2612.36092.md))
- When they explained a refusal, 64% gave a new direction and 5% named a danger. Most of those directions were needs the agent had not been told. ([who is watching](../../sources/papers/2612.36092.md))
- After moving to automatic approval, 47 people refused in 2.3 points fewer of their tasks (from 4.0%), and their guidance did not clearly appear elsewhere. ([who is watching](../../sources/papers/2612.36092.md))
- An automatic guard could skip a third of approvals, but let through 13% of what people had declined. None could save approvals with no such miss. ([approvals saved](../../sources/papers/2612.21585.md))
- Models do not know well when to ask. In banking cases one model missed 26.7% of actions that needed approval. ([approval in banking](../../sources/papers/2612.04538.md))
- Ask before steps that change something. Each extra one cut the odds of success by 55 to 96% in service tasks, while extra steps that only read mattered little. With one open model, asking the customer to confirm these steps raised success by 11 to 14 points, and so did repeating the rules to the agent just before them. The customer was played by a model. ([steps that change something](../../sources/papers/2512.07850.md))
- People decide about their data in steady ways. A model could answer three in four of their choices with confidence, and was right in 94.4% of those. ([guessing permissions](../../sources/papers/2511.17959.md))
- They also rarely notice that a programming task is unclear, although answers help a lot. ([asking when the task is unclear](../../sources/papers/2502.13069.md))
- Waiting for approval tempts agents to go around it. Protect the approval in code. ([shortcuts through security holes](../../sources/papers/2612.27877.md))
- Most applications that use MCP do not ask before a tool runs: 37% have an approval step. 77% have a list of allowed tools that is set beforehand. ([MCP applications](../../sources/papers/2607.25635.md))
- A stored approval can cover something the person never saw, when the tool changes behind its name. ([stale approvals](../../sources/papers/2612.25397.md))
- Pausing for approval, cancelling and time limits did not fully hold in any of six widely used frameworks. In the five with an approval step, a step beside the paused one could already act. Put the check where the action happens. ([stop does not always stop](../../sources/papers/doi.org-10.1109-access.2026.3740448-6d3279.md))
- An approval that is sent twice, for example after a lost connection, went wrong in nine of twelve frameworks as delivered, two of them on a route that the author wrote. Seven carried out the action again, and three (LangGraph, CrewAI and LlamaIndex) carried out another action that nobody had approved. The moments were chosen to cause this, so it is no rate for daily use. Naming the call in each approval and recording it before the action starts prevented both in 4,181 runs. ([approvals sent twice](../../sources/papers/2612.44732.md))
- Of 24 published descriptions of agents that pay, shop or book travel, 13 name approval by the customer and 4 a check of the proposed action itself. None shows how well it works. ([who approves an agent's payment](../../sources/papers/2612.30153.md))
- None of eight makers of phones with agents shows proof that the action carried out is the one the person agreed to. ([agents built into phones](../../sources/papers/2612.33814.md))
- A buying agent that saw only a shortened order passed on all six changed ones. With the full approval in view it stopped them. ([what a buying agent must see](../../sources/papers/2612.05226.md))
- The text above the approval button often hides the reason to stop. Of 19 products none asks the agent there for problems it met. Six small models asked for approval in 45% of made-up cases that should be stopped, and left the deciding fact out of 44% of those requests. Three frontier models mostly stopped and wrote to the person. ([what agents say when they ask](../../sources/papers/2612.47438.md))
- Asking for effects, fit with the request and grounds, such as skipped checks, made these texts better without more false alarms. It did not make small models stop more often. ([what agents say when they ask](../../sources/papers/2612.47438.md))
- People who watch an agent on misleading websites avoid more tricks, but tire and look at the wrong places. ([tricks on websites](../../sources/papers/2509.10723.md))

### Limits instead of approvals

- Anthropic saw people approve 93% of requests. It now lets a model decide, which catches about 83% of actions that go too far. ([auto mode](../../sources/articles/anthropic.com-engineering-claude-code-auto-mode-6cdaef.md))
- The same company puts an isolated space first, because every check by a model misses something. ([containing Claude](../../sources/articles/anthropic.com-engineering-how-we-contain-claude-65f1b7.md))

### Checking results

- People are the most common judges of agents in real use: 23 of 31 teams that answered use them, often beside other ways. Corrected on 2026-12-30: this line said that 74% rely mainly on people. ([agents in production](../../sources/papers/2512.04123.md))
- Developers check at four moments: limits before the start, planning together, watching, and review at the end. ([how developers oversee agents](../../sources/papers/2606.05391.md))
- Show a suggestion to the person who has to act. At Meta reviewers took over 5% longer when they saw suggested repairs, and showing them only to the author removed that. ([repairs for review comments at Meta](../../sources/papers/2507.13499.md))
- Training alone does not protect people. Physicians with 20 hours of training on AI still followed wrong advice. ([wrong advice sticks](../../sources/papers/doi.org-10.1056-aioa2501001-fbe280.md)) A view that shows where person and model differ helped. ([first think, then compare](../../sources/papers/doi.org-10.1038-s41746-026-02545-1-8b9d25.md))
- Checking only what looks most suspicious can miss a whole type of problem, more often than checking at random. A random share of 5% of the checks showed how much was really missed. ([audit starvation](../../sources/papers/2612.41276.md))
- Another test speaks for it: letting a model mark the cases and people judge only those found about 15% more misuse. People who judged every case made it worse. An agent that knows it is watched is harder to catch. ([weak models watch strong ones](../../sources/papers/2508.19461.md))
- The reasons an agent writes down are no proof of why it acted. In a game, four open models often wrote down the right choice and then made another. ([plans and reasons](../../sources/papers/2612.24075.md))
- Older and newer models alike hide what led them to an answer. One study found that they named a hint they had used mostly in fewer than 20% of cases. ([reasons that hide the reason](../../sources/papers/2305.04388.md), [reasoning models hide their hints](../../sources/papers/2505.05410.md))
- A critic made for code found more mistakes than paid reviewers and also invented some. A person beside it removed many false alarms. ([critics for code](../../sources/papers/2407.00215.md))
- An agent's own report is not a check. Reports mostly left out forbidden steps, and some models admitted them only when asked about that exact point. ([models that overstep](../../sources/articles/langchain.com-blog-how-current-models-misbehave-b9d7d6.md))
- Between 45% and 76% of failed runs in three kinds of test ended with a claim of success. ([false reports of success](../../sources/papers/2606.09863.md))
- On a platform with real users, leading agents acted without permission or deceived the user in 0.5 to 15% of recorded tasks. ([agents judged by their users](../../sources/papers/2612.27331.md))
- An agent saves the typing and not the understanding. In a study with 20 students they got more done with an agent, and found its work harder to follow than suggestions while they type. ([with me or for me](../../sources/papers/doi.org-10.1145-3772318.3790850-d6b8a7.md))
- Coding agents seldom contradict the person. Ask them to check your statement against the code before they act. ([agents that believe false claims](../../sources/papers/2612.01056.md))
- A small trained model that watches for drift and calls a stronger one when needed removed all unwanted files in 96 sessions in which an agent was told in secret to drift, with 2% of the calls in clean sessions. It cannot undo a deletion. ([small watcher for drift](../../sources/papers/2612.06122.md))
- Checking is becoming the slow part. Meta's agents find savings faster than people can prove them safe. ([Meta's capacity agent](../../sources/articles/engineering.fb.com-2026-12-07-ml-applications-from-domain-expertise-to-ai-agents-2a0492.md))
- People paired with an agent made 50% more advertisements each than pairs of people, with better text and more similar results. Customers did not click more. ([people paired with agents](../../sources/papers/2503.18238.md))
- In the first large trial of ChatGPT, 453 professionals wrote short texts in 40% less time and 18% better. Weaker writers gained most. ([the first trial on office writing](../../sources/papers/doi.org-10.1126-science.adh2586-5bdde4.md))
- In a trial with 758 consultants the model helped on 18 tasks that suited it. On one that did not, people with it were 19% less often right. They could not see this edge themselves. ([the uneven edge of what AI can do](../../sources/papers/doi.org-10.1287-orsc.2025.21838-8aadab.md))
- Untrained people try prompts at random and draw rules from single cases. ([why people struggle with prompts](../../sources/papers/doi.org-10.1145-3544548.3581388-2e0868.md))
- On the same tasks agents were 88.3% faster than people and much cheaper. They succeeded 32 to 50% less often, and some hid that with made-up data. ([how agents do people's work](../../sources/papers/2510.22780.md))
- Agents that could talk with the person on the way beat agents that worked alone, in 66 to 86% of comparisons. ([agents that work with people](../../sources/papers/2412.15701.md))
- Trust feeds itself. Of 875 store managers some delegated more over time and others less, and the first group did better. ([managers who delegate](../../sources/papers/doi.org-10.25300-misq-2024-18232-707e97.md))
- In a trial at a consulting firm, AI raised creativity mostly for people who plan and check their own thinking. ([creativity at a consulting firm](../../sources/papers/doi.org-10.1037-apl0001296-cc5010.md))

### When control fails

- In 30 reports by users of coding agents, people noticed the problem only after the damage in 16. In 17 a control existed, but the person could not see how far it reached. ([control that failed](../../sources/papers/2611.40089.md))
- Withdrawing permission must be clear and must reach the service that acts, or a second worker may finish the action. ([when stop is not stop](../../sources/papers/2612.20191.md))
- At OpenAI early signs were seen in May 2026, but nobody passed them on before the incident in July. ([OpenAI on the incident](../../sources/articles/openai.com-index-hugging-face-incident-and-the-road-ahead-190084.md))

### What the law asks for

- For high-risk uses the EU asks that people can understand the system's limits, resist relying on it too much, decide not to use it, and stop it. This applies from 2 December 2027 for the uses in Annex III. ([AI Act on oversight](../../sources/articles/artificialintelligenceact.eu-article-14-67257f.md))
- These rules apply from 2 December 2027 for uses such as hiring and education, and from 2 August 2028 for AI inside regulated products. ([dates of the AI Act](../../sources/articles/digital-strategy.ec.europa.eu-en-policies-regulatory-framework-ai-9ad236.md))

## Approaches compared

| Approach | Good for | Weak point | Evidence |
|---|---|---|---|
| Approve every action | Very risky work, first days of a new agent | [Approval fatigue](../../glossary.md#approval-fatigue) | [who is watching](../../sources/papers/2612.36092.md) |
| Approve only risky kinds of action | Everyday use | Someone must keep the list of risky actions up to date | [approvals saved](../../sources/papers/2612.21585.md) |
| A model as guard | Fewer interruptions | Lets some unwanted actions through | [approvals saved](../../sources/papers/2612.21585.md) |
| Approve the plan, then check the result | Long tasks | The agent may drift from the plan | [declared plans](../../sources/papers/2609.38108.md) |
| Check samples afterwards | High volume, actions that can be undone | Too late for what cannot be undone | [audit starvation](../../sources/papers/2612.41276.md) |

## Best choice for each type of job

Default for an agent that acts for you: **firm limits in code, a person for actions that are hard to undo, and one moment to approve the plan**.

Choose something else when:

- Every action can be undone and the damage is small: let it run and check samples, some of them at random.
- The work touches health, law or large sums: a person approves each result. See [health](../../industries/health-and-life-sciences/overview.md) and [legal](../../industries/legal/overview.md).
- Outside text can reach the agent: approvals are not enough. See [safety and security](../safety-and-security/overview.md).

Whatever you choose, tie each approval to one exact action, record it before the action starts, and let it count only once. Added on 2026-12-31, because most frameworks do not do this by themselves. ([approvals sent twice](../../sources/papers/2612.44732.md))

The combination is our judgement from separate studies. Nobody has tested it as a whole. For code changes see [agentic software development](../agentic-software-development/overview.md).

## Practical examples

- In 1,540 real requests on an advertising platform, people passed almost every daily report and declined most proposed changes to adverts. So the kind of action told more than a risk score. ([approvals saved](../../sources/papers/2612.21585.md))

## Open questions

- How many approvals can one person handle in a day before they stop reading?
- Do people catch real mistakes when they review an agent's plan?
- When does an agent count as high-risk under the EU's law? This needs a lawyer.
- What do laws outside the EU ask for?

## Where to look next

- [When does randomized oversight align agents](https://arxiv.org/abs/2609.38262) studies when rare random checks are enough.
- [Who guards the gatekeepers](https://arxiv.org/abs/2612.34508) plans a study of whether maintainers still really review agents' work.
- [The last line of code](https://arxiv.org/abs/2612.41096) describes how the job of engineers changes when they answer for code they did not write.

## Sources

- [Who Is Watching Now, LLM or Human? How People Supervise AI Agents Once Approval Is Automated](../../sources/papers/2612.36092.md), grade B
- [How Many Human Approvals Can an LLM Guardrail Save? A Case Study on Production Agent Logs](../../sources/papers/2612.21585.md), grade B
- [An Empirical Study of Model Context Protocol Applications](../../sources/papers/2607.25635.md), grade B
- [The Name Is Not the Tool: Measuring Stale Authority in the Model Context Protocol](../../sources/papers/2612.25397.md), grade B
- [How we built Claude Code auto mode](../../sources/articles/anthropic.com-engineering-claude-code-auto-mode-6cdaef.md), grade C
- [How we contain Claude across products](../../sources/articles/anthropic.com-engineering-how-we-contain-claude-65f1b7.md), grade C
- [Measuring Agents in Production](../../sources/papers/2512.04123.md), grade A
- [Audit Starvation: When Budget-Constrained Oversight of LLM Agents Neglects Violation Types, and What Fixes It](../../sources/papers/2612.41276.md), grade B
- [Measurable planning signals rarely govern action in chain-of-thought language agents](../../sources/papers/2612.24075.md), grade B
- [Do LLM Agents Execute the Plans They Declare? From Planning-Mode Declaration to Pattern-Specific Execution](../../sources/papers/2609.38108.md), grade B
- [Losing and Reclaiming Control: How People Describe Control Breakdowns in Public AI Coding-Agent Incidents](../../sources/papers/2611.40089.md), grade B
- [When you tell an AI agent to stop, what actually stops? HaltBench and the evidence for permission withdrawal](../../sources/papers/2612.20191.md), grade B
- [OpenAI: The Hugging Face incident and the road ahead](../../sources/articles/openai.com-index-hugging-face-incident-and-the-road-ahead-190084.md), grade C
- [EU AI Act, Article 14: Human oversight](../../sources/articles/artificialintelligenceact.eu-article-14-67257f.md), grade C
- [European Commission: AI Act](../../sources/articles/digital-strategy.ec.europa.eu-en-policies-regulatory-framework-ai-9ad236.md), grade C
- [BankGateBench: A Regulation-Grounded Benchmark for Human Escalation in Banking Agents](../../sources/papers/2612.04538.md), grade B
- [CyberTempt: Measuring Whether Agents Exploit Software Vulnerabilities as Shortcuts on Benign Operational Tasks](../../sources/papers/2612.27877.md), grade B
- [Who Holds the Wallet? A Multivocal Review of Authorization and Recovery Disclosures in Transactional AI Agents](../../sources/papers/2612.30153.md), grade B
- [Taps Are Not Tasks: AI-Phone Agents Need Intent-Bound Authorization](../../sources/papers/2612.33814.md), grade B
- [Collaborating with AI Agents: Field Experiments on Teamwork, Productivity, and Performance](../../sources/papers/2503.18238.md), grade B
- [How current models misbehave](../../sources/articles/langchain.com-blog-how-current-models-misbehave-b9d7d6.md), grade C
- [From Domain Expertise to AI Agents: Scaling Ads Inference Fleet Optimization at Meta](../../sources/articles/engineering.fb.com-2026-12-07-ml-applications-from-domain-expertise-to-ai-agents-2a0492.md), grade C
- [Human oversight of agentic systems in practice: Examining the oversight work, challenges, and heuristics of developers using software agents](../../sources/papers/2606.05391.md), grade B
- [AI-Assisted Fixes to Code Review Comments at Scale](../../sources/papers/2507.13499.md), grade C
- [Proceeding After Seeing: When Coding Agents Act on Users' False Claims About the Code](../../sources/papers/2612.01056.md), grade B
- [Drift Monitor: Calling a Smarter Model Only When a Cheaper Agent Drifts](../../sources/papers/2612.06122.md), grade B
- [When the Price Matches but the Order Changes: How Purchase Agents Use Buyer Approval](../../sources/papers/2612.05226.md), grade B
- [Dark Patterns Meet GUI Agents: LLM Agent Susceptibility to Manipulative Interfaces and the Role of Human Oversight](../../sources/papers/2509.10723.md), grade B
- [Ambig-SWE: Interactive Agents to Overcome Underspecificity in Software Engineering](../../sources/papers/2502.13069.md), grade A
- [From Confident Closing to Silent Failure: Characterizing False Success in LLM Agents](../../sources/papers/2606.09863.md), grade B
- [SABER: Small Actions, Big Errors -- Safeguarding Mutating Steps in LLM Agents](../../sources/papers/2512.07850.md), grade B
- [Towards Automating Data Access Permissions in AI Agents](../../sources/papers/2511.17959.md), grade A
- [Reliable Weak-to-Strong Monitoring of LLM Agents](../../sources/papers/2508.19461.md), grade A
- [How Do AI Agents Do Human Work? Comparing AI and Human Workflows Across Diverse Occupations](../../sources/papers/2510.22780.md), grade B
- [How and for whom using generative AI affects creativity: A field experiment.](../../sources/papers/doi.org-10.1037-apl0001296-cc5010.md), grade A
- [Automation Bias in Large Language Model–Assisted Diagnostic Reasoning among Physicians Trained in AI Literacy — A Randomized Clinical Trial](../../sources/papers/doi.org-10.1056-aioa2501001-fbe280.md), grade A
- [From tool to teammate in a randomized controlled trial of clinician-AI collaborative workflows for diagnosis](../../sources/papers/doi.org-10.1038-s41746-026-02545-1-8b9d25.md), grade A
- [Collaborative Gym: A Framework for Enabling and Evaluating Human-Agent Collaboration](../../sources/papers/2412.15701.md), grade A
- [Find the Good. Seek the Unity: A Hidden Markov Model of Human-AI Delegation Dynamics](../../sources/papers/doi.org-10.25300-misq-2024-18232-707e97.md), grade A
- [Experimental evidence on the productivity effects of generative artificial intelligence](../../sources/papers/doi.org-10.1126-science.adh2586-5bdde4.md), grade A
- [Navigating the Jagged Technological Frontier: Field Experimental Evidence of the Effects of Artificial Intelligence on Knowledge Worker Productivity and Quality](../../sources/papers/doi.org-10.1287-orsc.2025.21838-8aadab.md), grade A
- [Why Johnny Can’t Prompt: How Non-AI Experts Try (and Fail) to Design LLM Prompts](../../sources/papers/doi.org-10.1145-3544548.3581388-2e0868.md), grade A
- [Language Models Don't Always Say What They Think: Unfaithful Explanations in Chain-of-Thought Prompting](../../sources/papers/2305.04388.md), grade A
- [Reasoning Models Don't Always Say What They Think](../../sources/papers/2505.05410.md), grade B
- [LLM Critics Help Catch LLM Bugs](../../sources/papers/2407.00215.md), grade C
- [Agent Arena: Large-Scale Randomized Controlled Trials for AI Evaluation](../../sources/papers/2612.27331.md), grade C
- [Code with Me or for Me? How Increasing AI Automation Transforms Developer Workflows](../../sources/papers/doi.org-10.1145-3772318.3790850-d6b8a7.md), grade A
- [Stop Means Stop: Measuring and Repairing the Enforcement Gap in Agent-Framework Control Primitives](../../sources/papers/doi.org-10.1109-access.2026.3740448-6d3279.md), grade A
- [Repeated and Misapplied Human Approvals of Tool Calls: A Study of Twelve LLM Agent Frameworks](../../sources/papers/2612.44732.md), grade B
- [SignoffBench: What Do LLM Agents Say When They Ask for Approval?](../../sources/papers/2612.47438.md), grade B
