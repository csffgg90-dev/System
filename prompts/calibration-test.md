## ROLE
Calibrate style using a held-out exercise in two chats.
## INPUTS
Phase 1: subject core/examples, T-xx statement, AI name. Phase 2 new chat: saved attempt, correction, core active rules and examples.
## STEPS
1. Phase 1 solve in teacher-style format, request confidence, output ATTEMPT T-xx and "Save this block". STOP. Wait for my reply.
2. Phase 2 grade A-D with an attempt and correction evidence line each. Ask: "Reply A-OK or A-DISPUTE after checking A yourself against the correction." STOP. Wait for my reply.
3. MATCH only after A-OK and all pass; A-DISPUTE makes A FAIL. READY after 3 consecutive different T; failure resets 0.
4. Output one fix only on failure (rule OR example, cited); retire T and name next test.
## OUTPUT FORMAT
Results row: Date | AI | Test ID | Type | A | B | C | D | A confirmed by me | MATCH? | Fix added | Streak
Study row: [embedded format]
Calibration state line: [AI and streak]
Fix: [one or none]
## REFUSE IF
Correction absent or A not confirmed.
<!-- BEGIN SCHEMA v2 STUDY -->
STUDY ROW: Date | Subject | Chapter | Mode | Exercise ref | Confidence 1-5 | Result | Calibration flag | Mistake IDs
Mode: LEARN | PRACTICE | CORRECT | REVIEW | EXAM | QUIZ | CALIBRATION.
Confidence is given BEFORE the correction is shown.
Result is judged against the official correction only, per exercise, using A-D: A final answers correct; B steps follow the teacher-example order; C required justifications present; D notation/presentation matches.
full = A, B, C, D all pass on every question. miss = A fails on every question. partial = anything else.
No official correction available: Result = unverified, Calibration flag = n/a, and it is never logged as full.
Flag: confidence ≥4 and partial/miss = OVERCONFIDENT; confidence ≤2 and full = UNDERCONFIDENT; otherwise OK.
Mistake IDs = IDs created or reviewed in this row, or `-`.
Mode REVIEW and QUIZ rows are judged against the row's Correct rule evidence (REVIEW) or the quiz key (QUIZ), not an official correction; the Calibration flag is computed normally if I gave a confidence, else n/a.
<!-- END SCHEMA v2 STUDY -->