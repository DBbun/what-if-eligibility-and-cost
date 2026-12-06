# Blind second check of the coded rules (2026-12-06)

Sheet: `out/PERSON_CHECK_v2_one_question_per_row.xlsx` (40 rows, one rule and one question per row; first coder's answers hidden in `out/person_check_v2_AI_ANSWERS_key.csv`). Returned file: `out/PERSON_CHECK_v2_returned_2026-12-06.xlsx` (file name "PERSON_CHECK_AI_review"; answered by the author with GPT 6.2 Astra Medium (OpenAI)).

| Scan | Agree | Differ | Not sure |
|---|---|---|---|
| Devices and internet (20) | 17 | 1 | 2 |
| Diagnosis rules (20) | 15 | 3 | 2 |
| Total (40) | 32 (80%) | 4 | 4 |

Agreement among the 36 rows with a firm answer: 32 of 36 (89%).

## Where they differ
- D15 NCT07079787, "functional hand for grip function and computer use": first coder Yes (technology skill), reviewer No (hand function). Reviewer's reading is fair.
- X3 NCT05668091: the line shown (health records and surveys) does not itself require a diagnosis; the trial's other line does ("diagnosis of long-COVID from a healthcare provider"). Sheet picked the wrong line; the trial-level code stands.
- X6 NCT04880161, "clinical diagnosis of COVID-19": reviewer Yes, first coder No. The instruction says proof of the COVID infection itself does not count; the reviewer's own comment says the diagnosis is of acute COVID. First coder follows the rule.
- X10 NCT06025617, "referred by their GP": first coder counted it as a clinic or referral rule; reviewer No (no named clinic). The category needs a sharper definition: a GP referral is a referral rule but not a named clinic.

## Not sure
- D7 "has access to a smartphone or tablet": access vs own device unclear.
- D19 "able to participate in video calling": skill vs someone else setting it up.
- X8 "referred to the pneumology clinic": referral to a clinic, not stated as by it.
- X20 "a pre-2020 diagnosis": before 2020 rather than before the infection; effectively before COVID.

## What follows
- The differences are about borderline wording (access vs ownership, hand function, a GP referral), plus one row where the sheet showed the wrong line. None is a plain miscoding. X10 suggests splitting "named clinic" from "referral by a GP" and recounting that row of the table.
- Wording for the reports depends on who reviewed (see top).

## Resolution (2026-12-06)
Reviewer: the author, with help from GPT 6.2 Astra Medium (OpenAI). The 8 split rows were decided by the author:
- D15 functional hand: No (hand function, not technology skill). First coder wrong; NCT07079787 tech skill 1 -> 0.
- D7 access to a smartphone or tablet: Yes. First coder right.
- D19 able to participate in video calling: Yes (technology skill). First coder wrong; NCT07359482 tech skill 0 -> 1 (the trial also has "Ability to use a computer or digital device").
- X3 health records line: No for that line; the trial's other line requires a diagnosis from a healthcare provider. First coder's trial code right; sheet showed the wrong line.
- X6 clinical diagnosis of COVID-19: No (proof of the infection itself does not count). First coder right.
- X8 referred to the pneumology clinic: Yes. First coder right.
- X10 referred by their GP: not a named clinic; a separate kind of rule. NCT06025617 moved to a new column `requires_gp_referral`.
- X20 pre-2020 diagnosis: only before COVID. First coder right.

**Final: the first coder's code held for 37 of 40 (devices 18 of 20, diagnosis 19 of 20); 3 corrected.** Headline counts unchanged (80 own device, 22 technology skill, 34 and 9 any diagnosis-already-given rule, 74/42/32). ME/CFS table: named clinic 2 -> 1, GP referral 1. Backups of the coded files before the corrections: `_backup/*_before_check_2026-12-06.csv`.
