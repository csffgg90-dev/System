# Bac1 Study Kit

Context engineering workspace for 1ère Bac. This kit does not train or fine-tune AI. Use free-plan tools and check current limits; methods come only from your lessons and teacher examples.

## Profile
- Track:
- Subjects:
- Explanation language (French / Darija / mix):

## Every session
Paste the current `progress/state.md` STATE BLOCK first, then paste `prompts/session-starter.md` and select a mode.

## I want to…

| Goal | Load in this order |
|---|---|
| Set up for the first time | `docs/custom-instructions.md` → subject `README.md` → add lesson and 3–5 teacher examples using `prompts/ingest-lesson.md` and `templates/solved-exercise.md` → `prompts/extract-method.md` → fill subject `core.md` |
| Learn a lesson | `prompts/session-starter.md` (MODE LEARN) → `prompts/learn-lesson.md` → lesson/chapter pack → optionally `prompts/retrieval-quiz.md` |
| Practice | session starter (PRACTICE) → subject `core.md` → relevant lesson and up to 3 examples → `prompts/practice.md`; optionally `prompts/worked-example-fading.md` |
| Correct my work | session starter (CORRECT) → `prompts/correct-attempt.md` → attempt → official correction → relevant lesson/method; math: `prompts/verify-math.md` |
| Review this week | session starter (REVIEW) → last 7 days of logs → `prompts/weekly-review.md`; for category focus use `prompts/mistakes-by-category.md`; due reviews: `docs/spaced-review.md` |
| Exam week | session starter (EXAM) → `docs/exam-revision.md` → timed paper; after attempt reveal official correction. For mixed chapters also load `prompts/mixed-practice.md` |
| Calibrate a new subject/chapter | `docs/calibration-loop.md` → subject core, lesson, 3 teacher examples, then 3 held-out tests with corrections kept private until attempt |

At session end, use `prompts/session-wrapup.md`; paste its output rows into progress files yourself. Never ask AI to write directly to files. Unknown conventions: `TO CONFIRM WITH MY TEACHER`.

Canonical schemas: `docs/schemas.md`. Kit self-check: `docs/smoke-test.md`.

## Subjects
`math`, `economics`, and `management_accounting` (optional; delete only if not in your track). Each subject has a core pack and evidence-based method template. Keep cores under about 1,500 words.
