---
status: Partial
confidence: medium
applies_to: "Code that sets up cloud services"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 4
disagreement: "None found"
---
# Language for infrastructure

What to describe cloud services in, so that they can be built again.

## Short answer

Terraform, or its open twin OpenTofu, because it works for every cloud and agents write it about as cleanly as people do. Run at least two security scanners over every change, and let a person read the plan before anything is applied. Valid setup code by an agent is often not safe.

## What is known

- In 2,645 matched pairs, Terraform by agents and by people had weaknesses in upkeep equally often, 10.4% against 10.3%. ([infrastructure pull requests](../../sources/papers/2610.34613.md))
- Changes by agents were about four times larger. Those that named the agent were 8.4 points less likely to be merged. ([infrastructure pull requests](../../sources/papers/2610.34613.md))
- With detailed instructions on security, the best model passed one scanner in 92.5% of cases and another in only 23.1%. ([Terraform security](../../sources/papers/doi.org-10.5753-sbseg.2026.29299-7fac5e.md))
- Amazon lets agents write the rules that approve safe changes to its warehouse networks. Two engineers approve each rule. ([network rules](../../sources/papers/2612.20439.md))
- Agents miss things in a live cloud. With the usual tools they stopped by choice in 70 to 100% of unfinished runs, before they had found every resource. Showing the cloud as folders, with a check before each change, helped every model. ([cloud as files](../../sources/papers/2612.23711.md))

## Approaches compared

| Option | For | Against |
|---|---|---|
| Terraform or OpenTofu | Every cloud, much public code to learn from | Its own language, and a file with the state to look after |
| Pulumi or AWS CDK | Ordinary languages with types and tests | Less public code, and CDK is only for AWS |
| Bicep (Azure), CloudFormation (AWS) | No state file to look after | One cloud only |
| Commands by hand, or by an agent | Quick to try something | Nobody can repeat or review it |

The rows without a link are general knowledge of the languages, and nothing in them was measured for agents.

## Best choice for each type of job

Starting point: **Terraform or OpenTofu**, with two scanners and a person who approves the plan. This choice is also in [best-fit.md](../../best-fit.md).

| If this matters most | Change the starting point like this |
|---|---|
| Only Azure | Bicep |
| Developers who avoid a new language | Pulumi, or CDK on AWS |
| Safety | Give the agent rights to read, and let the pipeline apply the change |

## Practical examples

Nothing yet.

## Open questions

- Do agents write Pulumi or CDK better than Terraform?
- How often does an agent's change to the setup cause an outage?

## Where to look next

- [SWE-InfraBench](https://arxiv.org/abs/2606.05249) tests models on AWS CDK, not read yet.
- [Checkov](https://www.checkov.io/) and [Trivy](https://trivy.dev/) are the two free scanners used in the study.

## Sources

- [Do AI Coding Agents Write Infrastructure as Code Like Humans? An Empirical Study of GitHub Pull Requests](../../sources/papers/2610.34613.md), grade B
- [Security-First Evaluation of Text-to-Terraform: Benchmarking LLMs and SLMs for Secure IaC Generation](../../sources/papers/doi.org-10.5753-sbseg.2026.29299-7fac5e.md), grade A
- [Scaling Fleet-Wide Network Configuration Review with a Deployed Multi-Agent LLM Rule-Authoring System](../../sources/papers/2612.20439.md), grade C
- [CloudFS: An Agent-Native Interface for Cloud Infrastructure Management](../../sources/papers/2612.23711.md), grade B
