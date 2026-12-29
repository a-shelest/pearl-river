---
id: web:doi.org/10.1109/icse.2017.75
url: https://doi.org/10.1109/icse.2017.75
published: "2017-05-01"
read: "2026-12-30"
depth: L3
grade: A
topics: [practice]
---
# To Type or Not to Type: Quantifying Detectable Bugs in JavaScript

## What the source says

The authors took 400 bugs that had been fixed in public JavaScript projects, went back to the code just before the fix, and added types by hand. The type checkers TypeScript 2.0 and Flow 0.30 each reported 60 of them, which is 15%. The authors call this a careful estimate, because these bugs had already survived testing and review. The check for missing values alone raised what TypeScript found by 58%.

## What we conclude

Checking types helps people too. So if agents make fewer mistakes with types, that alone does not show that the best choice is different for agents.

## Limits

The types were added after the fact, by researchers who knew the bug and its fix, so a team that writes types in daily work may catch fewer. It counts bugs that could be found, and does not measure teams that work with and without types. Old versions of the tools. Read through [a free copy](https://discovery.ucl.ac.uk/10064729/). Published at ICSE 2017.

## Claim check

- **Measured:** share of fixed bugs on which the type checker reports an error once types are added.
- **Compared with:** the same code without types. Two type checkers.
- **Size of the effect:** 15%.
- **Typical or best:** an average over the sample.
- **Sample and chance:** 400 bugs drawn at random from closed reports on GitHub. Interval 11.5 to 18.5%.
- **Costs:** the authors measure the work of adding types. Not read closely.
- **End result:** bugs that could have been stopped, not bugs stopped.
- **Holds for:** public bugs of JavaScript projects of 2015.
- **Cause or link:** shows what is possible.
- **Version:** the published version of 2017.
- **Where:** 60 bugs, 15% and the interval: section IV-B. 58%: section V. Sample: section III, on the size of the sample.
