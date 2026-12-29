---
id: github:langfuse/langfuse
url: https://github.com/langfuse/langfuse
published: "2023-05-18"
read: "2026-12-30"
depth: L3
grade: C
topics: [operations-and-cost, evaluation]
---
# langfuse/langfuse

## What the source says

- Records what agents do, counts tokens and cost, scores results and keeps versions of prompts.
- The code is under the MIT licence, except folders named "ee". Those hold functions for companies, such as a log for audits, rules for how long data is kept, and automatic accounts. They need a paid licence when you host it yourself.
- Hosting needs PostgreSQL, Redis or Valkey, ClickHouse and file storage beside its own two programs. One machine with Docker Compose is enough to try it, without protection against a failure. For real use the maker advises Kubernetes or a cloud setup.
- It belongs to the maker of ClickHouse.

## What we conclude

A strong open choice, and heavier to run yourself than MLflow or Phoenix. Check whether you need a rule for deleting old data, because that part is paid.

## Limits

The maker's documentation. Nothing was run, and no independent comparison of quality was found.

## Claim check

- **Measured:** does not apply. Licence and documentation were read.
- **Compared with:** nothing.
- **Size of the effect:** does not apply.
- **Typical or best:** does not apply.
- **Sample and chance:** does not apply.
- **Costs:** free to host apart from the paid folders. The price of the paid licence is not on the pages read.
- **End result:** does not apply.
- **Holds for:** version 4.
- **Cause or link:** does not apply.
- **Version:** pages and main branch opened on 30 December 2026.
- **Where:** licence: LICENSE, first list, and "Open source" page. Ways to host: "Self-host Langfuse", table of options. Services: diagram on the "Open source" page. Owner: copyright line of LICENSE.
