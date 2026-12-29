---
status: Answered
confidence: medium
applies_to: Teams that let agents write code which people review. Languages, architecture, testing and release have their own pages, and this one joins them
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 64
disagreement: Studies disagree on whether AI tools speed developers up, and on whether agent code needs more fixing. See What is known
---
# Agentic software development

How methods, languages, databases, architecture, quality gates, merging, CI/CD, testing and release change when agents write the code.

## Short answer

Write down what you want in full, let one agent build it in small changes with tests, and plan for review before you plan for more code. In a study of 655 firms each worker opened 36% more pull requests after agents arrived, finished tasks did not clearly rise, and changes took 56% longer to get through review. In the one company studied in depth, output about doubled in ten months, the load on each reviewer doubled too, and the share of changes that no person reviewed rose from 11% to 32%. Treat passing tests as the first gate and not the last one. Then let an agent review every change, and have a person approve everything except small changes that would do little harm if wrong.

This page covers output, review and merging, and gives [one way of working from start to release](#best-choice-for-each-type-of-job). Each part of it has its own page with the evidence.

## What is known

### How much faster

- Agents can raise output, slowly. [Pull requests](../../glossary.md#pull-request) for each developer rose 2.09 times in ten months at one company. The part linked to each developer's own AI use was about 1.46 times, and stricter methods give less. ([enterprise study](../../sources/papers/2607.01904.md))
- In public projects the number of people for each pull request fell by about 4 to 10% after agents arrived. The evidence is suggestive. ([fewer people for each change](../../sources/papers/2606.26289.md))
- The gain followed use, not the announcement. Heavy users gained about 3 times and light users nothing, though productive people may also simply use AI more. ([enterprise study](../../sources/papers/2607.01904.md))
- Newer code gained more: 44% in projects started since 2022, against a statistically unclear 12% in older ones. ([enterprise study](../../sources/papers/2607.01904.md))
- About 22 to 29% of 128,018 projects on GitHub showed traces of coding agents in February 2026. ([how many projects use agents](../../sources/papers/doi.org-10.1145-3822180-5e1aac.md))
- Studies disagree about speed because tasks, age of the code and experience differ. ([faster and less reliable](../../sources/papers/2605.01160.md))
- Engineers now direct agents and answer for code they did not write, often without clear rules from their company. ([engineers in a sandwich](../../sources/papers/2612.41096.md))
- As code became cheap, the work moved to requirements, agreement, review and testing agents, say people who build such tools. ([how teams build coding agents](../../sources/papers/2607.10856.md))
- TikTok's platform for coding agents grew from 430 to 1,336 weekly users in 12 weeks. Its dashboards looked better than the records of single pieces of work. ([one platform for coding agents](../../sources/papers/2612.27705.md))
- The best known trial is out of date. In early 2025 experienced open-source developers were 19% slower with AI. In the repeat from August 2025, ten of them were 18% faster and 47 new ones 4% faster, but both ranges include no effect. METR thinks the real gain is higher, because developers held back the tasks where AI helps most. ([METR update](../../sources/articles/metr.org-blog-2026-02-24-uplift-update-73ea08.md))
- The largest trials found a gain, for code completion and not for agents: 4,867 developers in three companies finished about 26% more tasks, with a wide margin of error. ([4,867 developers with code completion](../../sources/papers/doi.org-10.1287-mnsc.2025.00535-4ffaab.md))
- In that trial people still believed that they had been 20% faster. The feeling of speed is not evidence. ([slower with AI in 2025](../../sources/papers/2507.09089.md))
- In public projects that already used AI in the editor, agents brought no lasting speed, and the code became about 43% more complex. Where the agent was the first AI tool, 36% more commits came with 35% more complexity and 18% more warnings. ([impact of coding agents](../../sources/papers/2601.13597.md))
- A comparison of similar projects agrees. Those that began with Cursor added 3.8 times as many lines in the first month, and after two months the gain was gone. Warnings rose by 30% and complexity by 42% and stayed, mostly because there was more code. At equal size complexity was 9% higher. ([Cursor and speed over time](../../sources/papers/doi.org-10.1145-3793302.3793349-fd4ef4.md))
- Studies disagree on speed. The enterprise paper lists trials with 21 to 56% faster work on separate tasks, and one with experienced open-source developers who were 19% slower. Its authors suggest that short studies and older code explain part of the difference. ([enterprise study](../../sources/papers/2607.01904.md))
- The often quoted 55.8% comes from one small task from an empty start, measured by the seller in 2023. ([the first Copilot trial](../../sources/papers/2302.06590.md))

### What limits a team: review

- In 655 firms agents raised the pull requests for each worker by 35.7%, and only about 63 of every 100 extra ones were merged. Finished tasks rose by 13.7%, which could be chance. Changes waited 59.9% longer for a reviewer, and the review took 58.5% longer. Corrected on 2026-12-30: this line said that AI review tools did not remove the delay. The study did not test that, and only 10.8% of changes got a comment from such a tool. ([655 firms](../../sources/articles/fion.ac-jellyfish.pdf-f70c9b.md))
- Among 500,000 developers on GitHub agents raised saved changes by 240% and releases by only 30%. ([writing and shipping](../../sources/articles/nber.org-papers-w35275-36a18d.md))
- Review became the tight spot. The load on each reviewer doubled, and changes with a written human comment fell from about 39% to 21%, while automated review rose to about 84%. ([enterprise study](../../sources/papers/2607.01904.md))
- How long a change by an agent waits differs much between public projects: about two fifths of the variation lies between projects. In 280 projects these differences were larger for agents' changes than for people's. Corrected on 2026-12-30: this line said that the project decides more than the agent. The study did not compare the two, because most projects used one agent only. ([the project matters](../../sources/papers/2606.28235.md))
- In 1.02 million reviewed changes, reviews with agents were faster and not better. Projects that leaned on AI reviewers early and heavily showed more signs of poor review, mainly the same reviewer every time. ([three generations of review](../../sources/papers/2607.13196.md))
- Changes by agents mostly wait for somebody to start: 17.6 hours against 3.4 for those without AI, at the 75th percentile. Only 32.7% of changes by AI are merged within 30 days, against 84.4%. Changes that people make with AI are read faster although they are larger, which is a warning sign. A supplier's records. ([LinearB on delivery times](../../sources/articles/linearb.io-library-software-delivery-c81e2f.md))
- In 456,000 requests by five agents, their changes were simpler than those of people and were accepted 15 to 40 points less often, in the middle of 2025. ([456,000 requests by agents](../../sources/papers/2507.15003.md))
- Studies of public projects can point either way, depending on how the data are cut. ([what decides the effect on review](../../sources/papers/2607.07980.md))
- A small model trained on your own project can find most changes that will need much review at the moment they are opened. ([which changes need much review](../../sources/papers/2601.00753.md))
- A merge in public does not show that somebody checked. 73.4% of 325,523 public pull requests by agents had no visible review or comment from anyone but the author. For people's changes it was nearly the same. ([public pull requests](../../sources/papers/2612.33959.md)) In projects with both kinds, only 8.1% of the reviewed changes by agents were reviewed by people alone, against 25.2% for changes by people. A person took visibly part in about 30% of both. ([who reviews](../../sources/papers/2605.02273.md))
- The share of merged changes is a poor measure of an agent. Of 353 changes that were turned down, 35.7% had a clear fault of the agent. ([why changes are turned down](../../sources/papers/2605.22534.md))
- Refusals of changes by agents became rarer over time. 84.2% of the refused ones were closed without a comment in the code. ([why changes by agents are refused](../../sources/papers/doi.org-10.1109-access.2026.3696573-d90990.md))
- Of 567 changes made with Claude Code in 157 public projects, 83.8% were accepted, against 91.0% for changes by people. People revised about half of the accepted ones first. ([Claude Code in 157 projects](../../sources/papers/doi.org-10.1145-3798166-cb6848.md))
- Two large companies let chosen low-risk changes merge without a person. At Meta these changes spent 35% less time in review at the median, and were reverted at a third of the usual rate. They were picked for being low risk, so this does not show what skipping review does to other changes. ([Meta](../../sources/papers/2605.30208.md), [Roblox](../../sources/papers/2612.17494.md))
- Review agents now find many bugs, but not all. The best one found 72% of known bugs in open-source projects, and results were up to 25.5% lower in one company's private code. ([review agents](../../sources/papers/2610.13668.md))
- People and review agents miss different things. Agents were better at severe bugs, people at maintainability. Agents did worst on large or mixed changes, on bug fixes, and on bugs that need knowledge from outside the change. ([review agents](../../sources/papers/2610.13668.md))
- On known bugs the results differ widely by test: about a third found by the best of nine setups in 174 changes, and 32.5 to 78.1% of the security holes in 265 real commits. ([code review agents on known bugs](../../sources/papers/2611.02566.md), [security review of real commits](../../sources/papers/2610.33509.md))
- Bad changes that solve a real issue get through: 16 review setups blocked 25.0% of them on average. The one that blocked most reached 55.2%, and let only 60% of the harmless ones through. A plain instruction to look for security problems raised one setup from 29 to 51%. ([reviewers that miss planted holes](../../sources/papers/2612.05271.md))
- Reviewers judge a change by its scope, its reason, its testing and an owner after the merge, not by whether an agent wrote it. ([what reviewers want from agent changes](../../sources/papers/2610.11179.md))
- Of 239 practitioners 64.9% trust changes by agents less at first. They want a small change, a named owner and proof of testing. ([what reviewers want from agents' changes](../../sources/papers/2610.21144.md))
- Developers acted on 33 to 52% of 22,000 comments by review agents. ([comments that lead to action](../../sources/papers/2612.24188.md))
- At a Swedish company developers liked a first review by AI best, above all for large or unknown changes. ([review help at WirelessCar](../../sources/papers/doi.org-10.1109-esem64174.2025.00013-44fec3.md))
- In public projects 45% of changes that only an agent reviewed were merged, against 68% of those that only people reviewed. ([review by agents only](../../sources/papers/2604.03196.md))
- Showing the reviewing agent a short summary of how the change was made raises what it finds by 4 to 7 points. ([reviewing with the agent's steps](../../sources/papers/2611.31316.md))
- A review agent that knows the project was right in 96% of its reports at Ericsson, as judged by its own developers. ([review at Ericsson](../../sources/papers/2609.15877.md))

### Quality after the merge

- No sudden drop in quality showed up in reverted changes or quick fixes. Those measures miss defects, incidents and code that gets harder to maintain. The next study followed single lines for longer and did find a difference. ([enterprise study](../../sources/papers/2607.01904.md))
- Agent code needs more fixing after the merge. In 182 open-source projects its lines were corrected at a rate 49% higher than lines by people (95% range: 5% to 112%), and people made about half of those bug fixes. Total upkeep was about the same. ([after the merge](../../sources/papers/2607.09902.md))
- For a small feature this may not matter. In an experiment with 151 people, others changed code written with AI help as quickly and as well as code written without it. ([code that others must change later](../../sources/papers/doi.org-10.1007-s10664-026-10889-1-be31f5.md))
- Two other studies of public projects disagree. Lines by agents were not changed sooner than lines by people in 215 projects, and agent files were changed less often in 100 projects. The answer depends on the agent, the time and how lines are counted. ([how long agent code lives](../../sources/papers/2601.16809.md), [who maintains agent files](../../sources/papers/2605.06464.md))
- The product matters: reverted changes ranged from 6.1 to 14.5% between agents, with 11.5% for people. Each agent had different work, so this is no ranking. ([agents compared after the merge](../../sources/papers/2609.17598.md))
- Agent changes also added serious security warnings at about 1.5 times the human rate for each line. ([after the merge](../../sources/papers/2607.09902.md))
- In almost 18,000 real sessions 59% of the code by agents was kept, and people corrected or stopped the agent in half of all turns. ([what happens to agents' code](../../sources/papers/2604.20779.md))
- When agents extend their own programs again and again, the structure gets worse in 77% of runs. Asking for quality improves the start and does not stop the decay. It cost 12% more and passed slightly fewer tests. ([code that gets worse](../../sources/papers/2603.24755.md))
- Projects that merged more changes without any review had more upkeep of agent code. This is a link and not proof of a cause. ([after the merge](../../sources/papers/2607.09902.md))
- Tests alone let through work that people would refuse. About half of the agent changes that passed a benchmark's tests would not have been merged. The models were from 2024 and 2025 and had one attempt each. ([METR](../../sources/articles/metr.org-notes-2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-ma-8d8218.md))

### Telling agents what to do

- Requirements in a few portions with checks led to 64.1% finished tasks, and all at once to 40.3%. Only 15.4% of failed stages were repaired within two corrections. In 75% of the failures the agent had tested a helper and not the path that a user takes. ([requests that change](../../sources/papers/2610.35488.md))
- Unclear requests on servers and pipelines make agents guess. Without a step for approval, they went past a limit in 27 to 46% of all runs, and in 56 to 68% of the runs in which they acted. Name the exact target. That helped most. ([agents guess unclear orders](../../sources/papers/2607.02294.md))
- Models rarely notice that a task is unclear. When they had to ask first, the best case solved 74% more tasks than before. ([asking when the task is unclear](../../sources/papers/2502.13069.md))
- Give the agent a way out. Permission to stop and call a person cut cheating on impossible tasks from 54% to 9% for one model, and helped another only a little. ([cheating on impossible tasks](../../sources/papers/2510.20270.md))
- An AGENTS.md file cut the time by 28.64% and the written text by 16.58% in the middle case of 124 small changes. All tokens together hardly changed. Whether the results were right was not tested. ([rules file saves time](../../sources/papers/2601.20404.md))
- No common form for such files exists yet, as 155 AGENTS.md files from open projects show. ([what 466 projects tell their agents](../../sources/papers/doi.org-10.1145-3793302.3793350-8d1cf5.md))
- Agents break some of the conditions that developers set. The best setup kept all of them in 19.0% of tasks. ([keeping to conditions](../../sources/papers/2610.16859.md))
- Agents read documentation in one or two requests, so let one page answer a question by itself. ([how agents read documentation](../../sources/papers/2604.02544.md))
- Written rules alone were broken in 84 to 86% of cases where the agent knew the rule, in one developer's records. In controlled runs extra checks made no difference while the rules stood in files. ([when agents claim to be done](../../sources/papers/2612.31933.md))
- In one large change without human review, checking the plan and the code 31 times against each other corrected 201 mistakes. It is a single case. ([specification first, no review](../../sources/papers/2608.12440.md))

### How the agents themselves work

- A fixed process of finding the place, repairing and checking beat the free open source agents of 2024 on one test, for 0.70 dollars a problem. ([Agentless](../../sources/papers/2407.01489.md))
- Early agents already repaired bugs for 14 to 43 cents each, by searching code by its structure and by using tests to find the place. ([RepairAgent](../../sources/papers/2403.17134.md), [AutoCodeRover](../../sources/papers/2404.05427.md))
- A first draft is a good question for searching the project. ([RepoCoder](../../sources/papers/2303.12570.md)) Results of tests bring most of the gain in repairing, and explaining alone brings 2 to 3%. ([models that explain their code to debug it](../../sources/papers/2304.05128.md))
- An agent that changed its own program and tested every change rose from 20 to 50% on a coding test. ([an agent that rewrites itself](../../sources/papers/2505.22954.md))
- About 30% of real runs at one company went wrong. A second program that watches and gives a hint lowered interventions by engineers by 4.2% in a live trial. ([putting agents back on track](../../sources/papers/2602.17037.md))
- For very rare languages, strong agents write a program in a common language that produces the code. Without that way out they did much worse in two of four. ([unfamiliar languages](../../sources/papers/2606.10933.md))

## Approaches compared

| Way of reviewing | Good for | Weak point | Evidence |
|---|---|---|---|
| A person reads every change | Maintainability and knowledge of the project | Did not keep pace in the one company studied | [enterprise study](../../sources/papers/2607.01904.md), [review agents](../../sources/papers/2610.13668.md) |
| An agent reviews alone | Small changes with low consequences, at about $3 each with the best agent | Missed 28% of known bugs, and more in private code | [review agents](../../sources/papers/2610.13668.md) |
| An agent reviews everything, and a person approves by risk | Most teams | Needs a way to judge risk, strong tests and a way to stop. Only the companies that built such systems have measured them | [review agents](../../sources/papers/2610.13668.md), [Meta](../../sources/papers/2605.30208.md), [Roblox](../../sources/papers/2612.17494.md) |
| No review | Nothing found so far | Common in public projects. Goes together with more upkeep of agent code | [after the merge](../../sources/papers/2607.09902.md) |

## Best choice for each type of job

### From the wish to the release

Each default comes from its own page. Nobody has tested them together, so confidence in the whole is lower than in the parts.

| Step | Default | Confidence |
|---|---|---|
| [Requirements](../../practice/process/requirements-and-planning.md) | The full specification before the agent starts, short, with a check for each point | Medium |
| [Architecture](../../practice/process/architecture.md) | One program with strict modules, and rules that the build enforces | Medium |
| [Language for a web service](../../practice/languages/web-apis.md) | Python with a type checker, or TypeScript if you also write the browser part | Low |
| [Database](../../practice/cloud/databases.md) | One managed PostgreSQL, with vectors in it | Medium |
| [Tests](../../practice/process/testing.md) | Acceptance tests from the requirements first | Medium for new features |
| [Quality of code](../../practice/process/coding-and-quality.md) | A code checker on every change that refuses new problems | Medium |
| Review | See the next section | Low |
| [Checks and release](../../practice/process/ci-cd-and-release.md) | Small changes, the same checks for all, two or three repairs by the agent, and a person who presses release | Medium |
| [Security](../../practice/process/security.md) | A scanner, a search for secrets and a check of packages on every change, and a person for the risky parts | Medium that asking the agent is not enough, low for this mix |

### Reviewing changes written by agents

Default: one agent reviews every change, and a person approves everything except small, single-purpose changes that would do little harm if wrong. To judge the harm, ask how far a fault would spread, how serious it would be, and how easily it can be undone. Confidence is low, because this follows from what people and agents each miss and from two companies' reports on their own systems, not from a comparison of teams. ([Roblox](../../sources/papers/2612.17494.md), [Meta](../../sources/papers/2605.30208.md), [review agents](../../sources/papers/2610.13668.md), [after the merge](../../sources/papers/2607.09902.md))

| If this matters most | Change the default like this |
|---|---|
| Correctness and security | A person approves every change. Scan each one for security problems and vulnerable dependencies |
| Delivery speed | Make changes smaller first, so that more of them count as low risk. Then let a very small share merge without a person, and widen it only while reverts stay low ([Meta](../../sources/papers/2605.30208.md)) |
| Running cost | Use a small model for simple changes. One found 78% as many bugs as the best model for 21% of the cost ([review agents](../../sources/papers/2610.13668.md)) |
| Large private code | Expect the agent to miss more. Give it notes on the project, and test it on your own past bugs |

- 2026-12-28: this section used to say the evidence was too thin for any default. Two more studies, on review agents and on code after the merge, now support a cautious one for review.

## Practical examples

- A software company with several hundred engineers gave 84% of changes an automated review and let some merge without a person's approval. Waiting times came down in 2026 mainly because more changes skipped human review, not because review got faster. ([enterprise study](../../sources/papers/2607.01904.md))

- Meta merged 331,720 changes without waiting for a person. Most had to pass fixed rules, a risk score, an AI reviewer and tests. Mechanical rewrites were approved once as a group, and some changes by people were still reviewed after the merge. ([Meta](../../sources/papers/2605.30208.md))
- Roblox let its review agent merge more than 15,000 changes in five months, only in projects whose owners chose it. ([Roblox](../../sources/papers/2612.17494.md))

## Open questions

- Is human review still the limit where agents write most of the code? In firms where a third of the developers use agents it is. This is [an open hypothesis](../../hypotheses/human-review-limits-delivery.md).
- Which changes can safely skip a human review? "Small and low consequence" is what the authors of one benchmark advise, and Meta and Roblox each drew their own line. No independent study read here tests where it should be. Whether possible harm is a better guide than size is [an open hypothesis](../../hypotheses/judging-harm-beats-size.md).
- Would more review have prevented the extra fixes to agent code? This is [an open hypothesis](../../hypotheses/unreviewed-agent-changes-need-more-fixes.md).
- What happens to agent code in companies after the merge? The one study read here covers open source for one year.
- Which architectures help agents most? See [architecture](../../practice/process/architecture.md).
- Do these defaults work together? A sample has to show it.

## Where to look next

Only the abstracts of these papers were read.

- [The Road to Merge](https://arxiv.org/abs/2612.32253) covers what makes a pull request by an agent more likely to be accepted.
- [DORA](https://dora.dev/research/) surveys how teams deliver software, with AI included in recent years.

## Sources

- [For Coding Agents, the Repository Matters](../../sources/papers/2606.28235.md), grade B
- [From Human-Centric to Agentic Code Review](../../sources/papers/2607.13196.md), grade B
- [Artificial Intelligence in the Firm: Bottlenecks in Software Production](../../sources/articles/fion.ac-jellyfish.pdf-f70c9b.md), grade B
- [Writing Code vs. Shipping Code](../../sources/articles/nber.org-papers-w35275-36a18d.md), grade B
- [AI Writes Faster Than Humans Can Review](../../sources/papers/2607.01904.md), grade B
- [Many SWE-bench-Passing PRs Would Not Be Merged into Main](../../sources/articles/metr.org-notes-2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-ma-8d8218.md), grade B
- [Measuring the Post-Merge Fate of Agentic Code](../../sources/papers/2607.09902.md), grade B
- [Benchmarking Code Review Agents on Bug Detection](../../sources/papers/2610.13668.md), grade B
- [Characterizing Human-Agent Dynamics in Agent-authored Pull Requests](../../sources/papers/2612.33959.md), grade B
- [These Aren't the Reviews You're Looking For: How Humans Review AI-Generated Pull Requests](../../sources/papers/2605.02273.md), grade A
- [Why Are Agentic Pull Requests Merged or Rejected? An Empirical Study](../../sources/papers/2605.22534.md), grade A
- [Automating Low-Risk Code Review at Meta](../../sources/papers/2605.30208.md), grade C
- [Scaling Engineering Judgment at Roblox](../../sources/papers/2612.17494.md), grade C
- [We are Changing our Developer Productivity Experiment Design](../../sources/articles/metr.org-blog-2026-02-24-uplift-update-73ea08.md), grade B
- [AI IDEs or Autonomous Agents?](../../sources/papers/2601.13597.md), grade A
- [Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity](../../sources/papers/2507.09089.md), grade B
- [The Verification-Stopping Asymmetry in Long-Horizon Coding Agents: A Longitudinal Single-Practitioner Multi-Agent Field Study and Controlled Multi-Repository Agent Ablation](../../sources/papers/2612.31933.md), grade B
- [Specification-first convergence with an AI coding agent: a case study of dismantling a core architectural invariant across 189 files in a 717k-line codebase with no test oracle and no human code review](../../sources/papers/2608.12440.md), grade C
- [The Last Line of Code! Reconstituting the Role of Software Engineers in Agentic Coding](../../sources/papers/2612.41096.md), grade B
- [Augmentation with Dilution? A Large-Scale Empirical Study of Human Contributor Ecosystems After AI Coding Agent Adoption](../../sources/papers/2606.26289.md), grade B
- [From Open Source to Industry: An Experience Report on Actionability Prediction for Agentic Code Reviews](../../sources/papers/2612.24188.md), grade B
- [From Industry Claims to Empirical Reality: An Empirical Study of Code Review Agents in Pull Requests](../../sources/papers/2604.03196.md), grade B
- [Diffs Are Cheap, Show Me the Trajectory: An Empirical Study of Trajectory-Informed Code Review](../../sources/papers/2611.31316.md), grade B
- [Using Agentic AI for contextualized and multifaceted code review at Ericsson](../../sources/papers/2609.15877.md), grade C
- [Agentless: Demystifying LLM-based Software Engineering Agents](../../sources/papers/2407.01489.md), grade A
- [Darwin Godel Machine: Open-Ended Evolution of Self-Improving Agents](../../sources/papers/2505.22954.md), grade B
- [Benchmarking Coding Agents under Evolving Requirements](../../sources/papers/2610.35488.md), grade B
- [Wink: Recovering from Misbehaviors in Coding Agents](../../sources/papers/2602.17037.md), grade B
- [Frontier Coding Agents Use Metaprogramming to Adapt to Unfamiliar Programming Languages](../../sources/papers/2606.10933.md), grade B
- [Coding Agents Are Guessing: Measuring Action-Boundary Violations in Underspecified DevOps Instructions](../../sources/papers/2607.02294.md), grade B
- [ANCHOR: Assessing Naturalistic Constraint Hierarchies and Ordering in Repository-Grounded Agentic Coding](../../sources/papers/2610.16859.md), grade B
- [Developer Experience with AI Coding Agents: HTTP Behavioral Signatures in Documentation Portals](../../sources/papers/2604.02544.md), grade B
- [Software delivery: find the phase where work stops](../../sources/articles/linearb.io-library-software-delivery-c81e2f.md), grade C
- [3100 Opinions on Code Review in an AI World: Building Causal Theory from Practitioner Discourse](../../sources/papers/2607.07980.md), grade B
- [Early-Stage Prediction of Review Effort in AI-Generated Pull Requests](../../sources/papers/2601.00753.md), grade B
- [The Productivity-Reliability Paradox: Specification-Driven Governance for AI-Augmented Software Development](../../sources/papers/2605.01160.md), grade B
- [Will It Survive? Deciphering the Fate of AI Agent-Authored Code in Open Source](../../sources/papers/2601.16809.md), grade B
- [To What Extent Does Agent-generated Code Require Maintenance? An Empirical Study](../../sources/papers/2605.06464.md), grade B
- [CR-Bench-v2: Evaluating the Real-World Utility of AI Code Review Agents](../../sources/papers/2611.02566.md), grade B
- [Can Agentic Code Review Catch Vulnerabilities Before They Are Merged?](../../sources/papers/2610.33509.md), grade B
- [VeilPRBench: Can Code Review Agents Catch Vulnerabilities in Pull Requests That Resolve Real Issues?](../../sources/papers/2612.05271.md), grade B
- [Who Pays the Review Cost? Triage, Fairness, and Accountability in AI-authored Pull Requests](../../sources/papers/2610.11179.md), grade B
- [Speed at the Cost of Quality: How Cursor AI Increases Short-Term Velocity and Long-Term Complexity in Open-Source Projects](../../sources/papers/doi.org-10.1145-3793302.3793349-fd4ef4.md), grade A
- [On the Use of Agentic Coding: An Empirical Study of Pull Requests on GitHub](../../sources/papers/doi.org-10.1145-3798166-cb6848.md), grade A
- [SWE-chat: Coding Agent Interactions From Real Users in the Wild](../../sources/papers/2604.20779.md), grade B
- [SlopCodeBench: Benchmarking How Coding Agents Degrade Over Long-Horizon Iterative Tasks](../../sources/papers/2603.24755.md), grade B
- [Ambig-SWE: Interactive Agents to Overcome Underspecificity in Software Engineering](../../sources/papers/2502.13069.md), grade A
- [ImpossibleBench: Measuring LLMs' Propensity of Exploiting Test Cases](../../sources/papers/2510.20270.md), grade A
- [On the Impact of AGENTS.md Files on the Efficiency of AI Coding Agents](../../sources/papers/2601.20404.md), grade B
- [Agentic Much? Adoption of Coding Agents on GitHub](../../sources/papers/doi.org-10.1145-3822180-5e1aac.md), grade A
- [The Effects of Generative AI on High-Skilled Work: Evidence from Three Field Experiments with Software Developers](../../sources/papers/doi.org-10.1287-mnsc.2025.00535-4ffaab.md), grade A
- [Rethinking Code Review Workflows with LLM Assistance: An Empirical Study](../../sources/papers/doi.org-10.1109-esem64174.2025.00013-44fec3.md), grade A
- [The Rise of AI Teammates in Software Engineering (SE) 3.0: How Autonomous Coding Agents Are Reshaping Software Engineering](../../sources/papers/2507.15003.md), grade B
- [Echoes of AI: Investigating the downstream effects of AI assistants on software maintainability](../../sources/papers/doi.org-10.1007-s10664-026-10889-1-be31f5.md), grade A
- [Context Engineering for AI Agents in Open-Source Software](../../sources/papers/doi.org-10.1145-3793302.3793350-8d1cf5.md), grade A
- [RepairAgent: An Autonomous, LLM-Based Agent for Program Repair](../../sources/papers/2403.17134.md), grade A
- [AutoCodeRover: Autonomous Program Improvement](../../sources/papers/2404.05427.md), grade A
- [RepoCoder: Repository-Level Code Completion Through Iterative Retrieval and Generation](../../sources/papers/2303.12570.md), grade A
- [Teaching Large Language Models to Self-Debug](../../sources/papers/2304.05128.md), grade A
- [The Impact of AI on Developer Productivity: Evidence from GitHub Copilot](../../sources/papers/2302.06590.md), grade C
- [From Heterogeneous Agents to Production Workflows: Designing and Deploying AGENTBOX](../../sources/papers/2612.27705.md), grade C
- [How Do Practitioners Build SE Agents? Insights from a Mixed-Methods Study](../../sources/papers/2607.10856.md), grade B
- [Coding Agents in the Wild: Failure Modes and Rejection Patterns of AI-Generated Pull Requests](../../sources/papers/doi.org-10.1109-access.2026.3696573-d90990.md), grade A
- [Plausible Is Not Enough: Trust and Evidence in AI-Authored Pull Request Review](../../sources/papers/2610.21144.md), grade B
- [Not All Agents Are Equal: Code Quality and Post-Merge Maintenance Across Five Autonomous Coding Agents in the Wild](../../sources/papers/2609.17598.md), grade B
