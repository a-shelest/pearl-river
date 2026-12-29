---
status: Partial
confidence: medium
applies_to: "Hiring, up to the end of 2026. Little on other work of personnel departments"
disagreement: "AI scoring was fairer than people in one study and unfair in others"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 5
---
# Hiring and human resources

Where agents help to choose and hire people, and what has been measured.

## Short answer

Let a voice agent hold the first interview, in the same way for everyone, and let people decide. In a trial with 70,000 applicants this led to more offers and to people who stayed longer. Do not let a model rank written applications: it prefers texts written by AI over those by people, and reads origin and gender from small signs. In the EU hiring counts as a high-risk use, with duties from December 2027. See [human oversight](../../topics/human-oversight/overview.md).

## What is known

### Interviews

- For simple jobs in customer service in the Philippines, 70,000 applicants were interviewed by a person or by a voice agent. After the agent 9.73% got offers, against 8.70% after a person, which is 12% more. More started and stayed. Recruiters gave the agent's interviews higher marks than their own, so part of the gain may be kinder judging. Given the choice, 78% took the agent. ([job interviews by voice agents](../../sources/papers/2607.28222.md))
- When applicants had to record answers alone, more than half fewer went on, also among the best. ([interviews without a partner](../../sources/papers/doi.org-10.65864-xfhmwm34h6-e5f25b.md))
- In the same study an AI program for scoring interviews predicted who had a new job a year later at least twice as well as recruiters, and marked women and minorities higher than people did. ([interviews without a partner](../../sources/papers/doi.org-10.65864-xfhmwm34h6-e5f25b.md))

### Written applications

- Large models prefer a summary that they wrote over the one by the person, by 67 to 82 points at equal quality. Between texts by two models the gap is small, so applicants who write without AI lose. An instruction or a vote of three models cut the gap to 23 to 61 points, but did not remove it. Corrected on 2026-12-30: this line did not say that the comparison is with people. ([models that prefer their own style](../../sources/papers/2509.00462.md))
- 18 models guessed origin and gender from hobbies and languages, although names were removed, and favoured some groups. ([hidden signs in applications](../../sources/papers/2603.05189.md))
- With AI on the side of applicants, employers choose 4 to 9% less accurately. ([applications written with AI](../../sources/papers/doi.org-10.1287-mnsc.2024.07027-b21776.md))

## Approaches compared

| Step | What the evidence says |
|---|---|
| Voice agent asks, people decide | Better results in the largest trial |
| Applicant records answers alone | Many good people leave |
| Model ranks written applications | Unfair in tests with fixed, equal quality |
| Model scores interviews | One good result for one commercial program |

## Best choice for each type of job

This default is also in [best-fit.md](../../best-fit.md).

| Job | Default | Choose something else when |
|---|---|---|
| First interview with many applicants | A voice agent asks the same core questions in a real conversation. People read or hear it and decide | Few applicants, or people who cannot or do not want to speak with a machine: a person |

Confidence is medium. One very large trial supports it, for simple jobs in one country.

## Practical examples

Nothing yet beyond the trials above.

## Open questions

- Does the result hold for skilled work and in other countries?
- What do agents do for training, pay and questions of employees?

## Where to look next

- [Bias in agents with memory for recruiting](https://doi.org/10.1145/3773966.3779376) shows in a simulation that memory adds and strengthens unfair choices. Peer reviewed. Abstract read only.
- [Bias by names in models that search applications](https://arxiv.org/abs/2407.20371) is an earlier test with 500 applications. Abstract read only.

## Sources

- [Voice AI in Firms: A Natural Field Experiment on Automated Job Interviews](../../sources/papers/2607.28222.md), grade B
- [A Brave New World of Hiring: A Natural Field Experiment on How Asynchronous Interviews and AI Assessment Reshape Recruitment](../../sources/papers/doi.org-10.65864-xfhmwm34h6-e5f25b.md), grade B
- [AI Self-preferencing in Algorithmic Hiring: Empirical Evidence and Insights](../../sources/papers/2509.00462.md), grade B
- [Small Changes, Big Impact: Demographic Bias in LLM-Based Hiring Through Subtle Sociocultural Markers in Anonymised Resumes](../../sources/papers/2603.05189.md), grade B
- [Does AI Cheapen Talk? Theory and Evidence from Global Entrepreneurship and Hiring](../../sources/papers/doi.org-10.1287-mnsc.2024.07027-b21776.md), grade A
