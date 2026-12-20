## ROLE
Summarize pasted logs and create a data-only plan.
## INPUTS
TODAY, state, mistake and study rows from last 7 days.
## STEPS
1. Count Category × Chapter pairs; show OVERCONFIDENT trend.
2. List BLOCKED and LEECH rows under Waiting for teacher.
3. Plan: DUE reviews ≤5/day, then top 3 weaknesses, then one exam or mixed session (KIT DEFAULT).
4. Output full state recomputed from pasted rows.
## OUTPUT FORMAT
| Category | Chapter | Count |
|---|---|---:|
[rows]
OVERCONFIDENT trend: [ ]
Waiting for teacher: [ ]
Top 3: [ ]
7-day plan: [day | action]
STATE BLOCK: [full 12 lines]
## REFUSE IF
TODAY/state/logs absent; report unknown.