# Research agenda for agentic software engineering

The long-term list of what we want to find out about building software with agents. [Our mission](mission.md) says why. Every line is a **proposed hypothesis from the user requirements, and not a finding**.

- **How it is used:** at most ten [hypotheses](hypotheses/index.md) are active at once. The weekly learning review picks the next ones, splits or rewords them, judges them and comes back to old ones as evidence arrives.
- **What it is not:** it does not replace the wider [knowledge base](coverage.md), which covers agentic AI in every field.
- **The null hypothesis for every line:** existing practice stays equally good or better when agents do the work.

## About agents, or good practice for everybody? (proposed)

[The central hypothesis](hypotheses/central-hypothesis.md) asks where the best choice is *different* with agents. So each line has a mark:

| Mark | Meaning | What to test |
|---|---|---|
| **Agents** | There is a reason why the best choice may differ from the one for people | Is it better than what teams of people normally do? |
| **Both** | As worded, it probably helps people too. A good result alone would not show that anything has changed | Is the gain so much larger or smaller with agents that the best choice changes? |

"Both" does not mean unimportant. These lines still improve the advice.

## The 22 hypotheses

"So far" is what our notes say today. Most of them rest on summaries, so it is a starting point and not a result.

### Deciding what to build

| # | Dimension | Hypothesis | Measured by | So far |
|---|---|---|---|---|
| 1 | Requirements. **Agents:** they guess where a person would ask | Specifications that can be run as tests leave less room for misunderstanding | Share accepted, rework, questions to people | Leans for. Showing small example tests first made the first answer right far more often, with a made-up user and in a trial with 15 people. ([tests to make the wish clear](sources/papers/doi.org-10.1109-tse.2024.3428972-086108.md)) |
| 2 | Methodology. **Agents:** direct requests in place of a process are new | Working from a specification gives more reliable results than direct requests | Accepted at the first try, delivery time, total cost | Disputed. The largest comparison found no fewer bugs and no less rework among tasks of equal risk, but most of its specifications were links to an issue. ([do specifications prevent bugs](sources/papers/doi.org-10.2139-ssrn.6515898-5c5fb6.md)) The full text at the start beat the same text bit by bit in 30 of 40 builds. ([full text or bit by bit](sources/papers/2603.17104.md)) A few checked portions beat the full text at once with all 12 models of another test. ([requests that change](sources/papers/2610.35488.md)) In one company's test of 50 tasks a guided process helped with features and changes to three or more files, and not with repairs. ([four processes and a direct request](sources/articles/uvik.net-blog-spec-driven-development-benchmark-e6acdc.md)) |
| 3 | Task size. **Both** | Small tasks that can be checked one by one beat large ones | Share finished, integration failures, coordination effort | Leans for. Rejected changes by agents were larger. ([failed pull requests](sources/papers/2601.15195.md)) |
| 4 | Project management. **Agents:** much of the planning serves communication between people | Light coordination by dependencies can beat sprints in projects led by agents | Predictability, throughput, administrative effort | Thin. One team dropped sprints and finished early by its own count, without a control. ([insurance platform](sources/papers/2612.15607.md)) |

### Building it

| # | Dimension | Hypothesis | Measured by | So far |
|---|---|---|---|---|
| 5 | Languages. **Both** | Stronger guarantees before the program runs make code by agents more correct | Pass@1 (right at the first try), defects, rounds of correction, token cost | Mixed. Python leads several tests, and checks by the compiler helped in others. ([languages for web services](practice/languages/web-apis.md)) |
| 6 | Architecture. **Both** | Clear borders between modules reduce unintended changes | Regressions, context used, integration failures | Open. No sound study compared the structures for agents. One open test exists, but agents grade themselves in it. ([architecture](practice/process/architecture.md)) |
| 7 | Tooling. **Agents:** editors have long given people this, while agents mostly search text | Finding and editing code by its structure makes agents more efficient | Time to finish, token cost, correctness | Leans for on cost: 10 to 30% less when the structure is part of the search results. As extra tools it cost more or solved fewer tasks. Correctness stayed about the same. ([symbols in search results](sources/papers/2612.29124.md)) |
| 8 | Code reuse. **Agents:** writing code again has become cheap | Making a small part anew can cost less than maintaining a complex shared one | Cost over its life, duplication, upkeep | Open. It works once, and nobody has shown that it works again and again. ([disposable code](sources/papers/2611.04383.md)) |
| 9 | Data access. **Agents** | Mixing structured search with search by meaning helps agents reach an application's knowledge, for some kinds of work | Accuracy of what is found, waiting time, consistency, cost | Leans for. Word search and search by meaning together did better than fixed designs, though most of the gain came from letting the agent search again. ([three search tools](sources/papers/2602.03442.md)) |
| 10 | Protocols. **Agents** | Standard interfaces to tools, such as MCP, make it less work to connect agents | Time to connect, tool errors, extra tokens | Thin. One comparison, from reading and not measuring. ([MCP or typed commands](sources/papers/2610.30157.md)) |

### Organising the agents

| # | Dimension | Hypothesis | Measured by | So far |
|---|---|---|---|---|
| 11 | Orchestration. **Agents** | Specialist agents beat general ones when a task is complex enough | Quality, waiting time, cost, coordination effort | Leans against. Teams did 0.3% worse than one agent on average, with a wide spread: up to 80.8% better where work splits well. ([260 combinations](sources/papers/2512.08296.md)) |
| 12 | Working in parallel. **Agents:** one more agent costs far less than one more person | Agents in parallel deliver faster, up to a limit that can be measured | Throughput, merge conflicts, rework | Leans against for one program: 1 to 5 points more at up to 3.8 times the cost. ([helpers in parallel](sources/papers/2611.33893.md)) One pair of changes in five clashes. ([clashing changes](sources/papers/2607.04697.md)) Nobody has measured delivery time against the number of agents |
| 13 | Documentation. **Agents:** they start each session without knowing the project | Documents with a clear structure, written for agents, improve their work and help them pick it up again | Context tokens, tasks solved, time to get started | Disputed. Instruction files did not raise solved tasks, and cost 20 to 23% more. ([test of AGENTS.md](sources/papers/2602.11988.md)) A second test found no effect either. ([do instruction files help](sources/papers/2607.27250.md)) Projects with such files lost less quality. ([a few pages of Markdown](sources/papers/2608.25241.md)) |
| 14 | Project memory. **Agents:** people remember yesterday | A lasting, structured memory of the project gives continuity across sessions and vendors | Time to recover context, work done twice, tasks solved | Leans against structure. Plain search in the raw history, with a second round, beat all 11 memory systems on one test. ([memory tax](sources/papers/2610.34073.md)) |

### Checking and releasing

| # | Dimension | Hypothesis | Measured by | So far |
|---|---|---|---|---|
| 15 | Testing. **Both** | Acceptance tests written before the code make it more correct | Defects that escape, share accepted, rounds of repair | Leans for: 15.5 to 23.7 points better with a strong model. A weak tester did harm. ([tests first](sources/papers/2605.17242.md)) |
| 16 | Quality gates. **Agents:** they write faster than people can review | Checks by fixed rules can replace part of the review by agents and people | Defects found, false alarms, review time | Open. A warning from small made-up projects: 13.3% of results passed every test and still broke the structure. ([structure that lasts](sources/papers/2603.27745.md)) |
| 17 | Security. **Both** | Automatic security checks together with a specialist review leave fewer holes | Holes found, holes missed, cost of repair | Open for the two together. As reviewers, leading models found 32.5 to 78.1% of holes. False alarms were not measured. ([security review of real commits](sources/papers/2610.33509.md)) |
| 18 | Human oversight. **Both** | Stopping for a person by risk beats asking for approval every time | People's time, defects, delivery speed | Leans for. People refused only about 3.5% of requests to change a file. ([who is watching](sources/papers/2612.36092.md)) |
| 19 | CI/CD. **Both** | Automatic checks on every change make integration and release less work | How often releases happen, how many fail, time to recover | Leans for, from surveys of teams of people. ([DORA](sources/articles/dora.dev-capabilities-continuous-delivery-6a600d.md)) |

### Running and keeping it

| # | Dimension | Hypothesis | Measured by | So far |
|---|---|---|---|---|
| 20 | Infrastructure. **Both** | Simpler platforms beat Kubernetes below a certain complexity | Time to deploy, reliability, effort to operate | Thin. Suppliers advise it, and no independent comparison was found. ([containers](practice/cloud/containers-and-kubernetes.md)) |
| 21 | Maintenance. **Agents:** constant upkeep was too expensive for people | Steady gardening by agents lowers technical debt | Complexity over time, age of dependencies, regressions | Mixed. Without a limit, agents rewrote up to 31 times the size of the original in small programs. The effect was weaker in complete projects. ([endless tidying](sources/papers/2610.36346.md)) |
| 22 | Self-healing. **Agents** | Repairs by an agent within firm limits recover better than fixed automation alone | Time to recover, repairs that worked, harmful actions | Open. One agent named the exact cause of 41% of alarms and misled in 4%. ([WhatsApp's operations agent](sources/papers/2612.21445.md)) It was not compared with fixed automation |

## The first three, made precise

A good result must come from the thing we changed, and not from something that came with it.

| Dimension | Compare | Keep apart from |
|---|---|---|
| **Languages** | Strictness of types within one language: Python with and without a type checker, and TypeScript loose and strict. Comparing languages is a separate step, because TypeScript and Rust guarantee very different things | How popular the language is, how well the model knows it, how mature its libraries are, and how fast it compiles |
| **Architecture** | One application without clear structure, one application with strict modules, and separate services. The first pair tests structure, and the second pair tests distribution. Modules do not need services | Size and purpose of the application, and how it is deployed |
| **Tooling** | Plain text, messages from a [language server](glossary.md#language-server), editing by [syntax tree](glossary.md#syntax-tree), and both together. Testing all four shows the effect of each and of the combination | Model, prompts and tasks. The effort to set up and run the tool counts as a cost |

We are equally ready to find that Python beats Rust, that one modular application beats services, or that plain files beat clever tools.

One more idea for tooling came from our notes **(proposed)**: agents may repair more with long, complete error messages, while people are served better by short ones. In one very preliminary test a small model repaired 53% of planted mistakes with full messages and 42% with minimal ones. ([detail in error messages](sources/papers/2606.01522.md))

## Where to start (proposed)

| Order | Line | Why |
|---|---|---|
| 1 | 7, tooling | Many small tasks on existing code, both options on the same tasks. The cheapest way to a clear answer |
| 2 | 2, specification or direct request | It is already the [first sample](docs/superpowers/specs/2026-12-27-first-samples.md), and builds the application that later tests need |
| 3 | 13 and 14, documentation and project memory | Clearly about agents, and our notes disagree with the common advice. It needs a project with some history, so it comes after the first sample |

The reading for each one comes first, on agents and on teams of people.
