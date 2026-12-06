# Rules that require a home, a device, internet or transport (2026-12-04)

Same 610 interventional trials as the eligibility pilot (ClinicalTrials.gov, pulled 2026-12-03: Long COVID 493, ME/CFS 82, Lyme 35). Coded file: `out/housing_device_rules_coded.csv`.

## Method
1. Keyword search of each trial's eligibility text for housing, address, shelter, phone, smartphone, computer, tablet, internet, email, video, Zoom and transport terms: 106 trials matched.
2. Each matching rule was read and coded by an AI model (Claude, model claude-opus-5-5). A blind check of 20 randomly chosen rules, answered without seeing the AI's codes (with help from GPT 6.2 Astra Medium (OpenAI)) and with differences resolved by me, confirmed the AI's code for 18 of 20; the errors were corrected (details: `CHECK_V2_RESULTS.md`). 8 of the 106 were not access rules (for example "able to swallow tablets", a cognitive test given by telephone) and were dropped.
3. A trial can have more than one kind of rule.

## Results (of 610 trials)

| Rule | Trials |
|---|---|
| Must have their own phone, smartphone, computer, tablet, internet or email | 80 (13%) |
| Must be able to use the technology (for example "able to use a smartphone", a digital-skills score, "inadequate visual or motor skills for computer use" as an exclusion) | 22 |
| Either of the two above | 92 (15%) |
| Excludes people with no fixed address or who are homeless ("no fixed address"; "homelessness or other social instability") | 2 |
| Requires reliable transportation to the site | 3 |
| Excludes people with a hearing impairment because study contact is by telephone | 1 |
| Must live with a family member or caregiver, or have a telephone or medical alert system | 1 |
| **States that the study lends devices** ("We will loan tablets and hotspots to participants who do not have hardware or internet", NCT05697042) | **1** |

By condition, own-device rules: Long COVID 66 of 493, ME/CFS 11 of 82, Lyme 3 of 35. 78 of the 80 trials started in 2020 or later.

## What it shows
- Remote studies often make a phone or internet a condition of entry. That is a reason to lend devices, not to drop remote steps: only one trial says in its rules that it lends them.
- Skill rules screen out people with cognitive, visual, motor or hearing disabilities, often without a stated reason.
- Housing is rarely named, but a device rule screens out many people without stable housing all the same.

## Limits
- Keyword search: rules worded without these terms are missed (for example "able to attend all visits").
- Eligibility text only: a study may lend devices or pay for rides without saying so in its eligibility rules.
- Coded by an AI model; in a blind check of a random sample, 18 of 20 codes held. The coded file is public so anyone can check the rest.
- Many of these are digital-treatment trials, where the device is part of the treatment; the fix there is a loaned device, not dropping the rule.

## Federal context (verified)
- HUD's definition of "chronically homeless" starts from a "homeless individual with a disability" (24 CFR 578.3, eCFR text current as of 2026-12-02; refers to 42 U.S.C. 11360(9)). So people who are chronically homeless have a disability by definition.
