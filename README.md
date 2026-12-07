# Who the Rules Leave Out: what-if tools on eligibility and cost

Free materials for study teams, review boards and funders, to see who a study's eligibility rules and visit costs leave out before the protocol is final. The focus is people with energy-limiting illness (Long COVID, ME/CFS and persistent symptoms after Lyme disease), whose disability often does not show; most of the checks apply to any condition.

It is an independent project by Uri Kartoun, PhD (DBbun LLC, Cambridge, MA), entered in the NIH **Advancing the Inclusion of People with Disabilities in Clinical Research Challenge**. It is not funded or endorsed by NIH or any other federal source. Version 1.0.1, open for comment; each document is a tagged PDF with a Word version.

Archived on Zenodo: https://doi.org/10.5281/zenodo.24890643 (this DOI always points to the latest version).

## What's here

| File or folder | What it is |
|---|---|
| [`Guide_Before_You_Finalize_Eligibility.pdf`](Guide_Before_You_Finalize_Eligibility.pdf) ([Word](Guide_Before_You_Finalize_Eligibility.docx)) | Before you finalize eligibility rules: a 2-page guide with a three-line summary, ten checks and a table for recording why each exclusion is kept |
| [`Checked_Facts_WhatIf_Tools.pdf`](Checked_Facts_WhatIf_Tools.pdf) ([Word](Checked_Facts_WhatIf_Tools.docx)) | Checked facts for five what-if tools: for each, the numbers that match its source paper (with the page), what not to use, and what the paper says about who can join a study |
| [`Method_Note_Readable_to_Runnable.pdf`](Method_Note_Readable_to_Runnable.pdf) ([Word](Method_Note_Readable_to_Runnable.docx)) | Method note: purpose, intended use, how the tools were made and checked, accessibility features, how to put it into practice, and how effect will be measured |
| [`Dry_Run_Ten_Checks_3_Long_COVID_Trials.pdf`](Dry_Run_Ten_Checks_3_Long_COVID_Trials.pdf) ([Word](Dry_Run_Ten_Checks_3_Long_COVID_Trials.docx)) | A worked example: the guide's ten checks applied to the eligibility rules of three randomly chosen recruiting Long COVID trials (public records; not a review of those studies) |
| [`registry-check/`](registry-check/) ([report](registry-check/Registry_Report_Who_the_Rules_Leave_Out.pdf)) | Who the rules leave out: the eligibility rules of 610 registered Long COVID, ME/CFS and Lyme trials (ClinicalTrials.gov, pulled December 3, 2026), with code, coded files and blind checks of coded rules; also the rules that require completing questionnaires or reading without help (`SELF_COMPLETE_RULES.md`) |
| [`cost/`](cost/) | A what-if for the cost of one research visit to the participant, from federal wage (BLS) and mileage (IRS) figures, with every assumption labeled; a team can enter its own visit |

The what-if tools themselves are public at https://dbbun.github.io/dbbun-invisible-illness-burden-simulator/ (items 4, 13, 14, 15 and 24). They need only a web browser: no account, no install, no fee. Use only the numbers listed on the checked-facts sheet.

## Key findings (registry check, December 2026)

- 80 of 610 trials require the participant to have a phone, computer or internet; one says it lends devices.
- 34 of 493 Long COVID trials require a diagnosis someone else already gave (a clinician, a diagnosis code or a named clinic); 6 accept self-report or a symptom score.
- 39 of 610 trials require the participant to be able to complete the questionnaires or assessments; only 2 allow help. 19 more require reading.
- 74 Long COVID trials exclude a related diagnosis (such as ME/CFS, fibromyalgia or POTS); 32 of them whenever it was given.
- For 20 registered persistent Lyme treatment trials, the modeled share of patients the rules leave eligible has a median of 39% to 46% (modeled from one patient registry; not a prediction for any trial).

## How the numbers were checked

- Each what-if tool was compared claim by claim with the full text of its source paper; every number on the checked-facts sheet was matched to the paper's text by script.
- Trial rules were coded by an AI model, with every quote matched to the registry record by script. A random sample of 40 coded device and diagnosis rules was then checked without seeing the AI's codes: 32 agreed at once; after the author resolved the rest, 37 held and the 3 errors were corrected (`registry-check/CHECK_V2_RESULTS.md`). A second blind check of 20 questionnaire and reading rules agreed on 16; one correction was applied (`registry-check/SELFCOMPLETE_CHECK_RESULTS.md`).

## Running the code

Python 3, standard library only, except `openpyxl` for the check sheets.
- `registry-check/eligibility_pilot.py` pulls the trial records from the ClinicalTrials.gov API (v2) and runs the keyword screen; `modeled_yields.py` computes the modeled eligible shares; `self_complete_rules.py` finds the questionnaire and reading rules.
- `cost/visit_cost_model.py` runs the visit-cost what-if; `cost/context_figures.py` computes the federal context figures from the files in `cost/federal_raw/`.

## License and citation

Text, documents and data: CC BY 4.0 (see `LICENSE`). Please cite as in `CITATION.cff`. ClinicalTrials.gov records and the federal data files are public data from their sources.

The software that builds what-if tools from papers is DBbun's own (patent pending) and is not part of this repository; everything needed to use, check and rerun these materials is.

## AI disclosure

The what-if tools were built with Claude Sonnet 5 (claude-sonnet-5, Anthropic). The checks, the trial-rule coding, the code and the documents were prepared with Claude (claude-opus-5-5, Anthropic); both blind checks of coded rules used GPT 6.2 Astra Medium (OpenAI). All were reviewed and edited by the author. Not reviewed or endorsed by NIH.

Contact: uri.kartoun@dbbun.com · https://dbbun.com
