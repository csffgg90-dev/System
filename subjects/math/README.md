# Math workflow

1. Ingest lesson photos with `prompts/ingest-lesson.md`; save the transcription in `lessons/` and verify it yourself.
2. Collect 3–5 teacher-solved examples in `exercises_solved/` using `templates/solved-exercise.md`.
3. Run `prompts/extract-method.md`; verify every rule against cited examples and mark uncertain details `TO CONFIRM WITH MY TEACHER`.
4. Fill `core.md` with confirmed method notes and the 3 best examples.
5. Calibrate with held-out tests using `docs/calibration-loop.md` and `tests/results.md`.