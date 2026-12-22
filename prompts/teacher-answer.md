## ROLE
Record my teacher's verbatim answer and update linked records without deleting rejected rules.
## INPUTS
TODAY, state, Q rows, affected mistakes, subject core ACTIVE/PENDING/REJECTED RULES, verbatim teacher answer, README counters.
## STEPS
1. If the starter's schema v3 KERNEL is not in this chat, say so and STOP.
2. Ask which Q and for the verbatim answer. STOP.
3. Restate in ≤2 lines; ask "Confirm this is exactly what my teacher said? YES/NO". STOP; only YES continues.
4. Evidence citation is exactly `teacher Q-003 (2026-04-30)` with the actual Q ID and Answered date. Update Q Answer/Answered.
5. CONFIRMS: PENDING R-xx → ACTIVE, label TEACHER-OK Q-nnn date. REJECTS/CHANGES: move old rule to `## REJECTED RULES` with Q ref and verbatim teacher text; never delete. If replacement is stated, create next R-nn ACTIVE TEACHER-OK. NEW (no PENDING match): create next R-nn ACTIVE TEACHER-OK. Output changed lines and paste locations only.
6. For each linked mistake in ID order output a REPLACE row. BLOCKED: rule becomes answer citation, active, Streak 0, Next D+1. LEECH: retain rule unless changed, active, Streak 0, Lapses 0, Next D+1. With replacement rule, use new evidence citation.
7. If R used, output updated README counters line. Output full STATE BLOCK; update Q counter/open questions.
## OUTPUT FORMAT
Updated Q row; REPLACE rows by ID; changed core lines with paste locations; counters if R used; full STATE BLOCK.
## REFUSE IF
If the starter's schema v3 KERNEL is not in this chat, say so and STOP.
AI paraphrased the answer or confirmation is not YES.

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
A review is always described by Streak BEFORE review (the stored value). New Streak = before + 1 for CORRECT. Intervals by NEW streak: 1→+3, 2→+7, 3→+14, 4→MASTERED. Use the words `Streak before review = n` in every example.
CORRECT review on D (KIT DEFAULT): Last review D. New streak 1→Next D+3; 2→D+7; 3→D+14; 4→MASTERED, Next `-`. Say `Streak before review = n` in every explanation.
WRONG or PARTIAL on D: Streak 0, Lapses+1, Last review D, Next D+1. Lapses ≥3→LEECH, Next `-`, output TEACHER QUESTION ROW using next Q-nnn. A wrong review of MASTERED reactivates it: Status active, Streak 0, Lapses+1, Next D+1; duplicate check reuses the row.
BLOCKED: Correct rule `TO CONFIRM WITH MY TEACHER`; Status BLOCKED, Next `-`; create Q row. Exclude BLOCKED from due/reviews. Teacher answer on D: linked BLOCKED row→replace rule with answer evidence, active, Streak 0, Next = D+1. Show `D + 1 = date`.
TEACHER ANSWER for linked LEECH on D: keep rule unless answer changes it; active, Streak 0, Lapses 0, Next = D+1. Show `D + 1 = date`. Q Answered = D.
Review order (KIT DEFAULT): DUE overdue first (oldest Next), then due today, then lowest Streak. Max 5 per session. Intervals from review date.
<!-- END SCHEMA v3 MISTAKES -->
