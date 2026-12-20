# Prompt embedding matrix v3

Starter comes first in every session; all other prompts depend on its KERNEL.

| Prompt | Blocks | Writes dates (y/n) | Writes study rows (y/n) | Writes mistake rows (y/n) | Creates IDs or state (y/n) | Note |
|---|---|---|---|---|---|---|
| calibration-test.md | STUDY | y | y | n | y | Grades saved attempts and writes calibration records. |
| correct-attempt.md | MISTAKES,STUDY | y | y | y | y | Compares an attempt, records study data, and logs mistakes. |
| economics-drills.md | none | y | n | n | n | Creates drills from supplied economics sources only. |
| exam-mode.md | MISTAKES,STUDY | y | y | n | y | Runs a timed paper and records corrections and mistakes. |
| extract-method.md | none | y | n | n | y | Creates candidate rules from supplied teacher examples. |
| glossary-builder.md | none | y | n | n | n | Extracts terms from supplied lesson text for review. |
| ingest-lesson.md | none | y | n | n | n | Transcribes supplied lesson material and reports counters. |
| ingest-solved-exercise.md | none | y | n | n | n | Transcribes statements and numbered teacher solution lines. |
| learn-lesson.md | none | y | n | n | n | Explains supplied lesson text and asks retrieval questions. |
| mixed-practice.md | STUDY | y | y | n | n | Mixes supplied tasks and writes dated study rows. |
| practice.md | STUDY | y | y | n | n | Collects attempts and confidence before a dated study entry. |
| retrieval-quiz.md | STUDY | y | y | n | n | Writes dated quiz study rows from supplied lesson content. |
| second-opinion.md | none | n | n | n | n | Checks a supplied attempt against a second source. |
| session-starter.md | KERNEL | y | n | n | y | Defines global state, source boundaries, and first chat steps. |
| session-wrapup.md | MISTAKES,STUDY | y | y | y | y | Recomputes pasted logs and returns handoff state. |
| solve-in-teacher-style.md | none | y | n | n | n | Uses active rules and supplied solved examples to solve. |
| spaced-review.md | MISTAKES,STUDY | y | y | y | y | Reads due mistake rows and writes review replacements. |
| teacher-answer.md | MISTAKES | y | n | n | y | Updates teacher questions, rules, and linked mistakes. |
| verify-math.md | none | y | n | n | n | Checks a result by substitution or another supplied method. |
| weekly-review.md | MISTAKES,STUDY | y | y | n | y | Summarizes pasted study rows and mistake patterns. |
| worked-example-fading.md | none | y | n | n | n | Hides steps from a supplied solved example. |

## Bundle footer table

| Mode | Student adds |
|---|---|
| learn | lesson |
| practice | attempt |
| correct | attempt+correction |
| review | state+logs |
| exam | paper |
| calibration | state+test+correction |
