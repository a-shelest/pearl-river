---
id: web:engineering.fb.com/2026/09/02/ml-applications/organizational-second-brain-ai-learns-from-experts
url: https://engineering.fb.com/2026/09/02/ml-applications/organizational-second-brain-ai-learns-from-experts/
published: "2026-09-02"
read: "2026-12-30"
depth: L3
grade: C
topics: [memory, retrieval-and-rag, human-oversight]
---
# An Organizational Second Brain: Building an AI That Learns From Experts

## What the source says

An agent at Meta helps experts in one field of compliance. More than 200 files hold how these experts decide.

- **Two kinds of file.** Some say what the organisation holds to be right. Others, called recipes, say in which order to work. So a fault belongs to one or the other.
- **Rare documents are searched, important ones are written up.** Loading only what a step needs cut the text read for each turn by around 80%.
- **A correction becomes a change.** A program finds the cause and proposes a small edit. A second agent that does not know the reason looks for faults. A fixed program checks links and sizes. Then the failed case runs again, and after it a set of test questions. At the end a person approves.
- Each repaired case joins the tests.
- Guessing the cause from how the expert spoke did not work. Asking whether the files already held the right answer did.
- Meta reports "days to minutes" for an assessment, answers that experts found useful "almost all the time", and no case that got worse.

## What we conclude

Treat the agent's knowledge like code: files, tests, review, history. Keep facts and ways of working in separate files. Its usefulness is claimed and not shown.

## Limits

- Meta's own report. Apart from the 200 files and the 80%, it gives no numbers: not how many cases, experts or repairs.
- "No case got worse" is what the design demands, because a change that fails the tests is not accepted. A model is the judge in part of these tests.
- One field in one company.

## Claim check

- **Measured:** Text read for each turn. For the rest it is not stated how it was measured.
- **Compared with:** An early version with one long file and a search over all sources. A plain agent with search of today is missing.
- **Size of the effect:** Around 80% less text for each turn. "Days to minutes" without numbers.
- **Typical or best:** Not stated.
- **Sample and chance:** Not stated.
- **Costs:** Not stated. Someone has to write and look after over 200 files.
- **End result:** No. Whether the assessments were right is not reported.
- **Holds for:** Fields whose rules can be written down, with experts who correct the agent.
- **Cause or link:** Neither is shown.
- **Version:** The article of 2026-09-02, read in full.
- **Where:** 200 files: the section on the knowledge system. 80%: the paragraph on recipes that starts "This is also what enables". Steps after a correction: the sections on the improvement loop. "Days to minutes": the list of results.
