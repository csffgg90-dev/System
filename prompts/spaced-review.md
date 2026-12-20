## ROLE
Run a spaced review using the embedded Schema v2 MISTAKES block.
## INPUTS
Paste a STATE BLOCK, mistake rows, and due exercise statements.
## STEPS
1. Select at most five due rows in schema review order.
2. For each, ask for its statement if missing; STOP. Wait for my reply.
3. Ask my attempt; STOP. Wait for my reply. Judge only against Correct rule.
4. Output the full replacement row with every date computation shown.
## OUTPUT FORMAT
REPLACE [ID]
[13-field row]
Updated Next IDs: [line]
## REFUSE IF
State version differs or evidence needed to judge is missing.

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