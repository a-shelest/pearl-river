# Learning Engine Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build the smallest complete learning loop for the knowledge base and prove it with real cloud runs, before any large snapshot starts.

**Architecture:** Knowledge, queue, ledger and lock are plain .md files on `main`. A small Python package, `scripts/pearl/`, does the parts that must not depend on an agent's judgement: identity of items, the writer lock, safety checks, pushing, time limits and indexes. Scheduled cloud runs follow the instructions in `tasks/` and call one command, `python3 scripts/run.py`.

**Tech Stack:** Python 3.13 standard library only, `unittest`, Git, GitHub Actions. Nothing to install in a cloud run.

**Spec:** `docs/superpowers/specs/2026-12-27-agentic-ai-knowledge-base-design.md`, with `2026-12-27-seed-sources.md` and `2026-12-27-first-samples.md` beside it.

## Scope

This plan covers steps 1 and 2 of the spec's build order: the learning engine and the dry run. The snapshot, the full schedule, the samples and the factory each get their own plan. What the dry run measures decides the snapshot plan.

**Nothing in this plan starts until the owner approves it.** Merging to `main` and creating scheduled tasks are marked **OWNER** where they need the owner.

## Global Constraints

- One run writes at a time. A lock expires 30 minutes after its last renewal. A busy run waits up to 10 minutes, then stops without writing.
- Commit and push at least every 10 minutes.
- Research stops with 5 minutes left, or a tenth of the run if that is longer.
- A failed push is retried 4 times with growing waits. Runs never force-push.
- Before every push: no secrets or personal details in any outgoing commit, a recorded licence for every attachment, no change to a protected path.
- Protected paths: `AGENTS.md`, `CLAUDE.md`, `tasks/`, `config.md`, `scripts/`, `.github/`, `docs/superpowers/`.
- arXiv: one request every 3 seconds, one connection, wait and retry on errors.
- At most 10 hypotheses are open at once.
- Evidence grades A, B, C, D and page statuses Answered, Partial, Pointers only, Not started, exactly as the spec defines them.
- Times are stored in UTC and shown in `Australia/Brisbane`.
- File names must work on Windows, because the local copy is on a Windows computer: lower case, only `a-z 0-9 . - _`, 100 characters or fewer, no reserved names such as `con`.
- Instructions in `AGENTS.md` and `tasks/` name no vendor. Anything specific to Claude goes in the `runtime` section of `config.md`.

## Review Focus

1. **The owner pushes to `main` during a run.** The run keeps both sets of changes. If both changed the same lines, the run saves its work to its own branch and says so. (Task 6)
2. **A run is cut off halfway through writing a file.** The old file or the new one survives, never half of one. (Task 1)
3. **arXiv answers "success" with an error message or an empty list.** This counts as a failed fetch, not as "no new papers". (Task 3)
4. **A title contains `|`, a line break or a link.** The catalogue table still reads back correctly. (Task 2)
5. **A run wakes after its lock was taken by another.** It cannot write to `main`, even on a retry. (Task 6)

## Files

| Path | Responsibility |
|---|---|
| `scripts/pearl/files.py` | Front matter, safe file writing, safe file names, config |
| `scripts/pearl/catalogue.py` | Item ids, duplicate check, catalogue tables |
| `scripts/pearl/sources.py` | Polite fetching from arXiv and GitHub search |
| `scripts/pearl/ledger.py` | Run files, queue, interrupted runs |
| `scripts/pearl/lock.py` | Writer lock |
| `scripts/pearl/safety.py` | Checks before every push |
| `scripts/pearl/sync.py` | Pull, push, retry, rescue branch |
| `scripts/pearl/checks.py` | Final checks, coverage and ledger indexes |
| `scripts/run.py` | The only command a run uses |
| `tests/` | One test file per module, plus `tests/helpers.py` |
| `AGENTS.md`, `CLAUDE.md`, `tasks/`, `config.md` | Instructions and settings |
| `templates/` | Topic page, source note, hypothesis, run file |
| `.github/workflows/checks.yml` | Tests, and the report on protected paths |

All tests run with `python3 -m unittest discover -s tests -t .`

---

### Task 1: Files, settings and repository structure

**Files:** Create `scripts/pearl/__init__.py`, `scripts/pearl/files.py`, `config.md`, `tests/__init__.py`, `tests/helpers.py`, `tests/test_files.py`, and the folders from the spec's Structure section, each with an `index.md`.

**Produces:**
- `read_page(path: Path) -> tuple[dict, str]` and `write_page(path: Path, meta: dict, body: str) -> None`. Front matter holds strings, integers and lists of strings only.
- `safe_name(text: str) -> str`
- `load_config(root: Path) -> dict` with keys `writer_lock_minutes`, `busy_wait_minutes`, `push_every_minutes`, `closing_minutes`, `push_retries`, `max_open_hypotheses`, `protected`.
- `tests/helpers.py`: `make_repo() -> tuple[Path, Path]`, a bare remote and a clone with one commit on `main`; `clone(remote: Path) -> Path`.

- [ ] **Step 1: Write the failing tests**

```python
def test_page_round_trip(self):
    write_page(p, {"status": "Partial", "tags": ["rag", "memory"], "sources": 3}, "# Hi\n")
    self.assertEqual(read_page(p), ({"status": "Partial", "tags": ["rag", "memory"], "sources": 3}, "# Hi\n"))

def test_interrupted_write_keeps_old_file(self):
    write_page(p, {}, "old\n")
    with mock.patch("os.replace", side_effect=OSError), self.assertRaises(OSError):
        write_page(p, {}, "new\n")
    self.assertEqual(read_page(p)[1], "old\n")

def test_safe_name(self):
    self.assertEqual(safe_name("OpenHands/OpenHands: v1?"), "openhands-openhands-v1")
    self.assertNotEqual(safe_name("CON"), "con")
    self.assertLessEqual(len(safe_name("x" * 300)), 100)

def test_config_matches_spec(self):
    c = load_config(REPO)
    self.assertEqual((c["writer_lock_minutes"], c["busy_wait_minutes"], c["push_every_minutes"],
                      c["closing_minutes"], c["push_retries"], c["max_open_hypotheses"]), (30, 10, 10, 5, 4, 10))
```

- [ ] **Step 2:** Run the tests. Expected: FAIL, `scripts.pearl.files` not found.
- [ ] **Step 3:** Implement. Write to a temporary file in the same folder, then `os.replace`. Long names keep the first 91 characters plus `-` and 8 characters of a SHA-256, so two long names stay different.
- [ ] **Step 4:** Create `config.md` with the values above, and the folder structure.
- [ ] **Step 5:** Run the tests. Expected: PASS. Commit.

### Task 2: Catalogue and duplicate check

**Files:** Create `scripts/pearl/catalogue.py`, `tests/test_catalogue.py`.

**Consumes:** Task 1.

**Produces:**
- `item_id(url: str) -> str`: `arxiv:2607.22807`, `github:openclaw/openclaw`, or `web:` plus the cleaned address.
- `note_path(item: str) -> Path`, for example `sources/papers/2607.22807.md`.
- `add_items(root: Path, items: list[dict]) -> tuple[list[str], list[str]]`, returning new and already known ids. Item keys: `id, title, date, url, topics, importance, status`.
- `load_catalogue(root: Path) -> dict[str, dict]`

Tables are split by type and ISO week of the item's date: `sources/catalogue/papers-2026-w52.md`.

- [ ] **Step 1: Write the failing tests**

```python
def test_same_item_has_one_id(self):
    self.assertEqual({item_id(u) for u in ("https://arxiv.org/abs/2607.22807v2", "http://arxiv.org/pdf/2607.22807",
                      "https://arxiv.org/html/2607.22807v1")}, {"arxiv:2607.22807"})
    self.assertEqual(item_id("https://github.com/OpenClaw/openclaw/tree/main"), "github:openclaw/openclaw")
    self.assertEqual(item_id("https://Example.com/a/?utm_source=x#top"), item_id("https://example.com/a"))

def test_second_add_is_known(self):
    self.assertEqual(add_items(root, [item]), (["arxiv:2607.22807"], []))
    self.assertEqual(add_items(root, [item]), ([], ["arxiv:2607.22807"]))

def test_awkward_title_reads_back(self):
    add_items(root, [{**item, "title": "A | B\n[C](http://d) \\| E"}])
    self.assertEqual(load_catalogue(root)[item["id"]]["title"], "A | B [C](http://d) \\| E")
```

- [ ] **Step 2:** Run. Expected: FAIL, module not found.
- [ ] **Step 3:** Implement. A line break in a title becomes one space. Escape `\` and `|` when writing and undo it when reading.
- [ ] **Step 4:** Run. Expected: PASS. Commit.

### Task 3: Fetching from arXiv and GitHub

**Files:** Create `scripts/pearl/sources.py`, `tests/test_sources.py`, `tests/data/arxiv-ok.xml`, `tests/data/arxiv-error.xml`, `tests/data/github-search.json`.

**Produces:**
- `class FetchFailed(Exception)`
- `arxiv_search(query: str, start: int, count: int, get=http_get, sleep=time.sleep) -> list[dict]`
- `github_search(query: str, count: int, get=http_get) -> list[dict]`

Both return catalogue items. `http_get(url: str) -> tuple[int, bytes]` sends the generic user agent `pearl-river-research/1.0`, with no personal details.

- [ ] **Step 1: Write the failing tests**

```python
def test_waits_and_retries(self):
    replies = iter([(429, b""), (503, b""), (200, OK)])
    self.assertEqual(len(arxiv_search("ti:agent", 0, 2, get=lambda u: next(replies), sleep=waits.append)), 2)
    self.assertTrue(all(w >= 3 for w in waits)); self.assertGreater(waits[1], waits[0])

def test_success_with_error_body_is_a_failure(self):
    for body in (ERROR_FEED, b"", b"<html>busy</html>"):
        with self.assertRaises(FetchFailed):
            arxiv_search("ti:agent", 0, 2, get=lambda u: (200, body), sleep=lambda s: None)

def test_gives_up_after_five_tries(self):
    with self.assertRaises(FetchFailed):
        arxiv_search("ti:agent", 0, 2, get=always_429, sleep=lambda s: None)
    self.assertEqual(always_429.calls, 5)

def test_github_items(self):
    got = github_search("topic:ai-agents stars:>1000", 2, get=lambda u: (200, GITHUB))
    self.assertEqual(got[0]["id"], "github:openclaw/openclaw")
```

An empty list is accepted only when the feed itself says there are zero results.

- [ ] **Step 2:** Run. Expected: FAIL.
- [ ] **Step 3:** Implement. Waits are 3, 9, 27 and 81 seconds. Parse with `xml.etree.ElementTree`, and refuse any feed containing a `DOCTYPE`.
- [ ] **Step 4:** Run. Expected: PASS. Commit.

### Task 4: Ledger and queue

**Files:** Create `scripts/pearl/ledger.py`, `ledger/queue.md`, `ledger/index.md`, `ledger/lessons.md`, `templates/run.md`, `tests/test_ledger.py`.

**Consumes:** Task 1.

**Produces:**
- `new_run_id(task: str, now: datetime) -> str`: `2026-12-28-0555-news-3f9a`. The time is Brisbane time, and the last part is random.
- `start_run(root, run_id, task, minutes, items) -> Path`, `log_item(root, run_id, item, result) -> None`, `finish_run(root, run_id, status, next_items) -> None`. Status is `finished`, `stopped` or `interrupted`.
- `close_dead_runs(root, active: str | None) -> list[str]`: marks every other `running` run as interrupted and returns its open items to the queue.
- `take(root, count) -> list[dict]`, `put(root, item: dict) -> None`. Queue item keys: `id, reason, what, added`. `reason` is 1 to 5, the rules in the spec's "How a run chooses its work". `take` returns the lowest reason first, then the oldest, and leaves items in the queue until they are logged as done.

- [ ] **Step 1: Write the failing tests**

```python
def test_dead_run_returns_only_unfinished_items(self):
    start_run(root, "r1", "news", 30, ["a", "b"]); log_item(root, "r1", "a", "done")
    self.assertEqual(close_dead_runs(root, active="r2"), ["r1"])
    self.assertEqual([i["id"] for i in take(root, 9)], ["b"])
    self.assertEqual(read_page(run_file("r1"))[0]["status"], "interrupted")

def test_closing_twice_changes_nothing(self):
    close_dead_runs(root, "r2"); self.assertEqual(close_dead_runs(root, "r2"), [])

def test_queue_order_and_no_duplicates(self):
    for i in (item("x", 4), item("y", 1), item("x", 4)): put(root, i)
    self.assertEqual([i["id"] for i in take(root, 9)], ["y", "x"])
```

- [ ] **Step 2:** Run. Expected: FAIL.
- [ ] **Step 3:** Implement.
- [ ] **Step 4:** Run. Expected: PASS. Commit.

### Task 5: Checks before every push

**Files:** Create `scripts/pearl/safety.py`, `tests/test_safety.py`.

**Consumes:** Task 1.

**Produces:** `check_outgoing(root: Path, base: str = "origin/main") -> list[str]`. It returns the problems found, and an empty list means safe. It reads every commit in `base..HEAD`, not only the final files. Messages name the file, commit and rule, and never repeat the secret.

- [ ] **Step 1: Write the failing tests** (secrets are assembled at run time, so the test file itself is clean)

```python
def test_secret_removed_later_is_still_caught(self):
    commit(repo, "a.md", "key " + "AKIA" + "ABCDEFGHIJKLMNOP"); commit(repo, "a.md", "clean")
    problems = check_outgoing(repo)
    self.assertEqual(len(problems), 1); self.assertNotIn("ABCDEFGHIJKLMNOP", problems[0])

def test_email_is_caught_but_noreply_is_not(self): ...   # "jane@" + "uni.edu" -> 1 problem; "noreply@anthropic.com" -> 0
def test_protected_paths(self): ...                      # editing, deleting or renaming tasks/news.md -> 1 problem each
def test_attachment_needs_licence(self): ...             # sources/attachments/x.pdf without x.pdf.md that has "licence" and "source" -> 1 problem
def test_normal_note_is_safe(self): ...                  # sources/papers/2607.22807.md -> []
```

- [ ] **Step 2:** Run. Expected: FAIL.
- [ ] **Step 3:** Implement with patterns for AWS, GitHub, Anthropic, OpenAI, Google and Slack keys, private key blocks, bearer tokens and email addresses. Check added lines and commit messages.
- [ ] **Step 4:** Run. Expected: PASS. Commit.

### Task 6: Writer lock and pushing

**Files:** Create `scripts/pearl/lock.py`, `scripts/pearl/sync.py`, `ledger/lock.md`, `tests/test_lock_sync.py`.

**Consumes:** `check_outgoing`, `read_page`, `write_page`, `make_repo`, `clone`.

**Produces:**
- `class LockBusy(Exception)`, `class LostLock(Exception)`, `class Unsafe(Exception)`, `class Rescued(Exception)`. `Rescued.branch` names the branch.
- `acquire(root, run_id, now, wait_minutes, sleep) -> None`, `holder(root, ref="origin/main") -> tuple[str | None, datetime | None]`, `release(root, run_id) -> None`
- `push_batch(root, run_id, message, now, sleep=time.sleep) -> str`, returning the pushed commit.

**The rule that makes this safe.** `push_batch` does this on every attempt: fetch; read the lock *from `origin/main`*; raise `LostLock` unless it names this run; rebase onto `origin/main`; run `check_outgoing`; push without force. A takeover always adds a commit to `main`, so if the lock changes after the check, GitHub rejects the push and the next attempt sees the new owner.

On `LostLock`, on a rebase conflict, or after 4 failed retries, the work is pushed to `claude/rescue-<run_id>`, and `Rescued` or `LostLock` is raised. The safety checks run before a rescue push too. If they fail, nothing is pushed.

- [ ] **Step 1: Write the failing tests**, using two clones of one remote

```python
def test_only_one_of_two_gets_the_lock(self):
    acquire(a, "run-a", now, 0, nosleep)
    with self.assertRaises(LockBusy): acquire(b, "run-b", now, 0, nosleep)

def test_simultaneous_takers(self): ...
    # b fetches first, then a acquires, then b tries to push its own lock -> LockBusy, remote still names run-a

def test_expired_lock_can_be_taken(self):
    acquire(a, "run-a", now, 0, nosleep); acquire(b, "run-b", now + minutes(31), 0, nosleep)
    self.assertEqual(holder(b)[0], "run-b")

def test_woken_run_cannot_write_to_main(self):
    # run-a takes the lock and edits a note; run-b takes over after 31 minutes
    before = remote_main()
    with self.assertRaises(LostLock): push_batch(a, "run-a", "late", now + minutes(40), nosleep)
    self.assertEqual(remote_main(), before); self.assertIn("claude/rescue-run-a", remote_branches())

def test_lock_lost_between_retries(self): ...
    # the first push fails for another reason, run-b takes over during the wait -> LostLock, main unchanged by run-a

def test_keeps_the_owners_changes(self): ...      # the owner pushes another file mid-run -> both are on main
def test_same_line_conflict_is_rescued(self): ...  # the owner changes the same line -> Rescued, the owner's text is on main
def test_secret_is_never_pushed(self): ...    # Unsafe raised, no branch on the remote contains the commit
def test_push_renews_the_lock(self): ...      # expiry moves to now + 30 minutes
```

- [ ] **Step 2:** Run. Expected: FAIL.
- [ ] **Step 3:** Implement. Retry waits are 2, 4, 8 and 16 seconds.
- [ ] **Step 4:** Run. Expected: PASS. Commit.

### Task 7: The run command and time limits

**Files:** Create `scripts/run.py`, `tests/test_run.py`.

**Consumes:** Tasks 1 to 6.

**Produces:** the only commands that task files may use:

| Command | Does | Exit code |
|---|---|---|
| `start --task T --minutes N [--items K]` | Pull, lock, close dead runs, bring in rescue branches, create the run file, push. Prints the run id and the items | 0, or 3 if busy |
| `known URL` | Says whether an item is already catalogued | 0 known, 1 new |
| `fetch arxiv\|github QUERY --count K` | Fetches and catalogues, prints new and known counts | 0, or 4 if the source failed |
| `done ITEM --result TEXT` / `gap --reason R --what TEXT` | Updates the run file and queue | 0 |
| `save -m TEXT` | `push_batch` | 0, 5 if stopped because of the lock, 6 if unsafe |
| `time` | Prints minutes left and `research`, `close` or `over` | 0 |
| `finish [--status S]` | Rebuild indexes, final checks, finish the run file, release the lock, push | 0, or 7 if checks failed and were queued |

The run id and start time are kept in `.pearl-run`, which Git ignores.

- [ ] **Step 1: Write the failing tests**

```python
def test_closing_time(self):
    self.assertEqual(phase(total=30, used=24), "research"); self.assertEqual(phase(total=30, used=25), "close")
    self.assertEqual(phase(total=90, used=81), "close");    self.assertEqual(phase(total=90, used=90), "over")

def test_whole_loop_and_resume(self): ...
    # run 1: start, finish one of two items, save, then disappear
    # run 2, 31 minutes later: run 1 is interrupted, and only the unfinished item is offered

def test_rescue_branch_is_brought_in(self): ...   # work is on main after the next start, and the branch is deleted only after that push succeeds
def test_busy_run_changes_nothing(self): ...      # exit 3 and remote main unchanged
```

`start` does not delete or merge a rescue branch that conflicts. It adds a queue item with reason 1 and leaves the branch.

- [ ] **Step 2:** Run. Expected: FAIL.
- [ ] **Step 3:** Implement with `argparse` and `phase(total: int, used: int) -> str`.
- [ ] **Step 4:** Run. Expected: PASS. Commit.

### Task 8: Final checks and indexes

**Files:** Create `scripts/pearl/checks.py`, `templates/topic.md`, `templates/note.md`, `templates/hypothesis.md`, `tests/test_checks.py`.

**Consumes:** Tasks 1, 2 and 4.

**Produces:** `final_checks(root: Path, changed: list[Path]) -> list[str]` and `build_indexes(root: Path) -> None`. The second writes `coverage.md`, `ledger/index.md` and each folder's `index.md`.

Required front matter:

| Page | Fields |
|---|---|
| Note | `id, url, published, read, grade, topics`, and the sections "What the source says", "What we conclude", "Limits" |
| Topic | `status, confidence, applies_to, tested, reviewed, next_review, independent_sources, disagreement` |
| Hypothesis | `status, job, opened, result_expires`, and the sections "What would disprove it", "Evidence it came from", "Evidence for", "Evidence against", "History" |

- [ ] **Step 1: Write the failing tests**, one per rule. Each builds a valid page, breaks one thing, and expects exactly one problem that names the file:
  - a note without a grade, or with grade `E`;
  - a topic marked Answered with two sources, or with three that are all grade C or D;
  - a claim line under "What is known" with no link to a note;
  - a broken internal link;
  - an eleventh open hypothesis;
  - a hypothesis whose "Evidence for" lists a source that is also under "Evidence it came from";
  - a page marked "Pointers only" with a link that has no description.

  Also: `build_indexes` run twice gives identical files, and `coverage.md` counts each status correctly.
- [ ] **Step 2:** Run. Expected: FAIL.
- [ ] **Step 3:** Implement.
- [ ] **Step 4:** Run. Expected: PASS. Commit.

### Task 9: Checks on GitHub

**Files:** Create `.github/workflows/checks.yml`, `scripts/protected_report.py`, `tests/test_protected_report.py`.

**Produces:** a workflow that runs all tests on every pull request and push to `main`. On a push to `main` it also runs `protected_report.py`, which fails when a commit changes a protected path without belonging to a merged pull request. A failed run emails the owner through GitHub's normal notifications.

- [ ] **Step 1: Write the failing test**

```python
def test_report(self):
    self.assertEqual(report(changed=["topics/rag.md"], merged_pr=False), [])
    self.assertEqual(report(changed=["tasks/news.md"], merged_pr=True), [])
    self.assertEqual(len(report(changed=["tasks/news.md"], merged_pr=False)), 1)
```

- [ ] **Step 2:** Run. Expected: FAIL. Implement `report(changed: list[str], merged_pr: bool) -> list[str]`. The workflow finds the pull request with `gh api repos/{repo}/commits/{sha}/pulls`. Permissions: `contents: read`, `pull-requests: read`.
- [ ] **Step 3:** Run. Expected: PASS. Push, and check that the workflow passes on GitHub. Commit.

### Task 10: Instructions, tasks and starting content

**Files:** Create `AGENTS.md`, `CLAUDE.md` (one line, `@AGENTS.md`), `README.md`, `state-of-play.md`, `glossary.md`, `best-fit.md`, `sources/registry.md`, `evaluation/fixed.md`, `evaluation/new.md`, `evaluation/independent.md`, `factory/readiness.md`, and `tasks/{learning-loop,news,gap-research,software-practice,trends,learning-review,sample-check,factory-check,source-check,snapshot-burst}.md`. Test: `tests/test_content.py`.

**Consumes:** the commands in Task 7 and the templates in Task 8.

- `AGENTS.md` has two parts: how to find an answer here, and the rules for runs. The rules include the spec's Safety section word for word.
- Each task file has the same sections: Purpose, Minutes, Steps, What to write, When to stop. Every step that writes uses a `scripts/run.py` command.
- The queue starts with every topic in the spec's First map, the 13 starting questions, and the seed sources.
- `evaluation/fixed.md` starts with five questions. `evaluation/independent.md` explains how the owner adds questions, and starts empty.
- `factory/readiness.md` says there is not enough information yet.

- [ ] **Step 1: Write the failing tests:** every command named in `tasks/` exists in `run.py`; every task file has the five sections; `AGENTS.md` and `tasks/` contain none of "Claude", "Codex", "GPT" or "Gemini" except inside links; every topic in the First map is in the queue; no file name breaks the Windows rule.
- [ ] **Step 2:** Run. Expected: FAIL. Write the content.
- [ ] **Step 3:** Run all tests. Expected: PASS. Commit.
- [ ] **Step 4:** Open a pull request with a short summary. **OWNER** merges it, because a scheduled run starts from `main`.

### Task 11: Dry run in the cloud

**Consumes:** everything above, merged to `main`.

**OWNER** first checks that usage credits are off in Settings > Usage, unless extra cost is wanted.

- [ ] **Step 1:** Create the scheduled task "Learning loop dry run" as a new session in the pearl-river cloud environment, with no connectors. Its prompt says: follow `tasks/learning-loop.md` in this repository, and push to `main` through `scripts/run.py`. It runs once, at a time agreed with the owner, by itself.
- [ ] **Step 2:** Check each line below against GitHub and the ledger, and record the evidence in `ledger/dry-run.md`:

| # | Check | Passes when |
|---|---|---|
| 1 | Starts by itself | The run started on schedule with nobody present, and stopped for no permission prompt |
| 2 | Structure and instructions | The run followed `tasks/learning-loop.md` without help |
| 3 | Sources | Five are in `sources/registry.md`, with why each is trusted |
| 4 | Catalogue | Ten relevant papers are catalogued |
| 5 | Reading | Three have complete notes |
| 6 | Knowledge | Two topic pages pass the final checks |
| 7 | Hypothesis | One is open, with what would disprove it |
| 8 | Gap | One is in the queue with a reason |
| 9 | Ledger and push | The run file is complete and its commits are on `main` |
| 10 | Local copy | **OWNER** pulls to the local copy without errors |
| 11 | Interrupted run | A second run is stopped on purpose. The third continues, repeats nothing and loses nothing |
| 12 | Two at once | Two runs start together, and only one writes |
| 13 | Expired lock | A run whose lock was taken over cannot write to `main` |
| 14 | Unsafe push | A fake secret and a changed protected file are both refused |
| 15 | Answers | Five questions are answered using only the repository. A separate session that did not write the pages scores them |
| 16 | Correction | A later run changes a conclusion because of new evidence, with the dated line that says why |

Checks 13 and 14 run in a throwaway clone with a throwaway branch in place of `main`, so nothing fake reaches the public repository.

- [ ] **Step 3:** Run each remaining task file once on two or three items, and record the result.
- [ ] **Step 4:** Fix what fails, with a test first, through a pull request. Repeat only the failed checks.

### Task 12: Measure one burst, then stop

- [ ] **Step 1:** Run one snapshot burst alone, with nothing else scheduled. **OWNER** notes the five-hour and weekly bars in Settings > Usage just before and after, because a run cannot read them.
- [ ] **Step 2:** Record in `ledger/dry-run.md`: minutes until the limit, items catalogued, notes, full reads, pages changed, conclusions that passed the checks, and the share of each bar used.
- [ ] **Step 3:** Write the snapshot plan from these numbers. No further bursts are scheduled until **OWNER** agrees to it.

---

## Decision after the dry run: a stronger barrier

Today, runs push as the owner, so protected files are guarded by our own script and a report afterwards. A web page that tricks an agent into skipping the script could get past that. Checked on 2026-12-27:

| Option | What the owner sets up | Effect |
|---|---|---|
| **1. A gate on `main` (recommended)** | One GitHub ruleset on `main`, with nobody on the bypass list. It requires a pull request and a passing check | Runs save to their own branch. A check that runs from `main`, which the branch cannot change, refuses protected files. Knowledge changes then merge by themselves. `main` updates once per run instead of every ten minutes |
| **2. A separate GitHub account for runs** | A second free account, invited to pearl-river with write access and not admin, then connected to Claude in place of the owner's | The runs themselves have fewer rights. Claude has one GitHub connection for each Claude account, so all of the owner's Claude work would use it |
| **3. A limited token in the cloud settings** | A token for this repository only | Not enough by itself. The owner's normal connection stays available to the run |

- GitHub rulesets are [free for public repositories](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets). Blocking pushes by file path is not available for them, which is why option 1 uses a check.
- GitHub [allows one free machine account](https://docs.github.com/en/site-policy/github-terms/github-terms-of-service) beside a personal one.
- Scheduled runs [act as the connected GitHub user](https://code.claude.com/docs/en/web-scheduled-tasks), and there is no setting for a separate identity for each task.
- With option 1, the owner's connection is still an administrator's. Whether a run could edit the ruleset has to be tested, and if it can, option 2 is added.
