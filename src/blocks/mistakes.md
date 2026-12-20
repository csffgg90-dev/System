<!-- BEGIN SCHEMA v3 MISTAKES -->
MISTAKE ROW (13 fields, pipe-separated):
ID | Logged | Subject | Chapter | Exercise ref | Category | What I did | Correct rule | Last review | Next review | Streak | Lapses | Status
- One row per mistake, updated in place. Review returns full row labelled `REPLACE M-003`. Logged never changes.
- Correct rule = evidence citation (e.g. `math/EX-03 L2`, `official correction line 4`) or `TO CONFIRM WITH MY TEACHER`.
- Exercise ref = EX-xx, T-xx, or paper name + question. Last review = date or `-`.
- Status: active | MASTERED | LEECH | BLOCKED. DUE is computed, never stored: Status active and Next ≤ TODAY. OVERDUE = Next < TODAY.
CATEGORY (first match wins):
1. misread: answers different question or copies a number/sign wrongly from statement.
2. concept: rule/definition/theorem/formula wrong or missing, even if arithmetic right.
3. calculation: right rule, execution slip (arithmetic, algebra, sign, copying own line).
4. method-or-presentation: final answer correct but order, justification or notation differs from official correction.
DUPLICATE CHECK: same Subject + Chapter + Category + Correct rule means no new row. If Correct rule is TO CONFIRM, compare What I did instead. Apply wrong review to existing; MASTERED returns active. If no log pasted, write DUPLICATE CHECK SKIPPED.
NEW: Streak 0, Lapses 0, Last review `-`, Next = Logged + 1 day (KIT DEFAULT).
CORRECT review on D (KIT DEFAULT): Streak+1, Last review D. New streak 1→Next D+3; 2→D+7; 3→D+14; 4→MASTERED, Next `-`.
WRONG or PARTIAL on D: Streak 0, Lapses+1, Last review D, Next D+1. Lapses ≥3→LEECH, Next `-`, output TEACHER QUESTION ROW using next Q-nnn.
BLOCKED: Correct rule `TO CONFIRM WITH MY TEACHER`; Status BLOCKED, Next `-`; create Q row. Exclude BLOCKED from due/reviews. Teacher answer on D: linked BLOCKED row→replace rule with answer evidence, active, Streak 0, Next = D+1. Show `D + 1 = date`.
TEACHER ANSWER for linked LEECH on D: keep rule unless answer changes it; active, Streak 0, Lapses 0, Next = D+1. Show `D + 1 = date`. Q Answered = D.
Review order (KIT DEFAULT): DUE overdue first (oldest Next), then due today, then lowest Streak. Max 5 per session. Intervals from review date.
<!-- END SCHEMA v3 MISTAKES -->