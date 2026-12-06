import re, sys, glob, os, csv, json
base = sys.argv[1]
DOC = re.compile(r"documented|documentation|medical record|health record|diagnos|\bICD|U09|code|referr|clinic\b|clinic |self[- ]report|questionnaire|score|criteria|meet|verified|confirmed", re.I)
OVL = re.compile(r"\bPOTS\b|postural (?:orthostatic )?tachycardia|dysautonomia|orthostatic intolerance|mast cell|\bMCAS\b|ehlers|\bEDS\b|hypermobil|fibromyalgia|chronic fatigue|ME/CFS|myalgic|long[- ]covid|post[- ]covid|\bPASC\b|post-acute sequelae|\blyme\b", re.I)
rows = list(csv.DictReader(open(base + "/out/diagnosis_label_rules_coded.csv", encoding="utf-8")))
out = {}
for r in rows:
    p = os.path.join(base, "out", "criteria", r["nct"] + ".txt")
    txt = open(p, encoding="utf-8").read(); head, body = txt.split("\n", 1)
    m = re.search(r"exclusion criteria\s*:?", body, re.I)
    inc, exc = (body[:m.start()], body[m.end():]) if m else (body, "")
    want_inc = any(r[k] == "1" for k in ["requires_prior_clinician_or_record_diagnosis","requires_diagnosis_code","requires_patient_of_or_referral_to_named_clinic","accepts_self_report_route"])
    want_exc = any(r[k] == "1" for k in ["excludes_related_label_any_time","excludes_related_label_before_infection_only"])
    il = [l.strip() for l in inc.splitlines() if l.strip() and DOC.search(l)] if want_inc else []
    el = [l.strip() for l in exc.splitlines() if l.strip() and OVL.search(l)] if want_exc else []
    out[r["nct"]] = {"inc": il, "exc": el, "n_chars": sum(map(len, il + el))}
json.dump(out, open(base + "/out/diagnosis_label_rule_text.json", "w", encoding="utf-8"), indent=1)
empty = [k for k, v in out.items() if (not v["inc"] and any(rows[i]["nct"]==k for i in range(len(rows))))]
print("trials", len(out))
for r in rows:
    v = out[r["nct"]]
    wi = any(r[k]=="1" for k in ["requires_prior_clinician_or_record_diagnosis","requires_diagnosis_code","requires_patient_of_or_referral_to_named_clinic","accepts_self_report_route"])
    we = any(r[k]=="1" for k in ["excludes_related_label_any_time","excludes_related_label_before_infection_only"])
    if (wi and not v["inc"]) or (we and not v["exc"]): print("MISSING", r["nct"], wi, len(v["inc"]), we, len(v["exc"]))
print("max chars", max(v["n_chars"] for v in out.values()))
