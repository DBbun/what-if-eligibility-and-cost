"""Pilot: eligibility rules of registered interventional trials for persistent Lyme,
Long COVID and ME/CFS (ClinicalTrials.gov API v2, public data), flagged for the rule types
that the checked papers give numbers for.

Run: python -I eligibility_pilot.py
Standard library only. Writes to out/ next to this script.

Flags are a keyword screen of the registry text; a hand check of a sample follows
(KEYWORD_SCREEN_CHECK.md). Numbers attached to flags come from Johnson et al., Healthcare 2025;13(1):20
(persistent Lyme registry, self-reported); they are MODELED shares for that registry, not
predictions for any trial.
"""
import csv, datetime, json, pathlib, re, time, urllib.parse, urllib.request

API = "https://clinicaltrials.gov/api/v2/studies"
OUT = pathlib.Path(__file__).resolve().parent / "out"
OUT.mkdir(exist_ok=True)

GROUPS = {
    "Lyme": '"Lyme disease" OR "Lyme borreliosis" OR "post-treatment Lyme" OR PTLDS OR "chronic Lyme" OR "persistent Lyme"',
    "Long COVID": '"long COVID" OR "post-acute COVID-19 syndrome" OR "post-COVID condition" OR PASC OR "post-COVID-19 condition"',
    "ME/CFS": '"myalgic encephalomyelitis" OR "chronic fatigue syndrome" OR ME/CFS OR "systemic exertion intolerance"',
}
START_FROM = {"Lyme": "1990-01-01", "Long COVID": "2020-01-01", "ME/CFS": "2015-01-01"}

# Rule types. Each: (name, applies to groups, section, regex). Section E = exclusion text, I = inclusion text.
RULES = [
    ("excl_coinfection", {"Lyme"}, "E",
     r"co-?infection|babesi|anaplasm|ehrlichi|bartonell|other tick[- ]borne"),
    ("excl_cfs_fms", {"Lyme", "Long COVID"}, "E",
     r"chronic fatigue syndrome|myalgic encephalomyelitis|\bME/CFS\b|\bCFS\b|fibromyalgia|\bFMS\b"),
    ("excl_psychiatric", {"Lyme", "Long COVID", "ME/CFS"}, "E",
     r"psychiatr|depress|anxiety|bipolar|schizo|psychos|mental (illness|disorder|health condition)|post-?traumatic stress|\bPTSD\b|somatoform|somatic symptom"),
    ("req_rash_or_serology", {"Lyme"}, "I",
     r"erythema migrans|\bEM\b|rash|western blot|immunoblot|serolog|ELISA|EIA|C6|two-tier|seropositiv|CDC (surveillance )?case definition"),
    ("req_positive_covid_test", {"Long COVID"}, "I",
     r"(positive|confirmed|documented)[^.;]{0,60}(PCR|antigen|test|SARS-CoV-2|COVID)|(PCR|antigen|laboratory)[- ]confirmed|serolog"),
    ("req_diagnosis_code_or_clinic", {"Long COVID"}, "I",
     r"U09\.9|ICD-?10|diagnos[a-z]+ (of|with) (long COVID|PASC|post-COVID)|post-COVID (clinic|care)"),
    ("exercise_or_walk_test", {"Lyme", "Long COVID", "ME/CFS"}, "IE+",
     r"cardiopulmonary exercise|\bCPET\b|VO2|treadmill|cycle ergomet|bicycle ergomet|6[- ]?minute walk|six[- ]minute walk|\b6MWT\b|sit[- ]to[- ]stand|exercise (test|capacity|tolerance)"),
    ("excl_bedbound_or_severe", {"Lyme", "Long COVID", "ME/CFS"}, "E",
     r"bed-?bound|housebound|wheelchair|unable to (walk|attend|travel|come)|severe(ly)? (ill|disabled)|very severe|non-?ambulatory"),
]


def fetch(query):
    rows, token = [], None
    while True:
        params = {"query.cond": query, "filter.advanced": "AREA[StudyType]INTERVENTIONAL",
                  "pageSize": 200, "format": "json"}
        if token:
            params["pageToken"] = token
        url = API + "?" + urllib.parse.urlencode(params)
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "research-script"}), timeout=60) as r:
            d = json.load(r)
        rows += d.get("studies", [])
        token = d.get("nextPageToken")
        if not token:
            return rows
        time.sleep(0.3)


def split_criteria(text):
    """Return (inclusion, exclusion) text. Falls back to whole text in inclusion if no split found."""
    t = text or ""
    m = re.search(r"exclusion criteria\s*:?", t, flags=re.I)
    if not m:
        return t, ""
    return t[: m.start()], t[m.end():]


def snippet(rx, text):
    m = re.search(rx, text, flags=re.I)
    if not m:
        return ""
    a, b = max(0, m.start() - 70), min(len(text), m.end() + 70)
    return re.sub(r"\s+", " ", text[a:b]).strip()


def main():
    out, seen = [], {}
    for group, q in GROUPS.items():
        got = fetch(q)
        print(f"{group}: {len(got)} interventional records from the API")
        for s in got:
            ps = s["protocolSection"]
            nct = ps["identificationModule"]["nctId"]
            start = ps.get("statusModule", {}).get("startDateStruct", {}).get("date", "")
            if start and start < START_FROM[group][: len(start)]:
                continue
            conds = "; ".join(ps.get("conditionsModule", {}).get("conditions", []))
            title = ps["identificationModule"].get("briefTitle", "")
            # Keep Lyme trials only if they are about persistent / post-treatment illness, not vaccines or acute treatment.
            if group == "Lyme":
                blob = (title + " " + conds + " " + ps.get("descriptionModule", {}).get("briefSummary", "")).lower()
                if not re.search(r"persist|post-?treatment|chronic|ptlds|prolonged|long-?term symptoms|late", blob):
                    continue
            elig = ps.get("eligibilityModule", {})
            text = elig.get("eligibilityCriteria", "")
            inc, exc = split_criteria(text)
            row = {
                "group": group, "nct": nct, "title": title, "conditions": conds,
                "status": ps.get("statusModule", {}).get("overallStatus", ""), "start": start,
                "phase": "; ".join(ps.get("designModule", {}).get("phases", []) or []),
                "enrollment": (ps.get("designModule", {}).get("enrollmentInfo", {}) or {}).get("count", ""),
                "sponsor": ps.get("sponsorCollaboratorsModule", {}).get("leadSponsor", {}).get("name", ""),
                "min_age": elig.get("minimumAge", ""), "max_age": elig.get("maximumAge", ""),
                "criteria_chars": len(text), "has_exclusion_section": bool(exc),
                "url": f"https://clinicaltrials.gov/study/{nct}",
            }
            outcomes = json.dumps(ps.get("outcomesModule", {}))
            for name, groups, sec, rx in RULES:
                if group not in groups:
                    row[name] = ""
                    row[name + "_text"] = ""
                    continue
                where = {"E": exc, "I": inc, "IE+": text + " " + outcomes}[sec]
                sn = snippet(rx, where)
                row[name] = int(bool(sn))
                row[name + "_text"] = sn
            if nct in seen:  # same trial in two groups: keep first, note the other
                seen[nct]["also_in"] = (seen[nct].get("also_in", "") + " " + group).strip()
                continue
            row["also_in"] = ""
            seen[nct] = row
            out.append(row)
            (OUT / "criteria").mkdir(exist_ok=True)
            (OUT / "criteria" / f"{nct}.txt").write_text(f"{nct} | {group} | {title}\n\n{text}\n", encoding="utf-8")

    fields = list(out[0].keys())
    if "also_in" in fields:
        fields.remove("also_in")
    fields.append("also_in")
    with open(OUT / "trials_flags.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(out)

    # Summary: share of trials per group with each flag (keyword screen; see KEYWORD_SCREEN_CHECK.md).
    with open(OUT / "summary.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["group", "rule", "trials_flagged", "trials_in_group", "percent"])
        for group in GROUPS:
            g = [r for r in out if r["group"] == group]
            for name, groups, _, _ in RULES:
                if group not in groups or not g:
                    continue
                k = sum(1 for r in g if r[name] == 1)
                w.writerow([group, name, k, len(g), round(100 * k / len(g), 1)])
    (OUT / "run_info.txt").write_text(
        f"Pulled {datetime.datetime.now():%Y-%m-%d %H:%M} from {API} (interventional studies only)\n"
        f"Trials kept: {len(out)}\nStart-date floors: {json.dumps(START_FROM)}\nQueries: {json.dumps(GROUPS, indent=1)}\n",
        encoding="utf-8")
    for group in GROUPS:
        print(group, sum(1 for r in out if r["group"] == group), "trials kept")


if __name__ == "__main__":
    main()
