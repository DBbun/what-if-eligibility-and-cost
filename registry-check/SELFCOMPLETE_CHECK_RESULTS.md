# Blind check of the self-completion and reading codes (2026-12-07)

**Files**
- Sheet: `out/SELFCOMPLETE_CHECK_one_question_per_row.xlsx`. It has 20 rows from 20 trials, one rule and one question per row, in random order.
- The first coder's answers were kept hidden in `out/selfcomplete_check_AI_ANSWERS_key.csv`.
- Returned file: `out/SELFCOMPLETE_CHECK_returned_2026-12-07.xlsx` (file name "SELFCOMPLETE_CHECK_completed").

**Who answered:** the author, with GPT 6.2 Astra Medium (OpenAI).

**First coder:** Claude (claude-opus-5-5).

## Results

| Question | Rows | Agree | Differ | Not sure |
|---|---|---|---|---|
| Shuts out someone who cannot fill in the questionnaires or assessments on their own | 14 | 11 | 2 | 1 |
| Requires reading or writing, no language named | 6 | 5 | 0 | 1 |
| **Total** | **20** | **16 (80%)** | **2** | **2** |

Of the 18 rows with a firm answer, the two coders agreed on 16 (89%). This is the same rate as the earlier check (32 of 36).

## Where they differ
- **S3, NCT05589272:** "participate in two assessments". The first coder answered Yes; the reviewer answered No, because taking part in an assessment can mean answering an examiner's questions. The reviewer's reading is fair and was accepted. All rules that ask only to *participate in* assessments were recoded as not counted: 5 lines in 5 trials. NCT07621588 still counts, because a second rule excludes "incomplete or incorrectly completed questionnaires". The Q count went from 43 to 39 trials.
- **S11, NCT06085911:** "unable to complete surveys in Norwegian". The reviewer answered Yes, but its own comment says the rule could be about language alone. The coding rule is that a rule naming a language counts as a language rule, so the first coder's code stands. Language rules are reported separately and are not counted (see limits).

## Not sure
- **R5, NCT06871293:** "Ability to read and attend… sessions or to receive… messages". Reading is explicit, but the "or" is unclear. Code kept (R).
- **S8, NCT07694232:** "Inability to complete online forms and receive zoom calls". This may be a technology rule. Code kept: it is a device rule, already counted in `HOUSING_DEVICE_RULES.md`.

## Effect on the counts (out of 610 trials)

| | Before check | After check |
|---|---|---|
| Must be able to complete questionnaires or assessments (Q) | 43 | **39** (Long COVID 37, ME/CFS 2) |
| Q or reading rule (R) | 60 | **56** (9%) |
| Any of Q, R, P or C | 88 | **85** (14%) |

Unchanged: the reading rules (19), impairment rules (29), cognitive cut-offs (7), the 12 Q trials that name cognitive or mental impairment, and the 2 Q trials that allow help.
