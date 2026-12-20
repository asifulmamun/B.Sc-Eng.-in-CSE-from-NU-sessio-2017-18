# Project analysis (2026-12-20)
**Type:** non-code file archive. **Stack:** none (git + static files). **Size:** 118 MB, 65 files.

## Strengths
Clear top-level split by content type; consistent `Q.` question naming; sources kept next to PDFs.

## Problems / tech debt
- Stray LibreOffice lock file: `Lab Files/7th Semester Lab Files/.~lock.E-Commerce and Web Engineering Lab.odt#` (committed).
- Inconsistent names: `System Analysis and Design Lab - 540244.docx.pdf`; `Ex.Lab.` vs `Ex.Lab` prefixes; mixed `Q.` formats (`Q.1st Sem Final-2018-Exam Code-611` vs `5611`); `Q.Mid Term-1st Sem-2018` ordering differs from others; spaces in names.
- Missing/uneven coverage: internal exams only for sems 1–4; no lab files for sems 1–5; 7th sem lab has no docx source for several; 6th sem SE lab has no source file.
- Binary-only repo: 118 MB of PDFs in git history (clone size grows with each revision); no Git LFS.
- README was a two-line stub (now reorganized); `index.html` is a placeholder with no links.
- No `.gitignore` before this setup (now added).

## Security / privacy risks
| Severity | Risk | File |
|---|---|---|
| High | Personal national/ID document committed; if repo is public it is exposed, and it stays in git history even if deleted | `Public_Documents/` |
| Medium | Student registration sheet "with details" (likely personal data of other students) | `Lab Files/6th Sem Lab Files/NCB CSE 10Batch Student Reg with details.xlsx` |
| Low | Lock file leaks editor state | see above |
(File contents were NOT opened; risk is inferred from filenames. Repo visibility not verified.)
