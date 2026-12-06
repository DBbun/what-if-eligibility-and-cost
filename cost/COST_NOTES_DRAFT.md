# What one research visit costs the participant: a what-if (draft, 2026-12-03)

**Modeled, not observed.** Federal wage and mileage figures plus labeled assumptions. Not clinical evidence. Sources: `SOURCES.md`.

## Federal context (CDC, public data)

- Adults with a disability were nearly three times as likely to skip a doctor because of cost: 22.6% vs 8.0% (BRFSS 2022, age-adjusted); 26.0% with a mobility disability.
- 36.2% live on a household income under $25,000, vs 17.1% without a disability.
- 45.7% are employed, vs 67.0%; 17.9% are unable to work, vs 1.8%.
- Long COVID (Household Pulse, Aug-Sep 2024): 5.3% of adults have it now; 80.1% of them have activity limits and 24.3% significant limits. Among adults with a disability, 9.7% have Long COVID now, vs 4.7% without; 45.7% of those with both report significant limits.

## The what-if: one 3-hour visit, 15 miles away (30 miles round trip), $100 payment (wages at the BLS 25th percentile, $18.07/hour)

| Who | Payment only | + mileage and parking | + companion's time | Home visit |
|---|---|---|---|---|
| A. No disability, works, drives self | -$24 | +$19 | +$19 | +$46 |
| B. Energy-limiting illness, works, needs a driver, 1 recovery day | -$250 | -$207 | -$126 | -$26 (half a recovery day) |
| C. Energy-limiting illness, cannot work, needs a driver, 2 recovery days | -$24 | +$19 | +$100 | +$100 (1 recovery day) |

Net to the participant's household (study pays minus cost: car at the IRS business rate, parking, lost wages, the companion's time). At the median wage the gaps widen.

**What the table shows:**
1. **The same visit and the same payment leave person B $250 behind and person A $24 behind.** The difference is the driver and the recovery day, not the visit.
2. **Paying mileage, parking and the companion's time closes most of the gap.** A home visit closes nearly all of it.
3. **Money does not capture person C's cost.** Paid in full, C still loses two days of capacity. That is why an energy plan for the visit (see the Energy-Aware Research Visits protocol, https://github.com/DBbun/energy-aware-research-visits) matters as much as the payment.

## Limits

One visit and three invented people. The assumptions drive the result; the script lets a team put in its own. Lost wages are valued at national hourly wages, which overstates them for part-time work and understates them for some. Benefit effects of payments are not modeled (see item 2.4 of the Energy-Aware Research Visits protocol).

## Files

`visit_cost_model.py` -> `out/visit_cost_scenarios.csv`; `context_figures.py` -> `out/context_figures.csv`; `SOURCES.md`; `federal_raw/`.
