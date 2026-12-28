---
id: web:doi.org/10.1038/s41586-024-07421-0
url: https://doi.org/10.1038/s41586-024-07421-0
published: "2024-06-19"
read: "2026-12-29"
depth: main
grade: A
topics: [evaluation,foundations]
---
# Detecting hallucinations in large language models using semantic entropy

## What the source says

- Ask the same question several times and see whether the meaning of the answers differs. This finds answers that the model made up, without knowledge of the subject.

## What we conclude

- A cheap check where no source exists: ask several times, and pass on to a person when the answers differ in meaning.

## Limits

- It misses mistakes that the model repeats every time. It was better than other ways to notice a guess, 0.79 against about 0.69, where 0.5 is chance and 1 is perfect. So it still misses many. It needs several answers for each question. Models of 2023, with short answers. Published in Nature.
