---
id: web:metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main
url: https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/
published: "2026-03-10"
read: "2026-12-28"
depth: main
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
- Scores judged by maintainers also seemed to improve more slowly each year (9.6 points a year less, standard error 5.5). METR calls this weak evidence, and it disappears when only the best model of each period is counted.

## What we conclude

Passing tests is a filter, not proof that a change is ready. Someone choosing a coding agent should have a sample of its work reviewed by the people who would have to accept it. They should also review some human changes the same way, because reviewers refuse good human work too.

## Limits

- METR publishes this as a note with less review than its research posts.
- One benchmark, one agent setup, three Python projects and four reviewers. The newest model was Claude Sonnet 4.5.
- The agents had one attempt and no feedback, which a human author would normally get. METR says better prompting might close much of the gap.
- Reviewers had no automated checks to look at, and could have recognised old human changes.
- Changes that failed the tests were counted as refused. A small check supports this: a valid change was wrongly failed in 1 of 27 tasks.
- Grade B because it is a measured, independent study without peer review.
