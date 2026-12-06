# Cost half: sources and run info (2026-12-03)

All public federal sources, no login. Raw downloads are in `federal_raw/`.

## Used as inputs to the per-visit what-if (`visit_cost_model.py`)

| Figure | Value | Source |
|---|---|---|
| Hourly wage, all occupations, national, 25th percentile | $18.07 | BLS OEWS, May 2025 (series OEUN000000000000000000007), BLS API v2; `federal_raw/bls_oews_national_hourly_latest.json` |
| Hourly wage, median | $24.51 | same, series ...08 |
| Hourly wage, mean (not used) | $33.54 | same, series ...03 |
| IRS standard mileage, business (full cost of running a car) | 76 cents/mile | IRS, Standard mileage rates, July 1 - Dec 31, 2026 (IR-2026-29); https://www.irs.gov/tax-professionals/standard-mileage-rates, read 2026-12-03 |
| IRS standard mileage, medical (fuel and oil only; not used) | 23.5 cents/mile | same; Jan 1 - June 30, 2026 was 20.5 (IR-2025-128) |

## Context only (not model inputs): `context_figures.py` -> `out/context_figures.csv`

- CDC Household Pulse Survey, post-COVID conditions (data.cdc.gov gsea-w83j), Aug 20 - Sep 16, 2024.
- CDC Disability and Health Data System, BRFSS 2022, age-adjusted (data.cdc.gov k62p-6esq; three indicator files).

## Recorded, not used

- SSA substantial gainful activity (SGA) monthly limits, non-blind / blind: 2025 $1,620 / $2,700; 2026 $1,690 / $2,830; 2027 $1,770 / $2,950. https://www.ssa.gov/oact/cola/sga.html, read in a browser on 2026-12-03 (the site refuses scripted downloads, so no raw copy is kept). Not used: SGA is a test of earnings from work, and how study payments affect benefits is covered, with verified sources, in the Energy-Aware Research Visits protocol (item 2.4: Public Law 114-63, $2,000 a year SSI and Medicaid exclusion, rare-disease trials only).

## Assumptions in the model (replace with your own)

Visit 3 hours; 30 miles round trip; 45 minutes' drive each way; parking $20; 8-hour work day; study payment $100. Recovery days after a visit: 0, 1 or 2 by profile, halved for a home visit. No source sets these numbers; post-exertional malaise varies widely. For comparison, one measured trip in the Energy-Aware Research Visits route report (Nov 24, 2026, North Cambridge to Brigham Circle by train) took about 60 minutes door to door, 20 of them standing on platforms.
