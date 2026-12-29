---
status: Partial
confidence: medium
applies_to: "Work of security teams: alarms, weaknesses and repairs, up to the end of 2026"
disagreement: "How safely alarms can be closed without a person"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 14
---
# Cybersecurity

Where agents help the people who defend systems, and what has been measured. How to protect your own agents is on [safety and security](../../topics/safety-and-security/overview.md).

## Short answer

Agents help security teams most by putting the dangerous items first and giving the reason. In a trial with chance groups, analysts with an agent found 3.1 to 6.5 times as many real attacks for each minute. But people rarely catch what the agent wrongly calls harmless. Do not let a model close alarms alone, because it may throw away a third of the real attacks. Agents also find real weaknesses in large programs, when each finding is proven by running it.

## What is known

### Alarms and reports

- Analysts who sorted reported emails with Microsoft's agent found 3.1 to 6.5 times as many real attacks for each minute, mostly because they did not see the emails that the agent called harmless. They checked its warnings. But when it called an attack harmless they missed 46% of these, against 17% without the agent. ([trial with phishing reports](../../sources/papers/2511.13860.md))
- Models that closed alarms alone removed 90% of the false ones and 31 to 44% of the real attacks. With fixed rules that decide first what the model may close, it hid none of 25 and 4 of 23 attacks in two tests. All of this was in a simulated company, and 39% of the attacks never came through at all, mostly new kinds. ([alarms closed without a person](../../sources/papers/2611.33470.md))
- With one hard rule against missed attacks and corrections by analysts, a system missed nothing in three of four settings. In the fourth it missed about a fifth. ([closing alarms without missing attacks](../../sources/papers/2609.32516.md))
- More computing does not help. A second look by the same agent mostly replaced a right decision. The best way of working for one model was the worst for another. ([sorting security alarms](../../sources/papers/2612.08243.md))

### Finding weaknesses

- On a real university network an agent came second among ten professionals and other agents. It cost less, but raised more false alarms. ([agents beside professional testers](../../sources/papers/2512.09882.md))
- A chain of agents found 203 unknown weaknesses in open-source software. ([203 weaknesses found in Singapore](../../sources/papers/2604.17860.md))
- Another, which is part of the Windows pipeline, found weaknesses with 266 official numbers. Searching 225 files that were known to hold holes cost about 4,700 dollars. ([weaknesses in Windows and Linux](../../sources/papers/2612.04546.md))
- For known weaknesses in packages the best models judged 88 to 89% rightly whether they matter for a project. ([does a weak package matter?](../../sources/papers/2609.08040.md))
- The strongest models of spring 2026 turned 157 and 120 of 898 known weaknesses into working attacks, with the usual protections and the makers' filters switched off. With the protections on, 45 and 21 of these still worked. A year earlier agents managed 13% of another, smaller set. ([ExploitGym](../../sources/papers/2605.11086.md), [CVE-Bench](../../sources/papers/2503.17332.md))
- In a test with 1,507 known weaknesses the best agents of 2025 could repeat about 20%. In August 2026 a system reached 91%. ([CyberGym](../../sources/papers/2506.02548.md), [weaknesses in Windows and Linux](../../sources/papers/2612.04546.md))
- A planner with specialists used unknown weaknesses twice as often as one agent in five tries, on only 14 cases. A second test points the same way: 13% against 2.5% of 40 cases. ([CVE-Bench](../../sources/papers/2503.17332.md), [teams that find new holes](../../sources/papers/doi.org-10.18653-v1-2026.eacl-long.2-b99af0.md))

### Repairing

- Usual tests count 1.83 times too many repairs as solved. Many only stop the crash. ([repairs that only hide the crash](../../sources/papers/2609.04075.md))
- For missing checks of rights the best agent repaired 78.99% of 46 cases. The same model with two simple aids, opening files and seeing whether its change fits, came to 75%. ([repairing missing access checks](../../sources/papers/2610.34290.md))

## Approaches compared

| Who decides on an alarm | Result |
|---|---|
| A person, with items ordered and explained by an agent | Faster and more often right, in a trial |
| The model alone | Few false alarms left, but 31 to 44% of attacks lost |
| Fixed rules first, then the model, then a person for the rest | Best supported design, but no trial compares all three |

## Best choice for each type of job

These defaults are also in [best-fit.md](../../best-fit.md).

| Job | Default | Choose something else when |
|---|---|---|
| Sorting alarms and reports | The agent orders and explains, fixed rules say what may be closed, and people decide the rest. They also see a sample of the closed ones, without the agent's opinion | Many harmless alarms of one known kind: a fixed rule, tested against old attacks |
| Finding weaknesses in your own code | A chain of agents that ends with a proof by running the code | Small programs: a scanner and one review by a strong model |

Confidence is medium. Microsoft ran the trial on its own product, but independent tests agree that a model should not close alarms alone.

## Practical examples

- Use in a pipeline: see the Windows case above, and [security in the development process](../../practice/process/security.md).

## Open questions

- How often do attackers fool such agents in daily use?
- What does one proven weakness cost to find?
- Do agents help attackers more than defenders?

## Where to look next

- [OSS-CRS](https://arxiv.org/abs/2603.08566) makes the open systems from the contest of the American research agency DARPA usable on ordinary projects. Abstract read only.
- [Overview of security tests for agents](https://arxiv.org/abs/2612.06948) lists the public tests. Title read only.
- [CORTEX](https://arxiv.org/abs/2510.00311) shares data from real investigations of alarms. Abstract read only.

## Sources

- [Randomized Controlled Trials for Phishing Triage Agent](../../sources/papers/2511.13860.md), grade C
- [Dynamic Reasoning in Next-Gen Detection and Response: An Empirical Study of LLM Triage, Reinforcement Tuning, and Adversarial Evasion](../../sources/papers/2611.33470.md), grade B
- [REFINE: A Resilient Evolution Framework for Intelligent Enterprise Alert Triage in Security Operations Centers](../../sources/papers/2609.32516.md), grade B
- [Benchmarking LLM Agents for SOC Alert Triage: Performance and Failure Modes](../../sources/papers/2612.08243.md), grade B
- [Comparing AI Agents to Cybersecurity Professionals in Real-World Penetration Testing](../../sources/papers/2512.09882.md), grade B
- [TitanCA: Lessons from Orchestrating LLM Agents to Discover 100+ CVEs](../../sources/papers/2604.17860.md), grade B
- [Hyenas: Scalable Repository-Wide Vulnerability Discovery with Coordinated Agents](../../sources/papers/2612.04546.md), grade B
- [VEX-Bench: Benchmarking LLM Agents for Assessing Exploitability of Software Supply Chain Vulnerabilities](../../sources/papers/2609.08040.md), grade B
- [PatchBench: Evaluating AI Agents for Vulnerability Patching](../../sources/papers/2609.04075.md), grade B
- [Repairing Broken Access Control in Web Applications with LLMs: An Empirical Benchmark Study](../../sources/papers/2610.34290.md), grade B
- [ExploitGym: Can AI Agents Turn Security Vulnerabilities into Real Attacks?](../../sources/papers/2605.11086.md), grade B
- [CVE-Bench: A Benchmark for AI Agents' Ability to Exploit Real-World Web Application Vulnerabilities](../../sources/papers/2503.17332.md), grade A
- [CyberGym: Evaluating AI Agents' Real-World Cybersecurity Capabilities at Scale](../../sources/papers/2506.02548.md), grade A
- [Teams of LLM Agents can Exploit Zero-Day Vulnerabilities](../../sources/papers/doi.org-10.18653-v1-2026.eacl-long.2-b99af0.md), grade A
