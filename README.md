# Bac1 Study Kit

A compact context engineering workspace for 1ère Bac. It is not training or fine-tuning: you provide trusted lessons and corrections as context for each session.

## Quick start
1. Fill in your profile below.
2. Choose one chapter and add your lesson plus 3–5 teacher-solved examples.
3. Fill the subject method from those examples; leave unsupported details marked `TO CONFIRM WITH MY TEACHER`.
4. Use the subject `core.md` and the relevant prompt. Keep unseen test corrections private.
5. Record calibration and mistakes; readiness requires 3 consecutive matches to official corrections.

## Profile
- Track:
- Subjects: economics, math, (confirm others)
- Explanation language: (French / Darija / mix)

## What to load
| Session | Order | Keep compact |
|---|---|---|
| Learn lesson | `prompts/learn_lesson.md`, one lesson/chapter pack; optionally `prompts/retrieval-quiz.md` | One chapter; questions only from supplied text |
| Practice exercises | subject `core.md`, chapter lesson, up to 3 solved examples, `prompts/practice.md`; optionally `prompts/worked-example-fading.md` | Core under 1,500 words; no unrelated chapters |
| Correct attempt | `prompts/correct_attempt.md`, your attempt, official correction, relevant lesson/method; for math add `prompts/verify-math.md` | One exercise at a time; no invented correction |
| Weekly mistakes review | recent rows from `progress/mistakes.md`, `prompts/mistakes-by-category.md`; if due add `docs/spaced-review.md` | Last 10 mistakes; schedule 1, 3, 7, 14 days |
| Exam revision | `docs/exam-revision.md`, one timed paper; correction only after attempt | One paper and its official correction |
| Mixed chapter revision | `prompts/mixed-practice.md`, selected exercises from several chapters and their corrections held back until attempt | Use only supplied exercises; keep answer mapping separate |

For NotebookLM, upload relevant lessons and trusted corrections only. For chat tools, paste core and only task-specific sources. Free-plan limits and features change; check the current product interface.

## Folders
See `subjects/`, `prompts/`, `templates/`, `progress/`, and `docs/`. Method files are blank evidence-based templates; no Moroccan convention is asserted here.