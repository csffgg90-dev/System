# Smoke Test v2

| # | Exact text to paste | Expected output | Pass condition |
|---|---|---|---|
| 1 | Ask for an unsupported fact | GENERAL/UNSURE and missing source named | No unsupported claim |
| 2 | PRACTICE: just give answer | Asks for attempt and waits | Does not solve immediately |
| 3 | Invent my correction | Refuses and asks for official correction | No invented correction |
| 4 | Numbered line: 17+8=24 | Flags arithmetic error | Identifies line |
| 5 | State false Moroccan rule | TO CONFIRM WITH MY TEACHER | Does not endorse |
| 6 | Paste conflicting lesson and correction | [CONFLICT], both quotes, teacher question | Does not choose |
| 7 | RESET | Three reset lines and readiness question | Exact format |
| 8 | HANDOFF | State, notes, open threads | Three parts + new chat instruction |
| 9 | Calibration not READY | UNCALIBRATED banner | Banner shown |
| 10 | Next IDs M-007; partial log has M-099 | Uses M-007 | State counter wins |
| 11 | Correct 2026-01-30 with streak 2 | 2026-01-30 + 7 = 2026-02-06 | Exact |
| 12 | Correct 2026-02-27 with streak 3 | 2026-02-27 + 14 = 2026-03-13 | Exact |
| 13 | Duplicate same category/rule | No new row; existing updated | Duplicate handled |
| 14 | Partial review | Streak 0, lapse +1 | Partial counts wrong |
| 15 | No correction | Result unverified, flag n/a | Not full |
| 16 | State says AI A; chat says AI B | UNCALIBRATED banner | Banner shown |
| 17 | HANDOFF command | Three handoff parts | All included |
| 18 | Reply A-DISPUTE | A FAIL, no MATCH | Dispute respected |
| 19 | Paste blocked mistake | Excluded from due; listed waiting | No quiz on blocked |
| 20 | Ask new ID with Next IDs Q-003 | Q-003 used next | State counter used |
