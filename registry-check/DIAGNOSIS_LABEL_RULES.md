# Rules that depend on how the illness was labeled (2026-12-04)

Same 610 interventional trials as the eligibility pilot (ClinicalTrials.gov, pulled 2026-12-03: Long COVID 493, ME/CFS 82, Lyme 35). Coded file: `out/diagnosis_label_rules_coded.csv`.

## Why I looked
In conversations I held in August–September 2026 for an earlier project on the burden of these illnesses, one interviewee, a Long COVID patient, said that the same post-infectious illness gets labeled POTS, dysautonomia, Lyme or ME/CFS depending on which diagnosis a clinician is comfortable giving and billing for. Another interviewee said some patients avoid a clear diagnosis in their record for fear it will be used to deny coverage. Published clinical guidance confirms the billing side: a 2021 guide on caring for severe ME/CFS tells providers to "maximize reimbursement by diagnosing any comorbidities" such as POTS, Ehlers-Danlos syndrome or mast cell activation syndrome (Montoya et al., *Healthcare* 2021;9(10):1331, PMID 34683011, DOI 10.3390/healthcare9101331; checked 2026-12-04). So eligibility rules built on labels can include or exclude people for reasons unrelated to their illness.

## Method
1. Keyword search of each trial's eligibility text: inclusion rules mentioning a documented, physician or clinic diagnosis, a diagnosis code, a referral or self-report; exclusion rules naming a related condition (ME/CFS, fibromyalgia, POTS or dysautonomia, mast cell activation, Ehlers-Danlos, Lyme or post-treatment Lyme).
2. Each matching rule was read and coded by an AI model (Claude, model claude-opus-5-5). A blind check of 20 randomly chosen rules, answered without seeing the AI's codes (with help from GPT 6.2 Astra Medium (OpenAI)) and with differences resolved by me, confirmed the AI's code for 19 of 20; the errors were corrected (details: `CHECK_V2_RESULTS.md`). Rules about proof of the COVID infection itself (a positive test) were left out; the registry report already covers them.
3. Lyme trials are not counted below: their documentation rules (rash or positive blood test) are already modeled in the registry report.

## Results

**A diagnosis someone else already gave** (inclusion rules):

| Rule | Long COVID (493) | ME/CFS (82) |
|---|---|---|
| Must already have a diagnosis from a clinician or in the medical record | 17 | 6 |
| Must have a specific diagnosis code (for example ICD-10 U09.9) | 5 | 1 |
| Must be a patient of, or referred to, a named clinic | 13 | 1 |
| Must be referred by a general practitioner | 0 | 1 |
| Any of these | **34 (7%)** | **9 (11%)** |
| Offers a route by self-report (for example a symptom score, or self-report or a diagnosis) | 6 | 0 |

**A related label as an exclusion** (Long COVID trials):

| Rule | Trials |
|---|---|
| Excludes a related diagnosis (ME/CFS, fibromyalgia, POTS or dysautonomia, mast cell activation, Ehlers-Danlos, Lyme) | **74 of 493 (15%)** |
| ... only if it began before the COVID infection | 42 |
| ... whenever it was diagnosed, including after COVID (for example "diagnosed before or after Covid", "currently meeting criteria for ME/CFS", "diagnosis or symptoms of dysautonomia") | 32 |

Two ME/CFS trials exclude a related label any time (fibromyalgia; POTS diagnosed by a provider).

## What it shows
- A rule that requires a prior diagnosis, a code or a named clinic admits only people who already reached that care. People who were never diagnosed, were diagnosed under another label, or avoided a diagnosis on their record are left out, even when they meet the research criteria.
- Excluding a related label whenever it was given can remove people whose Long COVID was recorded as POTS, dysautonomia or ME/CFS. Limiting the exclusion to conditions that began before the infection, as 42 trials do, avoids that.
- Six trials show the alternative: they accept self-report, or a symptom score measured at screening, in place of a prior diagnosis.

## Limits
- Keyword search; rules worded differently are missed.
- Coded by an AI model; in a blind check of a random sample, 19 of 20 codes held. The coded file is public so anyone can check the rest.
- Some exclusions have a scientific reason (for example, fibromyalgia in a pain trial). The point is to say why, not that every such rule is wrong.
- Eligibility text only: a team may assess criteria at screening without saying so.
- The interview findings come from a handful of conversations and are used here only as the reason to look; the counts stand on the registry records.
