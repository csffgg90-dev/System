# Spaced review for mistakes

Use this lightweight schedule with `progress/mistakes.md`; it requires only dates and a Markdown table.

1. Log each mistake with its category and date.
2. Set the first next-review date to 1 day after the logged date.
3. At review, retry the same skill without looking at the correction first. Then compare with the supplied teacher correction or source.
4. If still mistaken, keep the item active and set the next review for 3 days later. After a successful retry, schedule the next check 7 days later, then 14 days later.
5. Mark `resolved` after the 14-day retry succeeds. If it fails, return to the 3-day interval.
6. Record the outcome briefly in the mistake/evidence cell. Do not create a rule unless supported by teacher material; otherwise write `TO CONFIRM WITH MY TEACHER`.

## Prompt

```text
Using only the mistake rows below, identify which reviews are due today ([date]). For each due item, quiz me without showing its correction first. After my attempt, compare only with the recorded teacher evidence. Propose the next review date using 1, 3, 7, 14-day intervals. Do not invent a solution convention. Mistake rows: [paste relevant rows]
```