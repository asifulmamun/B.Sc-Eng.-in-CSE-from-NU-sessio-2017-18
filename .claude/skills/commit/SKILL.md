---
name: commit
description: Use when the user wants a commit message. Produce text only; never run git commit or git push.
---
Print:
```
<type>: <short title>     (feat|fix|docs|chore|refactor|test)

- Target: ...
- Done: ...
- Stuck: ... or "none"
- Tests: none exist (file archive) / what was checked
```
Existing history uses short plain messages (e.g. "lab files added", "question added").
