---
status: Partial
confidence: medium
applies_to: "Projects that lead a coding agent through specification, plan, building and review"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 12
disagreement: "Sellers claim fewer bugs, and a study of 119 public projects found none. Practitioners differ on whether a specification is worth keeping after the change"
---
# Guided development processes compared

Open projects that give a coding agent a process, such as Spec Kit, OpenSpec, BMAD and Superpowers.

## Short answer

Use one for larger new features, and a direct request for small changes. Start with **OpenSpec** when the code already exists, or **Superpowers** when one developer wants a process that starts by itself. Take Spec Kit when a company wants to adapt the steps, and BMAD when several people must decide much before coding.

Confidence is medium that writing down the wish first helps an agent with larger work. Do not choose these tools to get fewer bugs: in a large study of public projects that claim did not hold. It is low for the choice between the tools. One test measured three of them side by side, and the differences were too small to rank them. Superpowers was not in it.

Changed on 2026-12-29: this page said that nobody had measured the finished software of these tools side by side. A test from October 2026 did.

## What is known

- In one company's test with 50 real tasks, reviewers accepted 40 to 42 with a guided process and 36 with a direct request of the same text. That gap could be chance. It was large for features, data pipelines and changes to three or more files, and absent for repairs and small tasks. Spec Kit, Kiro, BMAD and OpenSpec came out alike, and OpenSpec was the quickest of them. ([four processes and a direct request](../sources/articles/uvik.net-blog-spec-driven-development-benchmark-e6acdc.md))
- People who use such tools report more reliable agents, and pay with more tokens and more reading. One team wrote on Reddit that it measured up to three times the tokens and about twice the time of a direct request. ([specifications in practice](../sources/papers/2608.25202.md))
- They use them for new features and mostly not for small tasks, repairs or scripts. ([specifications in practice](../sources/papers/2608.25202.md))
- OpenSpec and Spec Kit account for 85% of use in a sample of public projects. ([specifications in practice](../sources/papers/2608.25202.md))
- One author scored the tools from their documents. BMAD covers the most of the process with 10 of 12 points, Spec Kit got 8, OpenSpec 6 and Get Shit Done 4. The author made one of the six tools compared, so treat this as an opinion. ([six process tools compared](../sources/papers/2606.04967.md))
- Specifications go out of date. In projects with OpenSpec, three models found that about 10% of the examples whose test was edited later no longer agreed with that test. By hand 61% of these reports were right. ([specifications that go stale](../sources/papers/2612.40537.md))
- The claim that written specifications lead to fewer bugs did not hold in 88,052 changes of 119 public projects. None of them used one of the tools on this page. ([do specifications prevent bugs](../sources/papers/doi.org-10.2139-ssrn.6515898-5c5fb6.md))
- Short exact rules did help: breaches of the named rules fell from 148 to 23 in 250 small programs by five models. Whether the programs worked was not tested. ([a short frame of rules before the task](../sources/papers/2609.23270.md))
- In a strict process the agent mostly stayed within its files, but the agent that led the work judged its own checks too kindly, and once added work to an approved plan. More than half of the nine pieces of work were texts and not software. There was no comparison, so it does not show that the process helps. ([gated process on nine features](../sources/papers/2611.05094.md))
- Projects with the best specifications spent 11.8% of commits on bug fixes, and those with the worst 20.4%. The better ones also had four times as many contributors, and a code checker found about as many bugs in both, so this does not prove a cause. ([what good specifications contain](../sources/papers/2610.07534.md))
- Naming the requirement beside each piece of code let a program find most invented parts. Spec Kit and OpenSpec have no such check. ([marking code with requirements](../sources/papers/2606.30689.md))
- Security rules written for the application lowered failed tests of a server from 50 to 36 of 221. ([security in specifications](../sources/papers/2606.00167.md))

## Approaches compared

| Project | Best for | Licence | Watch out for |
|---|---|---|---|
| [OpenSpec](../sources/repos/fission-ai--openspec.md) | Changes to existing code, one folder for each change | MIT | No roles and no checks of its own |
| [Superpowers](../sources/repos/obra--superpowers.md) | One developer. Starts by itself, with tests first and reviews | MIT | It also starts for small work, so say when you want a direct change |
| [Spec Kit](../sources/repos/github--spec-kit.md) | Companies that switch agents and adapt the steps | MIT | Text and code drift apart when nobody checks |
| [BMAD Method](../sources/repos/bmad-code-org--bmad-method.md) | Products with several people and open questions | MIT | The most work and discipline |
| [AI-DLC](../sources/repos/awslabs--aidlc-workflows.md) | Approvals on record, for example at AWS customers | MIT-0 | Young, and few users so far |
| [Compound Engineering](../sources/repos/everyinc--compound-engineering-plugin.md) | Teams that want each change to teach the next one | MIT | 36 skills to learn |
| A direct request with a failing test | Small changes and repairs | None needed | Nothing is written down for later |

The columns "best for" and "watch out for" are our reading of the projects' own pages and of [six process tools compared](../sources/papers/2606.04967.md).

## Best choice for each type of job

| Job | Default | Choose something else when |
|---|---|---|
| A larger feature in existing code | OpenSpec | You want tests and reviews built in: Superpowers |
| One developer who wants a full process | Superpowers | The change is small: a direct request |
| A standard for a whole company | Spec Kit with your own steps | Approvals must be recorded: AI-DLC |
| A new product with many open questions | BMAD | One person decides everything: Superpowers |
| A small change or repair | A direct request with a failing test | A mistake would be costly: write down what must not change |

With any of them, do three things that the tools leave to you: name an owner for the text, link each requirement to a test, and let something outside the agent decide whether a check passed.

## Practical examples

- One engineer with four agents and written specifications delivered work planned for four people in half the time. It is a single case, and the engineer is one of the authors. ([one-person team](../sources/papers/2605.18461.md))

## Open questions

- Does a guided process reach a tested release more often than a direct request with the same content? One company's test says yes for larger work. This is the first planned sample of this project.
- Does Superpowers do as well as the tools that were tested?

## Where to look next

- [SpecMine](https://arxiv.org/abs/2608.25202) is a public collection of 470,795 specification files with their history.
- [EPIC](https://arxiv.org/abs/2610.07534) lists 40 practices for a good specification.

## Sources

- [Spec-Driven Development Benchmark 2026](../sources/articles/uvik.net-blog-spec-driven-development-benchmark-e6acdc.md), grade B
- [Spec-Driven Development as Prescribed and as Practiced](../sources/papers/2608.25202.md), grade B
- [From Prompt to Process: a Process Taxonomy and Comparative Assessment of Frameworks Supporting AI Software Development Agents](../sources/papers/2606.04967.md), grade C
- [Spec Decay in OpenSpec: An Empirical Study of Spec-Code Contradictions](../sources/papers/2612.40537.md), grade B
- [A Gated Spec-Driven Workflow: An Audit-Trail Study of Coding-Agent Work](../sources/papers/2611.05094.md), grade C
- [The EPIC Framework for Spec-Driven Development](../sources/papers/2610.07534.md), grade B
- [Citation Discipline in Spec-Driven Development](../sources/papers/2606.30689.md), grade B
- [Specification-Driven Development Benchmark: Security Knowledge Transition](../sources/papers/2606.00167.md), grade B
- [One Developer Is All You Need](../sources/papers/2605.18461.md), grade B
- [github/spec-kit](../sources/repos/github--spec-kit.md), grade C
- [Fission-AI/OpenSpec](../sources/repos/fission-ai--openspec.md), grade C
- [bmad-code-org/BMAD-METHOD](../sources/repos/bmad-code-org--bmad-method.md), grade C
- [obra/superpowers](../sources/repos/obra--superpowers.md), grade C
- [EveryInc/compound-engineering-plugin](../sources/repos/everyinc--compound-engineering-plugin.md), grade C
- [awslabs/aidlc-workflows](../sources/repos/awslabs--aidlc-workflows.md), grade C
- [Does Spec-Driven Development Reduce Defects? An Empirical Test of Industry Claims Across 119 Open-Source Repositories](../sources/papers/doi.org-10.2139-ssrn.6515898-5c5fb6.md), grade A
- [Specification Before Generation: A Pre-Registered, Five-Model Paired Evaluation of a Specification Frame for LLM-Generated Code in Money, Time, Idempotency, and Access Tasks](../sources/papers/2609.23270.md), grade B
