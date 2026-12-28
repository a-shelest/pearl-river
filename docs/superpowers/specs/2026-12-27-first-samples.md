# First practical samples

Date: 2026-12-27. User requirement: define the samples now. The list itself is Claude's proposal. The daily sample check still decides when each one has enough data, and a human validates each design before anything is built.

The samples serve the [central hypothesis](../../../hypotheses/central-hypothesis.md). Each one includes the choice that teams of people would normally make. They show what works best with agents. What works best for people comes from published research.

## How every sample works

- **One reference application.** All samples build the same small app: a team task tracker with sign-in, projects, tasks, comments, search and an activity log. It has an API, a web page and a database. Its requirements and acceptance tests are written once, so results can be compared.
- **Change it later, too.** After the first build, a fresh agent gets the same five change requests for every option. Building and changing are scored separately, because an option that wins the first build may lose when it has to be maintained.
- **At least two options.** Each sample builds the same thing in different ways and measures both the same way.
- **Hidden acceptance tests.** The agent that builds the app does not see the final tests.
- **Repeated runs.** Each option is built at least three times, because one agent run can be lucky.
- **Free to run.** Builds, tests and releases run in GitHub Actions, in a temporary environment that is removed afterwards. Plain containers are the default. Kubernetes is used only where a sample tests it. The code lives in `factory/samples/`, because standard runners are free only for public repositories.
- **Same record each time:** share of hidden tests passed, agent tokens and time, build and test time, number of fixes needed, and defects found later.

**Recorded for every build:** exact model and agent versions, prompts, tools, dependency versions, permissions, and limits on time and usage. Without these, nobody can repeat a result or explain why it changed.

Results apply to the agent and model used. Three builds are enough to spot a clear difference, but not to prove a general rule. Conclusions apply only to this kind of application. A language that suits a task tracker may not suit a data pipeline. When a conclusion matters for another kind of software, the system proposes a different reference application. Repeating a sample with another vendor's agent is a separate test.

## The list, in order

| # | Sample | Question it answers | Options compared |
|---|---|---|---|
| 1 | **Path to release** | Does a guided process get from requirements to a tested release more reliably? | Requirements, plan and small tasks, against one direct request |
| 2 | **Language** | Which language gives the best result for this kind of app when agents write the code? | TypeScript, Python, Go, C# and Rust |
| 3 | **Dividing the work** | How should work be split so that it merges quickly and safely? | One large change, small changes in sequence, small changes in parallel with a merge queue |
| 4 | **Quality gates** | Which checks catch real defects, and what do they cost in time? | Tests only, tests with static analysis, and both with an agent review. Known defects are planted, including broken transactions (ACID) and poor structure (SOLID) |
| 5 | **Architecture** | Is one well-structured application or a set of small services easier for agents to change? | Modular single application, and microservices |
| 6 | **Data and search** | Which storage answers the same questions best, and does the way agents reach it matter? | **Storage:** relational, vector, a hybrid of both, and plain indexed files, all with the same data and questions. **Access:** the best storage reached through an API, and through MCP |
| 7 | **Running and healing** | Can agents spot and repair faults safely? | Automatic restart and rollback only, against an agent that reads the logs and proposes a fix |
| 8 | **Cloud setup** | Which way of describing infrastructure works best for agents on AWS and Azure, and later Alibaba Cloud and Google Cloud? | Two infrastructure tools, checked without deploying |
| 9 | **Platform** | Is Kubernetes worth its complexity for this kind of app? | Plain containers, and Kubernetes, with the same release, failure and scaling tests |

## What each result would mean

An option is clearly better when it is ahead in all three builds. If none is, the simpler or cheaper option becomes the default.

| # | What we would advise |
|---|---|
| 1 | If the guided process wins: requirements, a plan and small tasks for a new app. If one direct request wins: that, with the guided process kept for larger work |
| 2 | The language that passes the most hidden tests after the five changes becomes the default for a web app. If another one costs much less, it is named for work where usage matters most |
| 3 | If one large change wins: that, for a first build. If small changes win: in parallel when they merge without more faults, otherwise in sequence |
| 4 | Tests only, plus each further check that catches planted defects which the cheaper ones miss |
| 5 | If the single application wins: start with it. If small services win: use them, and say from what size |
| 6 | The storage that answers best. MCP only if agents do better with it than with an API |
| 7 | If restart and rollback do as well: only those. If the agent repairs more without new faults: the agent proposes, and a person approves |
| 8 | For each cloud, the tool with the fewest failed checks |
| 9 | Plain containers, unless Kubernetes is clearly better in the release, failure or scaling test. Then Kubernetes for apps that need that |

Sample 1 comes first because it creates the reference app, CI/CD, release and logging setup that the others reuse. Sample 9 was added when Kubernetes became an option to test **(proposed)**.

## Known limits

- **Sample 2** starts from existing evidence. A [2026 study](https://arxiv.org/abs/2607.22807) of Python, Java, Rust and OCaml found that token cost varies a lot by language. It used programming problems, not an application that has to be maintained, so that gap is what the sample tests.
- **Sample 3** needs a merge queue. GitHub offers them for public repositories only when an [organisation owns the repository](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue), and pearl-river belongs to a personal account. The design for this sample chooses between a free organisation and an open source queue.
- **Sample 6** treats MCP as a way to reach data, not a kind of storage, so the two are compared separately.
- **Sample 7** covers short tests only. A temporary cluster cannot show how monitoring behaves over weeks.
- **Sample 8** can check that a setup is valid, but not that it works in a real cloud. That needs a paid account later.
- **Usage.** Five languages built three times is fifteen builds, each followed by five changes. Samples therefore run one at a time, and each design states the usage it expects.
