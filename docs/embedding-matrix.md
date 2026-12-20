# Prompt embedding matrix v3

| Prompt | Blocks | Writes dates (y/n) | Writes study rows (y/n) | Writes mistake rows (y/n) | Creates IDs or state (y/n) | Note |
|---|---|---|---|---|---|---|
| session-starter.md | KERNEL | y | n | n | y | Reads state; may set TODAY/date |
| correct-attempt.md | KERNEL,MISTAKES,STUDY | y | y | y | y | Reviews/logs mistakes and study |
| practice.md | KERNEL,STUDY | y | y | n | y | Practice log/state |
| spaced-review.md | KERNEL,MISTAKES,STUDY | y | y | y | y | Review and replacements |
| calibration-test.md | KERNEL,STUDY | y | y | n | y | Results and state |
| exam-mode.md | KERNEL,MISTAKES,STUDY | y | y | y | y | Exam log and mistakes |
| extract-method.md | KERNEL | n | n | n | y | Creates rule IDs |
| ingest-lesson.md | KERNEL-LITE | n | n | n | n | TODAY/language and counters only |
| ingest-solved-exercise.md | KERNEL-LITE | n | n | n | n | TODAY/language and counters only |
| solve-in-teacher-style.md | KERNEL | n | n | n | n | Reads calibration state |
| weekly-review.md | KERNEL,MISTAKES,STUDY | y | y | y | y | Reviews logs |
| teacher-answer.md | KERNEL,MISTAKES | y | n | y | y | Updates Q, R, and mistake state |
| glossary-builder.md | KERNEL-LITE | n | n | n | n | TODAY/language and counters only |
| learn-lesson.md | KERNEL-LITE | n | n | n | n | Source grounded learning |
| retrieval-quiz.md | KERNEL-LITE,STUDY | y | y | n | n | Writes dated QUIZ row |
| mixed-practice.md | KERNEL-LITE,STUDY | y | y | n | n | Writes dated rows |
| worked-example-fading.md | none | n | n | n | n | No schema state |
| economics-drills.md | KERNEL-LITE | n | n | n | n | Source grounded drills |
| second-opinion.md | none | n | n | n | n | No schema state |
| verify-math.md | none | n | n | n | n | Verification only |
| session-wrapup.md | KERNEL,MISTAKES,STUDY | y | y | y | y | Recomputes pasted state |
