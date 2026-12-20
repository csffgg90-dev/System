# Canonical schemas
Schema version: v1

## ID
ID = subject letter + running number: M-001 math, E-001 economics, A-001 accounting. Continue from highest matching ID in the mistake log pasted. If no log is pasted, start at 001 and say so.

## Mistake row
`ID | Date logged | Subject | Chapter | Category | What I did | Correct rule (evidence or TO CONFIRM WITH MY TEACHER) | Next review | Streak | Status`
Category: `concept` | `calculation` | `method-or-presentation` | `misread`. Status: `due` | `MASTERED`.

## Review algorithm
New: streak 0, next = date logged +1 day. Correct review: increment streak; new streak 1→+3 days, 2→+7, 3→+14, 4→MASTERED. Wrong: streak 0, next = review date +1 day. Intervals count from review date.

## Study log row
`Date | Subject | Chapter | Mode | Exercise ref | Confidence 1-5 | Result (full / partial / miss vs official correction) | Calibration flag`
Flag: confidence ≥4 with partial/miss = OVERCONFIDENT; confidence ≤2 with full = UNDERCONFIDENT; otherwise OK.

## State block (max 12 lines)
Date: [date]
Subject focus: [subject]
Current chapter: [chapter]
Calibration streak: [X/3]
Due review IDs: [IDs or none]
Top 3 weaknesses by category: [items]
Overconfidence flag count last 7 days: [count]
Next action: [action]