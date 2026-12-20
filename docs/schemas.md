# Canonical schemas

Use these formats everywhere; this file is the source of truth.

## Mistake row
`ID | Date logged | Subject | Chapter | Category | What I did | Correct rule (evidence or TO CONFIRM WITH MY TEACHER) | Next review | Streak | Status`

Category: `concept` | `calculation` | `method-or-presentation` | `misread`. Status: `due` | `MASTERED` only.

## Review algorithm
New mistake: Streak 0; Next review = logged date +1 day. Correct review: increment streak; new streak 1→+3 days, 2→+7 days, 3→+14 days, 4→MASTERED. Wrong review: streak 0; next review = review date +1 day. Intervals count from review date.

Example: logged 2026-01-01 → due Jan 2 (streak 0); correct Jan 2 → Jan 5 (1); correct Jan 5 → Jan 12 (2); correct Jan 12 → Jan 26 (3); correct Jan 26 → MASTERED (4).

## Study log row
`Date | Subject | Chapter | Mode | Exercise ref | Confidence 1-5 | Result (full / partial / miss vs official correction) | Calibration flag`

Flag: confidence ≥4 with partial/miss = `OVERCONFIDENT`; confidence ≤2 with full = `UNDERCONFIDENT`; otherwise `OK`.

## State block (max 12 lines)
```text
Date: [date]
Subject focus: [subject]
Current chapter: [chapter]
Calibration streak: [X/3]
Due review IDs: [IDs or none]
Top 3 weaknesses by category: [items]
Overconfidence flag count last 7 days: [count]
Next action: [action]
```