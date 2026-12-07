# Rules that require completing questionnaires or reading without help (2026-12-07)

The same 610 interventional trials as the eligibility pilot (ClinicalTrials.gov, pulled 2026-12-03: Long COVID 493, ME/CFS 82, Lyme 35).
- Script: `self_complete_rules.py`
- Matched lines: `out/self_complete_matched_lines.csv`
- Coded file: `out/self_complete_rules_coded.csv` (one row per rule line, with its code and a note)

Why I checked: interviewees in conversations I held in August and September 2026 said that people who are severely ill often cannot fill in questionnaires or diaries themselves. A rough first count gave 54 trials, but it mixed "unwilling" with "unable", so I checked each rule.

## Method
1. **Keyword search.** I searched each trial's eligibility text for rules about completing, filling in or answering questionnaires, surveys, diaries, forms or assessments, and for reading, literacy, "independently" and cognitive-impairment wording. 302 rule lines in 210 trials matched.
2. **Coding.** I read every line and coded it with an AI model (Claude, model claude-opus-5-5). Each line got one code:
   - **Q:** the person must be able to complete questionnaires, surveys, assessments or interviews, or is excluded if unable.
   - **R:** the person must be able to read or be literate, with no named language. This includes reading the consent form and exclusions for dyslexia or a reading disability.
   - **P:** a cognitive, sensory, physical or psychiatric impairment is named as the reason the person cannot take part, be assessed or consent.
   - **C:** a cognitive test score cut-off, for example the Montreal Cognitive Assessment (MoCA).
   - **Not counted:** a language rule that names a language (36 trials); a device or technology-skill rule (13 trials, already counted in `HOUSING_DEVICE_RULES.md`); willingness only, such as "willing to fill out questionnaires" (10 trials); or not this kind of rule at all, such as exercise tests or pregnancy tests.
3. **Overlap.** A trial can have more than one code. A rule that names a language and also asks for the ability to complete questionnaires in that language was coded as language, not Q. So Q is a conservative count.

Blind check (2026-12-07; results in `SELFCOMPLETE_CHECK_RESULTS.md`): the two coders agreed on 16 of 20 rows (16 of 18 firm answers). Accepted correction: rules that ask only to *participate in* assessments no longer count as Q (5 lines in 5 trials recoded; Q went from 43 to 39). Reviewer: the author, with GPT 6.2 Astra Medium (OpenAI).
- Sheet: `out/SELFCOMPLETE_CHECK_one_question_per_row.xlsx` (20 rows, made by `make_selfcomplete_check.py`, random seed 20261207).
- Self-completion question: 14 rows (10 coded Yes, 4 coded No; the No rows are willingness, named-language and device rules).
- Reading question: 6 rows (4 Yes, 2 No).
- The AI's answers are in `out/selfcomplete_check_AI_ANSWERS_key.csv`, which is not shown to the reviewer.

## Results (of 610 trials)

| Rule | Trials |
|---|---|
| **Q.** Must be able to complete the questionnaires, surveys or assessments (for example "Able to complete the questionnaires"; "able to self-complete the patient-reported outcomes instruments"; excluded for "cognitive impairment that prevented them from understanding and answering the questionnaires") | **39 (6%)**: Long COVID 37, ME/CFS 2, Lyme 0 |
| ...of which name cognitive or mental impairment as the reason | 12 |
| ...of which allow help or accommodations | **2**: "have a family member available to help" (NCT05298878); excluded only "without available accommodations" (NCT07216040) |
| ...of which use near-identical wording ("willing and able to provide informed consent, complete the surveys, clinical assessments…") | 6 |
| **R.** Must read or be literate, with no named language | 19: reading the consent form 9; literacy ("read and write", "illiterate" excluded) 7; dyslexia or a reading disability excluded 3 |
| Q or R | **56 (9%)** |
| **P.** An impairment named as preventing participation, assessment or consent (for example "Severe cognitive, physical, or psychological disability that would prevent participation"; "able to perform activities independently without assistance") | 29, of which vision or hearing 4 |
| **C.** Cognitive test cut-off (MoCA) | 7 (all Long COVID) |
| Any of Q, R, P or C | 85 (14%) |

The pilot's earlier rule counts (psychiatric, chronic fatigue syndrome and fibromyalgia, bedbound, exercise tests, devices) did not include any of these rule types.

## What it shows
- Long COVID trials often require the person to complete the questionnaires themselves, yet brain fog is one of the illness's common symptoms. Only 2 of the 39 trials say help or accommodations are allowed.
- Most of these rules give no reason tied to the science. Usually the measure could be read aloud, answered with a helper, done in shorter sessions or in large print, or (where a validated version exists) answered by a proxy.
- Some rules have a real scientific reason, and those should stay. Examples: a vision test that needs sight (NCT07523113), cognitive-testing trials that exclude impairments that would distort the test, and MoCA cut-offs that exclude dementia in cognitive-rehabilitation trials.

## In the guide (version 1.0.1, check 6)
"The same holds for questionnaires: 39 of the 610 trials require the participant to be able to complete the questionnaires or assessments, and only 2 allow help; 19 more require reading. Offer reading aloud, a helper or interviewer, audio, large print, shorter sessions, or a validated proxy version; exclude only when the measure itself needs unaided performance."

## Limits
- **Keyword search:** rules worded without these terms are missed. General rules such as "able to comply with study procedures" were not counted.
- **Eligibility text only:** a study may offer help with questionnaires without saying so in its rules.
- **AI coding:** coded by an AI model reading every line; a blind check of 20 rows agreed on 16, and the one accepted correction has been applied. The coded file lists every line and its code, so anyone can check them.
- **Language rules:** the 36 language rules were left out, but most of them also require reading.
