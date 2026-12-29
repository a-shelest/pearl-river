---
id: web:doi.org/10.5753/sbseg.2026.29299
url: https://doi.org/10.5753/sbseg.2026.29299
published: "2026-09-01"
read: "2026-12-30"
depth: L3
grade: A
topics: [practice, safety-and-security]
---
# Security-First Evaluation of Text-to-Terraform: Benchmarking LLMs and SLMs for Secure IaC Generation

## What the source says

Seven models wrote Terraform for AWS in 17 situations. Setup code that was valid was often not safe. With detailed instructions on security, the best model (Claude Opus 4) passed the scanner Trivy in 92.5% of cases, but Checkov in only 23.1%. Without such instructions it passed Trivy in 3% and Checkov never.

Other models were behind. Gemini 2.5 Pro passed Trivy in 79.2% and Checkov in 1.9%. GPT-5.4 passed Trivy in 16.4% with detailed instructions, and did better with shorter ones (51 passes against 24). Small models almost never passed, whatever the instructions. Checkov is the stricter one: nothing passed it and failed Trivy.

Sending the scanner's messages back once raised GPT-5.4 from 17.7 to 61.4% on Trivy, but only to 2.8% on Checkov. For the best model Checkov rose from 8.5 to 20.8%.

## What we conclude

Valid does not mean safe. Write the security rules into the request, and run a scanner on the result. Which scanner you choose decides what "safe" means: here every setup that failed the milder one also failed the strict one.

## Limits

17 situations with three services of AWS, five runs each, and four small models that are old. The rates count only valid code, and the code sent back is a different group each time. A failed rule is not always a real danger. The open version on [arXiv](https://arxiv.org/abs/2608.02672) was read.

Corrected on 2026-12-29: this note said that the scanners disagree. One is stricter than the other.

## Claim check

- **Measured:** share of valid setups that pass every rule of a scanner.
- **Compared with:** seven models and three levels of instruction. No people.
- **Size of the effect:** for the best model 3 to 92.5% on Trivy, 0 to 23.1% on Checkov.
- **Typical or best:** the best of seven models.
- **Sample and chance:** 3,570 runs. 134 valid ones behind the main numbers, intervals 86.8 to 95.9 and 16.8 to 31.0. Tested for chance.
- **Costs:** not stated in the parts read.
- **End result:** a clean scan, not an attack that was stopped.
- **Holds for:** AWS and Terraform.
- **Cause or link:** cause for the instructions.
- **Version:** arXiv 2608.02672, the open version of the SBSeg 2026 paper.
- **Where:** passes: table in section 4.2. Both scanners: Table 7. Sending back: Table 8. Limits: section 4.7.
