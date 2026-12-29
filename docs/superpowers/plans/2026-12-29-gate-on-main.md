# A gate on `main`

Date: 2026-12-29. This is option 1 of the [first plan](2026-12-27-learning-engine.md#decision-after-the-dry-run-a-stronger-barrier), approved with the [snapshot plan](2026-12-28-first-snapshot.md). It has to be on before the daily schedule starts on 31 December.

## Why

Runs read web pages, and two of them so far gave orders to AI agents. Until now only our own script stopped a run from changing its own instructions. A run that was tricked into skipping the script could push anything to `main`. With the gate, GitHub itself refuses.

## How it works

| What wants to go into `main` | What happens |
|---|---|
| Knowledge pages from a run | The run pushes them to a branch `claude/save-...`. The gate looks at every commit, which took about 15 seconds on a pull request, and the run then pushes the same commit to `main`. Nobody has to do anything |
| A pull request with knowledge pages only | The gate passes it |
| Anything else, such as instructions, scripts, settings, tests or the mission | Only a pull request can bring it in, and it waits until the owner presses **Approve** on GitHub |

The gate uses the workflow and the script from `main`, never those of the branch that it looks at. It reads the branch and does not run it. It uses the same rules as `scripts/run.py`: the lists `protected` and `writable` in `config.md`, and the search for secrets and email addresses.

## What the owner switches on

Do this once, after the pull request with the gate is merged. It takes about five minutes on a computer. Do step 1 first: without it, nobody can approve anything, and no such pull request can go in.

**1. The approval**

1. Open [Environments](https://github.com/a-shelest/pearl-river/settings/environments).
2. Open `protected-files`. GitHub made it by itself during a test. If it is not in the list, press **New environment** and give it exactly this name.
3. Tick **Required reviewers** and choose your own account.
4. Leave **Prevent self-review** off, because pull requests are opened in your name.
5. Untick **Allow administrators to bypass configured protection rules**.
6. Press **Save protection rules**.

**2. The rule on `main`**

1. Download [main.json](https://github.com/a-shelest/pearl-river/blob/main/.github/rulesets/main.json) with the button **Download raw file**.
2. Open [Rulesets](https://github.com/a-shelest/pearl-river/settings/rules), press **New ruleset** and then **Import a ruleset**, and choose the file.
3. Check that **Enforcement status** says **Active**, that the bypass list is empty, and that the required check is `gate` with the source **GitHub Actions**.
4. Press **Create**.

To switch it off again, open the rule and set **Enforcement status** to **Disabled**.

## How to approve a change

1. Open the pull request and scroll down to the checks. Next to `gate`, open **Details**. This is the page of the Gate run, and it lists what needs approval.
2. Press **Review deployments**, tick `protected-files` and press **Approve and deploy**.

Three things that can mislead:

- The button **Approve** in the review of a pull request is something else. GitHub greys it out there, because the pull request was opened in your name.
- Each new commit in the pull request needs a new approval.
- A Gate run from before the reviewer was set ends green and asks nobody. Run it again with **Re-run all jobs**.

## How we know that it works

Tested on 2026-12-29, on pull request 15: the gate ran from `main`, saw the protected files and held them back. Nobody was set as reviewer yet, so GitHub then let them pass by itself. Since then the gate passes nothing without a reviewer.

After the owner has switched it on:

- [ ] A run saves knowledge pages, and they reach `main`. Note how long a save takes.
- [ ] A pull request that changes a protected file cannot be merged before the owner approves it.
- [ ] A push of a protected file straight to `main` is refused by GitHub.

`scripts/run.py` first tries to push as before. So nothing changes for runs until the rule is on, and nothing has to change if it is switched off.

## What it does not stop

- **Wrong knowledge.** The gate checks where a run writes, and not whether it is true.
- **A planned attack.** A run could push a new workflow to a branch, and that workflow could report a false pass in the name of GitHub Actions. That takes several deliberate steps. The check after every push to `main` would still report a protected file that was changed without a pull request.
- **The owner's own access.** Tested on 2026-12-29 with numbers of a rule and a run that do not exist: from a cloud run, changing a rule and approving a waiting change are both refused. On another computer where the owner is signed in, both are possible.
