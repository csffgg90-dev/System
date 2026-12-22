# Bac1 Study Kit — Schema v3

Free-plan context engineering, not training or fine-tuning. Always paste the session starter first; mode prompts depend on its KERNEL. Generated: `prompts/`, `bundles/`, the generated block in `docs/schemas.md`, and the generated table in `docs/context-budget.md`. Edit only source files (`src/`, matrix, tools, tests, templates, and prose); never hand-edit generated outputs. Fast path: open `bundles/math-practice.md`, copy all, paste.

## Profile
- Track:
- Subjects:
- Language:
- AI tool(s):

## First-match decision tree
1. Profile empty → fill it.
2. No ACTIVE RULES → setup: starter, lesson ingestion, solved-exercise ingestion, extract method, teacher answers, then core.
3. Calibration not READY for this AI → LEARN, REVIEW and QUIZ work normally; solved exercises carry the UNCALIBRATED banner; run calibration-test when ≥3 active tests exist.
4. Otherwise choose:

| Goal | Paste, starter first |
|---|---|
| Learn | starter, learn-lesson, lesson; optional glossary-builder or retrieval-quiz |
| Practice | starter, practice, core, lesson/examples |
| Correct | starter, correct-attempt, attempt and official correction |
| No correction | starter, solve-in-teacher-style, second-opinion |
| Record teacher answer | starter, teacher-answer, Q row, affected rows, verbatim answer |
| Math check | starter, verify-math, numbered work |
| Economics drills | starter, economics-drills, lesson/case |
| Review | starter, spaced-review or weekly-review, state/log rows |
| Exam | starter, exam-mode, paper; correction after attempt |
| Wrap up | starter and session-wrapup; paste output into progress |

Guides: `docs/schemas.md`, `docs/calibration-loop.md`, `docs/day-1-checklist.md`, `docs/smoke-test.md`, `docs/smoke-results.md`, `docs/embedding-matrix.md`.