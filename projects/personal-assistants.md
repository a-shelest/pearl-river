---
status: Partial
confidence: medium
applies_to: "Assistants that run on your own computer and act for you"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 9
disagreement: "None found"
---
# Personal assistants compared

Four projects that act for one person on their own computer.

## Short answer

These assistants are useful and risky at the same time, because they read messages from strangers and can act on your computer. If you want one, choose Goose for work at the desk, or OpenClaw for reaching it from chat. Run either in an isolated space with few accounts, and approve skills yourself. Do not connect your main email or bank.

## What is known

- OpenClaw and five products based on it all showed serious weaknesses in 205 tests. How bad it was depended on the product and the model. ([OpenClaw attacks](../sources/papers/2604.03131.md))
- OpenClaw can be steered from many more places than the chat, and its protection covers them unevenly. ([ways into an assistant](../sources/papers/2612.23098.md))
- A study sorted 470 security reports about OpenClaw. Three faults together let an outsider run code on the computer. ([470 security reports](../sources/papers/2603.27517.md))
- OpenClaw runs tools directly on your computer unless you set up isolation. ([openclaw](../sources/repos/openclaw--openclaw.md))
- Each of these products guards a different place: OpenClaw controls who can reach it, and Hermes asks before single actions, in every channel. ([inside Claude Code](../sources/papers/2604.14228.md))
- Hermes writes its own skills. In one benchmark, skills written by the model did not help. ([hermes-agent](../sources/repos/nousresearch--hermes-agent.md), [skills survey](../sources/papers/2602.20867.md))
- Screenpipe finds repeated work by recording the screen, and lets people correct it before an agent takes over. ([screenpipe](../sources/repos/screenpipe--screenpipe.md))

## Approaches compared

| Project | Best for | Licence | Watch out for |
|---|---|---|---|
| [goose](../sources/repos/aaif-goose--goose.md) | Work at the desk, local models, neutral owner | Apache 2.0 | Its building parts are at an early stage |
| [openclaw](../sources/repos/openclaw--openclaw.md) | Reaching it from more than 20 chat services | MIT | Many security faults, isolation is not the default |
| [hermes-agent](../sources/repos/nousresearch--hermes-agent.md) | An assistant that learns over time | MIT | Review the skills it writes |
| [screenpipe](../sources/repos/screenpipe--screenpipe.md) | Finding work worth automating | Commercial | Records everything on the screen |

## Best choice for each type of job

Default: **Goose**, for an assistant that waits for you and does not read messages from strangers. Low confidence: the default rests on its smaller exposure, not on a comparison.

Choose OpenClaw when you must reach it from chat, and accept the work of keeping it isolated and up to date.

## Practical examples

Nothing yet.

## Open questions

- How safe are Goose and Hermes in the same tests as OpenClaw?
- What do people really use these assistants for every day?

## Where to look next

- [Office work](../industries/office-work/overview.md) shows how far agents get with email, documents and spreadsheets.
- [Taming OpenClaw](https://arxiv.org/abs/2603.11619) goes through threats and protections step by step.

## Sources

- [A Systematic Security Evaluation of OpenClaw and Its Variants](../sources/papers/2604.03131.md), grade B
- [A Security Analysis of the OpenClaw AI Agent Framework](../sources/papers/2603.27517.md), grade A
- [openclaw/openclaw](../sources/repos/openclaw--openclaw.md), grade C
- [Dive into Claude Code: The Design Space of Today's and Future AI Agent Systems](../sources/papers/2604.14228.md), grade B
- [NousResearch/hermes-agent](../sources/repos/nousresearch--hermes-agent.md), grade C
- [SoK: Agentic Skills, Beyond Tool Use in LLM Agents](../sources/papers/2602.20867.md), grade B
- [screenpipe/screenpipe](../sources/repos/screenpipe--screenpipe.md), grade C
- [aaif-goose/goose](../sources/repos/aaif-goose--goose.md), grade C
- [Understanding External Input Surfaces in Agentic Systems: A Taint-Guided Study of OpenClaw](../sources/papers/2612.23098.md), grade B
