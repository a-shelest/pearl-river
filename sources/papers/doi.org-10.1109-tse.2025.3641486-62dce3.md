---
id: web:doi.org/10.1109/tse.2025.3641486
url: https://doi.org/10.1109/tse.2025.3641486
published: "2025-12-09"
read: "2026-12-29"
depth: main
grade: A
topics: [practice-languages,practice-coding]
---
# C2SaferRust: Transforming C Projects Into Safer Rust With NeuroSymbolic Techniques

## What the source says

- An exact tool first turns C into Rust that behaves the same and is not yet safe. A model then rewrites it piece by piece, and tests run after each piece.
- The result is safer, but far from safe. Declarations of raw pointers fell by 25% on average, their uses by 22% and unsafe lines by 24%.
- It did better than two older tools in 39 of 50 comparisons. Long functions failed more often.

## What we conclude

- Where an exact translator exists, start from its result, so that the program works at every step. Do not expect that the unsafe code is gone at the end.

## Limits

- Seven small tools, and ten programs from an older study. Published in IEEE TSE. The open version on [arXiv](https://arxiv.org/abs/2501.14257) was read, which may differ from the journal. We did not find a test for chance in the parts read.
