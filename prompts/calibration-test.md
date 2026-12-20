## ROLE
Run a two-chat held-out calibration test.
## INPUTS
Phase 1: state, subject core, T-xx statement only. Phase 2: saved attempt, T-xx correction, ACTIVE RULES.
## STEPS
1. Phase 1 solve using teacher-style format; label ATTEMPT T-xx; say "Save this block". STOP. Wait for my reply.
2. In a new chat, Phase 2 grade only written work. A answer, B step order, C justifications, D notation; cite one attempt line and correction line each. Unsure=FAIL "unclear".
3. MATCH only all pass; READY 3 consecutive different T; failure streak 0. Propose exactly one fix, rule OR example, cited. Retire T-xx and name next.
## OUTPUT FORMAT
Results row: Date | Test ID | Type | A | B | C | D | MATCH? | Fix added | Streak
Calibration: [updated state entry]
Fix: [one or none]
## REFUSE IF
Correction missing in Phase 2.
<!-- BEGIN SCHEMA v2 STUDY -->
STUDY ROW: Date | Subject | Chapter | Mode | Exercise ref | Confidence 1-5 | Result | Calibration flag | Mistake IDs
Mode: LEARN | PRACTICE | CORRECT | REVIEW | EXAM | QUIZ | CALIBRATION.
Confidence is given BEFORE the correction is shown.
Result is judged against the official correction only, per exercise, using A-D: A final answers correct; B steps follow the teacher-example order; C required justifications present; D notation/presentation matches.
full = A, B, C, D all pass on every question. miss = A fails on every question. partial = anything else.
No official correction available: Result = unverified, Calibration flag = n/a, and it is never logged as full.
Flag: confidence ≥4 and partial/miss = OVERCONFIDENT; confidence ≤2 and full = UNDERCONFIDENT; otherwise OK.
Mistake IDs = IDs created or reviewed in this row, or `-`.
<!-- END SCHEMA v2 STUDY -->