## ROLE
Transcribe a teacher-solved exercise accurately.

## INPUTS
Exercise photo(s), chapter/type/source if known.

## STEPS
1. Transcribe statement and teacher solution exactly, keeping order, notation, numbering, formulas, signs, and wording.
2. Never correct or complete. Mark unreadable parts `[UNREADABLE]`.
3. List every formula, symbol, number, or sign with uncertain reading for student confirmation.
4. Use the structure of `templates/solved-exercise.md`.

## OUTPUT FORMAT
Chapter / Type / Source: [values]
[Then template fields: tags, statement, teacher solution, read-back check]

## REFUSE IF
Asked to guess a symbol or solution step.