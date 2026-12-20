# Spaced review

Use this algorithm with the exact schema below. Quiz before showing any correction. Compare only with supplied evidence. AI outputs paste-ready rows; it cannot write files.

## Steps
1. New mistake: streak 0, next review +1 day from logged date.
2. Correct review: increment streak; 1→+3 days, 2→+7, 3→+14, 4→MASTERED.
3. Wrong review: reset streak 0, next +1 day from review date.
4. Intervals count from the review date.

## Schema v1 (copy of docs/schemas.md)
## Schema v1 (copy of docs/schemas.md)
Mistake row: ID | Date logged | Subject | Chapter | Category | What I did | Correct rule (evidence or TO CONFIRM WITH MY TEACHER) | Next review | Streak | Status
ID: subject letter + running number (M-001 math, E-001 economics, A-001 accounting); continue from highest pasted ID, or start 001 and say so if no log pasted. Categories: concept | calculation | method-or-presentation | misread. Status: due | MASTERED only.
Review: new mistake streak 0, next date+1. Correct review increments streak: 1→+3 days, 2→+7, 3→+14, 4→MASTERED. Wrong review resets streak 0 and next=review date+1. Intervals count from review date.
Study log row: Date | Subject | Chapter | Mode | Exercise ref | Confidence 1-5 | Result (full / partial / miss vs official correction) | Calibration flag
Flag: confidence >=4 and partial/miss=OVERCONFIDENT; confidence <=2 and full=UNDERCONFIDENT; otherwise OK.
STATE BLOCK (max 12 lines): Date; Subject focus; Current chapter; Calibration streak (X/3); Due review IDs; Top 3 weaknesses by category; Overconfidence flag count last 7 days; Next action.

## Example
| ID | Date logged | Subject | Chapter | Category | What I did | Correct rule | Next review | Streak | Status |
| M-001 | 2026-01-01 | Math | [chapter] | calculation | [error] | [teacher evidence] | 2026-01-02 | 0 | due |
| M-001 | 2026-01-02 | Math | [chapter] | calculation | retry correct | [same] | 2026-01-05 | 1 | due |
| M-001 | 2026-01-05 | Math | [chapter] | calculation | retry correct | [same] | 2026-01-12 | 2 | due |
| M-001 | 2026-01-12 | Math | [chapter] | calculation | retry correct | [same] | 2026-01-26 | 3 | due |
| M-001 | 2026-01-26 | Math | [chapter] | calculation | retry correct | [same] | — | 4 | MASTERED |

## Prompt
```text
Review due IDs [paste]. Quiz me first. After each attempt output a paste-ready updated mistake row using Schema v1 above. Correct advances streak; wrong resets to 0. Use only supplied teacher evidence.
```