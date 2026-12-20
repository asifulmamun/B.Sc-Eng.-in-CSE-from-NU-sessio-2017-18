---
name: task-log-manage
description: Use when creating, updating or closing tasks and work logs in docs/tasks and docs/log.
---
# Tasks & logs
- Tasks: `docs/tasks/T-XXX-slug.md` (goal, context, steps, acceptance criteria, related files); add a row to `docs/tasks/index.md` (ID, title, status todo|doing|done, priority, link).
- Logs: `docs/log/YYYY-MM-DD-slug.md` (what was done, files changed, result, open issues); add a row to `docs/log/index.md`.
- Archive: when >20 done entries, move the oldest to `docs/tasks/archive/` (or `docs/log/archive/`) and link the archive index.
- Record bugs/risks as tasks; don't fix outside the task scope.
