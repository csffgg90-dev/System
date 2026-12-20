# Bac1 Study Kit — Schema v2

Free-plan context engineering, not training. Profile stays blank until you fill it. Every chat starts by pasting the state block.

## Profile
- Track:
- Subjects:
- Language:

## First-match decision tree
1. Profile empty → fill it.
2. No ACTIVE RULES → SETUP: `prompts/session-starter.md`, `prompts/ingest-lesson.md`, `prompts/ingest-solved-exercise.md`, `prompts/extract-method.md`; teacher-check; fill core.
3. Calibration not READY → starter + `prompts/calibration-test.md` (two phases, separate chats).
4. Otherwise choose:
| Goal | Paste, starter first |
|---|---|
| Learn | `prompts/learn-lesson.md` + lesson; optional `prompts/glossary-builder.md`, `prompts/retrieval-quiz.md` |
| Practice | `prompts/practice.md` + core, lesson/examples; optional `prompts/worked-example-fading.md` |
| Correct | `prompts/correct-attempt.md` + attempt and official correction |
| No correction | `prompts/solve-in-teacher-style.md` + `prompts/second-opinion.md` |
| Math verify | `prompts/verify-math.md` + numbered work |
| Economics drills | `prompts/economics-drills.md` + lesson/case |
| Review | `prompts/spaced-review.md` or `prompts/weekly-review.md` + state/logs |
| Exam | `prompts/exam-mode.md` + paper; correction after attempt |
| Wrap up | `prompts/session-wrapup.md`; paste outputs into progress |

Guides: `docs/schemas.md`, `docs/calibration-loop.md`, `docs/smoke-test.md`, `docs/day-1-checklist.md`, `docs/failure-modes.md`, `docs/context-budget.md`, `docs/custom-instructions.md`.