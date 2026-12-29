---
status: Partial
confidence: medium
applies_to: "Code that sets up cloud services"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 13
disagreement: "None found"
---
# Language for infrastructure

What to describe cloud services in, so that they can be built again.

## Short answer

Terraform, or its open twin OpenTofu, because it works for every cloud, agents write it about as cleanly as people do, and models did better in it than in two other formats. Write the security rules into the request, run a strict security scanner over every change, and let a person read the plan before anything is applied. Valid setup code by an agent is often not safe.

## What is known

- In 2,645 matched pairs, Terraform for AWS by agents and by people had weaknesses in upkeep equally often, 10.4% against 10.3%. Security was not measured. New setup code had one in about 39% of cases for both. ([infrastructure pull requests](../../sources/papers/2610.34613.md))
- Changes by agents were about four times larger. Those that the agent opened itself were 8.4 points less likely to be merged, and those sent in by a developer 2.1 points. ([infrastructure pull requests](../../sources/papers/2610.34613.md))
- With detailed instructions on security, the best model passed the scanner Trivy in 92.5% of cases and the stricter Checkov in only 23.1%. Without them it passed 3% and none. Nothing passed Checkov and failed Trivy. Sending the scanner's messages back once raised the best model on Checkov from 8.5 to 20.8%. ([Terraform security](../../sources/papers/doi.org-10.5753-sbseg.2026.29299-7fac5e.md))
- Older models got only 20.8 to 30.2% of setups to deploy at the first try. Feeding back the messages of a real trial run raised this to 54.6 to 91.6%, but only 8.4% met the rules on security. ([settings that really deploy](../../sources/papers/doi.org-10.1145-3797142-3f4299.md))
- Repairs by models looked valid every time, and only 32 to 50% passed a full check at the first try. With the results of the check given back it was 68 to 92%. ([repairs of cloud setup code](../../sources/papers/2609.28488.md))
- Ordered facts about the settings of each service raised right answers from 27.1 to 62.7%. ([facts about cloud settings](../../sources/papers/doi.org-10.1145-3817608-56fc5b.md))
- A small model trained with the messages of checking programs beat much larger ones on two of three tests. Its makers had written those two themselves. ([a small model for Terraform](../../sources/papers/doi.org-10.1145-3786583.3786898-943ab4.md))
- With the same models, Terraform passed the format check most often and matched the wish best. CDK did worst of three formats. ([three formats for setup code](../../sources/papers/2509.05303.md)) In real CDK projects the best model of early 2025 made only 34% of the changes rightly. ([changes to real CDK projects](../../sources/papers/2606.05249.md))
- Changes by hand make the code go stale. An agent that read the cloud's own record of calls wrote them back rightly in 97% of 372 tests, against 71% without that help. ([changes made beside the setup code](../../sources/papers/doi.org-10.1145-3832121-1c6102.md))
- Amazon lets agents write the rules that approve safe changes to its warehouse networks. Two engineers approve each rule. An agent could not replace them, and nobody counted wrong approvals. ([network rules](../../sources/papers/2612.20439.md))
- Agents miss things in a live cloud. With the usual tools they stopped by choice in 70 to 100% of unfinished runs, before they had found every resource. Showing the cloud as folders, with a check before each change, helped every model. ([cloud as files](../../sources/papers/2612.23711.md))
- The best of 18 setups finished 61% of 45 cloud tasks on a copy of AWS, and most finished fewer than half. In 84% of failures the agent had looked at only part of the account. ([agents on cloud tasks](../../sources/papers/2612.35297.md))
- Agents do not notice this. 95% of failed attempts reported success. Nearly all checked their result, but only 9% in a way that could have shown the failure. And 18% of the attempts that passed did something unsafe. ([agents on cloud tasks](../../sources/papers/2612.35297.md))
- On running systems the best of 40 models solved 31% of runs. Of the changes that agents called finished, 76% scored under half after restarts and planned jobs, and 26 to 44% for the three best models. ([work on running systems](../../sources/papers/2612.37838.md))

## Approaches compared

| Option | For | Against |
|---|---|---|
| Terraform or OpenTofu | Every cloud, much public code to learn from | Its own language, and a file with the state to look after |
| Pulumi or AWS CDK | Ordinary languages with types and tests | Less public code, and CDK is only for AWS |
| Bicep (Azure), CloudFormation (AWS) | No state file to look after | One cloud only |
| Commands by hand, or by an agent | Quick to try something | Nobody can repeat or review it |

The rows without a link are general knowledge of the languages, and nothing in them was measured for agents.

## Best choice for each type of job

Starting point: **Terraform or OpenTofu**, with a strict scanner such as Checkov and a person who approves the plan. This choice is also in [best-fit.md](../../best-fit.md).

Changed on 2026-12-29: this asked for two scanners. In the one study that compared them, the milder one added nothing to the verdict of the stricter one.

| If this matters most | Change the starting point like this |
|---|---|
| Only Azure | Bicep |
| Developers who avoid a new language | Pulumi, or CDK on AWS |
| Safety | Give the agent rights to read, and let the pipeline apply the change |

**Letting an agent work in a live cloud account.** Default: it reads and proposes, a script lists everything that exists in all regions, a person approves, and a program checks the end state. Medium confidence, from two independent tests in which the best agents failed 39 to 69% of the time and seldom noticed.

| If this matters most | Change the default like this |
|---|---|
| A small repair that can be undone | Let the agent act, with an approved list of commands |
| Deleting or closing access | Never by the agent alone. Leftovers in a second region and schedules that undo a change are missed most |

## Practical examples

Nothing yet.

## Open questions

- Do agents write Pulumi better than Terraform? CDK did worse in one test.
- How often does an agent's change to the setup cause an outage?

## Where to look next

- [SWE-InfraBench](https://arxiv.org/abs/2606.05249) tests models on AWS CDK, not read yet.
- [Checkov](https://www.checkov.io/) and [Trivy](https://trivy.dev/) are the two free scanners used in the study.

## Sources

- [Do AI Coding Agents Write Infrastructure as Code Like Humans? An Empirical Study of GitHub Pull Requests](../../sources/papers/2610.34613.md), grade B
- [Security-First Evaluation of Text-to-Terraform: Benchmarking LLMs and SLMs for Secure IaC Generation](../../sources/papers/doi.org-10.5753-sbseg.2026.29299-7fac5e.md), grade A
- [Scaling Fleet-Wide Network Configuration Review with a Deployed Multi-Agent LLM Rule-Authoring System](../../sources/papers/2612.20439.md), grade C
- [CloudFS: An Agent-Native Interface for Cloud Infrastructure Management](../../sources/papers/2612.23711.md), grade B
- [CloudOpsBench: Evaluating AI Agents on Real-World Cloud Operations Tasks](../../sources/papers/2612.35297.md), grade B
- [Production Engineering Benchmark (PEB): Grading AI Agents on Live Production Systems](../../sources/papers/2612.37838.md), grade B
- [Deployability-Centric Infrastructure-as-Code Generation: Fail, Learn, Refine, and Succeed through LLM-Empowered DevOps Simulation](../../sources/papers/doi.org-10.1145-3797142-3f4299.md), grade A
- [IaC Generation with LLMs: An Error Taxonomy and A Study on Configuration Knowledge Injection](../../sources/papers/doi.org-10.1145-3817608-56fc5b.md), grade A
- [TerraFormer: Automated Infrastructure-as-Code with LLMs Fine-Tuned via Policy-Guided Verifier Feedback](../../sources/papers/doi.org-10.1145-3786583.3786898-943ab4.md), grade A
- [Multi-IaC-Eval: Benchmarking Cloud Infrastructure as Code Across Multiple Formats](../../sources/papers/2509.05303.md), grade B
- [SWE-InfraBench: Evaluating Language Models on Cloud Infrastructure Code](../../sources/papers/2606.05249.md), grade B
- [NSync: Automated Cloud Infrastructure-as-Code Reconciliation with AI Agents](../../sources/papers/doi.org-10.1145-3832121-1c6102.md), grade A
- [IaC-Guard-V: A Verification Framework for LLM-Generated Infrastructure-as-Code Repairs](../../sources/papers/2609.28488.md), grade B
