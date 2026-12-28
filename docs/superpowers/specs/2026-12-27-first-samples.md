# First practical samples

Date: 2026-12-27. User requirement: define the samples now. The list itself is Claude's proposal. The daily sample check still decides when each one has enough data, and a human validates each design before anything is built.

The samples serve the [central hypothesis](../../../hypotheses/central-hypothesis.md). Each one includes the choice that teams of people would normally make. Every sample is an experiment, planned with [the experiment template](../../../templates/experiment.md).

## How every sample works

- **One reference application.** All samples build the same small app: a team task tracker with sign-in, projects, tasks, comments, search and an activity log. It has an API, a web page and a database. Its requirements and acceptance tests are written once, so results can be compared.
- **Change it later, too.** After the first build, a fresh agent gets the same five change requests for every option. Building and changing are scored separately, because an option that wins the first build may lose when it has to be maintained.
- **One thing changes at a time.** Each sample builds the same thing in different ways and measures them the same way. One option is the control: what teams of people would normally choose. A sample with two factors is split into two steps.
- **One main measure decides.** It is chosen before the first run. The others only raise new questions.
- **Hidden acceptance tests.** The agent that builds the app does not see the final tests.
- **Repeated runs.** One agent run can be lucky. A pilot of three builds for each option shows how much results vary. It never decides anything. See [how many runs](#how-many-runs-proposed).
- **Free to run.** Builds, tests and releases run in GitHub Actions, in a temporary environment that is removed afterwards. Plain containers are the default. Kubernetes is used only where a sample tests it. The code lives in `factory/samples/`, because standard runners are free only for public repositories.
- **Same record each time:** share of hidden tests passed, agent tokens and time, build and test time, number of fixes needed, and defects found later.

**Recorded for every build:** exact model and agent versions, prompts, tools, dependency versions, permissions, and limits on time and usage. Without these, nobody can repeat a result or explain why it changed.

Results apply to the agent and model used. Conclusions apply only to this kind of application. A language that suits a task tracker may not suit a data pipeline. When a conclusion matters for another kind of software, the system proposes a different reference application. Repeating a sample with another vendor's agent is a separate test.

## How many runs (proposed)

Three builds against three can never pass the usual limit of p below 0.05. If all three of one option beat all three of the other, chance alone still does that in 10% of cases, in a two-sided test that assumes nothing about how results are spread.

| Runs for each option | Lowest possible p-value |
|---|---|
| 3 | 0.10 |
| 4 | 0.029 |
| 5 | 0.008 |

Those are best cases, where the two groups do not overlap at all. To notice a difference twice as large as the usual spread takes about six runs for each option, and one as large as the spread takes about 17. So:

1. **Pilot:** three builds for each option. It checks the set-up and shows the spread.
2. **Full experiment:** only for options where the pilot looks promising. The number of runs is set from the spread before it starts, and the pilot's runs are not counted.
3. **Many small tasks where possible.** Giving both options the same 20 or more small changes shows more, for less usage, than building the whole app again.
4. **Several options at once** need a stricter limit than 0.05, because more comparisons give more lucky hits.
5. **A result is repeated** before it becomes general advice.

## The side of people

We have no human developers to act as a group in our experiments. The central hypothesis can still be tested, because it says that the usual choice is no longer the best:

- Published research shows what is best for teams of people. That choice is the control.
- The experiment shows whether it is still the best with agents.

The limit is that the two sides were measured in different places and ways. A page that uses both says so. Without good research on the side of people, a sample can say what works with agents, but not that anything has changed.

| # | What changes | Control (proposed) |
|---|---|---|
| 1 | The process | Requirements, plan and small tasks |
| 2 | First the strictness of types in one language, then the language | Set in the design, from research on teams of people |
| 3 | First the size of changes, then parallel or in sequence | Small changes in sequence |
| 4 | One added check at a time | Tests only |
| 5 | First the structure, then the split into services | Modular single application |
| 6 | First the storage, then the access | Relational database, reached through an API |
| 7 | Who repairs a fault | Automatic restart and rollback |
| 8 | The infrastructure tool | Set in the design, the most used one |
| 9 | The platform | Plain containers |

## The list, in order

| # | Sample | Question it answers | Options compared |
|---|---|---|---|
| 1 | **Path to release** | Does a guided process get from requirements to a tested release more reliably? | Requirements, plan and small tasks, against one direct request |
| 2 | **Language** | Which language gives the best result for this kind of app when agents write the code? | Strict and loose types in one language first, then TypeScript, Python, Go, C# and Rust |
| 3 | **Dividing the work** | How should work be split so that it merges quickly and safely? | One large change, small changes in sequence, small changes in parallel with a merge queue |
| 4 | **Quality gates** | Which checks catch real defects, and what do they cost in time? | Tests only, tests with static analysis, and both with an agent review. Known defects are planted, including broken transactions (ACID) and poor structure (SOLID) |
| 5 | **Architecture** | Is one well-structured application or a set of small services easier for agents to change? | One application without clear structure, one with strict modules, and microservices |
| 6 | **Data and search** | Which storage answers the same questions best, and does the way agents reach it matter? | **Storage:** relational, vector, a hybrid of both, and plain indexed files, all with the same data and questions. **Access:** the best storage reached through an API, and through MCP |
| 7 | **Running and healing** | Can agents spot and repair faults safely? | Automatic restart and rollback only, against an agent that reads the logs and proposes a fix |
| 8 | **Cloud setup** | Which way of describing infrastructure works best for agents on AWS and Azure, and later Alibaba Cloud and Google Cloud? | Two infrastructure tools, checked without deploying |
| 9 | **Platform** | Is Kubernetes worth its complexity for this kind of app? | Plain containers, and Kubernetes, with the same release, failure and scaling tests |

## What each result would mean

An option is better when the full experiment, and not the pilot, shows a difference that is large enough to matter and unlikely to be chance (p below 0.05). If none is, the control stays the default. "Not shown" is not the same as "no difference", so the page says how large a difference could have been missed.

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
- **Usage.** The pilot alone for five languages is fifteen builds, each followed by five changes. Two or three languages first would cost less. Samples therefore run one at a time, and each design states the usage it expects.
