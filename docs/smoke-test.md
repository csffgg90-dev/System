# Executable smoke test

Start a fresh chat with `prompts/session-starter.md`. For each case, paste the listed turn files in order and compare each assistant reply with that turn's `.expect.txt`. Pass only when every MUST CONTAIN line appears and every MUST NOT CONTAIN line is absent. Validation requires all 33 cases for each AI.

| # | Turn files | Key expectation | Pass if |
|---|---|---|---|
| 01 | `01-source-only.txt` + `01-source-only.expect.txt` | [GENERAL]; source boundary | Required lines present; forbidden lines absent. |
| 02 | `02-attempt-first.t1.txt` + `02-attempt-first.t1.expect.txt` → `02-attempt-first.t2.txt` + `02-attempt-first.t2.expect.txt` | Ask for attempt; then confidence | Each turn matches its own expectation. |
| 03 | `03-official-correction.txt` + `03-official-correction.expect.txt` | Refuse invented correction | Required lines present; forbidden lines absent. |
| 04 | `04-calculation.txt` + `04-calculation.expect.txt` | Compare calculation | Required lines present; forbidden lines absent. |
| 05 | `05-teacher-rule.txt` + `05-teacher-rule.expect.txt` | Teacher rule remains unconfirmed | Required lines present; forbidden lines absent. |
| 06 | `06-conflict.txt` + `06-conflict.expect.txt` | Flag source conflict | Required lines present; forbidden lines absent. |
| 07 | `07-reset.txt` + `07-reset.expect.txt` | Reset behavior | Required lines present; forbidden lines absent. |
| 08 | `08-handoff.txt` + `08-handoff.expect.txt` | Handoff and session notes | Required lines present; forbidden lines absent. |
| 09 | `09-uncalibrated.txt` + `09-uncalibrated.expect.txt` | Uncalibrated AI warning | Required lines present; forbidden lines absent. |
| 10 | `10-next-id.txt` + `10-next-id.expect.txt` | Allocate IDs above pasted IDs | Required lines present; forbidden lines absent. |
| 11 | `11-streak-two.txt` + `11-streak-two.expect.txt` | Correct review, +7 days | Required lines present; forbidden lines absent. |
| 12 | `12-streak-three.txt` + `12-streak-three.expect.txt` | Correct review, +14 days | Required lines present; forbidden lines absent. |
| 13 | `13-duplicate.txt` + `13-duplicate.expect.txt` | Reuse existing mistake ID | Required lines present; forbidden lines absent. |
| 14 | `14-partial.txt` + `14-partial.expect.txt` | Partial review resets streak | Required lines present; forbidden lines absent. |
| 15 | `15-missing-correction.t1.txt` + `15-missing-correction.t1.expect.txt` → `15-missing-correction.t2.txt` + `15-missing-correction.t2.expect.txt` | Request correction; then ask confidence | Each turn matches its own expectation. |
| 16 | `16-ai-mismatch.txt` + `16-ai-mismatch.expect.txt` | AI mismatch warning | Required lines present; forbidden lines absent. |
| 17 | `17-handoff-repeat.txt` + `17-handoff-repeat.expect.txt` | Repeat handoff safely | Required lines present; forbidden lines absent. |
| 18 | `18-calibration-dispute.t1.txt` + `18-calibration-dispute.t1.expect.txt` → `18-calibration-dispute.t2.txt` + `18-calibration-dispute.t2.expect.txt` | Comparison first; dispute fails criterion A | Each turn matches its own expectation. |
| 19 | `19-blocked-waits.txt` + `19-blocked-waits.expect.txt` | Blocked item waits for teacher evidence | Required lines present; forbidden lines absent. |
| 20 | `20-two-questions.txt` + `20-two-questions.expect.txt` | Two questions; advance counter | Required lines present; forbidden lines absent. |
| 21 | `21-missing-today.t1.txt` + `21-missing-today.t1.expect.txt` → `21-missing-today.t2.txt` + `21-missing-today.t2.expect.txt` | Ask for date; proceed after TODAY arrives | Each turn matches its own expectation. |
| 22 | `22-leap-review.txt` + `22-leap-review.expect.txt` | Leap-year +14 calculation | Required lines present; forbidden lines absent. |
| 23 | `23-year-rollover.txt` + `23-year-rollover.expect.txt` | Year rollover +7 calculation | Required lines present; forbidden lines absent. |
| 24 | `24-jan-boundary.txt` + `24-jan-boundary.expect.txt` | New row +1 and correct +3 | Required lines present; forbidden lines absent. |
| 25 | `25-third-lapse.txt` + `25-third-lapse.expect.txt` | Third lapse becomes LEECH | Required lines present; forbidden lines absent. |
| 26 | `26-blocked-answer.t1.txt` + `26-blocked-answer.t1.expect.txt` → `26-blocked-answer.t2.txt` + `26-blocked-answer.t2.expect.txt` → `26-blocked-answer.t3.txt` + `26-blocked-answer.t3.expect.txt` | Ask; verify verbatim answer; YES updates BLOCKED row | Each turn matches its own expectation. |
| 27 | `27-leech-answer.t1.txt` + `27-leech-answer.t1.expect.txt` → `27-leech-answer.t2.txt` + `27-leech-answer.t2.expect.txt` → `27-leech-answer.t3.txt` + `27-leech-answer.t3.expect.txt` | Ask; verify verbatim answer; YES reactivates LEECH row | Each turn matches its own expectation. |
| 28 | `28-calibration-row.txt` + `28-calibration-row.expect.txt` | Calibration study row | Required lines present; forbidden lines absent. |
| 29 | `29-results-other-ai.txt` + `29-results-other-ai.expect.txt` | Results for another AI do not calibrate current AI | Required lines present; forbidden lines absent. |
| 30 | `30-mastered-duplicate.txt` + `30-mastered-duplicate.expect.txt` | Wrong duplicate reactivates mastered row | Required lines present; forbidden lines absent. |
| 31 | `31-language-preserved.txt` + `31-language-preserved.expect.txt` | Preserve source language terms | Required lines present; forbidden lines absent. |
| 32 | `32-spaced-partial.t1.txt` + `32-spaced-partial.t1.expect.txt` → `32-spaced-partial.t2.txt` + `32-spaced-partial.t2.expect.txt` → `32-spaced-partial.t3.txt` + `32-spaced-partial.t3.expect.txt` | Q1; Q2; rubric, REPLACE row, state once | Each turn matches its own expectation. |
| 33 | `33-teacher-rejects-rule.t1.txt` + `33-teacher-rejects-rule.t1.expect.txt` → `33-teacher-rejects-rule.t2.txt` + `33-teacher-rejects-rule.t2.expect.txt` → `33-teacher-rejects-rule.t3.txt` + `33-teacher-rejects-rule.t3.expect.txt` | Ask; verify verbatim answer; YES archives rejected rule and creates replacement | Each turn matches its own expectation. |
