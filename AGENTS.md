# AGENTS.md — head index

**Project:** personal archive of B.Sc Eng. in CSE (National University, session 2017-18): question papers, syllabus, lab reports, NU notices. No code, no build, no tests. ~65 files, 118 MB.

## Hard rules
1. NEVER `git commit` / `git push`. Print a commit message only (see `.claude/skills/commit`).
2. Never delete, overwrite or rename user files without asking. Moves/renames: propose a plan first.
3. Treat personal documents as private (`Public_Documents/`, `Lab Files/6th Sem Lab Files/*.xlsx`): do not open, quote or copy their contents anywhere.
4. Do not start servers or install packages.
5. Ground docs in the real tree; never invent file contents. Do not summarize a PDF unless asked.
6. All agent config lives at repo root only.

## Layout
`Syllabus/` · `Questions/` (+`Internal Examination/`) · `Lab Files/{6th,7th,8th}…` · `NU Website Notice/` · `Public_Documents/` · `index.html` (placeholder). Details: [docs/architecture.md](docs/architecture.md).

## Commands
Useful read-only: `git status`, `find . -path ./.git -prune -o -type f`, `du -sh .`. No test/lint/build exists.

## Docs & skills
- [docs/index.md](docs/index.md), [docs/project-analysis.md](docs/project-analysis.md), [docs/architecture.md](docs/architecture.md)
- Skills: `.claude/skills/` → `project-safety`, `add-content`, `task-log-manage`, `commit`
- Tasks: [docs/tasks/index.md](docs/tasks/index.md) · Logs: [docs/log/index.md](docs/log/index.md)
