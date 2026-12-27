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

### Benchmark

A fixed set of tasks with a way to score them, used to compare agents or models. Label: common.
Source: [note](sources/articles/metr.org-notes-2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-ma-8d8218.md). More: [evaluation](topics/evaluation/overview.md).

### Grader

The code, person or model that decides whether an agent's result counts as a success. Also called: oracle, test oracle, verifier, reward function. Label: common.
Source: [note](sources/papers/2610.16067.md). More: [evaluation](topics/evaluation/overview.md).

### Harness

The software around a model or a test. Sources use the word for two things: METR means the program that lets a model act as an agent, and the study of faulty graders means the software that runs and scores the tests. Label: common.
Source: [note](sources/papers/2610.16067.md). More: [evaluation](topics/evaluation/overview.md).

### Pull request

A proposed change to a project's code that others can review before it is merged, which means made part of the main version. Also called: PR, merge request. Label: common.
Source: [note](sources/papers/2607.01904.md). More: [agentic software development](topics/agentic-software-development/overview.md).

### SWE-bench Verified

A benchmark of 500 real problems from open-source Python projects, checked by people. An agent passes a task when the project's tests pass after its change. Label: common.
Source: [note](sources/articles/metr.org-notes-2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-ma-8d8218.md). More: [evaluation](topics/evaluation/overview.md).
