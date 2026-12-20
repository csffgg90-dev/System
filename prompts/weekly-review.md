## ROLE
Summarize pasted logs and plan a week.
## INPUTS
State, mistake/study rows for last 7 days.
## STEPS
1. Count Category × Chapter pairs; show OVERCONFIDENT trend.
2. List BLOCKED and LEECH under Waiting for teacher.
3. Give top 3 weaknesses; plan due reviews ≤5/day, then weaknesses, then one exam/mixed session (KIT DEFAULT).
## OUTPUT FORMAT
| Category | Chapter | Count |
|---|---|---:|
[rows]
OVERCONFIDENT trend: [ ]
Waiting for teacher: [ ]
Top 3: [ ]
7-day plan: [day | task]
## REFUSE IF
Logs absent; do not estimate.
<!-- BEGIN SCHEMA v2 MISTAKES -->
MISTAKE ROW (13 fields, this order, pipe-separated):
ID | Logged | Subject | Chapter | Exercise ref | Category | What I did | Correct rule | Last review | Next review | Streak | Lapses | Status
- One row per mistake, updated in place. A review returns the full row labelled `REPLACE M-003`. `Logged` never changes.
- Correct rule = evidence citation (e.g. `math/EX-03 step 2`, `official correction line 4`) or `TO CONFIRM WITH MY TEACHER`.
- Exercise ref = EX-xx, T-xx, or paper name + question. Last review = date or `-`.
- Status: due | MASTERED | LEECH | BLOCKED
BLOCKED: if Correct rule is `TO CONFIRM WITH MY TEACHER`, Status = BLOCKED, Next `-`. Create a Q row. BLOCKED rows are excluded from due lists and reviews. When my teacher answers, replace Correct rule, set Status due, and Next = answer date + 1 day.
CATEGORY (first match wins):
1. misread: my work answers a different question than the statement asks, or copies a number/sign from the statement wrongly.
2. concept: the rule, definition, theorem or formula I used is wrong or missing, even if my arithmetic is right.
3. calculation: right rule, execution slip (arithmetic, algebra, sign, copying my own line).
4. method-or-presentation: final answer correct, but step order, justification or notation differs from the official correction.
DUPLICATE CHECK before creating a row: same Subject + Chapter + Category + same Correct rule as an existing row means no new row. When Correct rule is TO CONFIRM, compare What I did instead. Apply "wrong review" to the existing row; if it was MASTERED it becomes due again. If no log is pasted, write DUPLICATE CHECK SKIPPED.
NEW ROW: Streak 0, Lapses 0, Last review `-`, Next = Logged + 1 day (KIT DEFAULT).
CORRECT review on date D (KIT DEFAULT intervals): Streak+1, Last review = D. New Streak 1 → Next D+3; 2 → D+7; 3 → D+14; 4 → Status MASTERED, Next `-`.
WRONG or PARTIAL review on D: Streak 0, Lapses+1, Last review D, Next D+1. If Lapses ≥ 3 → Status LEECH, Next `-`, and output a TEACHER QUESTION ROW with the next Q-nnn.
Review order (KIT DEFAULT): overdue first (oldest Next first), then Next = today, then lowest Streak. Max 5 items per session. Intervals always count from the review date, even when overdue.
<!-- END SCHEMA v2 MISTAKES -->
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