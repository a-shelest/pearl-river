# Glossary

Agentic AI jargon in plain words, in alphabetical order.

Each entry has a meaning in one or two sentences, other names for the same thing, a label, a source and a link to its topic page. Where sources use a word differently, the entry says who means what.

- **Labels:** common, new, one company's term, or outdated.
- **What gets in:** a term used by at least two independent sources, or one that a reader needs to understand a page here.

Entries look like this:

```
### Term

What it means in plain words. Also called: other names. Label: common.
Source: [note](sources/papers/2601.00001.md). More: [topic](topics/memory/overview.md).
```

## Terms

### A2A

Agent2Agent, an open protocol with which agents of different teams or companies find each other and share tasks. Label: new.
Source: [note](sources/articles/a2a-protocol.org-latest-topics-a2a-and-mcp-922155.md). More: [tools and protocols](topics/tools-and-protocols/overview.md).

### Adaptive attack

An attack made by someone who knows the defence and adjusts to it. The opposite is a static attack, a fixed list that every defence is tested with. Label: common.
Source: [note](sources/papers/2510.09023.md). More: [safety and security](topics/safety-and-security/overview.md).

### Agent

A program in which a model chooses its own next steps and tools to reach a goal. There is no agreed definition: OpenAI stresses doing a task for you on its own, Anthropic stresses that the model directs its own steps. Also called: AI agent, LLM agent. Label: common.
Source: [note](sources/papers/2609.11018.md). More: [foundations](topics/foundations/overview.md).

### Agent framework

A library with ready-made parts for building agents, such as loops, tools, saved state and records of runs. Label: common.
Source: [note](sources/papers/2512.01939.md). More: [frameworks and platforms](topics/frameworks-and-platforms/overview.md).

### Agent memory

What an agent keeps and can use again later, inside or outside the model. Often split into working memory (the current task), episodic (what happened), semantic (facts) and procedural (how to do something). Label: common.
Source: [note](sources/papers/2602.06052.md). More: [memory](topics/memory/overview.md).

### Agent skill

A folder of instructions, and sometimes code, that an agent loads only when a task needs it. Label: new.
Source: [note](sources/papers/2602.20867.md). More: [tools and protocols](topics/tools-and-protocols/overview.md).

### Approval fatigue

People approving requests without reading them because there are too many. Label: new.
Source: [note](sources/papers/2612.36092.md). More: [human oversight](topics/human-oversight/overview.md).

### Autonomy

How far an agent acts without a person. It is a design choice, and separate from how capable the agent is. Several scales exist, with four or five levels each. Label: common.
Source: [note](sources/papers/2609.11018.md). More: [foundations](topics/foundations/overview.md).

### Benchmark

A fixed set of tasks with a way to score them, used to compare agents or models. Label: common.
Source: [note](sources/articles/metr.org-notes-2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-ma-8d8218.md). More: [evaluation](topics/evaluation/overview.md).

### Code review agent

An agent that reads a proposed change and reports problems before it is merged. Also called: review agent, automated review. Label: common.
Source: [note](sources/papers/2610.13668.md). More: [agentic software development](topics/agentic-software-development/overview.md).

### Compaction

Shortening the history of an agent so that it can go on working, mostly by a summary. Label: common.
Source: [note](sources/papers/2611.25673.md). More: [context](topics/context/overview.md).

### Context engineering

Choosing what a model gets to read at each step, and what is left out. The word replaces "prompt engineering" for agents that work over many steps. Label: common.
Source: [note](sources/papers/2507.13334.md). More: [context](topics/context/overview.md).

### Context rot

Answers get worse as the text in front of the model grows, even when it still fits. Some authors use the word for old statements in instruction files. Label: common.
Source: [note](sources/articles/research.trychroma.com-context-rot-fb9bfe.md). More: [context](topics/context/overview.md).

### Context window

The text a model can take into account at one time. When it is full, older text must be shortened, dropped or stored elsewhere. Also called: context. Label: common.
Source: [note](sources/papers/2606.22953.md). More: [memory](topics/memory/overview.md).

### Deep research

An agent searches the web for minutes or hours and writes a long report with sources. Label: common.
Source: [note](sources/papers/2506.11763.md). More: [web research and reports](topics/retrieval-and-rag/web-research.md).

### Digital twin of a person

A model that gets many facts about one real person and answers in their place. In industry a digital twin is a computer copy of a machine or plant. Label: new for people, common for machines.
Source: [note](sources/papers/2509.19088.md). More: [simulating people](topics/simulating-people/overview.md).

### Embedding

A list of numbers that stands for the meaning of a text, so that texts with similar meaning can be found by search. Also called: vector. A store of them is a vector database. Label: common.
Source: [note](sources/papers/2608.15008.md). More: [memory](topics/memory/overview.md).

### Full duplex

A voice agent that can listen and speak at the same time, like people on the phone. Label: common.
Source: [note](sources/papers/2603.13686.md). More: [voice agents](topics/voice-agents/overview.md).

### Grader

The code, person or model that decides whether an agent's result counts as a success. Also called: oracle, test oracle, verifier, reward function. Label: common.
Source: [note](sources/papers/2610.16067.md). More: [evaluation](topics/evaluation/overview.md).

### Harness

The program around a model that gives it tools, instructions and context, runs its actions and decides when to stop. Also called a scaffold. Some sources also use the word for the software that runs and scores tests. Label: common.
Source: [note](sources/papers/2612.05657.md). More: [frameworks and platforms](topics/frameworks-and-platforms/overview.md).

### Human in the loop

The system suggests an action and waits until a person approves it. With a human on the loop, it acts unless a person stops it. Many writers use the first term loosely for any human involvement. Label: common.
Source: [note](sources/papers/2609.11018.md). More: [foundations](topics/foundations/overview.md).

### Knowledge graph

A store of facts as items and the links between them, for example "company A owns company B". GraphRAG is retrieval that uses such a graph. Label: common.
Source: [note](sources/papers/2502.11371.md). More: [knowledge graphs](topics/knowledge-graphs/overview.md).

### Kubernetes

Open source software that runs containers, which are packaged programs, across many machines. It restarts, scales and updates them. Also called: K8s. EKS is the version run by AWS, and AKS the one run by Azure. Label: common.
Source: [note](sources/articles/docs.aws.amazon.com-decision-guides-latest-decision-guides-choosing-aws-containe-2d42db.md). More: [containers and Kubernetes](practice/cloud/containers-and-kubernetes.md).

### Language server

A program that knows the structure of the code and answers questions about it, such as where something is defined and what is wrong. Editors use it for people, and agents can use it too. Also called: LSP, after the protocol it speaks. Label: common.
Source: [note](sources/papers/2612.29124.md). More: [the research agenda](research-agenda.md#the-first-three-made-precise).

### Model as a judge

Using a model to score the output of another model or agent. Also called LLM-as-a-judge. Label: common.
Source: [note](sources/papers/2605.19196.md). More: [evaluation](topics/evaluation/overview.md).

### Model Context Protocol

An open standard that lets any agent application use tools and data from any server that follows it. Also called MCP. Label: common.
Source: [note](sources/articles/modelcontextprotocol.io-specification-2026-07-28-changelog-3c3c45.md). More: [tools and protocols](topics/tools-and-protocols/overview.md).

### Model router

A program that picks which model handles each request, usually to save money. Label: common.
Source: [note](sources/papers/2612.09311.md). More: [models for agents](topics/models-for-agents/overview.md).

### Multi-agent system

Several agents that work on one task, each with its own role or context. Also called: MAS, agent team. Label: common.
Source: [note](sources/papers/2503.13657.md). More: [multi agent systems](topics/multi-agent-systems/overview.md).

### OpenTelemetry

An open, shared format for the measures, logs and traces that software records, so that the tool that shows them can be changed later Label: common.
Source: [note](sources/articles/learn.microsoft.com-en-us-azure-azure-monitor-fundamentals-overview-34d650.md). More: [operations and cost](topics/operations-and-cost/overview.md).

### Orchestration

The part of a system that decides which model call or agent runs next and with what information. Label: common.
Source: [note](sources/papers/2608.00685.md). More: [multi agent systems](topics/multi-agent-systems/overview.md).

### Prompt cache

A store of text that a model has already processed. Repeating the same start of a prompt then costs much less. Also called prefix cache. Label: common.
Source: [note](sources/papers/2612.28038.md). More: [operations and cost](topics/operations-and-cost/overview.md).

### Prompt injection

Text that makes a model follow an attacker's instructions. It is indirect when the text is hidden in content the agent reads, such as an email or a web page. Also called: IPI for the indirect kind. Label: common.
Source: [note](sources/papers/2503.18813.md). More: [safety and security](topics/safety-and-security/overview.md).

### Pull request

A proposed change to a project's code that others can review before it is merged, which means made part of the main version. Also called: PR, merge request. Label: common.
Source: [note](sources/papers/2607.01904.md). More: [agentic software development](topics/agentic-software-development/overview.md).

### Retrieval-augmented generation

Finding fitting text in an outside collection and giving it to a model together with the question. Also called RAG. In agentic RAG the model decides itself when and how to search. Label: common.
Source: [note](sources/papers/2601.07711.md). More: [retrieval and rag](topics/retrieval-and-rag/overview.md).

### Schema

A description of data that a machine can check: which fields exist, their types and the allowed values. Label: common.
Source: [note](sources/papers/2609.00035.md). More: [tools and protocols](topics/tools-and-protocols/overview.md).

### Silicon sample

Answers to a survey that a model writes in place of people. Also called synthetic participants. Label: new.
Source: [note](sources/papers/2509.13397.md). More: [simulating people](topics/simulating-people/overview.md).

### Small language model

A model small enough to run on one ordinary graphics card or a laptop, often below 10 billion parameters. Also called SLM. Label: common.
Source: [note](sources/papers/2604.19299.md). More: [models for agents](topics/models-for-agents/overview.md).

### SWE-bench Verified

A benchmark of 500 real problems from open-source Python projects, checked by people. An agent passes a task when the project's tests pass after its change. Label: common.
Source: [note](sources/articles/metr.org-notes-2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-ma-8d8218.md). More: [evaluation](topics/evaluation/overview.md).

### Syntax tree

The structure of code as a program sees it: functions, conditions and values in place of lines of text. Comparing two trees shows what changed in the structure, and ignores layout. Also called: abstract syntax tree, AST. Label: common.
Source: [Python documentation](https://docs.python.org/3/library/ast.html). More: [the research agenda](research-agenda.md#the-first-three-made-precise).

### Token

The unit in which models read and write text, often a part of a word. Prices and limits are counted in tokens. Label: common.
Source: [note](sources/papers/2607.22807.md). More: [operations and cost](topics/operations-and-cost/overview.md).

### Trace

The full record of one agent run: each model call, tool call, result and cost. Label: common.
Source: [note](sources/papers/doi.org-10.18653-2026.findings-emnlp.598-0602f1.md). More: [operations and cost](topics/operations-and-cost/overview.md).

### Workflow

A fixed series of steps set in code, in which a model does some of the steps. In an agent the model chooses the steps. Label: common.
Source: [note](sources/articles/anthropic.com-engineering-building-effective-agents-090bba.md). More: [workflows and orchestration](topics/workflows-and-orchestration/overview.md).
