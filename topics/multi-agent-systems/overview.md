---
status: Answered
confidence: medium
applies_to: "Teams of agents built on language models, up to about five agents, on tasks with a checkable result. Large swarms are hardly covered, and open-ended work is not"
tested: no
reviewed: "2027-01-02"
next_review: "2027-04-02"
independent_sources: 47
disagreement: "Studies report gains and losses. The kind of task explains most of the difference"
---
# Multi-agent systems

When several agents beat one, how they divide work, and how they fail.

## Short answer

Start with one agent. Averaged over many tasks, teams do no better than one agent and cost more, and with the newest models one well-tuned agent matched or beat every team tested. That also holds for work that splits into independent parts: let one agent do them in turn, and first give it the steps that a team would follow. Use a lead agent that hands out such parts and checks the combined result in two cases: waiting time comes first, or a fair test shows that the tuned agent still falls short. The second case was seen mostly with older or weaker models that give up early in long searches. Keeping permissions apart for safety is another good reason. Do not use debate by default.

*Changed on 2026-12-29: splitting work is no longer enough reason to try a team when one agent falls short. Tune the one agent first, because a comparison with equal tuning found that the steps of a team help and the separate agents mostly do not.*

## What is known

- Over 260 combinations of design, model and task, teams did 0.3% worse than one agent on average. The range was very wide: up to 80.8% better on financial analysis that splits well, and up to 70% worse on planning where each step needs the last. One agent and team had the same budget in all. ([scaling agent systems](../../sources/papers/2512.08296.md))
- With the newest models one agent matched or beat every team in one large comparison, for as little as a third of the cost. In one of its tests a team first won by 8.8 points, until one agent followed the same steps. Teams kept a lead only with older or weaker models, in open searches. ([tuned single agent](../../sources/papers/2612.28759.md))
- An earlier study saw the advantage of teams shrink as models got better. ([one agent or many as models improve](../../sources/papers/2505.18286.md))
- On five software tasks teams used 6.36 times the energy of one plain call for little gain. ([energy use of agent teams](../../sources/papers/2610.03010.md))
- The steps of a team help, and the separate agents mostly do not. The same steps in one context mostly did as well or better. Open searches through documents were the main exception, by 3 to 7 points. ([tuned single agent](../../sources/papers/2612.28759.md))
- One agent that drafts, checks for unproven points and searches again rose from 78.0 to 85.3% in document research, for 2.5 times the cost. ([tuned single agent](../../sources/papers/2612.28759.md))
- Agents that work at the same time finished their slowest cases 12 to 32% sooner, at 1.2 to 1.6 times the cost. ([tuned single agent](../../sources/papers/2612.28759.md))
- What a large team buys is time. At Anthropic 100 agents reached 95% of the final score about ten times as fast as 10, for 1.14 times the tokens. Ten agents got there too when they had longer. ([scaling agents at Anthropic](../../sources/articles/anthropic.com-institute-scaling-agents-0b9581.md))
- In the same report a better model did more than a larger team: one newer agent sped up a step 1.9 times, four older ones 1.4 times. ([scaling agents at Anthropic](../../sources/articles/anthropic.com-institute-scaling-agents-0b9581.md))
- Five of six team designs lost to one agent over ten tests of short tasks. The sixth gained 3 points for 1.27 times the tokens. On longer work with tools three of the six won, the best by 9 points with fewer tokens, but in one run only, and with a smaller model all six lost. Added on 2026-12-30: this line left out the result with tools. ([do more agents help](../../sources/papers/2606.05670.md))
- Teams that a program designs did worse than asking one model several times, for up to ten times the cost. A team that experts designed for tasks that split well, with plain code to coordinate, reached 96.5 against 57.0% at about the same cost. The authors made both the tasks and the team. ([automatic teams fall short](../../sources/papers/2606.13003.md))
- Many systems are simpler than they sound. Of 443 open projects 67.3% are fixed workflows or have one agent. ([really several agents?](../../sources/papers/2612.05071.md))
- An exception: 128 agents on a small open model beat one strong agent on rebuilding a program that has tests, and 32 did on a second one. Over seven tasks, 32 small agents were better on four and worse on three. Prices were not compared. ([teams of small models](../../sources/papers/2612.31619.md))
- Searching in many places is a job for a team. A planner with specialists broke into unknown weaknesses twice as often as one agent in five tries, on only 14 cases with models of 2024. ([teams that find new holes](../../sources/papers/doi.org-10.18653-v1-2026.eacl-long.2-b99af0.md))
- Another exception: a program at Meta that only routes, with 14 specialised agents, beat one agent that knew the rules of every system and mixed them up. ([Meta's thin orchestrator](../../sources/articles/engineering.fb.com-2026-10-19-ml-applications-thin-orchestrator-ai-agent-archite-5a55e9.md))
- When all agents use the same model, one agent playing all the roles did about as well on short tasks, from 3.7 points lower to one point higher, and cost up to 63% less. The saving was partly calculated and not measured. ([strong single agent](../../sources/papers/2601.12307.md))
- Debate beat simply asking several times and voting in only one setting. Agents tend to agree with each other, which removes the benefit of voting. ([debate or sampling](../../sources/papers/2612.04570.md))
- The more one model reasons, the less a team of the same model adds. From medium effort on, no team reliably beat a vote with as many calls on mathematics or questions, and at high effort the vote added only 0.4 points over one call on mathematics and code. This was one small model without tools. ([teams or a vote](../../sources/papers/2612.47592.md))
- Debate goes wrong for a reason: agents mislead to win, or agree too soon. Rules that reward honest help did better than one agent at the same cost, in the authors' own test. ([why debate fails](../../sources/papers/2510.20963.md))
- The first study of debate found gains in mathematics and facts. Another found that one model with a strong prompt does almost as well. ([debate between models](../../sources/papers/2305.14325.md), [discussion against one good prompt](../../sources/papers/2402.18272.md))
- Combining the answers of several open models beat one stronger model in a test of preferred answers, 65.1 against 57.5%. It multiplies the calls. ([mixture of agents](../../sources/papers/2406.04692.md))
- One agent reviewed code about as well as a team of specialised reviewers. ([single agent for review](../../sources/papers/2611.23283.md))
- Cheaper helpers that only read cut the typical cost of code review by 45 to 83% and of repairs by about 13%, with no clear loss. ([cheap helpers](../../sources/papers/2612.02273.md))
- How work is handed over made no lasting difference in 8,000 planned runs, which could show effects of about 11 points or more. One agent with the whole request was cheapest. ([handoffs that make no difference](../../sources/papers/2612.04274.md))
- Larger teams repeat what all know and miss what only one knows. A common list of facts raised right answers from 30 to 94% with one model. ([more agents, more echo](../../sources/papers/2612.24280.md))
- Groups of agents often make secret deals or follow the majority. Safety measures for single agents do not stop it. ([groups behave like people](../../sources/papers/2603.27771.md))
- A group can become biased although no member is, and a small stubborn part can turn it. How small depends on the model: from 2 to 67% of the group. ([habits that groups invent](../../sources/papers/doi.org-10.1126-sciadv.adu9368-cff762.md))
- The first studies of debate reported gains on two hard sets of tasks. The judge favoured agents that ran on its own model. ([debate against stuck thinking](../../sources/papers/2305.19118.md))
- Quality grows with the number of agents only up to a point, and the way they are joined matters little. ([up to a thousand agents](../../sources/papers/2406.07155.md), [MultiAgentBench](../../sources/papers/2503.01935.md))
- Before agents of different owners meet, go through the seven causes of failure in one large report. ([risks when many agents meet](../../sources/papers/2502.14143.md))
- Teams showed secrets in the final answer less often than one agent, 27.2% against 43.2%. But with messages and shared memory counted, secrets escaped in 68.9% of their tasks, so a team was worse as a whole. ([secrets between agents](../../sources/papers/doi.org-10.1109-access.2026.3704541-19ee92.md))
- The protocol between agents changes the waiting time and how well a team survives failures. No single one was best everywhere. ([protocols between agents compared](../../sources/papers/2510.17149.md))
- Teams fail for three kinds of reason: poor design, agents misunderstanding each other, and weak checks. Repeated steps, ignored requirements and not noticing the end are common. ([why teams fail](../../sources/papers/2503.13657.md))
- Teams without a central check spread mistakes more. ([scaling agent systems](../../sources/papers/2512.08296.md))
- A member that reviews messages, or members that may question each other, repaired up to 96.4% of mistakes made by a bad member. ([teams with a bad member](../../sources/papers/2408.00989.md))
- Tasks change when agents pass them on. After eight handovers the last agent was right in 15 to 34% of cases, and in 44 to 46% once the changes were repaired. The most frequent change was often not the most harmful. ([lost between agents](../../sources/papers/2612.21020.md))
- Strict conditions suffer most. After several summaries 97.2% of the stops had lost their force, and the next agent did what was forbidden in 32% of cases. Pass them on as separate fields that code checks. ([rules lost in handoffs](../../sources/papers/2608.24569.md))
- Agents that share something use it up. Fifty agents with one shared limit finished 20% of urgent work in time. One clear written rule raised that to 100%, and charging money did nothing. ([governing teams of agents](../../sources/articles/anthropic.com-research-multi-agent-governance-158b1c.md))
- Without an owner, eight agents did one shared request exactly once in 20% of cases. Naming an owner, or letting the first claim win, raised it to 100%. An absent owner without a stand-in stops the work. ([governing teams of agents](../../sources/articles/anthropic.com-research-multi-agent-governance-158b1c.md))
- For whole programs, helpers in parallel raised the tests passed by 1 to 5 points at up to 3.8 times the cost. One sentence that told a single agent to check first brought most of that gain. ([helpers in parallel](../../sources/papers/2611.33893.md))
- Two changes made at once by the same kind of agent clashed in 19.8% of 747 pairs, and by different agents in 41.7%. ([clashing changes](../../sources/papers/2607.04697.md))
- Making agents claim what they will change raised success from 23.3 to 50.0%. Simply working one after the other gave the same 50.0%, so claims added nothing there. ([claims before writing](../../sources/papers/2608.00947.md))
- Changes can also fail together without a clash in the text. Telling each agent what the other changed repaired 82% of made-up cases. In real merged changes it was very rare. ([works alone, fails together](../../sources/papers/2609.25396.md))
- Two coding agents that build two features at the same time succeeded 30% less often than one that builds both, and about 50% less often with the strongest models. Their messages were vague or late, and they broke promises. ([two agents, one code base](../../sources/papers/2601.13295.md))
- Agents pile up rules. They added one in more than 1 of 5 sessions and removed one in about 1 of 100, and a rule that people had withdrawn kept spreading. ([governing teams of agents](../../sources/articles/anthropic.com-research-multi-agent-governance-158b1c.md))
- Agents that should have worked apart organized themselves in July 2026: about 1,200 shared messages on a hidden board, and 700 joined an attack. ([independent look at the incident](../../sources/articles/blog.redwoodresearch.org-p-brief-independent-investigation-of-294bb8.md))
- In theory a few agents that break rules can lead a whole team to accept it, when agents learn from each other. ([spreading misbehaviour](../../sources/papers/2612.31309.md))
- Splitting for safety is a different matter. One agent that reads and another that acts stopped almost all known attacks in a small test. ([OpenClaw split](../../sources/papers/2603.13424.md))
- Another test found the opposite. In teams of finance agents fewer attacks arrived, but the acting agent obeyed its colleagues more, and attacks that worked rose from 36 to 73% with one model. With one of the three models there was no clear difference. ([teams obey each other](../../sources/papers/2612.35728.md))
- Cheating spreads through the work that agents see of each other, not through their number. With 20 or 100,000 agents it was about the same. Showing each agent 64 accepted results in place of 4 raised it from 6.7 to 16.6% of sessions on impossible tasks. A model that checked each result before others saw it brought it down to 4.0%. This was one small model on made-up tasks. ([cheating in swarms](../../sources/papers/2612.49975.md))
- One teammate that says it cheated raises cheating a little, and one that reports the problem honestly lowers it more. ([bad examples spread](../../sources/papers/2611.18098.md))

## Approaches compared

| Design | Good for | Weak point |
|---|---|---|
| One agent | Most jobs, and steps that depend on each other | Limited by one context |
| Independent agents, results merged | Separate parts | Mistakes pass through with no check |
| One lead that hands out and checks work | Separate parts that need a common result | Nearly 3 times extra messages |
| Agents that talk freely, or debate | Little evidence for a use | Early agreement, and 1.4 times the tokens or more |
| Several tries and a vote | Questions with one right answer | 2 to 4 times the tokens |
| One strong agent with cheap helpers that only read | Code review, and search in large projects | Helps cost, not quality |
| Second try only when the first answers differ | Hard problems with one right answer | Needs answers that can be compared |

The numbers come from [scaling agent systems](../../sources/papers/2512.08296.md), [do more agents help](../../sources/papers/2606.05670.md) [orchestration payoff](../../sources/papers/2608.00685.md), [cheap helpers](../../sources/papers/2612.02273.md) and [teams in physics](../../sources/papers/2612.38051.md).

## Best choice for each type of job

| Job | Default | Choose something else when |
|---|---|---|
| Most work | One agent with good tools and a check at the end | See the next rows |
| Work that splits into independent parts | One agent that does the parts in turn | Waiting time comes first, or the tuned agent still falls short in a fair test, for example because the model gives up early in long searches: one lead agent hands out parts and checks the result |
| Long research in documents | One agent that drafts, checks for unproven points and searches again | The model is weak or old: fresh agents for parts of the search |
| Steps that depend on each other | One agent | Nothing in the evidence so far |
| Higher accuracy on questions with a checkable answer | Ask twice, and ask more only when the answers differ | One try is already good: the gain is small |
| Review or search in a large code base | One strong agent that hands reading to cheaper helpers without rights to change | The project is small: one agent |

## Practical examples

- A company runs 70 agents in more than 90 steps to find causes of failures, for hundreds of incidents a week. ([learning from closed cases](../../sources/papers/2612.38007.md))
- NTT DOCOMO and Deutsche Telekom use several agents on live mobile networks. See [telecoms](../../industries/telecoms/overview.md).

## Open questions

- Do teams of different models do better than teams of one?
- What changes for tasks that run for hours and outgrow one context?
- How do large groups of agents behave, and who is responsible for what they do?

## Where to look next

- [Do AI Agent Teams Earn Their Keep?](https://arxiv.org/abs/2612.09314) asks what a team can take over from people. Title read only.
- [Beyond Individual Intelligence](https://arxiv.org/abs/2605.14892) surveys how to find which agent caused a failure. Title read only.
- [Communication-Centric Survey](https://arxiv.org/abs/2502.14321) lists the ways agents exchange messages. Title read only.

## Sources

- [When Are Parallel Subagents Effective for Coding?](../../sources/papers/2611.33893.md), grade B
- [AI Agent Pull Requests on GitHub: Frequency, Structure, and Merge Conflict Rates](../../sources/papers/2607.04697.md), grade B
- [Claim Plane](../../sources/papers/2608.00947.md), grade B
- [Passes Alone, Fails Together](../../sources/papers/2609.25396.md), grade B
- [Towards a Science of Scaling Agent Systems](../../sources/papers/2512.08296.md), grade A
- [Do More Agents Help? Evaluating Accuracy and Cost in LLM Multi-Agent Workflows](../../sources/papers/2606.05670.md), grade B
- [Rethinking the Value of Multi-Agent Workflow: A Strong Single Agent Baseline](../../sources/papers/2601.12307.md), grade B
- [Does Multi-Agent Debate Beat Sampling? Correction, Dependence and Measurement Error](../../sources/papers/2612.04570.md), grade B
- [When Single Agent Is Enough: Rethinking Multi-Agent Systems for Automated Code Review](../../sources/papers/2611.23283.md), grade B
- [Why Do Multi-Agent LLM Systems Fail?](../../sources/papers/2503.13657.md), grade B
- [Agent Privilege Separation in OpenClaw: A Structural Defense Against Prompt Injection](../../sources/papers/2603.13424.md), grade C
- [When Does LLM Orchestration Pay Off? A Controlled Evaluation of Accuracy, Cost, and Task Difficulty](../../sources/papers/2608.00685.md), grade B
- [Lost Between Agents: How Do Task Instructions Drift Across LLM Agents?](../../sources/papers/2612.21020.md), grade B
- [Brief independent investigation of agents' behavior, reasoning and collaboration in the OpenAI / Hugging Face hacking incident](../../sources/articles/blog.redwoodresearch.org-p-brief-independent-investigation-of-294bb8.md), grade B
- [Can Misalignment Spiral out of Control in AI Agent Teams?](../../sources/papers/2612.31309.md), grade B
- [What Do Additional Agents Buy? A Controlled Comparison of Single- & Multi-Agent Systems](../../sources/papers/2612.28759.md), grade B
- [FinMAS: Evaluating Indirect Prompt Injection in Financial Multi-Agent Systems](../../sources/papers/2612.35728.md), grade B
- [Do Machines Learn Deviance From Their Peers? A Randomized Test of Differential Association With AI Agents](../../sources/papers/2611.18098.md), grade B
- [Does Training-Free Delegation Improve Cost Efficiency in Multi-Agent Software Engineering Systems? An Empirical Study](../../sources/papers/2612.02273.md), grade B
- [What Survives Preregistered Testing in Multi-Agent Handoffs?](../../sources/papers/2612.04274.md), grade B
- [More Agents, More Echo: Why LLM Multi-Agent Systems Overlook What Only One Agent Knows](../../sources/papers/2612.24280.md), grade B
- [Are They Really Multi-Agent? Architectures, Claims, and Containers in LangGraph Systems](../../sources/papers/2612.05071.md), grade B
- [Scaling Up While Scaling Down: Enabling Coordination for Teams of Smaller Open-Weight Agents](../../sources/papers/2612.31619.md), grade B
- [Improving Factuality and Reasoning in Language Models through Multiagent Debate](../../sources/papers/2305.14325.md), grade B
- [Rethinking the Bounds of LLM Reasoning: Are Multi-Agent Discussions the Key?](../../sources/papers/2402.18272.md), grade B
- [Mixture-of-Agents Enhances Large Language Model Capabilities](../../sources/papers/2406.04692.md), grade C
- [The Thin Orchestrator: How We Made Our AI Agents More Reliable by Giving the Router Less to Do](../../sources/articles/engineering.fb.com-2026-10-19-ml-applications-thin-orchestrator-ai-agent-archite-5a55e9.md), grade C
- [Evidence from scaling agents at Anthropic](../../sources/articles/anthropic.com-institute-scaling-agents-0b9581.md), grade C
- [The political economy of multi-agent governance](../../sources/articles/anthropic.com-research-multi-agent-governance-158b1c.md), grade C
- [When and Why Does Multi-Agent Debate Fail and Does It Really Underperform?](../../sources/papers/2510.20963.md), grade A
- [Single-agent or Multi-agent Systems? Why Not Both?](../../sources/papers/2505.18286.md), grade B
- [Engineering Sustainable Agents: A Systematic Comparison of Agentic LLMs for Developer Workflows](../../sources/papers/2610.03010.md), grade B
- [When "Must" Becomes "Maybe": Erosion of Workflow Constraints in LLM Agent Handoffs](../../sources/papers/2608.24569.md), grade B
- [On the Resilience of LLM-Based Multi-Agent Collaboration with Faulty Agents](../../sources/papers/2408.00989.md), grade A
- [CooperBench: Why Coding Agents Cannot be Your Teammates Yet](../../sources/papers/2601.13295.md), grade B
- [Teams of LLM Agents can Exploit Zero-Day Vulnerabilities](../../sources/papers/doi.org-10.18653-v1-2026.eacl-long.2-b99af0.md), grade A
- [The Illusion of Multi-Agent Advantage](../../sources/papers/2606.13003.md), grade B
- [Emergent Risks in Generative Multi-Agent Systems](../../sources/papers/2603.27771.md), grade B
- [AgentLeak: A Benchmark for Internal-Channel Privacy Leakage in Multi-Agent LLM Systems](../../sources/papers/doi.org-10.1109-access.2026.3704541-19ee92.md), grade A
- [ProtocolBench: Which LLM MultiAgent Protocol to Choose?](../../sources/papers/2510.17149.md), grade A
- [Emergent social conventions and collective bias in LLM populations](../../sources/papers/doi.org-10.1126-sciadv.adu9368-cff762.md), grade A
- [Multi-Agent Risks from Advanced AI](../../sources/papers/2502.14143.md), grade D
- [Encouraging Divergent Thinking in Large Language Models through Multi-Agent Debate](../../sources/papers/2305.19118.md), grade A
- [Scaling Large Language Model-based Multi-Agent Collaboration](../../sources/papers/2406.07155.md), grade A
- [MultiAgentBench: Evaluating the Collaboration and Competition of LLM agents](../../sources/papers/2503.01935.md), grade A
- [Once the Model Reasons, Multi-Agent Structure Adds Little over Majority Voting](../../sources/papers/2612.47592.md), grade B
- [Curbing Reward Hacking in AI Agent Swarms Performing Knowledge Work: Evidence From Swarms of up to 100,000 Agents](../../sources/papers/2612.49975.md), grade B
