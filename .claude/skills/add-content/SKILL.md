---
name: add-content
description: Use when adding, renaming or organizing files (question papers, lab reports, notices, syllabus) in this archive.
---
# Add / organize content
Place by type (see docs/architecture.md):
- Final/Improvement/Final Lab questions → `Questions/` as `Q.<n>th Sem <Final|Final Lab|Improvement>-<year>-Exam Code-<code>.pdf`
- Mid Term / Model Test → `Questions/Internal Examination/` as `Q.Mid Term-0<k>-<n>th Sem-<year>.pdf`
- Lab reports → `Lab Files/<n>th Sem(ester) Lab Files/`, keep `.docx/.odt` source beside exported `.pdf` with the same base name (never `.docx.pdf`).
- NU notices → `NU Website Notice/`, keep original NU filename.
- Syllabus → `Syllabus/`.
Do: update README table + docs/architecture.md if a folder/pattern is added; log it in docs/log.
Don't: add lock files (`.~lock*`), duplicates, or personal/other people's data; don't rename existing files unasked.
- After adding/renaming files, run `python3 scripts/generate-index.py` from repo root to regenerate `index.html` (Tailwind CDN, search, type badges; no manual edits).
