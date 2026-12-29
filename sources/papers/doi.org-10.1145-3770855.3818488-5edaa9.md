---
id: web:doi.org/10.1145/3770855.3818488
url: https://doi.org/10.1145/3770855.3818488
published: "2026-08-08"
read: "2026-12-30"
depth: L3
grade: B
topics: [practice, evaluation]
---
# SWE-Bench Mobile: Can Large Language Model Agents Develop Industry-Level Mobile Applications?

## What the source says

- 50 tasks from a real iPhone application in Swift and Objective-C, with written requirements and designs. The best of 22 setups passed all tests in 12% of them.
- The tests never build or start the application. They read the text of the change and look for the parts that should be there.
- The same model did up to six times better in one agent than in another: 12 against 2%, which is six tasks against one.
- A short prompt to program defensively raised the share of passed tests from 19.3 to 26.7%, but the share of finished tasks stayed at 10%. Four long prompts lowered it to 4%.
- Tasks that touch one or two files succeeded in 18%, and those with seven or more in 2%.
- The most common failure, in 54%, was a missing switch to turn the new function on and off.

## What we conclude

Large mobile applications are still hard for agents. Plan for close review, and give small tasks. The exact share is uncertain, because a change was judged by its text: some right changes may have failed, and some passed changes may not work.

## Limits

- One application with 50 tasks. One task is 2 points.
- Whether the changes build or work was not tested.
- The prompts were tried with one agent and one model, and the gain was not tested for chance.
- Grade B because of the way it was tested, although it was peer reviewed. Read in its open version.

## Claim check

- **Measured:** share of tasks where the text of the change passed all checks, and share of checks passed.
- **Compared with:** other agents and models. No person was measured on the same checks. The engineers' own change passes all of them.
- **Size of the effect:** 12% at best, 28.1% of the checks at best.
- **Typical or best:** 12% is the best. The setups range from 0 or 2 to 12%, and most lie between 4 and 10%.
- **Sample and chance:** 50 tasks. One setup was run three times and gave 6, 8 and 6%, another gave 4% each time. Ranges for the number of files are shown, no test between agents.
- **Costs:** 0.02 to 9.33 dollars for a task. The cheapest of the best three cost 1.30 dollars.
- **End result:** no. A change that looks right, not a working function.
- **Holds for:** one large iPhone application of 2025 and models up to early 2026.
- **Cause or link:** agent and prompt are causes, within the small sample. The number of files is only a link, since harder tasks touch more files.
- **Version:** open version 1, arXiv 2602.09540, February 2026. The published one was not compared.
- **Where:** 12% and 22 setups: Figure 4, p. 5. Way of testing: section 2.5, p. 4. Six times: Figure 6, p. 5. Files: Figure 5, p. 5. Prompts: Table 4, p. 6. Missing switch: section 3.9, p. 6. Limits: p. 8.
