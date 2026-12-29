---
status: Partial
confidence: medium
applies_to: "New services on AWS, Azure, Google Cloud or Alibaba Cloud. Based on the suppliers' own guides"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 8
disagreement: "None found"
---
# Identity and secrets

How programs prove who they are, and where to keep the passwords that remain.

## Short answer

Store as few secrets as you can. Inside a cloud, give each program its own identity: a role on AWS, or a managed identity on Azure. From GitHub, sign in to the cloud with a token made for each job, not with a stored key. Keep what is left, such as keys for other companies' services, in the cloud's secret store. Never let an agent see a secret that it does not need.

Let a program scan every change for secrets before the merge, because people and reviews miss most of them.

Three suppliers give the same advice about identities, each about its own products. The advice on scanning rests on outside studies.

## What is known

- AWS says to use its identity service for access between its own services, and Secrets Manager for other secrets. ([AWS Secrets Manager](../../sources/articles/docs.aws.amazon.com-secretsmanager-latest-userguide-intro.html-2d4cb0.md))
- On Azure, programs inside use managed identities. Programs outside can swap their own short token for access, so no password is stored. ([Entra federation](../../sources/articles/learn.microsoft.com-en-us-entra-workload-id-workload-identity-federation-608f12.md))
- GitHub makes a token for each job, which AWS, Azure and Google Cloud accept. ([GitHub sign-in to clouds](../../sources/articles/docs.github.com-en-actions-concepts-security-openid-connect-44d818.md))
- Key Vault keeps secrets, encryption keys and certificates in one service. ([Key Vault](../../sources/articles/learn.microsoft.com-en-us-azure-key-vault-general-overview-179b77.md))
- Anyone who can write to a GitHub repository can read its secrets. That includes an agent with write access. The exception is a secret in an environment with required reviewers, which a job gets only after a person approves. ([GitHub Actions security](../../sources/articles/docs.github.com-en-actions-reference-security-secure-use-03b05e.md))
- Secrets leak often. A seller of scanners counted 28.65 million new ones in public code in 2025, and found one in 3.2% of changes made with Claude Code, against 1.5% of all changes. Settings files for MCP held 24,008. ([29 million leaked secrets](../../sources/articles/dev.to-gitguardian-the-state-of-secrets-sprawl-2026-ai-service-leaks-surge-81-an-eb7d66.md))
- In pull requests by agents people brought in two thirds of the real secrets, and checks missed 81.1% of them before the merge. ([who leaks the secrets](../../sources/papers/2607.12428.md))
- An agent in a pipeline can run a program that reads a secret and never shows up in its change. ([code that nobody sees](../../sources/papers/2612.41217.md))

## Approaches compared

| Job | AWS | Azure | GitHub |
|---|---|---|---|
| Identity of a program in the cloud | IAM role | Managed identity | |
| Pipeline that signs in to a cloud | IAM role that trusts GitHub | Federation in Entra | Token for each job |
| Store for the secrets that remain | Secrets Manager | Key Vault | Secrets, limited to an environment |

Google Cloud has Secret Manager and accepts GitHub's tokens too. Alibaba Cloud was not checked.

## Best choice for each type of job

Starting point: **an identity for each program, and no stored cloud keys**. It is not in [best-fit.md](../../best-fit.md) yet, because mostly the suppliers support it.

| If this matters most | Change the starting point like this |
|---|---|
| Agents that call many services | A gateway that adds the secret after the agent has made its request. See [safety and security](../../topics/safety-and-security/overview.md) |
| Several clouds | Federation between them before a separate secret store |
| Strict rules on encryption keys | The tier with special hardware |

## Practical examples

Nothing yet.

## Open questions

- Which secret stores work well with agents that run on a developer's machine?

## Where to look next

- [Hardening sign-in from GitHub](https://docs.github.com/en/actions/concepts/security/openid-connect) explains the rules for repository and branch.
- [Secret Manager](https://docs.cloud.google.com/secret-manager/docs/overview) is Google Cloud's store.

## Sources

- [What is AWS Secrets Manager?](../../sources/articles/docs.aws.amazon.com-secretsmanager-latest-userguide-intro.html-2d4cb0.md), grade C
- [Workload identity federation concepts](../../sources/articles/learn.microsoft.com-en-us-entra-workload-id-workload-identity-federation-608f12.md), grade C
- [OpenID Connect in GitHub Actions](../../sources/articles/docs.github.com-en-actions-concepts-security-openid-connect-44d818.md), grade C
- [About Azure Key Vault](../../sources/articles/learn.microsoft.com-en-us-azure-key-vault-general-overview-179b77.md), grade C
- [Secure use reference for GitHub Actions](../../sources/articles/docs.github.com-en-actions-reference-security-secure-use-03b05e.md), grade C
- [The State of Secrets Sprawl 2026: AI-Service Leaks Surge 81% and 29M Secrets Hit Public GitHub](../../sources/articles/dev.to-gitguardian-the-state-of-secrets-sprawl-2026-ai-service-leaks-surge-81-an-eb7d66.md), grade C
- [Trust but Verify? Uncovering the Security Debt of Autonomous Coding Agents](../../sources/papers/2607.12428.md), grade B
- [What You Don't See Is What You Run: A Security Analysis of Ephemeral Software in AI Coding Agents](../../sources/papers/2612.41217.md), grade B
