# Who the rules leave out: eligibility rules of registered trials for persistent Lyme, Long COVID and ME/CFS

**Registry report, version 1.0.1 (January 2027: direct links to the files added, results unchanged; records pulled 2026-12-03). DBbun LLC, Cambridge, MA. License: CC BY 4.0.** Public registry data only (ClinicalTrials.gov). The eligible shares are **modeled** from one patient registry. They are not observed counts and not predictions for any one trial.

## Question

Eligibility rules decide who can join a study before anyone is asked. For people with persistent Lyme, Long COVID or ME/CFS, three things are common: a past diagnosis of chronic fatigue syndrome or fibromyalgia, a past psychiatric diagnosis, and very limited energy. How often do registered trials exclude people for these reasons? And for persistent Lyme, what share of patients would the rules leave eligible?

## What I did

1. **Pulled the trials.** I pulled every interventional study on ClinicalTrials.gov for Lyme disease (all years), Long COVID (2020 onward) and ME/CFS (2015 onward), using API v2 on 2026-12-03. That gave 610 records.
2. **Coded every Lyme record in full.** All 35 Lyme records were read and coded in full by an AI model. 22 are about persistent or post-treatment symptoms; 20 of these are treatment trials and 2 are diagnostic studies. Each rule was coded with a word-for-word quote from the record.
3. **Blind-coded a sample of the others.** A random sample of 40 Long COVID and 30 ME/CFS records was coded blind, without seeing the keyword flags. 11 of these 70 records turned out to be about other conditions, which left 39 and 20 on-topic trials. This sample also tested the keyword screen.
4. **Modeled the eligible share for the Lyme trials.** For the 20 persistent Lyme treatment trials, I modeled the share of people with persistent Lyme who would pass the rules that Johnson et al. measured in the MyLymeData registry (*Healthcare* 2025;13(1):20, Table 2):
   - Lyme documentation: rash or positive Western blot, 67%; positive blot alone, 36%.
   - At least one moderate symptom: 98%.
   - Past CFS or fibromyalgia diagnosis: 40%.
   - Past psychiatric diagnosis: 38%.
   - Either of those: 53%.
   - A tick-borne coinfection: 76%.

   **The method reproduces the paper's own cascade.** Multiplying these shares gives 65.7%, 39.4% and 9.5%, against the paper's 64%, 39% and 10%.

   **Each trial gets a range.** The low end reads every rule at full strength. The high end drops rules that are narrower than the paper's item, such as "severe depression only", or that were coded unclear.

## Results

### Persistent Lyme: 20 registered treatment trials

| Modeled eligible share (low to high) | Trials |
|---|---|
| 25% or less, even at the high end | 2 (NCT03500770: 7–24%; NCT04938687: 22%) |
| High end 50% or less | 11 of 20 |
| Median | 39% (low) to 46% (high) |
| No rule the paper measured | 1 (NCT05641116: 100%) |

Most trials use rules beyond the ones the paper measured, so the true shares are lower still:
- a minimum time ill;
- symptoms "not better explained" by another condition;
- the disability exclusions listed below.

**Rules that exclude people with disabilities outright,** quoted from the records:
- a physical disability that "might make study participation difficult" (NCT02344537, NCT04349605);
- deafness or vision impairment (NCT06655844);
- intellectual disability or an IQ under 85 (NCT06915324);
- learning disability (NCT00000937);
- autism (NCT02687165);
- people under guardianship (NCT05641116);
- cognitive impairment over age 60 (NCT03891667).

**Other rules worth noting:**
- **People ill the longest are capped out.** Four trials exclude people whose symptoms have lasted more than 10–12 years (NCT06785402, NCT06611111, NCT00001101, NCT00000938). One requires Lyme onset in the past 5 years (NCT05219929).
- **Coinfection exclusions are rare in the registry text.** Only 2 of 20 trials exclude coinfections, although 76% of registry patients report one.

### Long COVID (39 trials) and ME/CFS (20 trials), sample coded in full

| Rule | Long COVID | ME/CFS |
|---|---|---|
| Excludes some psychiatric condition | 24 (62%) | 12 (60%) |
| ... any psychiatric condition, not only severe ones | 11 | 5 |
| Excludes the most severely ill, or requires the ability to walk or attend | 10 (26%) | 5 (25%) |
| Requires a documented positive COVID test | 11 (28%), plus 7 unclear | n/a |
| Excludes ME/CFS or fibromyalgia | 6 (15%) | n/a |

**Across all 493 Long COVID records,** the keyword screen finds a ME/CFS or fibromyalgia exclusion in 68 (14%). That keyword matched the full-record coding in 38 of 38 sampled records.

**Examples of severity rules:**
- "Bedridden and in need of continuous care" (an exclusion);
- "Severe ME/CFS with less than 2 hours of upright activity a day" (an exclusion);
- "Must be able to sit two hours and do homework tasks";
- "able to walk for six minutes".

## What this means for study teams

1. **Before excluding a past CFS, fibromyalgia or psychiatric diagnosis, check how common it is.** In persistent Lyme, 53% of registry patients report one or the other, often as an earlier misdiagnosis. Excluding both removes about half of the people the trial is for. For psychiatric conditions, 11 of 39 Long COVID and 5 of 20 ME/CFS trials exclude any psychiatric condition, not only severe ones. Exclude only a current, severe condition where safety or the science requires it, and say why; where risk is the concern, plan monitoring and a safety plan instead of excluding everyone with a past diagnosis.
2. **Write severity rules on purpose.** A quarter of the sampled Long COVID and ME/CFS trials exclude the sickest people or require walking or travel. If the reason is safety or study visits, say so in the protocol, and offer home or remote options where possible.
3. **Justify each disability exclusion separately.** Hearing, vision, intellectual or learning disability are rarely needed for a symptom trial.
4. **Run the what-if first.** The public what-if tool built from the Johnson paper lets a team switch these rules on and off and see the modeled share change.
5. **Lend the device instead of requiring one.** 80 of the 610 trials require the participant to have a phone, computer or internet (access or ownership), and 22 require skill with the technology; only one says it lends tablets and hotspots. These rules screen out people without stable housing or money for data, and people whose disability makes the technology hard to use. Lend a device with a data plan, accept a shelter, clinic or case manager as the contact point, and pay for rides directly. Details: [coding notes (PDF)](https://github.com/DBbun/what-if-eligibility-and-cost/releases/download/v1.0.2/Registry_Check_Notes.pdf), part 2 (coded by an AI model; in a blind check of 20 rules, 18 codes held).
6. **Check the criteria, not the label.** The same illness can be recorded as Long COVID, POTS, dysautonomia or ME/CFS, partly because of billing; a 2021 clinical guide for severe ME/CFS advises providers to "maximize reimbursement by diagnosing any comorbidities" such as POTS (Montoya et al., PMID 34683011). 34 of 493 Long COVID and 9 of 82 ME/CFS trials require a diagnosis someone else already gave: from a clinician, as a diagnosis code, or by being a patient of a named clinic. 74 Long COVID trials exclude a related diagnosis; 42 limit that to conditions that began before the infection, but 32 exclude it whenever it was given. Assess the research criteria at screening, accept self-report where the science allows (6 trials already do), and limit related-diagnosis exclusions to conditions that began before the illness under study. Details: [coding notes (PDF)](https://github.com/DBbun/what-if-eligibility-and-cost/releases/download/v1.0.2/Registry_Check_Notes.pdf), part 3 (coded by an AI model; in a blind check of 20 rules, 19 codes held).

## Limits

- **One registry.** The eligible shares come from one self-selected, self-reported registry (MyLymeData). Its members may differ from patients in trial clinics.
- **The model's assumptions.** Rules are multiplied as if independent, which reproduces the paper's cascade within 2 points. Where a trial's rule differs from the paper's survey item, the range shows the uncertainty.
- **Registry text only.** These are registry records, not full protocols. Some records point to criteria they do not list.
- **Small samples.** The Long COVID and ME/CFS figures come from samples of 39 and 20 trials, about ±15 percentage points.
- **Not clinical evidence.** Nothing here is clinical evidence or a judgment of any trial's scientific choices. Some exclusions protect safety.

## Files

Each link downloads the file directly.

| File | Contents |
|---|---|
| [Coding notes (PDF)](https://github.com/DBbun/what-if-eligibility-and-cost/releases/download/v1.0.2/Registry_Check_Notes.pdf) | How the rules were coded and checked: the keyword screen, the device rules, the diagnosis rules and the blind check of 40 rules |
| [Lyme codes (CSV)](https://github.com/DBbun/what-if-eligibility-and-cost/releases/download/v1.0.2/Coded_Rules_Lyme.csv) | Full-record codes for the 35 Lyme records |
| [Long COVID and ME/CFS codes (CSV)](https://github.com/DBbun/what-if-eligibility-and-cost/releases/download/v1.0.2/Coded_Rules_Long_COVID_ME_CFS.csv) | Full-record codes for the Long COVID and ME/CFS sample |
| [Modeled eligible shares (CSV)](https://github.com/DBbun/what-if-eligibility-and-cost/releases/download/v1.0.2/Modeled_Eligible_Shares_Lyme.csv) | Low and high eligible share for the 20 Lyme treatment trials |
| [Device rule codes (CSV)](https://github.com/DBbun/what-if-eligibility-and-cost/releases/download/v1.0.2/Coded_Device_Rules.csv) | Device, internet, housing and transport rules: the 106 trials found by the search of all 610 |
| [Diagnosis rule codes (CSV)](https://github.com/DBbun/what-if-eligibility-and-cost/releases/download/v1.0.2/Coded_Diagnosis_Rules.csv) | Rules that depend on a diagnosis already given or a related label |
| [Code for the keyword screen (text)](https://github.com/DBbun/what-if-eligibility-and-cost/releases/download/v1.0.2/Code_Keyword_Screen.txt) | Python code that pulls the trials and runs the keyword screen |
| [Code for the modeled shares (text)](https://github.com/DBbun/what-if-eligibility-and-cost/releases/download/v1.0.2/Code_Modeled_Shares.txt) | Python code that computes the modeled eligible shares |

## AI disclosure

Code, coding and this report were prepared with Claude (claude-opus-5-5, Anthropic). Two separate Claude agents (claude-opus-5-5) read and coded the records in full, quoting the source text; every quote was checked by script against the record, and three Lyme records were re-read in full against their codes. I reviewed the method and the figures (2026-12-03). On 2026-12-06 I checked a random sample of 40 coded device and diagnosis rules without seeing the AI's codes, with help from GPT 6.2 Astra Medium (OpenAI), and resolved the differences myself: 32 of 40 agreed at once; after I resolved the other 8, 37 of 40 codes held and the 3 errors were corrected. The psychiatric, severity and Lyme coding had no blind check of this kind. Claude Opus 5.6 (claude-opus-5-6, Anthropic) added the file links in January 2027.
