---
id: web:docs.github.com/en/actions/reference/security/secure-use
url: https://docs.github.com/en/actions/reference/security/secure-use
published: "unknown"
read: "2026-12-30"
depth: L3
grade: C
topics: [practice]
---
# Secure use reference for GitHub Actions

## What the source says

GitHub's own rules for safe workflows.

- Anyone who can write to a repository can read all secrets set for it. A secret kept in an "environment" with required reviewers is the exception: a job gets it only after a person approves.
- Give each workflow the least access, with read access as the starting point.
- Fix every outside action to an exact commit. Best is a lockfile, which also covers what the actions use themselves. One bad action can reach all secrets.
- Do not run code from strangers' changes in workflows that have access to secrets.
- Do not use your own machines as runners for public repositories, because anyone can propose a change that runs there.
- Sign in to a cloud with short-lived tokens and not with stored keys.

## What we conclude

The rules matter more when agents write code, because an agent with write access can reach every secret too. That last step is our reading. Keep the secrets that matter behind an approval.

## Limits

Written by the seller. It gives no figures on attacks, and it says itself that hiding secrets in logs is not guaranteed.

## Claim check

- **Measured:** Nothing. It is documentation of a product with advice.
- **Compared with:** Does not apply.
- **Size of the effect:** Does not apply, because no gain is claimed.
- **Typical or best:** Does not apply.
- **Sample and chance:** Does not apply.
- **Costs:** Not stated.
- **End result:** Does not apply.
- **Holds for:** GitHub Actions.
- **Cause or link:** Does not apply.
- **Version:** The page as it was on 2026-12-30.
- **Where:** Secrets and access: section "Principle of least privilege". Approval: section "Consider requiring review for access to secrets". Lockfile: section "Using third-party actions". Own machines: section "Hardening for self-hosted runners".
