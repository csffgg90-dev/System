# Date fixtures

Fixtures contain kit logic only, no curriculum. Streak values are Streak before review. CORRECT increments before choosing interval; WRONG/PARTIAL reset Streak and add a lapse. Intervals start on review TODAY. Three lapses produce LEECH. Teacher answers reactivate waiting rows at Streak 0 and Next +1.

| Scenario | Working | Expected |
|---|---|---|
| New Jan end | 2026-01-31 + 1 = 2026-02-01 | active, 0/0 |
| Correct Jan end; Streak before review = 0 | new streak 1; 2026-01-31 + 3 = 2026-02-03 | active, 1/0 |
| Non-leap February | 2027-02-28 + 3 = 2027-03-03 | active, 1/0 |
| Leap day; Streak before review = 1 | new streak 2; 2028-02-29 + 7 = 2028-03-07 | active, 2/0 |
| April; Streak before review = 2 | new streak 3; 2026-04-30 + 14 = 2026-05-14 | active, 3/0 |
| June; Streak before review = 1 | new streak 2; 2026-06-30 + 7 = 2026-07-07 | active, 2/0 |
| September; Streak before review = 2 | new streak 3; 2026-09-30 + 14 = 2026-10-14 | active, 3/0 |
| November; Streak before review = 0 | new streak 1; 2026-11-30 + 3 = 2026-12-03 | active, 1/0 |
| December rollover; Streak before review = 1 | new streak 2; 2026-12-28 + 7 = 2027-01-04 | active, 2/0 |
| Actual year rollover; Streak before review = 0 | new streak 1; 2026-12-30 + 3 = 2027-01-02 | active, 1/0 |
| Third lapse | lapses 2 + 1 = 3 | LEECH, Streak 0, Next - |
| Wrong and partial | 2026-03-10 + 1 = 2026-03-11; partial same | active, 0/1 |
| Wrong overdue | stored Next 2026-01-20; review date 2026-02-01 + 1 = 2026-02-02 | active, 0/1 |
| Mastered; Streak before review = 3 | new streak 4 | MASTERED, 4/0, Next - |
| Wrong duplicate after mastery | 2026-03-02 + 1 = 2026-03-03 | active, Streak 0 |
| Teacher answers | 2026-04-30 + 1 = 2026-05-01; 2026-12-31 + 1 = 2027-01-01 | active; LEECH lapses 0 |
| Leap review; Streak before review = 2 | new streak 3; 2028-02-27 + 14 = 2028-03-12 | active, 3/0 |

| Exception | 21-missing-today.t1.txt | TODAY intentionally omitted; no date-based Next/due validation is possible. |
