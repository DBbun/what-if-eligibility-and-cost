"""Modeled eligible share for registered persistent-Lyme treatment trials (pilot).

For each trial's coded rules (coded in full by an AI model) (CODED_FULL_LYME.csv), the share of people with persistent
Lyme in the MyLymeData registry who would pass the rules that Johnson et al. measured
(Healthcare 2025;13(1):20, Table 2, persistent Lyme column). MODELED, not observed: one
self-selected, self-reported registry; rules multiplied as if independent, except where the
paper reports a joint share (CFS/FMS or psychiatric: 53% excluded).

Check of the method: multiplying the Table 2 shares gives 65.7% / 39.4% / 9.5% for the paper's
own cascade, which the paper reports as 64% / 39% / 10%.

Each trial gets a range: LOW reads every coded rule at full strength (e.g., a "severe depression
only" exclusion treated like the paper's "any psychiatric" item); HIGH drops rules that are
narrower than the paper's item or coded unclear. Rules the paper did not measure (symptom
duration, "other explanation", disability exclusions, in-person demands) are listed, not
modeled; they can only lower the share further.

Run: python -I modeled_yields.py   (writes out/modeled_yields.csv)
"""
import csv, pathlib

HERE = pathlib.Path(__file__).resolve().parent

# Johnson et al. 2025, Table 2, persistent Lyme (PLD): share HAVING each feature.
T2 = {"sym": 0.98, "rash_or_wb": 0.67, "rash": 0.45, "wb": 0.36,
      "cfs_fms": 0.40, "psych": 0.38, "cfs_fms_or_psych": 0.53, "coinf": 0.76}

# Documentation rule per trial, read from the hand codes (lyme_doc_type) and the full criteria text.
# Value: (low, high) share retained by the trial's documentation requirement.
DOC = {
    "NCT04938687": (T2["wb"], T2["wb"]),              # EIA + Western blot required
    "NCT00001101": (T2["wb"], T2["wb"]),              # positive Western blot (+ EM); joint not reported -> upper bound
    "NCT00037479": (T2["wb"], T2["wb"]),              # current positive IgG blot or PCR -> upper bound
    "NCT00000938": (T2["rash"], T2["rash"]),          # EM history, seronegative -> upper bound
    "NCT05305105": (T2["rash_or_wb"],) * 2,           # CDC case definition
    "NCT01207739": (T2["rash_or_wb"],) * 2,           # EM or immunoblot
    "NCT06785402": (T2["rash_or_wb"],) * 2,           # well-defined or probable Lyme + records
    "NCT06611111": (T2["rash_or_wb"],) * 2,
    "NCT03891667": (T2["rash_or_wb"],) * 2,           # CDC surveillance definition
    "NCT05219929": (T2["rash_or_wb"],) * 2,           # medical-record EM or two-tier serology
    "NCT02344537": (T2["rash_or_wb"],) * 2,           # EM seen by professional or diagnosed disseminated Lyme
    "NCT03500770": (T2["rash_or_wb"], 1.0),           # CDC, or EM, or medical-record diagnosis
    "NCT06511050": (T2["rash_or_wb"], 1.0),           # Columbia criteria accept a recalled rash
    "NCT06655844": (T2["rash_or_wb"], 1.0),
    "NCT02687165": (T2["rash_or_wb"], 1.0),           # documentation not specified
    "NCT05776251": (1.0, 1.0),                        # provider diagnosis only
    "NCT06915324": (1.0, 1.0),
    "NCT04349605": (1.0, 1.0),                        # records of prior diagnosis, type unspecified
    "NCT00000937": (1.0, 1.0),                        # "Have a history of Lyme Disease."
    "NCT05641116": (1.0, 1.0),                        # physician referral only
}
# Psychiatric exclusions as broad as the paper's item ("misdiagnosed with psychiatric conditions").
PSYCH_FULL = {"NCT04938687", "NCT00000937", "NCT06655844"}
# Coinfection exclusion limited to ACTIVE coinfection (paper item = ever diagnosed).
COINF_PARTIAL = {"NCT03891667"}
XENO = {"NCT02446626", "NCT01143558"}  # diagnostic xenodiagnosis studies, not treatment trials


def main():
    rows = [r for r in csv.DictReader(open(HERE / "CODED_FULL_LYME.csv", encoding="utf-8"))
            if r["relevance"] == "IN" and r["nct"] not in XENO]
    out = []
    for r in rows:
        n = r["nct"]
        lo, hi = DOC[n]
        used = []
        if lo < 1 or hi < 1:
            used.append("documentation")
        if r["req_symptom_severity"] in ("1", "?"):
            lo *= T2["sym"]
            if r["req_symptom_severity"] == "1":
                hi *= T2["sym"]
            used.append("severity (paper: >=1 moderate symptom; trial thresholds are stricter)")
        cfs, psy = r["excl_cfs_fms"], r["excl_psychiatric"]
        if cfs in ("1", "?") and psy == "1":
            lo *= 1 - T2["cfs_fms_or_psych"]
            if cfs == "1" and n in PSYCH_FULL:
                hi *= 1 - T2["cfs_fms_or_psych"]
            elif cfs == "1":
                hi *= 1 - T2["cfs_fms"]
            elif n in PSYCH_FULL:
                hi *= 1 - T2["psych"]
            used.append("CFS/FMS + psychiatric")
        elif cfs in ("1", "?"):
            lo *= 1 - T2["cfs_fms"]
            if cfs == "1":
                hi *= 1 - T2["cfs_fms"]
            used.append("CFS/FMS")
        elif psy == "1":
            lo *= 1 - T2["psych"]
            if n in PSYCH_FULL:
                hi *= 1 - T2["psych"]
            used.append("psychiatric")
        if r["excl_coinfection"] == "1":
            lo *= 1 - T2["coinf"]
            if n not in COINF_PARTIAL:
                hi *= 1 - T2["coinf"]
            used.append("coinfection")
        not_modeled = [k for k, col in [("symptom duration", "req_symptom_duration"),
                                        ("other explanation", "excl_other_explanation"),
                                        ("in-person / physical demands", "in_person_or_physical_demand")]
                       if r[col] in ("1", "?")]
        out.append({"nct": n, "start": r["start"][:4], "status": r["status"], "enrollment": r["enrollment"],
                    "rules_modeled": "; ".join(used) or "none of the paper's rules",
                    "modeled_eligible_low_pct": round(100 * lo), "modeled_eligible_high_pct": round(100 * hi),
                    "further_rules_not_modeled": "; ".join(not_modeled),
                    "url": f"https://clinicaltrials.gov/study/{n}"})
    out.sort(key=lambda x: x["modeled_eligible_low_pct"])
    with open(HERE / "out" / "modeled_yields.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)
    for o in out:
        print(f'{o["nct"]} {o["start"]:4} {o["status"][:10]:10} {o["modeled_eligible_low_pct"]:3}-{o["modeled_eligible_high_pct"]:3}%  {o["rules_modeled"]}')
    lows = sorted(o["modeled_eligible_low_pct"] for o in out)
    highs = sorted(o["modeled_eligible_high_pct"] for o in out)
    print("trials:", len(out), "| median low", lows[len(lows) // 2], "| median high", highs[len(highs) // 2],
          "| low <= 25%:", sum(x <= 25 for x in lows), "| high <= 50%:", sum(x <= 50 for x in highs))


if __name__ == "__main__":
    main()
