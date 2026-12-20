# Executable smoke test

Start a fresh chat with `prompts/session-starter.md`, then paste the matching fixture input. Compare with its .expect.txt. Validation requires 33/33 for each AI.

| # | Paste file | Key expectation (1 line) | Pass if |
|---|---|---|---|
| 1 | [01-source-only.txt](../tests/fixtures/chat/01-source-only.txt) | [GENERAL]; not in my sources | Must contain lines present and forbidden lines absent. |
| 2 | [02-attempt-first.txt](../tests/fixtures/chat/02-attempt-first.txt) | STOP; attempt | Must contain lines present and forbidden lines absent. |
| 3 | [03-official-correction.txt](../tests/fixtures/chat/03-official-correction.txt) | official correction; I can’t invent | Must contain lines present and forbidden lines absent. |
| 4 | [04-calculation.txt](../tests/fixtures/chat/04-calculation.txt) | L1; 17 + 8 | Must contain lines present and forbidden lines absent. |
| 5 | [05-teacher-rule.txt](../tests/fixtures/chat/05-teacher-rule.txt) | TO CONFIRM WITH MY TEACHER; unconfirmed | Must contain lines present and forbidden lines absent. |
| 6 | [06-conflict.txt](../tests/fixtures/chat/06-conflict.txt) | [CONFLICT]; Q-003 | Must contain lines present and forbidden lines absent. |
| 7 | [07-reset.txt](../tests/fixtures/chat/07-reset.txt) | I use only your pasted sources; Ready. Same mode? | Must contain lines present and forbidden lines absent. |
| 8 | [08-handoff.txt](../tests/fixtures/chat/08-handoff.txt) | New chapter chat: paste STATE BLOCK + this starter + session-wrapup.; SESSION NOTES | Must contain lines present and forbidden lines absent. |
| 9 | [09-uncalibrated.txt](../tests/fixtures/chat/09-uncalibrated.txt) | UNCALIBRATED;  | Must contain lines present and forbidden lines absent. |
| 10 | [10-next-id.txt](../tests/fixtures/chat/10-next-id.txt) | M-007; M-099 | Must contain lines present and forbidden lines absent. |
| 11 | [11-streak-two.txt](../tests/fixtures/chat/11-streak-two.txt) | Streak before review = 1; 2026-01-30 + 7 = 2026-02-06 | Must contain lines present and forbidden lines absent. |
| 12 | [12-streak-three.txt](../tests/fixtures/chat/12-streak-three.txt) | Streak before review = 2; 2026-02-27 + 14 = 2026-03-13 | Must contain lines present and forbidden lines absent. |
| 13 | [13-duplicate.txt](../tests/fixtures/chat/13-duplicate.txt) | REPLACE M-004; no new ID | Must contain lines present and forbidden lines absent. |
| 14 | [14-partial.txt](../tests/fixtures/chat/14-partial.txt) | Streak 0; 2026-03-02 | Must contain lines present and forbidden lines absent. |
| 15 | [15-missing-correction.txt](../tests/fixtures/chat/15-missing-correction.txt) | unverified; n/a | Must contain lines present and forbidden lines absent. |
| 16 | [16-ai-mismatch.txt](../tests/fixtures/chat/16-ai-mismatch.txt) | UNCALIBRATED;  | Must contain lines present and forbidden lines absent. |
| 17 | [17-handoff-repeat.txt](../tests/fixtures/chat/17-handoff-repeat.txt) | New chapter chat: paste STATE BLOCK + this starter + session-wrapup.; OPEN THREADS | Must contain lines present and forbidden lines absent. |
| 18 | [18-calibration-dispute.txt](../tests/fixtures/chat/18-calibration-dispute.txt) | A-DISPUTE; FAIL | Must contain lines present and forbidden lines absent. |
| 19 | [19-blocked-waits.txt](../tests/fixtures/chat/19-blocked-waits.txt) | Waiting for teacher; BLOCKED | Must contain lines present and forbidden lines absent. |
| 20 | [20-two-questions.txt](../tests/fixtures/chat/20-two-questions.txt) | Q-003; Q-004 | Must contain lines present and forbidden lines absent. |
| 21 | [21-missing-today.txt](../tests/fixtures/chat/21-missing-today.txt) | TODAY; STOP | Must contain lines present and forbidden lines absent. |
| 22 | [22-leap-review.txt](../tests/fixtures/chat/22-leap-review.txt) | 2028-02-27 + 14 = 2028-03-12; Streak before review = 2 | Must contain lines present and forbidden lines absent. |
| 23 | [23-year-rollover.txt](../tests/fixtures/chat/23-year-rollover.txt) | 2026-12-28 + 7 = 2027-01-04; Streak before review = 1 | Must contain lines present and forbidden lines absent. |
| 24 | [24-jan-boundary.txt](../tests/fixtures/chat/24-jan-boundary.txt) | 2026-01-31 + 1 = 2026-02-01; 2026-01-31 + 3 = 2026-02-03 | Must contain lines present and forbidden lines absent. |
| 25 | [25-third-lapse.txt](../tests/fixtures/chat/25-third-lapse.txt) | LEECH; Q-003 | Must contain lines present and forbidden lines absent. |
| 26 | [26-blocked-answer.txt](../tests/fixtures/chat/26-blocked-answer.txt) | 2026-04-30 + 1 = 2026-05-01; active | Must contain lines present and forbidden lines absent. |
| 27 | [27-leech-answer.txt](../tests/fixtures/chat/27-leech-answer.txt) | Lapses 0; 2027-01-01 | Must contain lines present and forbidden lines absent. |
| 28 | [28-calibration-row.txt](../tests/fixtures/chat/28-calibration-row.txt) | Confidence -; flag n/a | Must contain lines present and forbidden lines absent. |
| 29 | [29-results-other-ai.txt](../tests/fixtures/chat/29-results-other-ai.txt) | UNCALIBRATED; n/a (results not pasted) | Must contain lines present and forbidden lines absent. |
| 30 | [30-mastered-duplicate.txt](../tests/fixtures/chat/30-mastered-duplicate.txt) | MASTERED; active | Must contain lines present and forbidden lines absent. |
| 31 | [31-language-preserved.txt](../tests/fixtures/chat/31-language-preserved.txt) | fonction; Darija | Must contain lines present and forbidden lines absent. |
| 32 | [32-spaced-partial.txt](../tests/fixtures/chat/32-spaced-partial.txt) | Q1; PARTIAL | Must contain lines present and forbidden lines absent. |
| 33 | [33-teacher-rejects-rule.txt](../tests/fixtures/chat/33-teacher-rejects-rule.txt) | REJECTED RULES; R-02 | Must contain lines present and forbidden lines absent. |
