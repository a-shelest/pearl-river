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

### Agent

A program in which a model chooses its own next steps and tools to reach a goal. There is no agreed definition: OpenAI stresses doing a task for you on its own, Anthropic stresses that the model directs its own steps. Also called: AI agent, LLM agent. Label: common.
Source: [note](sources/papers/2609.11018.md). More: [foundations](topics/foundations/overview.md).

### Autonomy

How far an agent acts without a person. It is a design choice, and separate from how capable the agent is. Several scales exist, with four or five levels each. Label: common.
Source: [note](sources/papers/2609.11018.md). More: [foundations](topics/foundations/overview.md).

### Benchmark

A fixed set of tasks with a way to score them, used to compare agents or models. Label: common.
Source: [note](sources/articles/metr.org-notes-2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-ma-8d8218.md). More: [evaluation](topics/evaluation/overview.md).

### Code review agent

An agent that reads a proposed change and reports problems before it is merged. Also called: review agent, automated review. Label: common.
Source: [note](sources/papers/2610.13668.md). More: [agentic software development](topics/agentic-software-development/overview.md).

### Grader

The code, person or model that decides whether an agent's result counts as a success. Also called: oracle, test oracle, verifier, reward function. Label: common.
Source: [note](sources/papers/2610.16067.md). More: [evaluation](topics/evaluation/overview.md).

### Harness

The software around a model or a test. Sources use the word for two things: METR means the program that lets a model act as an agent, and the study of faulty graders means the software that runs and scores the tests. Label: common.
Source: [note](sources/papers/2610.16067.md). More: [evaluation](topics/evaluation/overview.md).

### Human in the loop

The system suggests an action and waits until a person approves it. With a human on the loop, it acts unless a person stops it. Many writers use the first term loosely for any human involvement. Label: common.
Source: [note](sources/papers/2609.11018.md). More: [foundations](topics/foundations/overview.md).

### Kubernetes

Open source software that runs containers, which are packaged programs, across many machines. It restarts, scales and updates them. Also called: K8s. EKS is the version run by AWS, and AKS the one run by Azure. Label: common.
Source: [note](sources/articles/docs.aws.amazon.com-decision-guides-latest-decision-guides-choosing-aws-containe-2d42db.md). More: [containers and Kubernetes](practice/cloud/containers-and-kubernetes.md).

### Pull request

A proposed change to a project's code that others can review before it is merged, which means made part of the main version. Also called: PR, merge request. Label: common.
Source: [note](sources/papers/2607.01904.md). More: [agentic software development](topics/agentic-software-development/overview.md).

### SWE-bench Verified

A benchmark of 500 real problems from open-source Python projects, checked by people. An agent passes a task when the project's tests pass after its change. Label: common.
Source: [note](sources/articles/metr.org-notes-2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-ma-8d8218.md). More: [evaluation](topics/evaluation/overview.md).
