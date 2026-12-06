"""Federal context figures for the cost what-if (reproducible from federal_raw/).

Sources (public, downloaded 2026-12-03 via the CDC Socrata API, data.cdc.gov):
  - gsea-w83j  Household Pulse Survey, post-COVID conditions (Long COVID)
  - k62p-6esq  Disability and Health Data System (DHDS), BRFSS-based
These are CONTEXT only. They are not inputs to the per-visit cost model.

Run: python -I context_figures.py   (writes out/context_figures.csv)
"""
import csv, pathlib

HERE = pathlib.Path(__file__).resolve().parent
RAW = HERE / "federal_raw"


def dhds(fname, year, response, strat1):
    """Age-adjusted US prevalence for one response and one disability stratum, no second stratum."""
    for r in csv.DictReader(open(RAW / fname, encoding="utf-8")):
        if (r["year"] == year and r["locationabbr"] == "US" and r["response"] == response
                and r["data_value_type"] == "Age-adjusted Prevalence" and r["stratification1"] == strat1
                and not r["stratification2"]):
            return r["data_value"], r["low_confidence_limit"], r["high_confidence_limit"]
    return None


def main():
    rows = []
    for strat in ["Any Disability", "No Disability", "Mobility Disability", "Cognitive Disability"]:
        v = dhds("cdc_dhds_Could_not_see_a_doct.csv", "2022", "Yes", strat)
        if v:
            rows.append(("DHDS/BRFSS 2022", f"Could not see a doctor due to cost, past 12 months: {strat}", *v))
    for strat in ["Any Disability", "No Disability"]:
        v = dhds("cdc_dhds_Income_level_among_a.csv", "2022", "<$15,000", strat)
        w = dhds("cdc_dhds_Income_level_among_a.csv", "2022", "$15,000 to <$25,000", strat)
        if v and w:
            rows.append(("DHDS/BRFSS 2022", f"Household income under $25,000 (sum of two bands): {strat}",
                         f"{float(v[0]) + float(w[0]):.1f}", "", ""))
        for resp in ["Employed", "Unable to Work"]:
            e = dhds("cdc_dhds_Employment_status_am.csv", "2022", resp, strat)
            if e:
                rows.append(("DHDS/BRFSS 2022", f"{resp}: {strat}", *e))
    # Household Pulse: latest period for selected Long COVID indicators, national and by disability.
    hps = list(csv.DictReader(open(RAW / "cdc_hps_post_covid_conditions_gsea-w83j.csv", encoding="utf-8")))
    last = max(int(r["time_period"]) for r in hps if r["value"])
    label = next(r["time_period_label"] for r in hps if int(r["time_period"]) == last)
    for r in hps:
        if int(r["time_period"]) != last or not r["value"]:
            continue
        ind = r["indicator"]
        keep = (r["group"] == "National Estimate") or (r["group"] == "By Disability status")
        if keep and ("currently" in ind.lower() or "activity limitation" in ind.lower()):
            rows.append((f"Household Pulse, {label}", f"{ind} [{r['subgroup']}]", r["value"], r["lowci"], r["highci"]))
    (HERE / "out").mkdir(exist_ok=True)
    with open(HERE / "out" / "context_figures.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["source", "measure", "percent", "ci_low", "ci_high"])
        w.writerows(rows)
    for r in rows:
        print(" | ".join(r))


if __name__ == "__main__":
    main()
