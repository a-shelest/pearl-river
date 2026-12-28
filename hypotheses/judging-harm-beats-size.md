---
status: open
job: Deciding which agent changes may merge without a person
opened: "2026-12-28"
result_expires: none
---
# Judging how much harm a change could do picks the changes that can skip a person better than its size does

## Null hypothesis

For the same share of changes that skip a person, choosing by possible harm lets through as many faulty changes as choosing by size.

## What would disprove it

Written before looking for evidence. The comparison needs the same projects and about the same share of changes skipping a person. Any one of these makes it wrong:

- Changes chosen by size alone are reverted, corrected or cause incidents no more often than changes chosen by possible harm, in at least two independent studies or data sets.
- A judgement of possible harm adds nothing once the size of the change and the files it touches are known.
- People or models who judge the same changes disagree so often that the choice is close to chance.

If a mix of both works clearly better than either, the hypothesis must be rewritten as advice on the mix.

## Evidence it came from

- [Roblox's report](../sources/papers/2612.17494.md) suggested it, because it judges possible harm separately from whether the code is correct. This does not count as proof.
- [Meta's report](../sources/papers/2605.30208.md) suggested that a predicted risk can decide what skips a person. This does not count as proof.

## Evidence for

Nothing yet.

## Evidence against

Nothing yet.

## History

- 2026-12-28: opened. Our default for review uses both size and harm, without evidence on which of them matters. An answer would make that advice simpler or stricter.
