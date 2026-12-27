---
status: Partial
confidence: low
applies_to: "New services whose code is on GitHub, deployed to AWS or Azure. Based on the suppliers' own guides"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 3
disagreement: "None found"
---
# Delivery pipelines

Which service to use to build, test and release software to a cloud.

## Short answer

If the code is on GitHub, use GitHub Actions, whichever cloud you release to. Sign in to the cloud without stored keys, fix every outside action to an exact version, and ask a person before the release to production. The cloud suppliers' own tools make sense when a rule says that nothing may leave that cloud.

Confidence is low, because no comparison of the tools was read. How to release is on the page about CI/CD, and this page is about the tool.

## What is known

- GitHub can swap a token made for one job for short access to AWS, Azure or Google Cloud. ([GitHub sign-in to clouds](../../sources/articles/docs.github.com-en-actions-concepts-security-openid-connect-44d818.md))
- GitHub's own rules ask for the least access and for actions fixed to an exact commit. ([GitHub Actions security](../../sources/articles/docs.github.com-en-actions-reference-security-secure-use-03b05e.md))
- Being ready to release at any time goes with better stability, in surveys by Google's research group. It does not need every change to be released at once. ([DORA](../../sources/articles/dora.dev-capabilities-continuous-delivery-6a600d.md))

## Approaches compared

| Option | Good for | Watch out for |
|---|---|---|
| GitHub Actions | Code on GitHub, any cloud | Outside actions can be changed by others, so fix the version |
| CodeBuild and CodePipeline (AWS) | Teams that must stay inside AWS | CodeCatalyst, another AWS tool, is [closed to new customers](https://aws.amazon.com/codecatalyst/) |
| Azure DevOps | Companies that already use it | Not studied yet |
| GitLab | Code on GitLab | Not studied yet |

The table is partly our reading.

## Best choice for each type of job

Starting point: **GitHub Actions**, when the code is on GitHub. It is not in [best-fit.md](../../best-fit.md) yet, because mostly the suppliers support it.

| If this matters most | Change the starting point like this |
|---|---|
| Nothing may leave the cloud | The cloud's own tools, or your own machines for GitHub Actions |
| Kubernetes | A tool that makes the cluster follow the repository, not studied yet |
| Agents that change the pipeline | A person approves every change to the pipeline's own files |

## Practical examples

Nothing yet.

## Open questions

- How do GitHub Actions, GitLab and Azure DevOps compare in time and cost?
- How well do agents write and repair pipelines?

## Where to look next

- [Secure use of GitHub Actions](https://docs.github.com/en/actions/reference/security/secure-use) is a list of rules to follow.
- [Environments in GitHub](https://docs.github.com/en/actions/concepts/workflows-and-actions/deployment-environments) can hold a release until a person approves.

## Sources

- [OpenID Connect in GitHub Actions](../../sources/articles/docs.github.com-en-actions-concepts-security-openid-connect-44d818.md), grade C
- [Secure use reference for GitHub Actions](../../sources/articles/docs.github.com-en-actions-reference-security-secure-use-03b05e.md), grade C
- [Continuous delivery](../../sources/articles/dora.dev-capabilities-continuous-delivery-6a600d.md), grade C
