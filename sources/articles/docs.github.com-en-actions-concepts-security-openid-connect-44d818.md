---
id: web:docs.github.com/en/actions/concepts/security/openid-connect
url: https://docs.github.com/en/actions/concepts/security/openid-connect
published: "unknown"
read: "2026-12-30"
depth: L3
grade: C
topics: [practice]
---
# OpenID Connect in GitHub Actions

## What the source says

- A GitHub workflow can ask for a token that is made for one job, and swap it for short access to AWS, Azure, Google Cloud or HashiCorp Vault. The access ends with the job.
- First you set up trust at the cloud. There you state which repository, branch or environment may do so, and with which role.
- Repositories made after 15 July 2026 name owner and repository by fixed numbers in the token by default. Rules copied from older guides use only the names.
- The same way works for private package stores with Dependabot, and in a preview for GitHub Apps.

## What we conclude

This replaces cloud keys stored in GitHub. The rule about which repository, branch or environment is allowed is the part to get right.

## Limits

- Written by the seller. It explains how it works and measures nothing.
- It does not say how often a rule is too wide, or what an attacker could do inside a permitted job.

## Claim check

- **Measured:** Does not apply, because this is documentation of a feature.
- **Compared with:** Cloud keys stored as secrets in GitHub. In words only.
- **Size of the effect:** Not stated.
- **Typical or best:** Does not apply, because no result is given.
- **Sample and chance:** Does not apply to documentation.
- **Costs:** Not stated. Setting up trust at each cloud is extra work.
- **End result:** Not shown that it prevents attacks.
- **Holds for:** GitHub's own service. The new form of the name does not exist on servers run by the customer.
- **Cause or link:** Does not apply to documentation.
- **Version:** Page as read on 30 December 2026. It has no date.
- **Where:** short access: section "Benefits of using OIDC"; trust and job: section "How OIDC integrates with GitHub Actions"; the new form: section "Understanding the OIDC token"; package stores: section "OIDC support for Dependabot".
