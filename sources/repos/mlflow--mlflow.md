---
id: github:mlflow/mlflow
url: https://github.com/mlflow/mlflow
published: "2018-06-05"
read: "2026-12-30"
depth: L3
grade: C
topics: [operations-and-cost, evaluation]
---
# mlflow/mlflow

## What the source says

- Records runs of agents and models in the OpenTelemetry format, with time and tokens for each step. It scores them with models as judges, and keeps prompts and experiments.
- It is under Apache 2.0. It began in 2018 at Databricks.
- One command starts it, and it then keeps its data in a small SQLite file. For a team there is a ready setup with PostgreSQL and file storage.

## What we conclude

The lightest start with a full open source licence. Move from the small file to PostgreSQL when more than a few people use it.

## Limits

The maker's documentation. Nothing was run, and no independent comparison of quality was found.

## Claim check

- **Measured:** does not apply. Licence and documentation were read.
- **Compared with:** nothing.
- **Size of the effect:** does not apply.
- **Typical or best:** does not apply.
- **Sample and chance:** does not apply.
- **Costs:** free software. The cost of running it is not stated.
- **End result:** does not apply.
- **Holds for:** SQLite is the default since version 3.7.0.
- **Cause or link:** does not apply.
- **Version:** documentation "latest" and the main branch, opened on 30 December 2026.
- **Where:** licence: LICENSE.txt. Start and storage: "Self-hosting", with "Default Storage Backend Change" and "Docker Compose". Format and tokens: page "MLflow Tracing".
