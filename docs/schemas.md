# Canonical schemas. Schema version: v2
Copy blocks into prompts byte-for-byte between their markers. Any change here requires re-syncing every prompt that embeds the block.

<!-- BEGIN SCHEMA v2 KERNEL -->
Schema version: v2. Dates are ISO YYYY-MM-DD. "+N days" means N calendar days. Always show each date computation as `YYYY-MM-DD + N = YYYY-MM-DD`.
IDs: mistakes M-001 math, E-001 economics, A-001 accounting. Take the next number from the `Next IDs` line of the STATE BLOCK, never from the highest ID in a partial paste. After creating IDs, output the updated `Next IDs` line. If no STATE BLOCK is pasted, ask for it; never silently start at 001.
Pack items per subject folder: EX-01 example, T-01 held-out test, R-01 method rule, Q-01 teacher question, G-01 glossary term. Outside their folder, prefix with the folder: math/EX-03.
Banner: if the subject's Calibration entry is not READY, begin every solved exercise with `UNCALIBRATED: style not yet verified against my teacher.`
STATE BLOCK (11 lines, this order):
Schema version: v2
Date: YYYY-MM-DD
Subject focus: [subject]
Current chapter: [chapter]
Calibration: math [X/3 | READY | n/a] | economics [X/3 | READY | n/a] | accounting [X/3 | READY | n/a]
Due review IDs: [max 5 IDs in review order, then "+N more", or none]
Next IDs: M-[nnn] | E-[nnn] | A-[nnn]
Top 3 weaknesses: [category + chapter, three items]
Overconfidence flags last 7 days: [count]
Open teacher questions: [subject/Q-ids or none]
Next action: [one action]
If a pasted STATE BLOCK shows another schema version, stop and say so.
<!-- END SCHEMA v2 KERNEL -->

<!-- BEGIN SCHEMA v2 MISTAKES -->
MISTAKE ROW (13 fields, this order, pipe-separated):
ID | Logged | Subject | Chapter | Exercise ref | Category | What I did | Correct rule | Last review | Next review | Streak | Lapses | Status
- One row per mistake, updated in place. A review returns the full row labelled `REPLACE M-003`. `Logged` never changes.
- Correct rule = evidence citation (e.g. `math/EX-03 step 2`, `official correction line 4`) or `TO CONFIRM WITH MY TEACHER`.
- Exercise ref = EX-xx, T-xx, or paper name + question. Last review = date or `-`.
- Status: due | MASTERED | LEECH
CATEGORY (first match wins):
1. misread: my work answers a different question than the statement asks, or copies a number/sign from the statement wrongly.
2. concept: the rule, definition, theorem or formula I used is wrong or missing, even if my arithmetic is right.
3. calculation: right rule, execution slip (arithmetic, algebra, sign, copying my own line).
4. method-or-presentation: final answer correct, but step order, justification or notation differs from the official correction.
DUPLICATE CHECK before creating a row: same Subject + Chapter + Category + same Correct rule as an existing row means no new row. Apply "wrong review" to the existing row; if it was MASTERED it becomes due again. If no log is pasted, write DUPLICATE CHECK SKIPPED.
NEW ROW: Streak 0, Lapses 0, Last review `-`, Next = Logged + 1 day (KIT DEFAULT).
CORRECT review on date D (KIT DEFAULT intervals): Streak+1, Last review = D. New Streak 1 → Next D+3; 2 → D+7; 3 → D+14; 4 → Status MASTERED, Next `-`.
WRONG or PARTIAL review on D: Streak 0, Lapses+1, Last review D, Next D+1. If Lapses ≥ 3 → Status LEECH, Next `-`, and output a teacher question `Q-nn: why do I keep failing [rule]?`.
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
<!-- END SCHEMA v2 STUDY -->

## Worked date examples (use as test fixtures)
- Review correct on 2026-01-30, new Streak 2 → Next = 2026-01-30 + 7 = 2026-02-06.
- Review correct on 2026-02-27, new Streak 3 → Next = 2026-02-27 + 14 = 2026-03-13.
- Wrong review on 2026-03-01 → Streak 0, Lapses+1, Next = 2026-03-01 + 1 = 2026-03-02.