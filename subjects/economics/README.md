# Economics workflow

1. Ingest lesson text with `prompts/ingest-lesson.md`; save it in `lessons/` and verify the transcription.
2. Collect 3–5 teacher-solved examples in `exercises_solved/` using `templates/solved-exercise.md`.
3. Run `prompts/extract-method.md`; verify cited rules and mark uncertain details `TO CONFIRM WITH MY TEACHER`.
4. Fill `core.md` from confirmed evidence and select the 3 clearest examples.
5. Calibrate held-out tests using `docs/calibration-loop.md` and `tests/results.md`.