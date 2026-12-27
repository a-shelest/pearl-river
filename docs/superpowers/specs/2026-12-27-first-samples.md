# First practical samples

Date: 2026-12-27. Alexy asked for the samples to be defined now. The list itself is Claude's proposal. The daily sample check still decides when each one has enough data, and a human validates each design before anything is built.

## How every sample works

- **One reference application.** All samples build the same small app: a team task tracker with sign-in, projects, tasks, comments, search and an activity log. It has an API, a web page and a database. Its requirements and acceptance tests are written once, so results can be compared.
- **At least two options.** Each sample builds the same thing in different ways and measures both the same way.
- **Hidden acceptance tests.** The agent that builds the app does not see the final tests.
- **Repeated runs.** Each option is built at least three times, because one agent run can be lucky.
- **Free to run.** Builds, tests and releases run in GitHub Actions, with a temporary Kubernetes cluster that is removed afterwards. The code lives in `factory/samples/`, because standard runners are free only for public repositories.
- **Same record each time:** share of hidden tests passed, agent tokens and time, build and test time, number of fixes needed, and defects found later.

Results apply to the agent and model used, which are recorded. Repeating a sample with another vendor's agent is a separate test.

## The list, in order

| # | Sample | Question it answers | Options compared |
|---|---|---|---|
| 1 | **Path to release** | Does a guided process get from requirements to a tested release more reliably? | Requirements, plan and small tasks, against one direct request |
| 2 | **Language** | Which language gives the best result for this kind of app when agents write the code? | TypeScript, Python, Go, C# and Rust |
| 3 | **Dividing the work** | How should work be split so that it merges quickly and safely? | One large change, small changes in sequence, small changes in parallel with a merge queue |
| 4 | **Quality gates** | Which checks catch real defects, and what do they cost in time? | Tests only, tests with static analysis, and both with an agent review. Known defects are planted, including broken transactions (ACID) and poor structure (SOLID) |
| 5 | **Architecture** | Is one well-structured application or a set of small services easier for agents to change? | Modular single application, and microservices, each given the same five changes |
| 6 | **Data and search** | When is a relational database with an API the best choice, and when is a vector store searched through MCP? | Relational with an API, vector store with MCP, and plain indexed files |
| 7 | **Running and healing** | Can agents spot and repair faults safely? | Kubernetes restart and rollback only, against an agent that reads the logs and proposes a fix |
| 8 | **Cloud setup** | Which way of describing infrastructure works best for agents on AWS and Azure, and later Alibaba Cloud and Google Cloud? | Two infrastructure tools, checked without deploying |

Sample 1 comes first because it creates the reference app, CI/CD, release, logging and Kubernetes setup that the others reuse.

## Known limits

- **Sample 2** starts from existing evidence. A [2026 study](https://arxiv.org/abs/2607.22807) of Python, Java, Rust and OCaml found that token cost varies a lot by language. It used programming problems, not an application that has to be maintained, so that gap is what the sample tests.
- **Sample 3** needs a merge queue. GitHub offers them for public repositories only when an [organisation owns the repository](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue), and pearl-river belongs to a personal account. The design for this sample chooses between a free organisation and an open source queue.
- **Sample 7** covers short tests only. A temporary cluster cannot show how monitoring behaves over weeks.
- **Sample 8** can check that a setup is valid, but not that it works in a real cloud. That needs a paid account later.
- **Usage.** Five languages built three times is fifteen builds. Samples therefore run one at a time, and each design states the usage it expects.
