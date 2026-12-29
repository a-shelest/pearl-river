---
id: web:doi.org/10.1145/3340571
url: https://doi.org/10.1145/3340571
published: "2019-10-12"
read: "2026-12-30"
depth: L3
grade: A
topics: [practice]
---
# On the Impact of Programming Languages on Code Quality

## What the source says

The authors repeated a well-known study of 2014. It had linked programming languages to the number of bug fixes in 729 projects on GitHub, with 17 languages and 1.5 million commits.

- **Repeating it worked only in part.** One of four questions gave about the same answer, one gave it only with other groups of languages, and two could not be repeated because code or data was missing.
- **The data had errors.** One in five commits was missing, 80% of those in Perl. Files of translations were counted as TypeScript code. Of the commits labelled as bug fixes, 36% were none, and 11% of the real ones were missed.
- **Most of the result went away.** The first study found 11 languages linked to more or fewer bug fixes. After cleaning the data and counting the doubt about the labels, 4 were left: more fixes for C++, fewer for Clojure, Haskell and Ruby.
- **What was left is small.** For projects with the most and the least fixes, C++ and Clojure, the expected ranges overlap for the most part.

## What we conclude

For software written by people, there is no good proof here that the choice of language changes the number of defects much. It is useful as the side of people when we ask whether the language matters more with agents. It also shows how to check a study of repositories: read a sample of its labels by hand before you believe a small effect.

## Limits

- It looks at public projects from before 2014, where teams chose their language for many reasons. The domain and the age of a project were not taken into account.
- A commit that looks like a bug fix stands in for a defect. Defects that nobody fixed are not seen.
- It compares languages, and not types switched on and off in the same language.
- "Not shown" is not proof that languages make no difference.

## Claim check

- **Measured:** Commits labelled as bug fixes for each project and language, found by words in the message. Not defects themselves.
- **Compared with:** The first study's own numbers, and each language with the average of all.
- **Size of the effect:** From 11 languages with a link to 4. The coefficient of C++ fell from 0.23 to 0.16 and that of Clojure from -0.29 to -0.15.
- **Typical or best:** All languages in the data are shown. C++ and Clojure are the extremes.
- **Sample and chance:** 708 projects and 1.4 million commits after cleaning. Corrected for many tests, and the doubt in the labels was simulated 100,000 times. Ten developers judged 400 commits.
- **Costs:** Over six months of work to repeat one study.
- **End result:** No. Bug fixes in records, not failures that users saw.
- **Holds for:** Open projects with many stars, written by people before 2014.
- **Cause or link:** A link only. The authors say so.
- **Version:** Version 2 of 2019-04-24 of [the authors' copy](https://arxiv.org/abs/1901.10220). Published in an ACM journal in October 2019. Not withdrawn when all papers were checked on 2026-12-29.
- **Where:** Repeating: section 3.3, p. 10. Missing commits: p. 10. Translations: p. 11. 36% and 11%: p. 12. The four languages and the coefficients: Table 6 (a) and (e), p. 15. Overlap: Figure 6, p. 15 and 16. Limits: section 5, p. 15 to 18. Six months: section 7, p. 20.
