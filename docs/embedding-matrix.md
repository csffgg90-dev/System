# Prompt embedding matrix v3

| Prompt | Blocks | Writes dates (y/n) | Writes study rows (y/n) | Writes mistake rows (y/n) | Creates IDs or state (y/n) | Note |
|---|---|---|---|---|---|---|
| session-starter.md | KERNEL | y | n | n | y | Reads state |
| correct-attempt.md | KERNEL,MISTAKES,STUDY | y | y | y | y | Reviews and logs |
| practice.md | KERNEL,STUDY | y | y | n | y | Dated practice |
| spaced-review.md | KERNEL,MISTAKES,STUDY | y | y | y | y | Review rows |
| calibration-test.md | KERNEL,STUDY | y | y | n | y | Results and state |
| exam-mode.md | KERNEL,MISTAKES,STUDY | y | y | y | y | Exam log |
| extract-method.md | KERNEL | n | n | n | y | Rule IDs |
| ingest-lesson.md | KERNEL-LITE | n | n | n | n | Transcription |
| ingest-solved-exercise.md | KERNEL-LITE | n | n | n | n | Transcription |
| solve-in-teacher-style.md | KERNEL | n | n | n | n | Reads state |
| weekly-review.md | KERNEL,MISTAKES,STUDY | y | y | y | y | Review |
| teacher-answer.md | KERNEL,MISTAKES | y | n | y | y | Q/R/mistakes |
| glossary-builder.md | KERNEL-LITE | n | n | n | n | Glossary |
| learn-lesson.md | KERNEL-LITE | n | n | n | n | Lesson |
| retrieval-quiz.md | KERNEL-LITE,STUDY | y | y | n | n | QUIZ row |
| mixed-practice.md | KERNEL-LITE,STUDY | y | y | n | n | Study rows |
| worked-example-fading.md | none | n | n | n | n | No state |
| economics-drills.md | KERNEL-LITE | n | n | n | n | Drills |
| second-opinion.md | none | n | n | n | n | No state |
| verify-math.md | none | n | n | n | n | Verification only |
| session-wrapup.md | KERNEL,MISTAKES,STUDY | y | y | y | y | Recomputes logs |
