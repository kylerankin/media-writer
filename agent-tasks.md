# agent-tasks.md: task traceability for agents

Every task an AI agent does in this repository gets one row in the table below.
A row links the task to its issue, its branch, its pull request and its status,
so a person can see what agents are working on and what they finished.

The rules for doing the work live in [`AGENTS.md`](AGENTS.md) and in the
`AGENTS.md` of each directory. This file only tracks the work.

## How to add a row

- One row per task. Add it when the agent opens the branch, not when it merges.
- Use the status words this repo already uses: "proven" (a run id or merged PR
  backs it), "unproven" (claimed, not verified) and "not run".
- Link the issue and the pull request. Never paste their bodies here.
- Update the status when the PR merges or closes. Do not delete rows; a closed
  row is part of the history.
- Keep rows short. One line each.

## Tasks

| Date | Task | Issue | Branch | PR | Status |
|---|---|---|---|---|---|
| 2026-12-05 | Add this task-traceability log | #56 | chore/agent-task-traceability-56 | (open) | unproven |

## What this file is not

It is not a test report. Test results go where the repo says: run ids in PRs,
the screenshots branch for pictures. It is not a session log. Long notes stay
in the pull request that did the work.