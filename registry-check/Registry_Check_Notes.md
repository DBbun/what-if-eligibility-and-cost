# Who the rules leave out: notes on how the rules were coded and checked

**Notes to the registry report, version 1.0 (January 2027; records pulled December 3, 2026). DBbun LLC, Cambridge, MA. License: CC BY 4.0.** These notes bring together four working notes from December 2026. The results are unchanged. All figures come from public registry records (ClinicalTrials.gov), not full study protocols. In the data files, 1 means yes, 0 means no, ? means unclear, and an empty cell means not coded.

## 1. The keyword screen against full-record coding

**Sample.** A random sample of 40 Long COVID trials and 30 ME/CFS trials. A separate AI agent (Claude, model claude-opus-5-5) read the full eligibility text of each record without seeing the keyword results. Every code of "yes" or "unclear" carries a word-for-word quote, and a script checked each quote against its source.

**Off-topic records.** 11 of the 70 records are not about the target condition: 1 in the Long COVID set and 10 in the ME/CFS set. The rates below count on-topic trials only: 39 Long COVID and 20 ME/CFS.

**How well the keyword screen agreed with the full-record codes** (records coded "unclear" left out):

| Rule | Long COVID agreement | ME/CFS agreement | Can the keyword figure be used? |
|---|---|---|---|
| Excludes ME/CFS or fibromyalgia | 100% (6 of 6 found, no false hits) | Not applicable | Yes |
| Excludes psychiatric conditions | 89% (misses 4 of 24; no false hits) | 96% | Only as a lower bound |
| Requires a positive COVID test | 82% (3 false hits, 3 misses) | Not applicable | No; use the full-record sample |
| Requires a Long COVID diagnosis code or clinic | 88%, but finds 0 of 3 | Not applicable | No |
| Exercise or walk test | 71% | 90% | No; the keyword screen also searches outcome measures, and the full-record coding read only the eligibility text |
| Excludes severe or bedbound people, or people unable to walk or attend | 73% (misses 10 of 10) | 64% (misses 10 of 11) | No; the keyword screen misses this almost completely |

**Full-record rates in on-topic trials** (the figures to quote):

| Rule | Long COVID (39 trials) | ME/CFS (20 trials) |
|---|---|---|
| Excludes some psychiatric condition | 24 (62%), plus 2 unclear | 12 (60%), plus 1 unclear |
| Of these, any psychiatric condition | 11 | 5 |
| Requires a documented positive COVID test | 11 (28%), plus 7 unclear | Not applicable |
| Excludes ME/CFS or fibromyalgia | 6 (15%), plus 2 unclear | Not applicable |
| Excludes the most severely ill, or requires the ability to walk or attend sessions | 10 (26%), plus 3 unclear | 5 (25%), plus 1 unclear |
| States an in-person or site-distance requirement | 2, plus 3 unclear | 4, plus 2 unclear |

**Limits.** With 39 and 20 trials, a share of about 60% has a 95% interval of roughly plus or minus 15 percentage points. The rule on severe illness covers several kinds of limit: walking requirements, attendance requirements and exclusions of people who are bedbound.

## 2. Rules that require a home, a device, internet or transport

**Method.** A keyword search of the eligibility text of all 610 trials found 106 with words about housing, phones, computers, internet or transport. An AI model (Claude, model claude-opus-5-5) read and coded each one. 8 of the 106 were not access rules (for example "able to swallow tablets") and were dropped. A trial can have more than one kind of rule.

| Rule | Trials (of 610) |
|---|---|
| Must have a phone, smartphone, computer, tablet, internet or email | 80 (13%) |
| Must be able to use the technology | 22 |
| Either of the two above | 92 (15%) |
| Excludes people with no fixed address or who are homeless | 2 |
| Requires reliable transportation to the site | 3 |
| Excludes people with a hearing impairment because study contact is by telephone | 1 |
| Must live with a family member or caregiver, or have a telephone or medical alert system | 1 |
| States that the study lends devices (NCT05697042) | 1 |

By condition, the 80 device rules are in 66 of 493 Long COVID trials, 11 of 82 ME/CFS trials and 3 of 35 Lyme trials.

**What it shows.**
- Remote studies often make a phone or internet a condition of entry. That is a reason to lend devices, not to drop remote steps.
- Skill rules can screen out people with cognitive, visual, motor or hearing disabilities, often without a stated reason.
- Housing is rarely named, but a device rule screens out many people without stable housing all the same.

**Limits.** Rules worded without the search terms are missed. A study may lend devices or pay for rides without saying so in its eligibility rules. In many of these trials the device is part of the treatment; the fix there is a loaned device, not dropping the rule.

## 3. Rules that depend on how the illness was labeled

**Why I looked.** In conversations I held in August and September 2026 for an earlier project, one person with Long COVID said that the same illness gets labeled POTS, dysautonomia, Lyme or ME/CFS depending on which diagnosis a clinician is comfortable giving and billing for. A 2021 guide on caring for severe ME/CFS tells providers to "maximize reimbursement by diagnosing any comorbidities" such as POTS (Montoya et al., *Healthcare* 2021;9(10):1331, PMID 34683011). So rules built on labels can include or exclude people for reasons unrelated to their illness.

**Method.** A keyword search of the eligibility text, then each matching rule was read and coded by an AI model (Claude, model claude-opus-5-5). Rules about proof of the COVID infection itself were left out. Lyme trials are not counted here, because the report already models their documentation rules.

**A diagnosis someone else already gave** (rules for joining):

| Rule | Long COVID (493 trials) | ME/CFS (82 trials) |
|---|---|---|
| Must already have a diagnosis from a clinician or in the medical record | 17 | 6 |
| Must have a specific diagnosis code (for example ICD-10 U09.9) | 5 | 1 |
| Must be a patient of, or referred to, a named clinic | 13 | 1 |
| Must be referred by a general practitioner | 0 | 1 |
| Any of these | 34 (7%) | 9 (11%) |
| Offers a route by self-report | 6 | 0 |

**A related label as a reason to exclude** (Long COVID trials):

| Rule | Trials (of 493) |
|---|---|
| Excludes a related diagnosis (ME/CFS, fibromyalgia, POTS or dysautonomia, mast cell activation, Ehlers-Danlos, Lyme) | 74 (15%) |
| Of these, only if it began before the COVID infection | 42 |
| Of these, whenever it was diagnosed, including after COVID | 32 |

**What it shows.** A rule that requires a prior diagnosis, a code or a named clinic admits only people who already reached that care. Limiting an exclusion to conditions that began before the infection, as 42 trials do, avoids removing people whose Long COVID was recorded under another name.

**Limits.** Rules worded differently are missed. Some exclusions have a scientific reason (for example, fibromyalgia in a pain trial). The point is to say why, not that every such rule is wrong.

## 4. The blind check of 40 coded rules

On December 6, 2026, I checked 40 randomly chosen rules, 20 from part 2 and 20 from part 3, without seeing the AI's codes, with help from GPT 6.2 Astra Medium (OpenAI).

| Scan | Agreed | Differed | Not sure |
|---|---|---|---|
| Devices and internet (20 rules) | 17 | 1 | 2 |
| Diagnosis (20 rules) | 15 | 3 | 2 |
| Total (40 rules) | 32 (80%) | 4 | 4 |

I then decided the 8 open rules myself. The AI's first code held for 37 of 40: 18 of 20 for devices and 19 of 20 for diagnosis. The three corrections were:
- NCT07079787, "functional hand for grip function and computer use": about hand function, not technology skill.
- NCT07359482, "able to participate in video calling": this is a technology skill.
- NCT06025617, referred by a general practitioner: not a named clinic, so it became its own kind of rule.

The headline counts did not change. In the ME/CFS table, the named-clinic count went from 2 to 1.

## AI disclosure

The coding and the December working notes were prepared with Claude (claude-opus-5-5, Anthropic). Claude Opus 5.6 (claude-opus-5-6, Anthropic) brought the notes together in January 2027. GPT 6.2 Astra Medium (OpenAI) helped with the blind check.
