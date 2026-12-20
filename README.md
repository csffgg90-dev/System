# Bac1 Study Kit

Free-plan, plain-Markdown context engineering for 1ère Bac; no model training or fine-tuning. Use only your lessons and teacher-checked examples. Unknown conventions: `TO CONFIRM WITH MY TEACHER`.

## Profile
- Track:
- Subjects:
- Explanation language:

## Every session
Paste the current `progress/state.md` block, then `prompts/session-starter.md` and choose a mode.

## I want to…

| Goal | Load in order |
|---|---|
| Brand new here | `docs/day-1-checklist.md` |
| Set up a subject | `subjects/<subject>/README.md` → `prompts/ingest-lesson.md` → `prompts/ingest-solved-exercise.md` → `prompts/extract-method.md` → teacher checklist → `core.md` |
| Learn a lesson | `prompts/session-starter.md` LEARN → `prompts/learn-lesson.md` → lesson → optional `prompts/glossary-builder.md` or `prompts/retrieval-quiz.md` |
| Practice | starter PRACTICE → subject core → lesson and examples → `prompts/practice.md`; optional `prompts/worked-example-fading.md` |
| Correct my attempt | starter CORRECT → `prompts/correct-attempt.md` → attempt and official correction; math: `prompts/verify-math.md` |
| Solve an exercise that has no correction | `prompts/solve-in-teacher-style.md` + `prompts/second-opinion.md` |
| Economics drills | `prompts/economics-drills.md` + lesson and supplied case |
| Weekly review | `prompts/weekly-review.md` + last 7 days of logs/state; `docs/spaced-review.md` for due items |
| Exam revision | `docs/exam-revision.md` + timed paper; `prompts/mixed-practice.md` for mixed chapters |
| Calibrate a new subject | `docs/calibration-loop.md` + pool of 6 corrected tests; `subjects/<subject>/tests/results.md` |
| Wrap up | `prompts/session-wrapup.md`; paste returned rows into progress files yourself |

## Reference guides
`docs/schemas.md` (canonical schema v1) · `docs/smoke-test.md` · `docs/failure-modes.md` · `docs/context-budget.md` · `docs/custom-instructions.md` · `docs/TRAINING.md` (calibration pointer).

Subject folders contain `lessons/`, `examples/` (EX-xx), `exams/`, and `tests/pool/` (T-xx held out). An exercise belongs in examples OR pool, never both. `management_accounting` is OPTIONAL - delete if not in my track. Check current free-plan limits; they change.