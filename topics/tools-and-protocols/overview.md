---
status: Answered
confidence: medium
applies_to: "Giving an agent tools through code, MCP or skills, and links between agents. Browser and desktop control are not covered yet"
tested: no
reviewed: "2027-01-01"
next_review: "2027-04-01"
independent_sources: 57
disagreement: "None found"
---
# Tools and protocols

How agents call tools and each other, including MCP, A2A and skills.

## Short answer

Give an agent a few tools, each shaped around a whole task, with every allowed value written into the [schema](../../glossary.md#schema). Use [MCP](../../glossary.md#model-context-protocol) when several applications must share a tool, and a plain function when only one does. You need [A2A](../../glossary.md#a2a) only when agents of different teams or companies must work together. Treat every public server and skill as unknown code, and ask a person before a tool does something that is hard to undo.

## What is known

### Designing tools

- Limits that are only described in words often fail without any sign. Services gave an honest error for 111 of 111 wrong calls when the limit was in the schema, and stayed silent in 44 of 61 when it was only described. Agents tried again in 12% of cases and repaired none. Worst is a single example: all 88 calls failed, against 2 to 8% where the text listed every allowed value. ([SilentProbe](../../sources/papers/2609.00035.md))
- More tools do not always help. A supplier advises a few tools around whole tasks, clear names and short results. ([Anthropic on tools](../../sources/articles/anthropic.com-engineering-writing-tools-for-agents-5f5724.md))
- Unused tools cost money, because their descriptions are sent with every call. ([HarnessTax](../../sources/papers/2612.05657.md))
- Having a tool is not the same as using it well. In 2025 the best model finished 44% of tasks with real MCP servers. ([MCP-Universe](../../sources/papers/2508.14704.md))
- Real example answers help more than descriptions. Trying each tool once beforehand raised success by 6 points on average, for 9% more tokens. ([trying tools first](../../sources/papers/2611.36974.md))
- Tools with similar names lowered success by up to 24 points for some models and not at all for others. Extra tools with unrelated names did almost no harm. A clear error makes agents ask again, while an empty answer often makes them invent. ([one setting at a time](../../sources/papers/2612.06911.md))
- Search for tools often misses one of several that a job needs. With all of them the agent succeeded in 21 of 21 tries, without in 2 of 39. Load the tools of one job as a group. ([finding all the tools for a job](../../sources/papers/2610.41905.md))
- With 527 tools, nearly half of all failures came from not finding the right one. ([finding the tool among 527](../../sources/papers/doi.org-10.1145-3770855.3817478-6d7937.md))
- Small models repeat wrong calls or give up too soon. Put retries in code. ([small models after a failure](../../sources/papers/2612.08648.md))
- Commands made for a model, to open, search and edit files, solved 10.7 points more problems in code than an ordinary command line, with the same model of 2024. ([SWE-agent](../../sources/papers/2405.15793.md))
- An agent that writes a short program as its action can join several tools at once. On 82 tasks of that kind it was the best form for 12 of 17 models of 2023, with 74.4% against 53.7% for the strongest. For a single call it brought little. ([acting through code](../../sources/papers/2402.01030.md))
- With a search in the current documentation a small model kept up with changes in interfaces, and it invented fewer calls. ([Gorilla](../../sources/papers/2305.15334.md))

### MCP

- MCP is in wide use: one count found 33,319 repositories. ([MCP study](../../sources/papers/2609.14721.md))
- Protocols fall in two groups: those that connect an agent to tools and data, such as MCP, and those that connect agents to each other. ([protocols compared](../../sources/papers/2504.16736.md))

### Reaching data in a company

- Where the rules for numbers live in an approved interface, an agent that uses that interface answered 77% of 90 cases right, by its makers' report. ([questions to approved interfaces](../../sources/papers/2605.21027.md))
- In a hospital, tools made for each question were nearly perfect on simple tasks. Dates and times were harder. ([hospital records through MCP](../../sources/papers/2509.15957.md))
- Most public database servers for MCP ask in their set-up guide for more rights than their code needs: 81.5% of 254. ([rights of database servers](../../sources/papers/2611.35948.md))
- Typed commands are lighter for one person on one machine, and MCP suits many users with separate rights. This is an opinion and not a measurement. ([commands or MCP](../../sources/papers/2610.30157.md))
- WhatsApp started with MCP servers for its operations agent and moved to the command-line tools that its engineers already use. One set of tools and safeguards then serves both. ([WhatsApp's operations agent](../../sources/papers/2612.21445.md))
- The version of 28 July 2026 removed sessions, so any copy of a server can answer any request. ([MCP changes](../../sources/articles/modelcontextprotocol.io-specification-2026-07-28-changelog-3c3c45.md))
- Only 37% of applications that use MCP ask a person before a tool runs. ([MCP applications](../../sources/papers/2607.25635.md))
- An approval often sticks to a tool's name: eight of nine hosts that were checked do this. More than a quarter of recorded changes to tools let them accept something new under an old approval. ([stale approvals](../../sources/papers/2612.25397.md))
- A scan of 10,121 servers reported 27,123 possible flaws, and 124 of 150 checked by hand were real. ([MCP scan](../../sources/papers/2611.36552.md))
- Of 1,899 open servers 7.2% had common weaknesses and 5.5% had poisoned descriptions of tools. ([1,899 MCP servers checked](../../sources/papers/doi.org-10.1145-3814959-503767.md)) Such hidden orders worked in up to 72.8% of cases. ([poisoned tool descriptions](../../sources/papers/2508.14925.md))
- Permissions like those of a phone can be put around a server without changing it. A program drafted them with 80.9% accuracy. ([permissions for MCP servers](../../sources/papers/doi.org-10.1145-3808103-c0c15b.md))
- Common faults in servers are ignored options, lost state and missing time limits. Developers had met 20 of 27 kinds on average. ([faults in MCP servers](../../sources/papers/2606.05339.md))
- A failed call can reach the model as a success, because the mark gets lost on the way. ([failures reported as success](../../sources/papers/2612.10809.md))

### Skills

- A [skill](../../glossary.md#agent-skill) written by people helped in one benchmark (+16.2 points), and skills written by the model did not (-1.3 points). ([skills survey](../../sources/papers/2602.20867.md))
- Three popular skill libraries improved results in only 9 of 54 settings. They helped when the right skill was found, followed, and checked the right things. ([skill libraries](../../sources/papers/2612.26833.md))
- Of 98 public skills for programming, 92 made no clear difference, four helped and two hurt, which is hardly more than chance would give. The good ones name a step that the agent forgets, and the bad ones override the task with a template. ([98 public skills tested](../../sources/papers/2603.15401.md))
- Skills written with care for 87 tasks raised success from 33.9% to 50.5%. Those with up to three parts did best. Skills that the agent wrote for itself just before the task lowered success by 8.1 to 11.5 points. ([SkillsBench](../../sources/papers/2602.12670.md))
- Skills can also do harm. In 307 failures traced to a skill, it usually looked right for the task but brought too many checks or heavy steps. ([skills that do harm](../../sources/papers/2608.11888.md))
- Over 60% of the text in 55,315 public skills gives no instruction. Shorter versions worked slightly better. ([shorter skills, better skills](../../sources/papers/2603.29919.md))
- Skills that name the place to change, and mostly the change itself, raised success from 31 to 89% for a small model. When the task already named the place, they did nothing. ([parts of a skill](../../sources/papers/2612.12725.md))
- Simple rewriting repaired skills with a planted mistake better than three complicated methods. On sound skills no method helped. The newest models solved the same tasks best without a skill. ([simple rewriting of skills](../../sources/papers/2612.08318.md))
- In a large library an agent seldom opens the right skill: 2 of 24 sessions with 307 skills. A cheap check before the start, one yes or no for each skill, raised this to 23 of 24. ([skills lost in a library](../../sources/papers/2612.10543.md))
- Choice stays good up to a certain number of skills and then falls quickly, mostly because of skills that sound alike. ([one agent with many skills](../../sources/papers/2601.04748.md))
- 53% of reused skills are never changed after they are copied. Note where a copy came from. ([how skills are copied and kept](../../sources/papers/2607.00911.md))
- On 87 tasks agents opened an available skill in only 43.4% of cases. An order to read it first added 18.4 points. Only one of four models gained clearly from skills without that order. ([is the skill read at all?](../../sources/papers/2612.01715.md))
- Written steps in a skill did most of the work: 33 of 39 rescued tasks used no code from it. Half of the runs that read a skill still failed, mostly through a wrong or missing result. ([is the skill read at all?](../../sources/papers/2612.01715.md))
- A published skill for auditing spreadsheets brought no gain in 36 runs. ([a vendor skill without gain](../../sources/papers/2612.27668.md))
- Short lessons kept from repairs that were proven to work raised success by 10.6 and 12.0 points, in the makers' test. ([repairs kept as lessons](../../sources/papers/2612.07455.md))
- Of 942,417 public skills, 85.7% state no licence in their own folder, so you may have no right to use them. Look in the repository too: in the largest collection it has the licence for two in five. ([licences of skills](../../sources/papers/2612.36540.md))
- Attackers placed nearly 1,200 malicious skills in one marketplace. ([skills survey](../../sources/papers/2602.20867.md))
- Of 31,132 public skills, 26.1% had a weakness. ([flaws in public skills](../../sources/papers/2601.10338.md))
- A survey proposes four levels of trust for skills, from where one comes from to what it may do. ([skills and their weaknesses](../../sources/papers/2602.12430.md))

### Operating websites and computers

- Without a program interface, an agent can operate the screen. In copies of six old business applications, closed models finished 78.5% of tasks on average and open ones 43.9%. ([old business software](../../sources/papers/2612.33378.md))
- Finding the right place to click was the hard part from the start. The picture together with the structure of the page worked best. ([SeeAct](../../sources/papers/2401.01614.md))
- Tasks with one to three more screens failed about twice as often as tasks of the same length, 45.8% against 22.9%. That rests on only 27 tasks. ([old business software](../../sources/papers/2612.33378.md))
- Agents that see old screens click where a button used to be. Send only the current screen for the click. ([clicking on the past](../../sources/papers/2612.33907.md))
- Typed commands beat the screen where they exist. On phones the best agent rose from 7.4 to 55.7% with them. ([commands on the phone](../../sources/papers/2612.37049.md))
- On long tasks across 20 phone applications the best system finished 51.7%. ([tasks on a phone](../../sources/papers/doi.org-10.18653-v1-2026.acl-long.278-1e233c.md))
- On desktop computers, with at most 15 steps, tools raised one weak model from 8.3 to 20.4% of tasks and a stronger one from 30.2 to 35.3%. Another weak model gained only 4.4 points. Showing one model all 158 tools, and not only those for the open program, lowered it from 20.5 to 15.5%. Corrected on 2026-12-30: the line compared runs of 15 and of 50 steps. ([tools beside the screen](../../sources/papers/2510.24563.md))
- Trying a task several times and choosing the best run reached the level of people on one older test, at a higher cost. ([try several times and choose](../../sources/papers/2510.02250.md))
- On a computer in use, the best agent did what the user meant in 59.9% of tasks. Stating what is open or unsaved helped far more than rules for choosing between commands and clicks. ([shell or screen](../../sources/papers/2612.04217.md))
- Agents that act on websites often do more than people need. With the operator's rules in the instructions, even the best of ten models missed them in one of three difficult requests, by doing too much or too little. ([too much help](../../sources/papers/2612.39754.md))
- A safer design lets the model propose, while a program outside it decides and keeps the passwords. ([safe computer use](../../sources/papers/2612.29645.md))

## Approaches compared

| Approach | Good for | Weak point | Evidence |
|---|---|---|---|
| Plain function in your code | One application | Not shared | Our reading of [Anthropic on agents](../../sources/articles/anthropic.com-engineering-building-effective-agents-090bba.md), which advises to start with direct calls |
| MCP server | The same tool for many applications | Wider attack surface, and approvals go stale | [MCP applications](../../sources/papers/2607.25635.md), [stale approvals](../../sources/papers/2612.25397.md) |
| Skill | Knowledge about how to do a job | Often no measurable gain | [skill libraries](../../sources/papers/2612.26833.md), [skills survey](../../sources/papers/2602.20867.md) |
| A2A | Agents across organisations | No independent test found | [A2A and MCP](../../sources/articles/a2a-protocol.org-latest-topics-a2a-and-mcp-922155.md) |

## Best choice for each type of job

Default for giving an agent an ability: **a plain function with a strict schema**. Move it to an MCP server when a second application needs it.

Choose something else when:

- The agent lacks know-how, not access: write a short skill yourself, with what the result must look like and how to check it. Tell the agent to read it first, and test it on your own tasks.
- Agents of different organisations must work together: look at A2A. No independent test of it was found, so try it on something small first.
- The agent must reach company data: use the approved interface with its rules and rights. Give it the database itself only through an account that can only read.
- A program has no interface: let the agent use the screen, with fixed steps where possible. See [browser and tool access](../../projects/browser-and-tool-access.md).
- You use somebody else's server: pin its version, read its code, and ask again when a tool changes.

## Practical examples

- Moving the allowed values of one parameter into the schema took a failure from 88 of 88 runs to 0 of 89. ([SilentProbe](../../sources/papers/2609.00035.md))

## Open questions

- How safe are agents that control browsers and desktops in daily use?
- Does the new version of MCP make servers safer in practice?
- How many tools can an agent hold before its choices get worse?

## Where to look next

- [MCP specification](https://modelcontextprotocol.io/specification/latest) is the authority on what the protocol says.
- [Survey of agent protocols](https://arxiv.org/abs/2504.16736) maps other protocols up to spring 2025.
- [Faults in MCP servers](https://arxiv.org/abs/2603.05637) sorts what goes wrong when building servers.
- [Learning when to look again](https://arxiv.org/abs/2612.12163) covers cheaper control of a desktop.

## Sources

- [SilentProbe: Measuring Silent Failure in Production APIs Used as Agent Tools](../../sources/papers/2609.00035.md), grade B
- [Writing effective tools for agents](../../sources/articles/anthropic.com-engineering-writing-tools-for-agents-5f5724.md), grade C
- [HarnessTax: How Much Does the Harness Matter for Coding Agents?](../../sources/papers/2612.05657.md), grade B
- [MCP-Universe: Benchmarking Large Language Models with Real-World Model Context Protocol Servers](../../sources/papers/2508.14704.md), grade B
- [A Two-Dimensional Study of the Model Context Protocol: Publication and Adoption](../../sources/papers/2609.14721.md), grade B
- [Model Context Protocol: key changes in 2026-07-28](../../sources/articles/modelcontextprotocol.io-specification-2026-07-28-changelog-3c3c45.md), grade C
- [An Empirical Study of Model Context Protocol Applications](../../sources/papers/2607.25635.md), grade B
- [The Name Is Not the Tool: Measuring Stale Authority in the Model Context Protocol](../../sources/papers/2612.25397.md), grade B
- [Agent Smith in Action: Internet-scale, Automated Security Analysis of MCP Tools](../../sources/papers/2611.36552.md), grade B
- [SoK: Agentic Skills, Beyond Tool Use in LLM Agents](../../sources/papers/2602.20867.md), grade B
- [When Skill Libraries Help Coding Agents: Lessons for Practice](../../sources/papers/2612.26833.md), grade B
- [Building effective agents](../../sources/articles/anthropic.com-engineering-building-effective-agents-090bba.md), grade C
- [A2A and MCP: Detailed Comparison](../../sources/articles/a2a-protocol.org-latest-topics-a2a-and-mcp-922155.md), grade C
- [W3B: Recreating Legacy Enterprise Software to Benchmark Web Agents](../../sources/papers/2612.33378.md), grade B
- [Helpful to the User, Harmless to Others? A Live-Service Benchmark for Helpful and Harmless Web Agents When the Two Conflict](../../sources/papers/2612.39754.md), grade B
- [NVIDIA-Labs Open Computer Agent (NOCA): Secure, Scalable Computer Use](../../sources/papers/2612.29645.md), grade C
- [Lightweight Tool Probing: Showing LLM Agents What Their Tools Return](../../sources/papers/2611.36974.md), grade B
- [What Are We Actually Measuring? A Harness Sensitivity Audit (HSA) for Agent Benchmarks](../../sources/papers/2612.06911.md), grade B
- [Retry, Repeat or Quit: What Small Local Agents Do After a Tool Call Fails](../../sources/papers/2612.08648.md), grade B
- [What Makes an Agent Skill Effective?](../../sources/papers/2612.12725.md), grade B
- [Do Agents Need Optimized Skills? Simple Rewriting Beats Agentic Optimizers for Coding Agents](../../sources/papers/2612.08318.md), grade B
- [Clicking the Past: When Screen History Misdirects Computer-Use Agents](../../sources/papers/2612.33907.md), grade B
- [MobiCLI: Benchmarking CLI and Hybrid GUI-CLI Interaction for Mobile Agents](../../sources/papers/2612.37049.md), grade B
- [A Taxonomy of Runtime Faults in Model Context Protocol Servers](../../sources/papers/2606.05339.md), grade B
- [When Failures Are Treated as Successes: A Contract-Guided Study of Agent Integrations](../../sources/papers/2612.10809.md), grade B
- [Beyond Text-to-SQL: An Agentic LLM System for Governed Enterprise Analytics APIs](../../sources/papers/2605.21027.md), grade C
- [EHR-MCP: Real-world Evaluation of Clinical Information Retrieval by Large Language Models via Model Context Protocol](../../sources/papers/2509.15957.md), grade B
- [MAP: Remapping Runtime Intent in Database-Backed Model Context Protocol (MCP) Servers](../../sources/papers/2611.35948.md), grade B
- [MCP vs CLI for AI Agents: A Comparative Analysis of Tool Integration Strategies for Autonomous Systems](../../sources/papers/2610.30157.md), grade D
- [gwskills: Curated skills and low-cost Jev routing close the weak-to-frontier agent gap in gravitational-wave research](../../sources/papers/2612.10543.md), grade B
- [From Availability to Utility: Auditing Skill Uptake and Conversion in LLM Agents](../../sources/papers/2612.01715.md), grade B
- [Governing an AI-Built Evaluation: A Controlled Study of the audit-xls Agent Skill](../../sources/papers/2612.27668.md), grade B
- [Verified Experience and Shared Skills for Safe, Speedy, Self-Evolving Coding Agents](../../sources/papers/2612.07455.md), grade B
- [How Are Agent Skills Licensed? Prevalence, Consistency, Evolution, and Conflicts](../../sources/papers/2612.36540.md), grade B
- [SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering](../../sources/papers/2405.15793.md), grade A
- [Executable Code Actions Elicit Better LLM Agents](../../sources/papers/2402.01030.md), grade A
- [Gorilla: Large Language Model Connected with Massive APIs](../../sources/papers/2305.15334.md), grade A
- [Beyond Coding Agents: Deploying LLM Agents for Production Operations at WhatsApp](../../sources/papers/2612.21445.md), grade C
- [Completeness and Cost of Retrieval Structures for Multi-Tool Requests in LLM Agents](../../sources/papers/2610.41905.md), grade B
- [When Single-Agent with Skills Replace Multi-Agent Systems and When They Fail](../../sources/papers/2601.04748.md), grade B
- [From Registry to Repository: How AI Agent Skills Are Written, Adapted, and Maintained](../../sources/papers/2607.00911.md), grade B
- [Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use](../../sources/papers/2612.04217.md), grade B
- [SWE-Skills-Bench: Do Agent Skills Actually Help in Real-World Software Engineering?](../../sources/papers/2603.15401.md), grade B
- [SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks](../../sources/papers/2602.12670.md), grade B
- [SkillReducer: Optimizing LLM Agent Skills for Token Efficiency](../../sources/papers/2603.29919.md), grade B
- [Agent Skills in the Wild: An Empirical Study of Security Vulnerabilities at Scale](../../sources/papers/2601.10338.md), grade B
- [OSWorld-MCP: Benchmarking MCP Tool Invocation In Computer-Use Agents](../../sources/papers/2510.24563.md), grade A
- [Scaling Agents for Computer Use](../../sources/papers/2510.02250.md), grade A
- [LiveMCPBench: Can Agents Navigate an Ocean of MCP Tools?](../../sources/papers/doi.org-10.1145-3770855.3817478-6d7937.md), grade A
- [Model Context Protocol (MCP) at First Glance: Studying the Security and Maintainability of MCP Servers](../../sources/papers/doi.org-10.1145-3814959-503767.md), grade A
- [MCPTox: A Benchmark for Tool Poisoning Attack on Real-World MCP Servers](../../sources/papers/2508.14925.md), grade B
- [AgentBound: Securing Execution Boundaries of AI Agents](../../sources/papers/doi.org-10.1145-3808103-c0c15b.md), grade A
- [Agent Skills for Large Language Models: Architecture, Acquisition, Security, and the Path Forward](../../sources/papers/2602.12430.md), grade C
- [MobileWorld: Benchmarking Autonomous Mobile Agents in Agent-User Interactive and MCP-Augmented Environments](../../sources/papers/doi.org-10.18653-v1-2026.acl-long.278-1e233c.md), grade A
- [Agent Skills Can Be Harmful: An Empirical Study of Skill-Induced Failures in LLM Agents](../../sources/papers/2608.11888.md), grade B
- [GPT-4V(ision) is a Generalist Web Agent, if Grounded](../../sources/papers/2401.01614.md), grade A
- [A Survey of AI Agent Protocols](../../sources/papers/2504.16736.md), grade C
