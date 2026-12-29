---
status: Answered
confidence: medium
applies_to: "Software written with coding agents, and the pipeline that builds it"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 21
disagreement: "Two studies seem to differ on invented packages. See What is known"
---
# Security in the development process

How to keep software safe when agents write much of it.

## Short answer

Treat every change by an agent as written by a skilled stranger. Run a security scanner, a search for secrets and a check of new packages on each change, and write tests for what must never happen. A person reviews everything that touches sign-in, payments, personal data or the pipeline. Asking the agent to write safe code is not enough. Give the agent itself little access, because text that it reads can mislead it.

## What is known

### The code

- In tasks where people had once made a security mistake, the best agent made 57% of the features work, but only 11.8% were also safe. All agents had been told to think about security, and naming the very risk raised the safe share only to 15.1%. ([unsafe features](../../sources/papers/2512.03262.md))
- Of 500,000 pieces of code, those by models had more serious weaknesses than those by people, although they were simpler. ([half a million pieces of code](../../sources/papers/doi.org-10.1109-issre66568.2025.00035-4b2cf9.md))
- In 307 tasks with tests for both, the best of 10 models gave code that was correct and safe in under 15% of cases. Longer thinking did not reliably help. ([correct and safe at once](../../sources/papers/2511.20709.md))
- In old C and C++ projects the best of five agents gave correct and safe code in 23.8% of 105 tasks. ([secure code in old projects](../../sources/papers/doi.org-10.18653-v1-2026.acl-long.1107-94ef97.md))
- As reviewers of real commits leading models found 32.5 to 78.1% of security holes, and eight together 91.3%. False alarms were not measured. ([security review of real commits](../../sources/papers/2610.33509.md))
- To find faults, run an attack and look at what happens. Judging such a record was right in 88% of cases, against 61% when a model only read the code. ([attack first, then judge](../../sources/papers/2610.25916.md))
- Agents solved about half of 22 moves to encryption that quantum computers cannot break. Some passed their own test between two new copies and then failed with an old partner or with another program, so test against both. ([moving to new encryption](../../sources/papers/2612.06106.md))
- Repairs of weaknesses look better than they are. Usual tests count 1.83 times too many as solved, because many only stop the crash. ([repairs that only hide the crash](../../sources/papers/2609.04075.md))
- For missing checks of rights, models alone repaired 38% of cases and 66% when they could open files and saw whether their change fitted the code. ([repairing missing access checks](../../sources/papers/2610.34290.md))
- AI tools added about 1.5 times as many security problems as they removed, in real projects. ([debt behind the AI boom](../../sources/papers/2603.28592.md))
- Name the security rules that must hold. In one banking application this lowered faults from 11 to 3, by the inventors' own count. In an independent test the named rules were kept far better, while a general scanner saw no clear change. ([security rules in the specification](../../sources/papers/2602.02584.md), [a short frame of rules before the task](../../sources/papers/2609.23270.md))
- Setup code that is valid is often not safe. With detailed instructions on security the best model passed a mild scanner in 92.5% of cases and a strict one in 23.1%. ([Terraform security](../../sources/papers/doi.org-10.5753-sbseg.2026.29299-7fac5e.md))
- Scanners and types miss faults between files, such as a setting that nobody declared. Corrected on 2026-12-30: this line named a route without its check for sign-in, but the study looked for that and found none. ([patchwork faults](../../sources/papers/2607.08981.md))

### The packages

- Models sometimes name packages that do not exist, and an attacker can publish one under that name. ([invented packages](../../sources/papers/2605.01047.md))
- In changes that agents handed in, only 0.13% of added packages did not exist. Open versions and forgotten lockfiles were far more common. ([packages by agents](../../sources/papers/doi.org-10.1109-access.2026.3764482-b6230e.md))

### The agent and the pipeline

- Anyone who can write to a repository on GitHub can read its secrets, except those kept behind an approval by a person. ([GitHub Actions security](../../sources/articles/docs.github.com-en-actions-reference-security-secure-use-03b05e.md))
- Hidden text on GitHub already tries to mislead coding agents. ([hidden text on GitHub](../../sources/papers/2611.28763.md))
- Repairs of security holes in public packages are visible before any warning. The best agent missed 59% of 89 such repairs, so take new versions quickly. ([security fixes nobody announced](../../sources/papers/2612.13924.md))
- Run two scanners on the workflow files of the project. Nine were compared, and each misses weaknesses that it claims to cover. ([scanners for workflows](../../sources/papers/2601.14455.md))
- Isolation comes first, because every check by a model misses something. ([containing Claude](../../sources/articles/anthropic.com-engineering-how-we-contain-claude-65f1b7.md))

## Approaches compared

| Check | Finds | Misses |
|---|---|---|
| Security scanner | Known bad patterns | Missing checks, and mistakes in logic |
| Search for secrets | Keys in the code | Keys that were shown to the agent |
| Check of packages | Invented, old and unsafe ones | A trusted package that turns bad |
| Tests for what must not happen | Mistakes in rights and logic | What nobody thought of |
| Review by an agent | Some mistakes in logic | See [agentic software development](../../topics/agentic-software-development/overview.md) |
| Review by a person | Risks that need knowledge of the business | Much, when tired or when the change is large |

The table is partly our reading of the notes above.

The two findings on invented packages can both be true, in our reading: models invent names while they work, and few of these reach a finished change. The danger is during the work, when an agent installs a package.

## Best choice for each type of job

**A change by an agent to software in real use.** Default: scanner, search for secrets, check of packages and tests for what must not happen, on every change. A person reviews the risky parts. Medium confidence that asking is not enough, low for this exact mix.

| If this matters most | Change the default like this |
|---|---|
| Delivery speed | Keep all automatic checks, and ask a person only for risky files |
| Correctness and security | Two different scanners, and a person for every change |
| An agent that works without a person | An isolated space without secrets, and a list of allowed packages |

## Practical examples

Nothing yet.

## Open questions

- Which scanner finds most of the mistakes that agents make?
- How well do newer models do on the same 186 features?
- How often are coding agents attacked in real use?

## Where to look next

- [Safety and security of agents](../../topics/safety-and-security/overview.md) covers attacks on the agent itself.
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) lists the most common risks in web applications.
- [Identity and secrets](../cloud/identity-and-secrets.md) helps to avoid stored keys.

## Sources

- [Is Vibe Coding Safe? Benchmarking Vulnerability of Agent-Generated Code in Real-World Tasks](../../sources/papers/2512.03262.md), grade A
- [Debt Behind the AI Boom: A Large-Scale Empirical Study of AI-Generated Code in the Wild](../../sources/papers/2603.28592.md), grade B
- [Security-First Evaluation of Text-to-Terraform: Benchmarking LLMs and SLMs for Secure IaC Generation](../../sources/papers/doi.org-10.5753-sbseg.2026.29299-7fac5e.md), grade A
- [The Patchwork Problem in LLM-Generated Code](../../sources/papers/2607.08981.md), grade B
- [LLM Ghostbusters: Surgical Package Hallucination Suppression via Adaptive Unlearning](../../sources/papers/2605.01047.md), grade B
- [Dependency Hygiene in Agent-Authored Pull Requests](../../sources/papers/doi.org-10.1109-access.2026.3764482-b6230e.md), grade A
- [Secure use reference for GitHub Actions](../../sources/articles/docs.github.com-en-actions-reference-security-secure-use-03b05e.md), grade C
- [Who Is Prompt-Injecting Coding Agents? An Empirical Study of Hidden AI-Directed Text on GitHub](../../sources/papers/2611.28763.md), grade B
- [How we contain Claude across products](../../sources/articles/anthropic.com-engineering-how-we-contain-claude-65f1b7.md), grade C
- [DualGauge: Automated Joint Security-Functionality Benchmarking of Specification-Only Code Generation by LLMs and Coding Agents](../../sources/papers/2511.20709.md), grade B
- [Can Agentic Code Review Catch Vulnerabilities Before They Are Merged?](../../sources/papers/2610.33509.md), grade B
- [PQCMigrate-Bench: Can LLM Agents perform Real-World Post-Quantum Cryptographic Migrations?](../../sources/papers/2612.06106.md), grade B
- [PatchBench: Evaluating AI Agents for Vulnerability Patching](../../sources/papers/2609.04075.md), grade B
- [Repairing Broken Access Control in Web Applications with LLMs: An Empirical Benchmark Study](../../sources/papers/2610.34290.md), grade B
- [PatchlessBench: Can Coding Agents Spot High-Severity Fixes Inside the Patchless Window?](../../sources/papers/2612.13924.md), grade B
- [Unpacking Security Scanners for GitHub Actions Workflows](../../sources/papers/2601.14455.md), grade B
- [SecureVibeBench: Benchmarking Secure Vibe Coding of AI Agents via Reconstructing Vulnerability-Introducing Scenarios](../../sources/papers/doi.org-10.18653-v1-2026.acl-long.1107-94ef97.md), grade A
- [Human-Written vs. AI-Generated Code: A Large-Scale Study of Defects, Vulnerabilities, and Complexity](../../sources/papers/doi.org-10.1109-issre66568.2025.00035-4b2cf9.md), grade A
- [Secure Agentic Coding through Counterexample-Grounded Feedback](../../sources/papers/2610.25916.md), grade B
- [Constitutional Spec-Driven Development: Enforcing Security by Construction in AI-Assisted Code Generation](../../sources/papers/2602.02584.md), grade C
- [Specification Before Generation: A Pre-Registered, Five-Model Paired Evaluation of a Specification Frame for LLM-Generated Code in Money, Time, Idempotency, and Access Tasks](../../sources/papers/2609.23270.md), grade B
