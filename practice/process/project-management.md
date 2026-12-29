---
status: Partial
confidence: low
applies_to: "Small and medium software teams that work with coding agents, 2025 and 2026"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 10
disagreement: "One team dropped sprints and did well, and one person reports success with weekly sprints. Neither compared the two"
---
# Project management

Whether teams with agents still need sprints, estimates and project managers. Planning of the work itself is on [requirements and planning](requirements-and-planning.md).

## Short answer

Use a steady flow of small, checkable tasks, limit how many wait for review, and hold one short regular talk about risks and unclear points. Leave out sprints and point estimates unless others depend on fixed dates. Let agents write lists, reports and first estimates. A person must still own the goal, the risks and the decisions. The evidence is thin: single cases, and one experiment in one company.

## What is known

### Sprints and estimates

- A team that built an insurance platform with agents dropped sprints and estimates for a steady flow of work, and finished early by its own count. It kept a monthly look back and rough sizes for budget talks. Its team, tools and support changed at the same time, so the early finish can't be credited to the missing sprints. ([insurance platform](../../sources/papers/2612.15607.md))
- One person with eight agents reports that weekly sprints with firm rules worked. ([one person and eight agents](../../sources/articles/scrum.org-node-110627-8a9bca.md))

### Who plans

- Planning by AI alone was fastest, missed more risks and caused more work to be done again. Both together missed the fewest and adapted best to a change, in one small job with one team for each way. Corrected on 2026-12-30: this line said that people alone adapted best. ([who should plan a sprint](../../sources/papers/2604.13814.md))
- One engineer with agents did a project planned for four people in half the planned time, in a single case that this engineer helped to report. The authors name knowledge of the company as the limit. ([one-person team](../../sources/papers/2605.18461.md))
- In a workshop, 40 people at a company for embedded systems expected roles and team structure to change. These are expectations and not results. ([workshop on AI-first work](../../sources/papers/2609.30863.md))

### Where the time goes

- Review is the tight spot when agents write the code. The load on each reviewer doubled in one company. See [agentic software development](../../topics/agentic-software-development/overview.md). ([enterprise study](../../sources/papers/2607.01904.md))
- A study of 655 firms confirms it: after agents arrived, a change took 56.1% longer from the request for review to the merge, and finished tasks did not clearly rise. ([655 firms](../../sources/articles/fion.ac-jellyfish.pdf-f70c9b.md))
- Changes by agents wait 17.6 hours for a reviewer, against 3.4 for others, in a supplier's records of 8.1 million changes. In the same records the release step is the longest one in good teams. ([LinearB on delivery times](../../sources/articles/linearb.io-library-software-delivery-c81e2f.md))
- With much use of AI, finished tasks for each developer rose 33.7% and incidents for each merged change more than tripled, in another supplier's records. ([Faros on teams with much AI](../../sources/articles/faros.ai-blog-ai-acceleration-whiplash-takeaways-b1b74b.md))
- At one large company, using AI for reviews did not help people to keep up. Time for reviewing and checks before the review did. ([review at one large company](../../sources/papers/2611.18939.md))
- Engineers often carry responsibility for agent code without clear rules from their company. ([engineers in a sandwich](../../sources/papers/2612.41096.md))

## Approaches compared

| Approach | Good for | Weak point |
|---|---|---|
| Steady flow with a limit on open work | Small tasks by agents, one team | Others can't plan on fixed dates |
| Sprints | Several teams or customers that need a rhythm | A two-week plan is old after a day when work is fast |
| AI alone plans | Lists, first estimates, reports | Misses risks that nobody wrote down |

The weak points in the first two rows are our judgement.

## Best choice for each type of job

| Job | Default | Choose something else when |
|---|---|---|
| One team with agents | A steady flow, a limit on work that waits for review, and a weekly talk about risks | Customers or other teams need dates: short sprints |
| Project manager's work | Agents collect status and draft plans. A person owns goals, risks and promises | No evidence supports more so far |

## Practical examples

- The insurance platform describes its whole way of working, with what replaced sprints. ([insurance platform](../../sources/papers/2612.15607.md))

## Open questions

- Does a flow or a sprint give better results for the same team? Nobody has compared them.
- How much coordination can agents do for several teams?

## Where to look next

- [Generative AI in IT project management](https://arxiv.org/abs/2604.21958) is a review. It finds the research at an early stage. Abstract read only.
- [Use of language models in Scrum in Brazil](https://conf.researchr.org/details/xp-2026/xp-2026-papers/2/Adoption-of-Large-Language-Models-in-Scrum-Management-Insights-from-Brazilian-Practi) asked 70 people. Title read only.

## Sources

- [Artificial Intelligence in the Firm: Bottlenecks in Software Production](../../sources/articles/fion.ac-jellyfish.pdf-f70c9b.md), grade B
- [Rebuilding an Enterprise Software Development Lifecycle Around Coding Agents: An Industrial Experience Report from the London Specialty Insurance Market](../../sources/papers/2612.15607.md), grade C
- [Empiricism at Machine Speed Part 3: The Agentic Case Study](../../sources/articles/scrum.org-node-110627-8a9bca.md), grade D
- [Cognitive Offloading in Agile Teams: How Artificial Intelligence Reshapes Risk Assessment and Planning Quality](../../sources/papers/2604.13814.md), grade C
- [One Developer Is All You Need: A Case Study of an AI-Augmented One-Person Squad in a Brownfield Enterprise](../../sources/papers/2605.18461.md), grade C
- [Developing a Roadmap to an AI-first Organization: A Case Study in Embedded Software Development](../../sources/papers/2609.30863.md), grade B
- [AI Writes Faster Than Humans Can Review: A Longitudinal Study of an Enterprise "2x" Mandate](../../sources/papers/2607.01904.md), grade B
- [The Last Line of Code! Reconstituting the Role of Software Engineers in Agentic Coding](../../sources/papers/2612.41096.md), grade B
- [Software delivery: find the phase where work stops](../../sources/articles/linearb.io-library-software-delivery-c81e2f.md), grade C
- [Ten takeaways from the AI Engineering Report 2026: The Acceleration Whiplash](../../sources/articles/faros.ai-blog-ai-acceleration-whiplash-takeaways-b1b74b.md), grade C
- [Level Up! AI-Driven Challenges and Adaptations to Code Review Practices](../../sources/papers/2611.18939.md), grade B
