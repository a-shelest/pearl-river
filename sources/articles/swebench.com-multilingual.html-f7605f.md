---
id: web:swebench.com/multilingual.html
url: https://www.swebench.com/multilingual.html
published: "unknown"
read: "2026-12-30"
depth: L3
grade: B
topics: [evaluation, agentic-software-development, practice]
---
# SWE-bench Multilingual

## What the source says

The test has 300 real problems from 42 projects in nine languages. The site publishes for thirteen models which problems each one solved, in February 2026, always with the same simple agent. We added these up by language. Averages over all models were Rust 70.8%, Java 69.8, PHP 69.6, C and C++ 68.3, JavaScript and TypeScript 65.5, Ruby 62.2 and Go 52.9. Go was the lowest for twelve of the thirteen models. Cost for each problem was nearly the same, from 0.43 to 0.59 dollars.

The makers' own first test, with one model in 2025, solved 43% here and 63% of the Python problems in SWE-bench Verified. Rust was the highest there too, but C and C++ were the lowest, and not Go.

## What we conclude

The languages lie close together, except that Go did worse with this agent. The margin of chance is about ten points either way or more, so only the gap to Go says something, and it may come from the chosen problems. Do not choose a language by this list.

## Limits

The sums are ours. They were worked out again from the published records on 2026-12-30, with the same result. About 43 problems for each language, from few projects, and the Go projects may simply have harder problems. Python and C# are not in it.

## Claim check

- **Measured:** Whether a repair passes the tests of the real project, for each problem and model.
- **Compared with:** Other languages, but with other problems in other projects. The same problem in two languages, the fair comparison, is missing.
- **Size of the effect:** Go 52.9%, the others 62.2 to 70.8%, as average shares of solved problems.
- **Typical or best:** Averages over thirteen models from 39.7 to 72.7% overall.
- **Sample and chance:** 42 to 44 problems for each language, one attempt each. The site does not test for chance. The margin is our estimate.
- **Costs:** 0.43 to 0.59 dollars for each problem.
- **End result:** Partly. Passing tests is not the same as a repair that a project would accept.
- **Holds for:** Small repairs in well-known open projects: 10 changed lines at the median. Not for new services.
- **Cause or link:** Only a link. The makers say that harder problems in some languages may explain the difference.
- **Version:** Page as read on 2026-12-30. Records from February 2026.
- **Where:** 300, 42 and nine: heading "Summary". 43 and 63%, and Rust and C: "Results". 10 lines: "Limitations". Records: the table "Multilingual" on the site's front page.
