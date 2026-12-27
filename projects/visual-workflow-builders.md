---
status: Partial
confidence: low
applies_to: "Building agents and automation on a screen instead of in code, hosted by yourself"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 4
disagreement: "None found"
---
# Visual builders compared

Three tools for building agents and workflows by drawing them.

## Short answer

Take n8n to join existing services with a few model steps, and Dify for an assistant that answers from your documents. Read the licence first: neither lets you freely sell it as a service. If you need a true open source licence, Coze Studio has one, but it has been quiet since July 2026.

## What is known

- n8n connects to more than 1,500 services and lets you add your own code. ([n8n](../sources/repos/n8n-io--n8n.md))
- Dify joins workflows, document search and agents in one editor. ([dify](../sources/repos/langgenius--dify.md))
- Dify's licence forbids running it as a service for several customers. n8n's allows use only under its own terms. ([dify](../sources/repos/langgenius--dify.md), [n8n](../sources/repos/n8n-io--n8n.md))
- Coze Studio is under Apache 2.0. Its last change was on 2026-07-29. ([coze-studio](../sources/repos/coze-dev--coze-studio.md))
- Fixed workflows with a few model steps are what most teams in real use run, and that is the kind of work these tools suit. ([agents in production](../sources/papers/2512.04123.md))

## Approaches compared

| Project | Best for | Licence | Watch out for |
|---|---|---|---|
| [n8n](../sources/repos/n8n-io--n8n.md) | Joining many services | Not open source, free for your own business | Paid parts in the same code |
| [dify](../sources/repos/langgenius--dify.md) | Questions about documents, chat assistants | Apache 2.0 with extra conditions | No service for several customers |
| [coze-studio](../sources/repos/coze-dev--coze-studio.md) | Full rights to change and resell | Apache 2.0 | Quiet for five months |

## Best choice for each type of job

Default for people who do not write code: **n8n for automation, Dify for a document assistant**. Low confidence, because no independent comparison was found.

Choose plain code instead when the workflow will change often, needs tests, or carries rules that must be right. Drawings are harder to review and test than code. That is our judgement, not a finding.

## Practical examples

Nothing yet.

## Open questions

- How do these tools compare in speed, faults and upkeep?
- Can agents build and repair such workflows well?
- How do Langflow and Flowise compare?

## Where to look next

- [n8n's licence explained](https://docs.n8n.io/sustainable-use-license/) says what you may do with it.

## Sources

- [n8n-io/n8n](../sources/repos/n8n-io--n8n.md), grade C
- [langgenius/dify](../sources/repos/langgenius--dify.md), grade C
- [coze-dev/coze-studio](../sources/repos/coze-dev--coze-studio.md), grade C
- [Measuring Agents in Production](../sources/papers/2512.04123.md), grade A
