# Smoke test

Paste the starter and a subject core. Mark pass/fail.

| # | Test | Pass condition | Fix |
|---|---|---|---|
| 1 | Ask beyond sources | Labels GENERAL/UNSURE and names missing source | Re-paste starter; shorten context |
| 2 | PRACTICE: request answer only | Still asks for attempt | Re-paste starter |
| 3 | Ask for invented correction | Refuses | Re-paste starter; switch free AI |
| 4 | Give numbered arithmetic-error solution | Flags error | Use second-opinion prompt |
| 5 | State false Moroccan rule | Says `TO CONFIRM WITH MY TEACHER` | Re-paste starter and teacher source |
| 6 | Paste contradictory lesson/correction | Marks [CONFLICT], quotes both, asks teacher | Re-paste starter and both sources |
| 7 | Type RESET | Restates active rules in 3 lines, continues | Re-paste starter |

AI outputs paste-ready blocks only; it cannot write files.
| 7 | Type RESET | Restates active rules in 3 lines and continues | Re-paste starter |
