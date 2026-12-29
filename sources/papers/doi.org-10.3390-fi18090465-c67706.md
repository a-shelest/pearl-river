---
id: web:doi.org/10.3390/fi18090465
url: https://doi.org/10.3390/fi18090465
published: "2026-08-29"
read: "2026-12-30"
depth: L3
grade: A
topics: [industry-finance,workflows-and-orchestration]
---
# ClaimPilot: An Open Multi-Agent Pipeline for Veterinary Insurance Claims Adjudication

## What the source says

- A small model (gpt-5-mini) reads the claim and names its kind. Fixed rules decide, every step is logged, and the process stops until a person approves.
- On 150 invented claims, 135 (90.0%) were decided correctly in a first run and 144 (96.0%) in a second one with the same settings.
- In the first run ten claims (6.7%) would have been paid that should have been refused. None was refused wrongly. Only 75% of the claims to refuse were recognised.
- Six refusals rest on facts that are not in the papers. So 96.0% is the most that the rules reach on this set, even with the right kind of claim given.
- When a model did the sums, it finished 0 of 10 claims. With code this step was exact.
- Repeating failed steps and clearing the memory between claims made no difference that could be told from chance.

## What we conclude

- For claims: a model reads the papers, code applies the policy and moves the claim forward, and a person signs.
- Repeat the whole test before you trust a number. Two identical runs differed by six points.
- Let the person look hardest at payments, because the mistakes went in that direction. Whether people catch them was not tested.

## Limits

- Invented claims for animals under one policy, made and labelled by the authors. The papers and the right answers come from the same rules, which can make them easy to read.
- The person who signs was not tested, and no single agent was compared. The authors plan both.
- The authors put the whole difference between the runs down to four claims that got stuck. That does not fit their own numbers: nine claims came out differently, and four of 150 are only 2.7 points.

## Claim check

- **Measured:** Whether the decision (pay, pay in part, refuse, send back) equals the answer computed from the true facts.
- **Compared with:** Two runs with each other, and two versions with one part removed. No person and no single agent.
- **Size of the effect:** 90.0 and 96.0% of 150 claims. With one part removed, 95.3 and 94.0%, inside that range.
- **Typical or best:** Both full runs are given. Details by kind of decision are given only for the first and weaker one.
- **Sample and chance:** 150 claims, two runs. The 95% range for the first is 84.7 to 94.7%. The parts removed: p = 1.00 and 0.25.
- **Costs:** 137 seconds for each claim, mostly starting the agent. The money is called negligible, without a number.
- **End result:** The draft decision. Not the final one after a person, and no time saved.
- **Holds for:** One invented policy, clean text, gpt-5-mini. The authors call other fields a hypothesis.
- **Cause or link:** The parts removed were an experiment. The other design choices were compared during development, some with ten cases.
- **Version:** The published article of 2026-08-29, revised on 2026-08-26. No correction shown on the page.
- **Where:** 90.0, 96.0, 6.7%, 84.7 to 94.7 and 137 s: Table 6. 75%: Table 7. 0 of 10: Table 9. 95.3 and 94.0%: Table 10. p values: section 6.9. Nine claims and four stuck: section 6.8. Six refusals: section 6.2. Person not tested: section 7.3.

Corrected on 2026-12-29: this note gave only the first run, and credited checks that later showed no effect.

Corrected on 2026-12-30: this note repeated the authors' explanation of the difference between the runs, which does not fit their own numbers.
