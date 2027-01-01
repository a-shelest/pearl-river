---
status: Partial
confidence: low
applies_to: "Building agents and automation on a screen instead of in code, hosted by yourself"
tested: no
reviewed: "2027-01-01"
next_review: "2027-04-01"
independent_sources: 7
disagreement: "None found"
---
# Visual builders compared

Three tools for building agents and workflows by drawing them.

## Short answer

Take n8n to join existing services with a few model steps, and Dify for an assistant that answers from your documents. Add a check of the model's result and approval by a person yourself, because most public workflows lack both. Read the licence of the release you install first. n8n may not be sold as a service. Dify's releases up to 1.21.1 forbid it too, but its main branch has moved to a true open source licence. If you need one today, Coze Studio has it, but it has been quiet since July 2026.

## What is known

- n8n connects to more than 1,500 services and lets you add your own code. ([n8n](../sources/repos/n8n-io--n8n.md))
- Dify joins workflows, document search and agents in one editor. ([dify](../sources/repos/langgenius--dify.md))
- Dify's releases up to 1.21.1 forbid running it as a service for several customers. Its main branch now carries the plain Apache 2.0 licence. n8n's licence allows use only inside your own business. Changed on 2027-01-01, because Dify changed its licence file. ([dify](../sources/repos/langgenius--dify.md), [n8n](../sources/repos/n8n-io--n8n.md))
- Coze Studio is under Apache 2.0. Its last change was on 2026-07-29. ([coze-studio](../sources/repos/coze-dev--coze-studio.md))
- Fixed workflows with a few model steps are what most teams in real use run, and that is the kind of work these tools suit. ([agents in production](../sources/papers/2512.04123.md))
- In 6,003 public n8n workflows models mostly write text, pull out facts or sort. Only about 11% handle errors in the model's results. In 27% the result reaches an outside service with nothing in between, and in 3% a person approves first. These are public templates, and nobody measured how often they fail. ([6,000 workflows in n8n](../sources/papers/2606.29116.md))
- Agents can build Dify workflows from a description, with 75 to 96% success on 100 tasks in the makers' own test. ([agents that build Dify workflows](../sources/papers/2611.01563.md))
- Text from strangers can take over an agent in a workflow. That worked on 4,174 GitHub workflows and eight n8n templates. ([comments that hijack workflows](../sources/papers/2605.11229.md))

## Approaches compared

| Project | Best for | Licence | Watch out for |
|---|---|---|---|
| [n8n](../sources/repos/n8n-io--n8n.md) | Joining many services | Not open source, free for your own business | Paid parts in the same code |
| [dify](../sources/repos/langgenius--dify.md) | Questions about documents, chat assistants | Extra conditions up to 1.21.1, then Apache 2.0 | Which licence your release has |
| [coze-studio](../sources/repos/coze-dev--coze-studio.md) | Full rights to change and resell | Apache 2.0 | Quiet for five months |

## Best choice for each type of job

Default for people who do not write code: **n8n for automation, Dify for a document assistant**. Low confidence, because no independent comparison was found.

Choose plain code instead when the workflow will change often, needs tests, or carries rules that must be right. Drawings are harder to review and test than code. That is our judgement, not a finding.

## Practical examples

Nothing yet.

## Open questions

- How do these tools compare in speed, faults and upkeep?
- Can agents repair such workflows well? They can build them, by the makers' own test.
- How do Langflow and Flowise compare?

## Where to look next

- [n8n's licence explained](https://docs.n8n.io/sustainable-use-license/) says what you may do with it.

## Sources

- [n8n-io/n8n](../sources/repos/n8n-io--n8n.md), grade C
- [langgenius/dify](../sources/repos/langgenius--dify.md), grade C
- [coze-dev/coze-studio](../sources/repos/coze-dev--coze-studio.md), grade C
- [Measuring Agents in Production](../sources/papers/2512.04123.md), grade A
- [Characterizing Large Language Model Agentic Workflows: A Study on N8n Ecosystem](../sources/papers/2606.29116.md), grade B
- [CHATDIFY: Automating End-to-End Dify Workflow Synthesis from Natural Language via Multi-Agent Collaboration](../sources/papers/2611.01563.md), grade B
- [Comment and Control: Hijacking Agentic Workflows via Context-Grounded Evolution](../sources/papers/2605.11229.md), grade A
