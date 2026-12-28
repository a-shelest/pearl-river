---
id: web:doi.org/10.5753/sbseg.2026.29299
url: https://doi.org/10.5753/sbseg.2026.29299
published: "2026-09-01"
read: "2026-12-29"
depth: main
grade: A
topics: [practice, safety-and-security]
---
# Security-First Evaluation of Text-to-Terraform: Benchmarking LLMs and SLMs for Secure IaC Generation

## What the source says

Seven models wrote Terraform for AWS in 17 situations. Setup code that was valid was often not safe. With detailed instructions on security, the best model (Claude Opus 4) passed the scanner Trivy in 92.5% of cases, but Checkov in only 23.1%. Without such instructions it passed Trivy in 3% and Checkov never.

Other models were far behind: GPT-5.4 passed Trivy in 16.4%, and small models almost never, whatever the instructions. Checkov is the stricter one: nothing passed it and failed Trivy. Sending the scanner's messages back raised GPT-5.4 from 17.7 to 61.4% on Trivy, but hardly on Checkov.

## What we conclude

Valid does not mean safe. Write the security rules into the request, and run a scanner on the result. Which scanner you choose decides what "safe" means: here every setup that failed the milder one also failed the strict one.

## Limits

17 situations with three services of AWS, five runs each, and four small models that are old. Differences were tested for chance. The rates count only valid code. A failed rule is not always a real danger. The open version on [arXiv](https://arxiv.org/abs/2608.02672) was read.

Corrected on 2026-12-29: this note said that the scanners disagree. One is stricter than the other.
