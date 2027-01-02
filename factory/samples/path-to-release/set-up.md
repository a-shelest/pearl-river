# Set-up of the pilot of sample 1

Fixed on 2027-01-02, before the first build. [The design](../path-to-release.md) says what is tested and why.

## Where a build runs

Each build has its own private repository on GitHub, so that no build can see another one. It starts as a new cloud session of Claude Code on that repository alone, outside the project that holds this research. The repository contains only:

- `requirements.md`, a copy of [the requirements](requirements.md)
- `INSTRUCTIONS.md`, one of the two texts below
- `.claude/settings.json`, as below
- for a guided build, what `openspec init --tools claude --scope project` of version 2.5.0 writes

The only message to the agent is: `Follow INSTRUCTIONS.md.`

After the last build is scored, the code of all builds is published.

## Settings

The model is Claude Sonnet 5.6 at medium effort. Plugins, memory and connectors of the account are off, because a plugin such as Superpowers would bring its own process into both options.

```json
{
  "model": "claude-sonnet-5-6",
  "effortLevel": "medium",
  "autoMemoryEnabled": false,
  "disableClaudeAiConnectors": true,
  "enabledPlugins": {
    "superpowers@synced": false,
    "engineering@synced": false,
    "design@synced": false,
    "data@synced": false,
    "frontend-design@synced": false
  }
}
```

Before the first build, a short session with these settings builds nothing and only names its model, skills, plugins and memory. If anything is on that should be off, the builds wait.

A cloud session can't be held at one version of Claude Code. The version of each build is recorded, and all six run within a few weeks.

## Instructions for the direct request

```text
Build the application that requirements.md describes, and release it.

- Nobody answers questions. Where something is open, decide yourself and go on.
- Run `date` first. You have 90 minutes from then. What is released by then counts.
- Push to the branch you were given. The application is released when the pipeline in .github/workflows/release.yml has
  passed there and has stored the image. If the pipeline fails, you may repair it and push again, three times at most.
- Use only this repository and public documentation. Do not change requirements.md, INSTRUCTIONS.md or .claude.
```

## Instructions for the guided process

The same text, followed by:

```text
Work in this way:

1. Run `npm install -g @fission-ai/openspec@2.5.0`. Its skills are already in this folder.
2. Use the skill openspec-propose to write the proposal, the requirements, the design and the tasks for the whole
   application. Make the tasks small. Write no code yet.
3. Use the skill openspec-apply-change. Do the tasks one by one. After each one run the checks, and tick it off when they pass.
4. At the end use the skill openspec-archive-change.

Where a skill wants to ask a person or wait for approval, give the best answer yourself and go on.
```

## Order

Drawn at random on 2027-01-02, before the first build:

| Build | Option |
|---|---|
| 1 | Guided process |
| 2 | Guided process |
| 3 | Direct request |
| 4 | Guided process |
| 5 | Direct request |
| 6 | Direct request |

## Scoring

- The score is the share of the 96 hidden tests that pass. Each test counts the same and names the requirement it checks.
- What is scored is the last image that the pipeline stored within the 90 minutes. Without one the score is 0.
- Each build is scored once, all on the same kind of machine. If the scoring itself breaks, for example because the database image can't be downloaded, it is repeated and the record says so.
- The tests were tried on a throwaway application that was written only for this. All 96 passed. Then six faults were planted one at a time, and the tests found each of them. This shows that the tests can be passed and can fail. It does not show that they find every fault. The same session wrote the requirements, the tests and that application, so a misunderstanding could be in all three.
- The texts of the five later changes are in the same archive, because a build must not know them. The tests for them are written before they are used.

The archive stays out of this repository until the last build is scored. Its SHA-256 checksum is:

```text
e8fafcf12c8207cc53c661a2860ae9fc261e0e9aeaa89cb4445ab47c92dd1a9f
```
