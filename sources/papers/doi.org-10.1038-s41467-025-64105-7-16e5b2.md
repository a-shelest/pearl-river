---
id: web:doi.org/10.1038/s41467-025-64105-7
url: https://doi.org/10.1038/s41467-025-64105-7
published: "2025-10-14"
read: "2026-12-29"
depth: main
grade: A
topics: [tools-and-protocols, evaluation, multi-agent-systems]
---
# Evaluating large language model agents for automation of atomic force microscopy

## What the source says

The authors let agents run an atomic force microscope, an instrument that feels the surface of a sample. They also made a test of 100 tasks for the whole laboratory process, from planning to analysis.

- The best model, GPT-4o, finished 65% of the tasks. It was right in 88% of tasks that only need the manual, and in 33% of those that only need analysis.
- Claude 3.5 Sonnet, which led in earlier tests of knowledge about materials, did badly in the laboratory.
- Agents sometimes did things that nobody had asked for. The authors call it sleepwalking.
- With GPT-4o several agents did better than one, 70 against 58%, on ten tasks. With the other models it made hardly a difference. Both setups were upset by small changes in the wording of instructions.

## What we conclude

Knowledge of a field does not mean an agent can run its instruments. Test on the instrument, with limits in ordinary code, before leaving an agent alone with it.

Corrected on 2026-12-29: this note said that several agents did clearly better than one. That was one model on ten tasks.

## Limits

Four models of 2024 and one kind of instrument. No test for chance was found. Peer reviewed, so grade A.
