---
id: web:doi.org/10.1038/s41586-025-08661-4
url: https://doi.org/10.1038/s41586-025-08661-4
published: "2025-03-19"
read: "2026-12-30"
depth: L3
grade: A
topics: [workflows-and-orchestration]
---
# Optimizing generative AI by backpropagating language model feedback

## What the source says

- Written criticism by a model is passed back through all steps of a system to improve each part, such as prompts, code, molecules or treatment plans.
- It solved 36% of hard programming tasks, against 31% for an earlier way of criticising and trying again.
- On hard science questions it reached 55.0%. The same model alone reached 51.0% in the authors' test and 53.6% in its maker's report.
- Prompts tuned this way for a cheap model did as well as DSPy on two tasks and better on one, 91.9 against 84.9%.

## What we conclude

- A second method, after DSPy, to improve a chain of steps by feedback and not by hand. The gains are small to middling.

## Limits

- By the makers. It used GPT-4o and older models.
- On the science questions it answered several times and took the most common answer. The comparison had one answer, so part of the gain may come from that.
- Molecules were judged by computer models and treatment plans by calculation. Nothing was tried in a laboratory or on a patient.
- Published in Nature. The open version of 2024 was read, and its numbers may differ.

## Claim check

- **Measured:** tasks solved, questions right, and calculated scores for molecules and plans.
- **Compared with:** the model alone, an earlier method of criticism, and DSPy.
- **Size of the effect:** 5 points in programming, 1.4 to 4 points in science, 0 to 7 points against DSPy.
- **Typical or best:** averages. The earlier method had one example in its prompt and this one none.
- **Sample and chance:** five runs in programming with a spread of 1 to 2 points. For science and prompts no spread is given in the parts read.
- **Costs:** up to one more call for each link between steps in each round. No amount in money.
- **End result:** for programming and questions yes, for medicine and chemistry no.
- **Holds for:** tasks where a result can be criticised or tested.
- **Cause or link:** cause, with the unequal number of answers as an exception.
- **Version:** open version, arXiv 2406.07496, June 2024.
- **Where:** programming: Table 1, p. 8. Science: Table 2, p. 10, and the vote: section 3.2, p. 9. Prompts: Table 3, p. 11.
