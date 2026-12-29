---
id: web:doi.org/10.1093/jla/laae003
url: https://doi.org/10.1093/jla/laae003
published: "2024-01-01"
read: "2026-12-30"
depth: L3
grade: A
topics: [industry-legal]
---
# Large Legal Fictions: Profiling Legal Hallucinations in Large Language Models

## What the source says

- General chat models made up legal facts in at least 58% of answers to checkable questions about court cases in the United States. The range was 58% for the best of four models to 88% for the weakest.
- They did worse on harder questions and lower courts, and better on newer and better known cases. On whether one case agrees with another they were about as good as a coin.
- They often accepted wrong assumptions in the question, and were not good at knowing when they were wrong.

## What we conclude

- Never ask a general model without search about a court case.

## Limits

- Models of 2023, without search. Newer models were not tested.
- The cases were drawn at random from all years, so many are obscure. Lawyers ask more often about well-known ones.
- Only federal courts in the United States.
- Read through the authors' copy on [arXiv](https://arxiv.org/abs/2401.01301). Published in the Journal of Legal Analysis.

## Claim check

- **Measured:** share of answers that contradict the records of the court. For open questions, share of answers in which the model contradicts itself, which gives a lower limit.
- **Compared with:** the four models with each other. No lawyer and no search tool was tested.
- **Size of the effect:** 58, 69, 72 and 88%.
- **Typical or best:** averages over many kinds of question. The easiest ones went much better.
- **Sample and chance:** 5,000 random cases from each of three levels of court. Standard errors are given.
- **Costs:** not stated.
- **End result:** right or wrong facts. Not harm in a real case.
- **Holds for:** ChatGPT 4 and 3.5, PaLM 2 and Llama 2 (13 billion parameters).
- **Cause or link:** links only for age, court and fame of a case.
- **Version:** the authors' copy on arXiv.
- **Where:** 58 and 88%: introduction and Figure 1. Sample: section 4.1. Harder questions: section 5.1.1. Courts and fame: 5.1.2 to 5.1.5. Wrong assumptions: section 5.2 and Figure 8. Knowing when wrong: section 5.3.
