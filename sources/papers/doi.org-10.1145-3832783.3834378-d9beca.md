---
id: web:doi.org/10.1145/3832783.3834378
url: https://doi.org/10.1145/3832783.3834378
published: "2026-10-07"
read: "2026-12-30"
depth: L3
grade: A
topics: [frameworks-and-platforms]
---
# Understanding Bugs in Modern Agentic Frameworks

## What the source says

- Sorts 409 fixed bugs of LangChain, LangGraph, CrewAI, AutoGen and SmolAgents by sign, cause and place.
- 54% showed as a crash or an error message, 11% as a failed start and 10% as a wrong output. Steps in an unexpected order made up 5%, ignored settings 3%, and a wrong or incomplete record of the run 3%.
- 52% had an ordinary programming mistake as cause. 22% had one that only agent frameworks have, most often a mismatch with a model.
- The part that connects to models had the most bugs, 25%, before the part that coordinates steps and agents with 20%. The order differs by framework: in CrewAI coordination led clearly, in SmolAgents the part that runs tools and code.
- 47% of the fixes in the model part came with a test, against 66% for coordination. The parts for stored knowledge (45%) and for running and monitoring (31%) were lower still.
- 16 of 35 chosen bugs could also be found or made in at least one other framework.

## What we conclude

Test the order of steps, your settings and the run record after every framework upgrade. No framework studied is shown to be safer.

## Limits

- Only reported and fixed bugs count. The authors say that silent failures are missing, so crashes are probably overrated. Another study of five frameworks sorts most reports as wrong results.
- LangChain was cut to a sample of 100, so the shares describe this collection and not how common a bug is. The authors say so.
- Bugs up to August 2025. For the 35 transfer tests some were picked because they looked likely to transfer.

## Claim check

- **Measured:** Sign, cause, place and trigger of 409 fixed bugs, sorted by hand by two authors, with a third for disagreements.
- **Compared with:** An earlier study of three libraries for language models. No comparison with ordinary software.
- **Size of the effect:** All percentages are shares of the 409 bugs, except the shares with a test, which are shares of the fixes in one part, such as 47 of 101.
- **Typical or best:** Totals over five frameworks. AutoGen gives 146 of the bugs and LangGraph 17.
- **Sample and chance:** 820 candidates, 501 checked, 409 kept. Agreement between the two sorters was above 0.89 after the first rounds. Links between cause, sign and place were tested (p below 0.001).
- **Costs:** Not stated.
- **End result:** No. It counts bugs, not harm to users or time lost.
- **Holds for:** The core code of five Python frameworks, not mistakes of the people who use them.
- **Cause or link:** Records only. The causes were read from the fixes.
- **Version:** Published at ASE 2026, read in the open copy on arXiv (2604.08906).
- **Where:** 409 and the sample: p. 3; signs: Table 1, p. 5; causes: Table 2, p. 7; parts and tests: Table 3, p. 8; 16 of 35: p. 9; limits: p. 10.
