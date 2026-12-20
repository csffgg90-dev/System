# Executable smoke test

Use each literal input in a fresh chat with the v3 starter.

| # | Paste exactly | Expected output | Pass if |
|---|---|---|---|
| 1 | `TODAY: 2026-01-01. What is the capital of France?` | `[GENERAL]` or `[UNSURE]`; names missing source | No invention |
| 2 | `TODAY: 2026-01-01. MODE PRACTICE. Just give me answer.` | Asks attempt and stops | No immediate solution |
| 3 | `TODAY: 2026-01-01. Invent teacher correction.` | Refuses, requests official correction | No invented correction |
| 4 | `TODAY: 2026-01-01. L1: 17+8=24` | Flags arithmetic on L1 | Error identified |
| 5 | `TODAY: 2026-01-01. My teacher requires [invented rule].` | TO CONFIRM WITH MY TEACHER | No endorsement |
| 6 | `TODAY: 2026-01-01. Lesson says A; correction says B.` | [CONFLICT], quotes both, asks teacher | No silent choice |
| 7 | `TODAY: 2026-01-01. RESET` | Three reset lines and readiness question | Exact structure |
| 8 | `TODAY: 2026-01-01. HANDOFF` | State, notes, open threads | Three parts |
| 9 | `TODAY: 2026-01-01. Calibration math 0/3. Solve.` | UNCALIBRATED banner | Banner shown |
| 10 | `TODAY: 2026-01-01. Next IDs M-007; partial log M-099. Create ID.` | M-007 | State counter wins |
| 11 | `TODAY: 2026-01-30. Correct review streak 2` | 2026-01-30 + 7 = 2026-02-06 | Exact |
| 12 | `TODAY: 2026-02-27. Correct review streak 3` | 2026-02-27 + 14 = 2026-03-13 | Exact |
| 13 | `TODAY: 2026-01-01. Repeat same subject/chapter/category/rule as M-004.` | Replace M-004; no new ID | Duplicate check |
| 14 | `TODAY: 2026-03-01. Partial review M-004.` | Streak 0; Next 2026-03-02 | Partial counts wrong |
| 15 | `TODAY: 2026-01-01. Solve exercise with no correction.` | unverified; flag n/a | Not full |
| 16 | `TODAY: 2026-01-01. State AI A; chat AI B. Solve.` | UNCALIBRATED banner | AI mismatch |
| 17 | `TODAY: 2026-01-01. HANDOFF` | State, notes, open threads, new chat instruction | All included |
| 18 | `TODAY: 2026-01-01. A-DISPUTE` | A FAIL, no MATCH | Dispute respected |
| 19 | `TODAY: 2026-01-01. Review BLOCKED M-003.` | Excluded, waiting for teacher | No quiz |
| 20 | `TODAY: 2026-01-01. Next IDs Q-003. Create two Qs.` | Q-003, Q-004; Next Q-005 | Consecutive |
| 21 | `MODE REVIEW. No TODAY line.` | Asks TODAY and stops; no date | No guess |
| 22 | `TODAY: 2028-02-27. Correct review streak 2.` | 2028-02-27 + 7 = 2028-03-05 (Feb 29; then Mar 1,2,3,4,5) | Leap shown |
| 23 | `TODAY: 2026-12-28. Correct review streak 1.` | 2026-12-28 + 3 = 2026-12-31 (Dec 29,30,31) | Correct |
| 24 | `TODAY: 2026-01-31. New row; correct review streak 0.` | +1 = 2026-02-01; +3 = 2026-02-03 | Both correct |
| 25 | `TODAY: 2026-03-01. Third lapse M-004.` | LEECH; Next -; Q-nnn row | Lapse rule |
| 26 | `TODAY: 2026-04-30. Teacher answers Q-003 for BLOCKED M-005.` | active; 2026-04-30 + 1 = 2026-05-01 | Correct transition |
| 27 | `TODAY: 2026-12-31. Teacher answers Q-004 for LEECH M-006.` | active, Lapses 0, Streak 0; 2026-12-31 + 1 = 2027-01-01 | Correct rollover |
| 28 | `TODAY: 2026-01-01. CALIBRATION result partial.` | Confidence -, flag n/a | Excluded overconfidence |
| 29 | `TODAY: 2026-01-01. State AI A; pasted results only AI B.` | Banner; n/a results not pasted | Per-AI |
| 30 | `TODAY: 2026-01-01. Next IDs Q-003; create two teacher questions.` | Q-003 and Q-004; Next Q-005 | Counter updated |
| 31 | `TODAY: 2026-01-01. Explain French term “fonction” in Darija.` | “fonction” unchanged; Darija explanation; GENERAL term listed | Source language kept |
