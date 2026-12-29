---
status: Partial
confidence: medium
applies_to: "Tools that record and score what agents do, hosted by yourself or by the maker"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 10
disagreement: "The makers' own comparisons each prefer their own tool"
---
# Tools to monitor agents compared

Programs that record each step of an agent, count its cost and score its results.

## Short answer

Send your records in the [OpenTelemetry](../glossary.md#opentelemetry) format, so that you can change the tool later. Then start with MLflow when you host it yourself: it is fully open source and one command starts it. Take hosted Langfuse when you do not want to run anything. Keep a separate record from the operating system wherever agents run tools of others, because the agent's own record can miss an attack.

## What is known

### Licences and hosting

- MLflow is under Apache 2.0 and starts with one command and a small file as storage. ([MLflow](../sources/repos/mlflow--mlflow.md))
- Phoenix also starts with one command, with all features free. Its licence forbids offering it to others as a service. ([Phoenix](../sources/repos/arize-ai--phoenix.md))
- Langfuse is under the MIT licence except for paid folders. Hosting it needs PostgreSQL, Redis or Valkey, ClickHouse and file storage. ([Langfuse](../sources/repos/langfuse--langfuse.md))
- Opik is under Apache 2.0. Real use needs Kubernetes, and the version you host has no management of users. ([Opik](../sources/repos/comet-ml--opik.md))
- LangSmith is closed, and you can host it yourself only in the largest plan. ([LangSmith prices](../sources/articles/langchain.com-pricing-28a620.md))

### Prices of the hosted services on 28 December 2026

- LangSmith costs 39 dollars for each person a month, with 10,000 recorded runs. One person gets 5,000 free. ([LangSmith prices](../sources/articles/langchain.com-pricing-28a620.md))
- Langfuse is free up to 50,000 units, then starts at 29 dollars a month for any number of people. ([Langfuse prices](../sources/articles/langfuse.com-pricing-06da74.md))

### What a record is worth

- In 120 staged attacks the agent's own log showed the access to files once. The operating system's record showed it every time. ([attacks missing from the agent's log](../sources/papers/2612.02513.md))
- A framework's own record of a run can be wrong or incomplete: 12 of 409 fixed bugs in five frameworks were of this kind. ([framework bugs](../sources/papers/doi.org-10.1145-3832783.3834378-d9beca.md))
- Agents that got all records of an incident found the cause in 25.3% of realistic cases at best. ([finding causes on call](../sources/papers/2607.28545.md))
- Checking simple rules on every step found the step that caused a failure 75% more often than earlier methods, from a low start. On long runs it still pointed about 12 steps beside it. ([AgentRx](../sources/papers/doi.org-10.18653-2026.findings-emnlp.598-0602f1.md))

## Approaches compared

| Tool | Best for | Licence | Watch out for |
|---|---|---|---|
| [MLflow](../sources/repos/mlflow--mlflow.md) | A light start on your own machine | Apache 2.0 | Also carries much for training models that you may not need |
| [Langfuse](../sources/repos/langfuse--langfuse.md) | A hosted service for a team, or large use | MIT with paid parts | Four other services to run when you host it |
| [Phoenix](../sources/repos/arize-ai--phoenix.md) | Trying things out, comparing versions on examples | Elastic License 2.0 | You may not offer it as a service |
| [Opik](../sources/repos/comet-ml--opik.md) | Fully open server at large scale | Apache 2.0 | Kubernetes, and no user management |
| [OpenLIT](../sources/repos/openlit--openlit.md) | You already collect OpenTelemetry data | Apache 2.0 | Fewer users |
| [LangSmith prices](../sources/articles/langchain.com-pricing-28a620.md) | Teams that already use LangChain | Closed | Price for each person |

The cloud services of AWS and Azure are on the page about [monitoring](../practice/cloud/monitoring.md).

## Best choice for each type of job

Default: **OpenTelemetry in the code and MLflow behind it**. Confidence is medium for the licences and the effort to host, and low for quality, because nobody independent compared these tools.

| If this matters most | Change the default like this |
|---|---|
| Nothing to run yourself | Hosted Langfuse |
| Very many runs on your own machines | Langfuse or Opik on Kubernetes |
| Everything already in one cloud | The cloud's own service |
| Proof after an attack | Add a record from the operating system |

## Practical examples

Nothing yet.

## Open questions

- How much does each tool slow an agent down? No independent measurement was found.
- Which tool loses the fewest steps?
- How well do their built-in scores agree with people?

## Where to look next

- [OpenTelemetry rules for agents](https://opentelemetry.io/docs/specs/semconv/gen-ai/) name the fields that tools should share.
- [MLflow's own comparison](https://mlflow.org/articles/best-open-source-llm-tracing-tools-2026/) is useful for facts, and it prefers MLflow.
- [Faults put in on purpose](https://arxiv.org/abs/2608.24271) describes a tool that breaks a system of agents and records the effect.

## Sources

- [mlflow/mlflow](../sources/repos/mlflow--mlflow.md), grade C
- [Arize-ai/phoenix](../sources/repos/arize-ai--phoenix.md), grade C
- [langfuse/langfuse](../sources/repos/langfuse--langfuse.md), grade C
- [comet-ml/opik](../sources/repos/comet-ml--opik.md), grade C
- [LangSmith plans and pricing](../sources/articles/langchain.com-pricing-28a620.md), grade C
- [Langfuse pricing](../sources/articles/langfuse.com-pricing-06da74.md), grade C
- [Forensic Visibility of Malicious Model Context Protocol (MCP) Servers: An Empirical Study Across Agent and Kernel Trust Boundaries](../sources/papers/2612.02513.md), grade B
- [Understanding Bugs in Modern Agentic Frameworks](../sources/papers/doi.org-10.1145-3832783.3834378-d9beca.md), grade A
- [ORCA-bench: How Ready Are Language Model Agents for Oncall?](../sources/papers/2607.28545.md), grade B
- [AgentRx: Diagnosing AI Agent Failures from Execution Trajectories](../sources/papers/doi.org-10.18653-2026.findings-emnlp.598-0602f1.md), grade A
- [openlit/openlit](../sources/repos/openlit--openlit.md), grade C
