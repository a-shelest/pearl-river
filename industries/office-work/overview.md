---
status: Answered
confidence: medium
applies_to: "Assistants and agents for email, meetings, documents, slides and spreadsheets, up to the end of 2026"
disagreement: "How much time is saved. Two trials report 19 to 26 minutes a day, and one with groups chosen by chance about an hour a week. All three rest on what staff said"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 16
---
# Office work

What agents and assistants do for email, meetings, documents, slides and spreadsheets.

## Short answer

Give people an assistant for reading and writing: email, summaries, first drafts and search. Expect one to two hours saved each week for those who use it. Do not expect the whole department to produce more by itself, because no trial read here showed that.

Do not let an agent finish office jobs alone yet. In tests it completed only a part of longer tasks, and an email from a stranger can take over an agent that reads your inbox. Let it draft and suggest, and send, delete or pay only with your yes.

## What is known

### What assistants save

- In 66 companies chance decided who got an assistant. Users spent two hours less a week on email, of nearly twelve. Over everybody who was given it, it was 1.4 hours. What they did at work stayed the same. ([7,137 office workers](../../sources/papers/2504.11436.md))
- At the British tax office, also with groups by chance, staff reported about an hour a week. ([Copilot at the tax office](../../sources/articles/gov.uk-government-publications-evaluation-report-phase-3-trial-of-microsoft-copi-fa9ec5.md))
- At the Home Office short tasks took 28% less time, and independent assessors found the work clearly better, in 19 experiments with 44 people. It could not show more output, and it adds that a third ministry found no measurable gain. ([Copilot at the Home Office](../../sources/articles/gov.uk-government-publications-m365-copilot-evaluation-report-m365-copilot-evalu-368821.md))
- Two larger trials report more, by the guesses of the staff: 26 minutes a day for 20,000 civil servants and 19 at the ministry for work and pensions. ([Copilot for 20,000 civil servants](../../sources/articles/gov.uk-government-publications-microsoft-365-copilot-experiment-cross-government-d4a0b1.md), [Copilot at the ministry for work](../../sources/articles/gov.uk-government-publications-an-evaluation-of-dwps-microsoft-copilot-365-trial-ca353f.md))
- Questions about the goal before writing improved the text a little, by 0.09 points on a scale of 1 to 4. They took eleven more minutes, and people liked it less. ([questions before the writing](../../sources/papers/2610.30945.md))

### How far agents get alone

- The best model passed 33.5% of 206 email tasks, although almost every tool call ran without an error. ([work in an inbox](../../sources/papers/2609.31906.md))
- Over several days the best one finished 20.0% of the tasks completely, and results fell when something changed on the way. ([office work over several days](../../sources/papers/2604.23781.md))
- In long spreadsheets the best model did 34.89% right and found faults in only 12.00%. ([long work in spreadsheets](../../sources/papers/2606.29955.md)) Another test with real files found 38.4%. ([real spreadsheets](../../sources/papers/doi.org-10.18653-v1-2026.findings-acl.523-b86ac3.md))
- Agents that could use the Office programs, check their result and repair it got 53.0 and 68.8% in an office exam. The same models in one try got 36%. People are reported at 95.5%. ([an office exam for agents](../../sources/papers/2606.10956.md))
- Rebuilt slides opened without trouble and were often wrong inside. ([drawing slides again](../../sources/papers/2609.29718.md))
- On a full personal computer the best model finished 55.4% of the tasks, and jobs across several programs were the hardest. ([a personal computer with everything on it](../../sources/papers/2606.16748.md))
- In a made-up company the best agent of early 2025 finished 30% of the tasks alone. ([a made-up software company](../../sources/papers/2412.14161.md))

### What goes wrong

- False emails took over all 63 real email programs with agents that were tried. Warnings in the prompt hardly helped, and rules for each tool call still let a quarter through. Asking the mail provider whether a claim is true stopped them, in its makers' own test. ([emails that take over the assistant](../../sources/papers/2507.02699.md))
- Four of nine agents fell for emails that were written to deceive agents. ([agents that fall for fraud by email](../../sources/papers/2610.31404.md))

## Approaches compared

| Approach | Strong | Weak |
|---|---|---|
| An assistant inside the office programs | Proven time savings, rights stay as they are | Only helps people who use it often |
| An agent with its own access to the inbox and files | Can do whole small jobs | Finishes a part of them, and strangers can steer it |
| A fixed workflow for one repeated job | The same each time, easy to check | Somebody must build it |

## Best choice for each type of job

**Helping staff with email, meetings and texts.** Default: an assistant inside the office programs, with training for each role. Medium confidence that it saves some time, low that a department produces more. *Changed on 2026-12-29: the first was high, which now needs reviewed evidence for this very choice.*

| If this matters most | Change the default like this |
|---|---|
| The same job every week | A [fixed workflow](../../topics/workflows-and-orchestration/overview.md) |
| Large spreadsheets | Small steps, a person who checks the cells, or a program written once and tested |
| Sorting a full inbox | The agent labels and drafts, and never sends or deletes alone |
| Numbers from company data | See [questions to databases](../../topics/retrieval-and-rag/questions-to-databases.md) |

## Practical examples

- [The Home Office report](https://www.gov.uk/government/publications/m365-copilot-evaluation-report/m365-copilot-evaluation-report) shows how to test an assistant with diaries, surveys and short tests.

## Open questions

- Does the saved time lead to more or better work for a whole organisation?
- How good are agents for meetings? No careful study was read.

## Where to look next

- [Personal assistants](../../projects/personal-assistants.md) compares open projects that act on your own computer.
- [Documents](../../practice/process/documents.md) covers texts that people and agents share.

## Sources

- [Shifting Work Patterns with Generative AI](../../sources/papers/2504.11436.md), grade B
- [Evaluating the Impact of Microsoft Copilot in HMRC](../../sources/articles/gov.uk-government-publications-evaluation-report-phase-3-trial-of-microsoft-copi-fa9ec5.md), grade B
- [Home Office: M365 Copilot evaluation report](../../sources/articles/gov.uk-government-publications-m365-copilot-evaluation-report-m365-copilot-evalu-368821.md), grade B
- [Microsoft 365 Copilot Experiment: Cross-Government Findings Report](../../sources/articles/gov.uk-government-publications-microsoft-365-copilot-experiment-cross-government-d4a0b1.md), grade B
- [UK Department for Work and Pensions: evaluation of its Microsoft 365 Copilot trial](../../sources/articles/gov.uk-government-publications-an-evaluation-of-dwps-microsoft-copilot-365-trial-ca353f.md), grade B
- [Metacognitive Scaffolds Create Productive Friction for AI-Assisted Knowledge Work](../../sources/papers/2610.30945.md), grade B
- [EmailBench: A Benchmark for Evaluating LLM Agents on Enterprise Email and Productivity Tasks](../../sources/papers/2609.31906.md), grade B
- [ClawMark: A Living-World Benchmark for Multi-Turn, Multi-Day, Multimodal Coworker Agents](../../sources/papers/2604.23781.md), grade B
- [SpreadsheetBench 2: Evaluating Agents on End-to-End Business Spreadsheet Workflows](../../sources/papers/2606.29955.md), grade A
- [Finch: Benchmarking Finance & Accounting across Spreadsheet-Centric Enterprise Workflows](../../sources/papers/doi.org-10.18653-v1-2026.findings-acl.523-b86ac3.md), grade A
- [Mind the Gap: Can Frontier LLMs Pass a Standardized Office Proficiency Exam?](../../sources/papers/2606.10956.md), grade B
- [PPTBench: Can Coding Agents Reconstruct the Visual World through Structured, Editable Slides](../../sources/papers/2609.29718.md), grade B
- [MyPCBench: A Benchmark for Personally Intelligent Computer-Use Agents](../../sources/papers/2606.16748.md), grade B
- [TheAgentCompany: Benchmarking LLM Agents on Consequential Real World Tasks](../../sources/papers/2412.14161.md), grade B
- [Your Mailbox Is Mine: Prompt Injection Attacks Against Real-World LLM Email Agents](../../sources/papers/2507.02699.md), grade B
- [AgentPhishing: A Benchmark of LLM Email Agents Under Adaptive Attack](../../sources/papers/2610.31404.md), grade B
