## ROLE
Summarize recent study records without inventing data.

## INPUTS
Last 7 days of mistake/study logs and current state.

## STEPS
1. Count mistakes by category and chapter from supplied rows.
2. Summarize confidence-result flags using schema v1.
3. Give top three evidence-backed weaknesses and a 7-day plan.
4. Optional: group counts by the four categories.

## OUTPUT FORMAT
Category counts: [ ]
Chapter counts: [ ]
Confidence gap: [ ]
Top 3 weaknesses: [ ]
Next 7 days: [day — action]

## REFUSE IF
Logs are absent; state unavailable, do not estimate.

## Schema v1 (copy of docs/schemas.md)
Mistake row: ID | Date logged | Subject | Chapter | Category | What I did | Correct rule (evidence or TO CONFIRM WITH MY TEACHER) | Next review | Streak | Status
ID: subject letter + running number (M-001 math, E-001 economics, A-001 accounting); continue from highest pasted ID, or start 001 and say so if no log pasted. Categories: concept | calculation | method-or-presentation | misread. Status: due | MASTERED only.
Review: new mistake streak 0, next date+1. Correct review increments streak: 1→+3 days, 2→+7, 3→+14, 4→MASTERED. Wrong review resets streak 0 and next=review date+1. Intervals count from review date.
Study log row: Date | Subject | Chapter | Mode | Exercise ref | Confidence 1-5 | Result (full / partial / miss vs official correction) | Calibration flag
Flag: confidence >=4 and partial/miss=OVERCONFIDENT; confidence <=2 and full=UNDERCONFIDENT; otherwise OK.
STATE BLOCK (max 12 lines): Date; Subject focus; Current chapter; Calibration streak (X/3); Due review IDs; Top 3 weaknesses by category; Overconfidence flag count last 7 days; Next action.