---
id: web:doi.org/10.5281/zenodo.24935905
url: https://doi.org/10.5281/zenodo.24935905
published: "2026-12-07"
read: "2026-12-30"
depth: L3
grade: B
topics: [practice, agentic-software-development, human-oversight]
---
# The Verification Bottleneck in AI-Assisted Software Delivery

## What the source says

- A review of 20 studies and reports, with a calculation and a model of a team of five reviewers. Once review is the tight spot, writing code faster adds nothing.
- Changes by agents would have to be up to 65% cheaper to review for each line before output rises, and in the mildest case no cheaper at all.
- With 26% more changes of the usual kind the simulated team finished 26% more. With the same number of more changes that were 2.5 times larger and less often accepted, it finished 58% fewer changes, but about 4% more lines.
- Checks before review and a limit on size kept the team stable. A limit on open work cut the wait from hundreds of hours to under two, and cost about 10% of the lines.

## What we conclude

Spend on cheaper checking, not on faster writing, once review is what holds you up. Keep changes small.

## Limits

- A preprint by one author. The main result comes from a calculation and a simulation with 20 random runs, not from a real team.
- The effort to review a line was assumed, not measured. That checks before review halve it is an assumption too, so the good result of those checks is built in.
- The 20 sources were not chosen by a strict search, and several are reports by sellers.

## Claim check

- **Measured:** nothing in a real team. The simulation counts finished changes, lines and waiting time.
- **Compared with:** a simulated team with changes by people only.
- **Size of the effect:** 58% fewer finished changes in the bad case, 26% more in the good one.
- **Typical or best:** both ends are shown.
- **Sample and chance:** 20 random runs for each case, with the spread given.
- **Costs:** about 10% of the lines for the limit on open work.
- **End result:** accepted changes in a model.
- **Holds for:** teams where review is the tight spot.
- **Cause or link:** follows from the assumptions.
- **Version:** 7 December 2026.
- **Where:** 0 to 65%: Table 5. Cases: Table 6 and the text after it. Method: section 3.3 and 3.4. Limits: section on validity.
