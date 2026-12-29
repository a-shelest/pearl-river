---
id: web:fion.ac/jellyfish.pdf
url: https://fion.ac/jellyfish.pdf
published: "2026-12-16"
read: "2026-12-30"
depth: L3
grade: B
topics: [agentic-software-development]
---
# Artificial Intelligence in the Firm: Bottlenecks in Software Production

## What the source says

Two researchers at Harvard follow 720,542 workers at 655 firms from January 2021 to August 2026, with records of code, tasks and calendars. They compare firms that had just adopted an AI tool with firms that adopted it later.

**Twelve months after agents arrived**

- Each worker opened 35.7% more pull requests and saved 36.0% more changes. Lines of code rose by 44.0%, but that number could just be chance. Only about 63 of every 100 extra pull requests were merged, against 86 of 100 before.
- Finished tasks rose by 13.7% and finished large pieces of work by 18.0%. Both could be chance. A rise of more than 30.7% in tasks can be ruled out.
- The number of engineers showed no clear change. Anything from 15.6% fewer to 10.5% more fits the data. Reports of bugs did not clearly change either.
- A change took 56.1% longer from the request for review until it was merged, 1.99 days more than the usual 3.56. For changes with a comment, the wait for a reviewer rose by 59.9% and the review itself by 58.5%. Reviewers wrote 38.6% more comments.
- Firms with many code projects had the longer delays: 69.7% more time, against 25.4% in firms with few.

**Other findings**

- Tools that only complete code raised pull requests by 20.9%. They had no clear effect on finished tasks or on review.
- 79.1% of the firms had used some AI tool for review. But only 10.8% of all changes got a comment from one, and people wrote most comments. The study did not measure what such tools do to the delay.
- In the authors' model, 62.4% of the gain that gets lost between code and finished work is lost at review.

## What we conclude

Plan for review before you buy more writing. It is not known from this study whether AI review would shorten the delay, because firms still used it for few changes.

## Limits

- A working paper, not peer reviewed, with data from one supplier of measuring tools. The supplier checked it only for secrets.
- Firms chose when to adopt, and larger ones came first. The authors correct for size, and the trends before were alike.
- In the average firm at least a third of the developers used agents after a year, so agents did not write most of the code.
- Finished tasks in Jira are a rough measure of output, and testing and release were not measured apart from review.
- Part of the longer review may come from worse code.

## Claim check

- **Measured:** Records of code, tasks and calendars for each firm and month. Finished tasks and time to merge are the measures that matter here.
- **Compared with:** Firms that had not adopted the tool yet. The effect of agents comes on top of tools that complete code.
- **Size of the effect:** Pull requests: 1.73 more for each worker and month, on 4.83. Finished tasks: 13.7%, unclear, on 1.80 to 3 a month. Time to merge: 1.99 days more, on 3.56.
- **Typical or best:** Averages over firms, twelve months after adoption.
- **Sample and chance:** 655 firms. Errors are grouped by firm. Clear: pull requests, saved changes, time to merge, waiting and review time, comments for each change. Just not clear: lines of code, finished tasks, large pieces of work, share of changes that were blocked.
- **Costs:** The usual worker used agents for 178 dollars a month and the mean was 808, in the firms with such data in July 2026.
- **End result:** Yes, as finished tasks and bug reports. Not sales or value for users.
- **Holds for:** Firms that pay for a measuring tool, with GitHub and Jira, up to August 2026.
- **Cause or link:** A cause is plausible, as firms adopted at different times and the trends before were flat. The part played by review comes from a model.
- **Version:** The authors' version of 2026-12-16, first written in January 2026. Not peer reviewed.
- **Where:** Data and firms: section 2.1, p. 9. Use by workers and money: section 2.4, p. 17. Code: section 4.3, p. 30 and 31. Tasks, bugs and engineers: sections 4.5 and 4.6, p. 33 and 34. Review: section 5.2, p. 37 and 38. AI review: section 5.3, p. 39. Many projects: section 5.4.2, p. 40. 62.4%: p. 42. Trends before: section 4.2, p. 30.
