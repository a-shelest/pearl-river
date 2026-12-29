---
id: web:metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main
url: https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/
published: "2026-03-10"
read: "2026-12-30"
depth: L3
grade: B
topics: [evaluation, agentic-software-development]
---
# Many SWE-bench-Passing PRs Would Not Be Merged into Main

## What the source says

METR asked four active maintainers of three open-source projects (scikit-learn, Sphinx and pytest) to review 296 changes written by AI agents. The changes were attempts at 95 tasks from SWE-bench Verified, made by five models released between mid-2024 and late 2025. Only changes that passed the benchmark's tests went to review. The maintainers were not told who wrote each change.

- They also reviewed 47 human changes that had really been merged. They accepted 68% of those, so METR measured the agents against that level and not against 100%.
- On that scale the maintainers' acceptance was about 24 percentage points below the benchmark score (standard error 2.7). Roughly half of the changes that passed the tests would not have been merged.
- Reasons for refusal were code quality, breaking other code, and not fixing the problem at all.
- The gap appeared in all three projects.
- Scores judged by maintainers also seemed to improve more slowly each year (9.6 points a year less, standard error 5.5). METR calls this weak evidence, and it is no longer more than chance when only the best model of each period is counted.

## What we conclude

Passing tests is a filter, not proof that a change is ready. Someone choosing a coding agent should have a sample of its work reviewed by the people who would have to accept it. They should also review some human changes the same way, because reviewers refuse good human work too.

## Limits

- METR publishes this as a note with less review than its research posts.
- One benchmark, one agent setup, three Python projects and four reviewers. The newest model was Claude Sonnet 4.5.
- The agents had one attempt and no feedback, which a human author would normally get. METR says better prompting might close much of the gap.
- Reviewers had no automated checks to look at, and could have recognised old human changes.
- Changes that failed the tests were counted as refused. A small check supports this: a valid change was wrongly failed in 1 of 27 tasks. Those tasks were not drawn at random.
- The uncertainty of the 68% for human work is not part of the margins given.
- Grade B because it is a measured, independent study without peer review.

## Claim check

- **Measured:** Whether a maintainer would accept the change, or ask for more work.
- **Compared with:** The tests of the benchmark, and human changes that had been merged.
- **Size of the effect:** About 24 points lower. Without the correction for human work, maintainers accepted a third to a half of what the tests did.
- **Typical or best:** All five models together. The gap differs between them.
- **Sample and chance:** 296 changes by agents and 47 by people. The gap is far more than chance, and the slower progress is not surely so.
- **Costs:** Not stated.
- **End result:** A judgement as in real review, but nothing was merged.
- **Holds for:** Small repairs of about 17 lines in mature Python projects, without a second attempt.
- **Cause or link:** Two judgements of the same changes, so a direct comparison.
- **Version:** Note of 10 March 2026, read on 30 December 2026.
- **Where:** gap and speed: section "Basic Results"; reviewers and tasks: section "Maintainers and Repositories"; 68% and 1 of 27: section "Data and Methods"; projects: section "A7. Results by Repository"; limits: section "Technical limitations".
