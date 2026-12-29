---
id: web:doi.org/10.1109/tse.2025.3641486
url: https://doi.org/10.1109/tse.2025.3641486
published: "2025-12-09"
read: "2026-12-30"
depth: L3
grade: A
topics: [practice-languages,practice-coding]
---
# C2SaferRust: Transforming C Projects Into Safer Rust With NeuroSymbolic Techniques

## What the source says

- An exact tool (C2Rust) first turns C into Rust that behaves the same and is not yet safe. A small model (GPT-4o mini) then rewrites it piece by piece, and tests run after each piece. A piece that still fails after five tries stays as it was.
- The result is safer, but far from safe. In seven small tools, declarations of raw pointers fell by 25% on average, their uses by 22% and unsafe lines by 24%.
- In the functions that the tests really run, the gain was only about half as large: 13%, 13% and 14%.
- On ten programs from an older study it was the best of three tools in 39 of 50 comparisons. For unsafe lines it won on all ten. The two older tools use fixed rules and no model.
- Long functions failed more often.

## What we conclude

- Where an exact translator exists, start from its result, so that the program works at every step. Do not expect that the unsafe code is gone at the end.
- "All tests pass" says little here, because the tests reach only a small part of the functions. Write more tests before the model starts.

## Limits

- The tests of the seven tools run between 13 and 35% of their functions. A mistake in the others would not be seen.
- One of the two older tools ran on only four of the ten programs. It counts as beaten on the other six.
- One old, cheap model and one run for each program. No test for chance. The measures count unsafe parts, not real mistakes in memory.
- The open version was read, which may differ from the journal.

## Claim check

- **Measured:** Raw pointers declared and used, lines, calls and casts in unsafe code, counted by a program. Tests decide if a piece is kept.
- **Compared with:** The output of the exact tool, and two older tools with fixed rules (Laertes and CROWN). No strong model that translates the C directly in the main comparison.
- **Size of the effect:** Falls of 25, 22 and 24% in all code, and of 13, 13 and 14% in functions that tests run. Unsafe calls fell by 8 and 7%.
- **Typical or best:** Averages over seven tools. The abstract gives the best cases instead, 38 and 28%.
- **Sample and chance:** 17 programs, one run. Chance was not tested.
- **Costs:** 0.01 to 2.10 dollars and under 5 minutes to nearly 14 hours for each program.
- **End result:** A step on the way: fewer unsafe parts, with the old tests still passing.
- **Holds for:** Command-line tools in C of up to about 43,000 lines, GPT-4o mini, Rust of 2022.
- **Cause or link:** Before and after on the same program, so the gain comes from the tool. Removing single parts of it changed little in three programs.
- **Version:** Version 2 on [arXiv](https://arxiv.org/abs/2501.14257), of 2025-12-04, five days before the journal. Not withdrawn.
- **Where:** 25, 22, 24 and 8%: Table 2a, p. 8. 13, 13, 14 and 7%: Table 2b, p. 8. 39 of 50: last rows of Table 3, p. 10. Four of ten: footnote 6, p. 8. Parts removed: Table 4, p. 11. Time: section 4.3, p. 7. Dollars: Table 6, p. 13. Functions that tests run: Table 8, p. 14.
