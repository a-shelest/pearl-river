---
id: web:doi.org/10.18653/v1/2026.findings-acl.523
url: https://doi.org/10.18653/v1/2026.findings-acl.523
published: "2026-01-01"
read: "2027-01-01"
depth: L3
grade: A
topics: [industry-finance,evaluation]
---
# Finch: Benchmarking Finance & Accounting across Spreadsheet-Centric Enterprise Workflows

## What the source says

- In 172 pieces of work with real spreadsheets and mails, people judged that GPT-5.1 Pro finished 38.4%, at 16.8 minutes each. Claude Sonnet 4.5 finished 25.0%.
- Work with more than two steps went worse: 23.5% against 44.3% for shorter work.
- Of the failures of the second system that were looked at, 35% came from wrong formulas and 25% from taking the wrong data.
- A model as judge agreed with people on 82 and 90% of the cases, and was a little more generous.

## What we conclude

- Real, untidy spreadsheets still need a person who checks each result, above all the formulas and the ranges.

## Limits

- Models of the end of 2025. Only two systems were judged by people. Claude Opus 4.5 was judged by a model alone.
- Many of the files come from one company, Enron, in the early 2000s, and the rest from public bodies and firms.
- No person did the same work, so we do not know how often people pass. Finished products did better than a single call to the same kind of model, 42 against 32% when a model judged. Published in Findings of ACL 2026.

## Claim check

- **Measured:** share of whole pieces of work judged as passed, by people with a reference answer.
- **Compared with:** two products with each other, and single calls to models. No comparison with people.
- **Size of the effect:** 38.4 against 25.0% of 172 pieces of work.
- **Typical or best:** averages. By kind of task the better system got from 0% (translation) to 39.2% (calculation).
- **Sample and chance:** 172 pieces of work, one run each. Chance was not tested.
- **Costs:** 16.8 minutes for each piece of work on average. Money is not stated.
- **End result:** finished office work, where one wrong step fails the whole piece.
- **Holds for:** finance and accounting work in files, with products of late 2025.
- **Cause or link:** a measurement, not an experiment. The products differ from the single calls in several ways at once.
- **Version:** the published version in Findings of ACL 2026.
- **Where:** 38.4 and 25.0%: Tables 4 and 6. Time and number of steps: section 3.2 and Table 2. Kinds of task: Table 3. Failures: section 3.3. Judge: section 3.2. Limits: section 7.
