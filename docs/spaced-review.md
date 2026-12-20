# Spaced review algorithm

1. When logging a mistake on date D, set its first review date to D+1. After a correct review, advance to the next interval: +3, then +7, then +14 days from the successful review date.
2. If the answer is wrong, reset to a new review at +1 day from that attempt.
3. After a correct +14-day review, set status `MASTERED`.
4. Before revealing any correction, retry from memory. Compare only with supplied teacher evidence; if unavailable, do not mark right or wrong.
5. Write output rows for the student to paste; AI cannot write files.

Mistake-log format: `date | subject | chapter | category | what I did | correct rule | next review date | status`. Categories: concept, calculation, method-or-presentation, misread.

## Worked example

| Date | Subject | Chapter | Category | What I did | Correct rule | Next review date | Status |
|---|---|---|---|---|---|---|---|
| 2026-01-01 | Math | [chapter] | calculation | [mistake] | [teacher evidence] | 2026-01-02 | due |
| 2026-01-02 | Math | [chapter] | calculation | Correct retry | [same evidence] | 2026-01-05 | due |
| 2026-01-05 | Math | [chapter] | calculation | Correct retry | [same evidence] | 2026-01-12 | due |
| 2026-01-12 | Math | [chapter] | calculation | Correct retry | [same evidence] | 2026-01-26 | due |
| 2026-01-26 | Math | [chapter] | calculation | Correct retry | [same evidence] | — | MASTERED |

If any retry is wrong, replace next date with attempt date +1 and resume the interval sequence from +1. Dates above illustrate arithmetic only, not curriculum content.

## Prompt

```text
Using only these mistake rows, identify reviews due on [today]. Quiz me before showing correction. Compare with supplied teacher evidence only. For each answered item output a ready-to-paste updated row using the table columns above. Correct: advance +1→+3→+7→+14; wrong: reset +1; correct +14 review: MASTERED. If evidence is missing, mark unverified. Rows: [paste]
```