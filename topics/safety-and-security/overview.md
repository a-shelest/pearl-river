---
status: Partial
confidence: medium
applies_to: "Agents that read content from outside and can use tools. Mostly about hidden instructions. Other risks have pointers only"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 12
disagreement: "Vendors and the authors of defences report far lower attack rates than independent tests that adapt to the defence"
---
# Safety and security

Attacks on agents, permissions, isolation and safe failure.

## Short answer

Assume that an agent will sometimes obey instructions hidden in what it reads, because every defence that relies on the model has been broken. Limit the damage in ordinary code: give the agent one job and few tools, keep the part that reads untrusted text apart from the part that acts, and check every important action against rules before it runs. No defence is complete. The ones that limit actions have held up best, but few have faced an attacker who knew how they work.

## What is known

### Defences that were tested and broken

- Attackers who knew the defence beat 12 published ones, most of them more than 90% of the time. They covered careful prompts, special training, filters and secret checks. ([the attacker moves second](../../sources/papers/2510.09023.md))
- An earlier study broke eight defences in more than half of the attempts. ([adaptive attacks](../../sources/papers/2503.00061.md))
- Filters look better in fixed tests than they are. One went from 0 to 28% successful attacks once the attacker adapted. ([AutoDojo](../../sources/papers/2606.15057.md))
- Every setup that asked the model to guard a secret leaked it in the end. ([nine defences](../../sources/papers/2604.23887.md))

### Defences that were tested and held up better

- Fixing the steps from the trusted request, and checking where data may go, was the most effective of ten defences. It also cost the most normal usefulness. ([CaMeL](../../sources/papers/2503.18813.md), [AutoDojo](../../sources/papers/2606.15057.md))
- Checking each tool call against rules stopped every attack in a test on a live machine, on one model. ([LivePI](../../sources/papers/2605.17986.md))
- Rules outside the model cut successful attacks from 25.8 to 4.2% in a small independent repeat, at about 15 times the model calls. An attack aimed at it did not do better, but only one was tried. ([repeat of Progent](../../sources/papers/2606.26479.md))
- Splitting a reading agent from an acting agent cut 649 known attacks to 2. Nobody attacked the split design itself. ([OpenClaw split](../../sources/papers/2603.13424.md))
- A fixed check in code on what leaves the system leaked nothing in 15,000 attempts. ([nine defences](../../sources/papers/2604.23887.md))

### Recommended, but not measured

- Six design patterns share one rule: after an agent has read untrusted content, it must not be able to trigger an action that matters. ([design patterns](../../sources/papers/2506.08837.md))

### How big the problem is

- Agents with 2026 models followed hidden instructions in 11 to 30% of cases on a live test machine. Group chat was the worst channel. ([LivePI](../../sources/papers/2605.17986.md))
- In public GitHub projects real attacks are still rare: 43 in about 145 million items from 2026. They target the agents that sort issues, review code and run builds. ([hidden text on GitHub](../../sources/papers/2611.28763.md))
- Vague requests are riskier. When the user leaves the action open, filters let through about half of the attacks. ([AutoDojo](../../sources/papers/2606.15057.md))

### How to read claims about defences

- Most papers test only fixed attacks, and only about a quarter report repeated runs. ([audit of 217 papers](../../sources/papers/2612.00254.md))
- Resisting an instruction by dropping the text can ruin the task. The safest setups lost or changed text in more than a quarter of cases. ([security and fidelity](../../sources/papers/2606.30783.md))

## Approaches compared

| Defence | Tested against an attacker who knew it | Result | Price |
|---|---|---|---|
| Warnings and markers in the prompt | Yes | Broken | Almost none |
| Special training of the model | Yes | Broken, but raises the effort | Can drop text from the task |
| Filters that look for attacks | Yes | Broken, still stops simple attacks | Can block normal work |
| Rules checked before each tool call | In small tests only | Held | Rules to write, and some lost tasks |
| Steps fixed from the trusted request | Yes, by an automated attacker | Best of ten | The largest loss of usefulness |
| Reader and actor kept apart | No | Held against known attacks | A second agent to run |
| A person approves risky actions | Not covered by these sources | Unknown | Human time. See [human oversight](../human-oversight/overview.md) |

The evidence for each row is under What is known.

## Best choice for each type of job

| Job | Default | Choose something else when |
|---|---|---|
| An agent that reads outside content and can act | Few tools, a rule check in code before every action that matters, and reading kept apart from acting | Correctness and security come first: also fix the steps before any outside content is read, and accept that some tasks fail. No private data and no actions that matter: a filter is enough |
| Agents that work on public code projects | Strip HTML comments, give read-only access, and let a person merge | The project accepts text only from trusted members |
| Keeping a secret | Do not put it in the prompt, and check outgoing text in code | There is no good exception |

Confidence is medium that defences inside the model are not enough, where several independent studies agree. It is low for which outside defence is best.

## Practical examples

- A survey of hidden text on GitHub found 19 of 43 attacks aimed at projects of large companies, such as Google, OpenAI and Microsoft. Removing HTML comments stopped all of them in a replay. ([hidden text on GitHub](../../sources/papers/2611.28763.md))

## Open questions

- Do rules outside the model hold against strong attackers who know them?
- How much normal work is lost with the newest models?
- Which permissions do agents need in practice, and who grants them?
- Not covered yet: poisoned tools and skills, isolation (sandboxes), agents that act against their owner's wishes, and attacks across several agents.

## Where to look next

- [OWASP GenAI Security Project](https://genai.owasp.org/) keeps shared names for the risks of agents, with a top 10 list.
- [AgentDojo](https://arxiv.org/abs/2406.13352) is the test that most of these studies use. Its numbers are for fixed attacks.
- [MCP-38](https://arxiv.org/abs/2603.18063) lists the threats to systems that connect tools through MCP. Title read only.
- [SoK: guardrails and real incidents](https://arxiv.org/abs/2612.06023) compares 25 defences with 28 real incidents and lists what no defence covers. Models did its coding without a human check, so use it as a list of leads.

## Sources

- [The Attacker Moves Second: Stronger Adaptive Attacks Bypass Defenses Against LLM Jailbreaks and Prompt Injections](../../sources/papers/2510.09023.md), grade B
- [Adaptive Attacks Break Defenses Against Indirect Prompt Injection Attacks on LLM Agents](../../sources/papers/2503.00061.md), grade B
- [AutoDojo: A Generative Benchmark for Evaluating Prompt Injection Defenses in LLM Agents](../../sources/papers/2606.15057.md), grade B
- [Evaluation of Prompt Injection Defenses in Large Language Models](../../sources/papers/2604.23887.md), grade C
- [Defeating Prompt Injections by Design](../../sources/papers/2503.18813.md), grade B
- [LivePI: More Realistic Benchmarking of Agents Against Indirect Prompt Injection](../../sources/papers/2605.17986.md), grade B
- [Adaptive Evaluation of Out-of-Band Defenses Against Prompt Injection in LLM Agents](../../sources/papers/2606.26479.md), grade C
- [Agent Privilege Separation in OpenClaw: A Structural Defense Against Prompt Injection](../../sources/papers/2603.13424.md), grade C
- [Design Patterns for Securing LLM Agents against Prompt Injections](../../sources/papers/2506.08837.md), grade B
- [Who Is Prompt-Injecting Coding Agents? An Empirical Study of Hidden AI-Directed Text on GitHub](../../sources/papers/2611.28763.md), grade B
- [What Do Evaluations of LLM Defenses Report? An Audit of Papers on Jailbreak and Prompt Injection Defenses](../../sources/papers/2612.00254.md), grade B
- [Security--Fidelity Tradeoffs: The Hidden Cost of Prompt Injection Defense](../../sources/papers/2606.30783.md), grade B
