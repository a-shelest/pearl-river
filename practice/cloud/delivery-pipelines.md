---
status: Partial
confidence: low
applies_to: "New services whose code is on GitHub, deployed to AWS or Azure. Based on the suppliers' own guides"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 10
disagreement: "None found"
---
# Delivery pipelines

Which service to use to build, test and release software to a cloud.

## Short answer

If the code is on GitHub, use GitHub Actions, whichever cloud you release to. Sign in to the cloud without stored keys, fix every outside action to an exact version, and ask a person before the release to production. Check the workflow files themselves with two free scanners, actionlint and poutine. Start an agent in a workflow only for people with write access. The cloud suppliers' own tools make sense when a rule says that nothing may leave that cloud.

Confidence is low for the choice of tool, because no test of one tool against another was read, and medium for the safety rules. How to release is on the page about CI/CD, and this page is about the tool.

## What is known

- GitHub can swap a token made for one job for short access to AWS, Azure or Google Cloud. Repositories made after 15 July 2026 name themselves by numbers in it, so rules from older guides may not fit. ([GitHub sign-in to clouds](../../sources/articles/docs.github.com-en-actions-concepts-security-openid-connect-44d818.md))
- GitHub's own rules ask for the least access and for actions fixed to an exact commit. ([GitHub Actions security](../../sources/articles/docs.github.com-en-actions-reference-security-secure-use-03b05e.md))
- Being ready to release at any time goes with better stability, in surveys by Google's research group. It does not need every change to be released at once. ([DORA](../../sources/articles/dora.dev-capabilities-continuous-delivery-6a600d.md))
- A minute on GitHub's machines costs $0.006 on Linux, $0.010 on Windows and $0.062 on a Mac. ([GitHub Actions prices](../../sources/articles/docs.github.com-en-billing-reference-actions-runner-pricing-977932.md))
- Azure DevOps gives 1,800 minutes a month free. The first $40 a month take away that limit, and each further job at the same time costs $40 more. ([Azure DevOps prices](../../sources/articles/azure.microsoft.com-en-us-pricing-details-devops-azure-devops-services-d08990.md))
- The free plan of GitLab.com has 400 minutes a month. ([GitLab minutes](../../sources/articles/docs.gitlab.com-ci-pipelines-compute_minutes-a36255.md))
- Of nine scanners for GitHub workflows, none finds everything. The authors advise actionlint with poutine as a base. ([scanners for workflows](../../sources/papers/2601.14455.md))
- Of 13,392 workflows with agents, 496 could be taken over by strangers, mostly through the text of an issue. ([strangers' text in agent workflows](../../sources/papers/2605.07135.md))
- Cheap models found about 80% of known weaknesses in workflows, and removed 72 to 76% cleanly from start to end. Some changed parts where nothing was wrong. The repairs were not tested by running them. ([repairing weak workflows](../../sources/papers/2611.14963.md))
- Agents and people write weak spots for upkeep into Terraform files equally often: 10.4% and 10.3% of matched changes for AWS. Security was not measured. ([infrastructure pull requests](../../sources/papers/2610.34613.md))

## Approaches compared

| Option | Good for | Watch out for |
|---|---|---|
| GitHub Actions | Code on GitHub, any cloud | Outside actions can be changed by others, so fix the version |
| CodeBuild and CodePipeline (AWS) | Teams that must stay inside AWS | CodeCatalyst, another AWS tool, is [closed to new customers](https://aws.amazon.com/codecatalyst/) |
| Azure DevOps | Companies that already use it, and teams with very many minutes, because each extra job has a fixed price | Few public studies cover it |
| GitLab | Code on GitLab | The free plan stops at 400 minutes a month |

The table is partly our reading.

| Price in December 2026 | GitHub Actions | Azure DevOps | GitLab.com |
|---|---|---|---|
| Free | Public repositories, and some minutes in each plan | 1,800 minutes a month, one job at a time | 400 minutes a month |
| More | $0.006 a minute on Linux | $40 a month for each job at a time, without a limit on minutes | Minutes can be bought, price not read |

At these prices, Azure DevOps is cheaper from about 6,700 minutes a month for one job at a time. The sum is ours.

## Best choice for each type of job

Starting point: **GitHub Actions**, when the code is on GitHub. It is not in [best-fit.md](../../best-fit.md) yet, because mostly the suppliers support it.

| If this matters most | Change the starting point like this |
|---|---|
| Nothing may leave the cloud | The cloud's own tools, or your own machines for GitHub Actions |
| Kubernetes | A tool that makes the cluster follow the repository, not studied yet |
| Agents that change the pipeline | A person approves every change to the pipeline's own files |
| Agents that run inside the pipeline | Start them only for people with write access, give them the number of an issue and not its text, and check their answer against a fixed list |
| Running cost | Use Linux machines, because a Mac costs ten times as much, and join very short jobs |

## Practical examples

Nothing yet.

## Open questions

- How do GitHub Actions, GitLab and Azure DevOps compare in speed?
- How often do repairs by agents work when the workflow is really run?

## Where to look next

- [Secure use of GitHub Actions](https://docs.github.com/en/actions/reference/security/secure-use) is a list of rules to follow.
- [Environments in GitHub](https://docs.github.com/en/actions/concepts/workflows-and-actions/deployment-environments) can hold a release until a person approves.

## Sources

- [OpenID Connect in GitHub Actions](../../sources/articles/docs.github.com-en-actions-concepts-security-openid-connect-44d818.md), grade C
- [Secure use reference for GitHub Actions](../../sources/articles/docs.github.com-en-actions-reference-security-secure-use-03b05e.md), grade C
- [Continuous delivery](../../sources/articles/dora.dev-capabilities-continuous-delivery-6a600d.md), grade C
- [GitHub Actions runner pricing](../../sources/articles/docs.github.com-en-billing-reference-actions-runner-pricing-977932.md), grade C
- [Azure DevOps Services pricing](../../sources/articles/azure.microsoft.com-en-us-pricing-details-devops-azure-devops-services-d08990.md), grade C
- [GitLab compute minutes](../../sources/articles/docs.gitlab.com-ci-pipelines-compute_minutes-a36255.md), grade C
- [Unpacking Security Scanners for GitHub Actions Workflows](../../sources/papers/2601.14455.md), grade B
- [Demystifying and Detecting Agentic Workflow Injection Vulnerabilities in GitHub Actions](../../sources/papers/2605.07135.md), grade B
- [GHA-SmellFix: Taking Action with Agentic LLMs for Detecting and Refactoring GitHub Actions Workflow Smells](../../sources/papers/2611.14963.md), grade B
- [Do AI Coding Agents Write Infrastructure as Code Like Humans? An Empirical Study of GitHub Pull Requests](../../sources/papers/2610.34613.md), grade B
