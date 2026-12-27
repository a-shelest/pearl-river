---
status: Partial
confidence: medium
applies_to: "Documents in software projects that both people and agents use"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 8
disagreement: "None found"
---
# Documents for people and agents

How to write and keep documents so that agents can use them and people still can.

## Short answer

Keep one set of plain Markdown files beside the code. Put the few things an agent must know into one short instruction file that points to the rest. Remove what is out of date, because agents believe it and a warning does not stop them. Turn facts that can be counted into automatic checks. A special copy for agents, such as llms.txt, has no proven use.

## What is known
- For contracts, one company lets an agent fill a table overnight and mark unusual terms with the reason and source. People confirm. ([contracts read overnight at OpenAI](../../sources/articles/openai.com-index-openai-contract-data-agent-8b6346.md))

### What agents read

- Agents mostly use instruction files and notes. Manuals were 10.6% of all uses, and descriptions of interfaces 1.3%. ([what agents read](../../sources/papers/2608.20195.md))
- 97% of websites with a file llms.txt got no recorded request for it in one month, and 15 tools never asked for it. ([who reads llms.txt](../../sources/papers/2610.38361.md))

### What goes wrong

- Old, wrong statements were the largest group of failures in one person's record: 48 of 118. ([118 failures in a notes system](../../sources/papers/2610.32578.md))
- A monthly check by a model found about half of the known old statements. What it reported was right in at least 93% of cases. ([118 failures in a notes system](../../sources/papers/2610.32578.md))
- Agents opened outdated files in up to 33% of tasks without being asked. A warning helped two agents, and pointed the third to the file. ([old files mislead agents](../../sources/papers/2612.34047.md))
- Around 70% of specifications that no longer matched were never corrected. ([specifications that go stale](../../sources/papers/2612.40537.md))

### What helps

- A rule that runs as a check stopped the failure every time in one small test. ([118 failures in a notes system](../../sources/papers/2610.32578.md))
- Instruction files help when a person writes them and keeps them short. See [requirements and planning](requirements-and-planning.md). ([a few pages of Markdown](../../sources/papers/2608.25241.md))
- Scientists already mark which files are meant for people, each in their own way. One researcher advises agreeing on it. ([marks for human readers](../../sources/papers/2607.25975.md))

## Approaches compared

| Form | People | Agents |
|---|---|---|
| Markdown beside the code | Easy to read and review | Easy to find and change |
| Short instruction file such as AGENTS.md | Useful summary | Read at each start, so every line costs money |
| Extra copy for agents (llms.txt) | None | Seldom asked for |

The first two rows are partly our judgement.

## Best choice for each type of job

| Job | Default | Choose something else when |
|---|---|---|
| Documents in a project | Markdown beside the code, one short instruction file, and checks for facts that can be counted | Readers outside the team need more: publish pages made from the same files |
| Old documents | Delete them, the history keeps them | The law asks you to keep them: move them out of the agent's reach |

## Practical examples

- This repository works like this: Markdown pages, one instruction file and a program that checks links and format.

## Open questions

- Does the format matter to agents, for example tables against lists?
- How should pictures and diagrams be stored so that agents can use them?

## Where to look next

- [How coding agents visit documentation websites](https://arxiv.org/abs/2604.02544) compares nine agents. Abstract read only.

## Sources

- [From Agent Behaviour to Agent-Friendly Documentation: An Empirical Study of How Coding Agents Discover, Read, and Write Technical Documentation](../../sources/papers/2608.20195.md), grade B
- [Manifest-Assisted Retrieval in Artificial Intelligence Search: Evidence Gaps and a Security Evaluation](../../sources/papers/2610.38361.md), grade B
- [Lessons Outlive Their Failures: A Case Study of Rules for AI Coding Agents](../../sources/papers/2610.32578.md), grade B
- [Do LLMs and Coding Agents Know What to Ignore? An Empirical Study of Restricted and Outdated Information](../../sources/papers/2612.34047.md), grade B
- [Spec Decay in OpenSpec: An Empirical Study of Spec-Code Contradictions](../../sources/papers/2612.40537.md), grade B
- [A Few Pages of Markdown: Committed AI Configuration and Lower Quality Cost after Coding-Agent Adoption](../../sources/papers/2608.25241.md), grade B
- [Who is scientific code for? Maintaining human-readable landmarks in agent-written code](../../sources/papers/2607.25975.md), grade D
- [OpenAI contract data agent](../../sources/articles/openai.com-index-openai-contract-data-agent-8b6346.md), grade C
