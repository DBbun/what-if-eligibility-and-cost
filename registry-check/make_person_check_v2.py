"""Blind person check, v2: one rule line and one plain question per row; AI answers kept in a separate key file.
Run: python -I make_person_check_v2.py"""
import csv, json, random, re, pathlib
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
here = pathlib.Path(__file__).resolve().parent; out = here / "out"
random.seed(20261206)
def good(l): l = l.strip(" *-0123456789.\\"); return len(l) > 15 and not l.endswith(":")
def clean(l):
    l = re.sub(r"^\s*(\*|\d+\\?\.)\s*", "", l).replace("\\<", "<").replace("\\>", ">").strip()
    return re.sub(r"^[^A-Za-z0-9<>(\[]+", "", l)  # drop leading bullets or symbols

# ---- housing/device scan: lines per trial with INC/EXC tag
H = {}; cur = None
for ln in open(out / "housing_device_matched_lines.txt", encoding="utf-8"):
    m = re.match(r"## (NCT\d+)", ln)
    if m: cur = m.group(1); H[cur] = []; continue
    m = re.match(r"\s*(INC|EXC|\?) \| (.*)", ln)
    if cur and m and good(m.group(2)): H[cur].append((m.group(1), clean(m.group(2))))
hc = {r["nct"]: r for r in csv.DictReader(open(out / "housing_device_rules_coded.csv", encoding="utf-8"))}
DEV = re.compile(r"phone|smartphone|computer|internet|tablet|device|e-?mail|wi-?fi|laptop|web|online|app\b|video", re.I)
SKL = re.compile(r"abl|competen|literate|literacy|skill|familiar|comfortable|proficien|capable|use", re.I)
Q_DEV = "Does this rule require the person to have their own phone, computer, tablet or internet access?"
Q_SKL = "Does this rule require skill in using a phone, computer or the internet?"
def pick(pool, n): return random.sample(pool, min(n, len(pool)))
hitems = []
yes_dev = [(t, l) for t, r in hc.items() if r["requires_own_device_or_internet"] == "1" for l in H.get(t, []) if DEV.search(l[1])]
no_dev = [(t, l) for t, r in hc.items() if r["requires_own_device_or_internet"] == "0" for l in H.get(t, [])]
yes_skl = [(t, l) for t, r in hc.items() if r["requires_tech_skill"] == "1" for l in H.get(t, []) if SKL.search(l[1])]
no_skl = [(t, l) for t, r in hc.items() if r["requires_tech_skill"] == "0" for l in H.get(t, []) if DEV.search(l[1])]
def one_per_trial(pool, score=None):
    """One line per trial, trials in random order; within a trial, the line that best fits the question."""
    by = {}
    for t, l in pool: by.setdefault(t, []).append(l)
    ts = sorted(by); random.shuffle(ts)
    return [(t, max(by[t], key=score) if score else random.choice(by[t])) for t in ts]
for pool, n, q, ai in ((yes_dev, 10, Q_DEV, "Yes"), (no_dev, 4, Q_DEV, "No"), (yes_skl, 4, Q_SKL, "Yes"), (no_skl, 2, Q_SKL, "No")):
    for t, (tag, line) in one_per_trial(pool)[:n]: hitems.append(dict(trial=t, tag=tag, text=line, q=q, ai=ai))

# ---- diagnosis scan: inclusion and exclusion lines per trial
D = json.load(open(out / "diagnosis_label_rule_text.json", encoding="utf-8"))
dc = {r["nct"]: r for r in csv.DictReader(open(out / "diagnosis_label_rules_coded.csv", encoding="utf-8"))}
ok = lambda l: good(l) and not re.match(r"\W*(inclusion criteria|a study participant will be eligible)", l, re.I)
inc = {t: [clean(l) for l in v["inc"] if ok(l)] for t, v in D.items()}
exc = {t: [clean(l) for l in v["exc"] if ok(l)] for t, v in D.items()}
# inclusion lines for every coded trial, straight from the saved registry text (needed for the "No" items)
for t in dc:
    body = open(out / "criteria" / (t + ".txt"), encoding="utf-8").read().split("\n", 1)[1]
    m = re.search(r"exclusion criteria\s*:?", body, re.I)
    inc[t] = [clean(l) for l in (body[:m.start()] if m else body).splitlines() if ok(l)]
REL = re.compile(r"\bPOTS\b|postural|dysautonomia|orthostatic|mast cell|MCAS|ehlers|\bEDS\b|hypermobil|fibromyalgia|chronic fatigue|ME/CFS|myalgic|\blyme\b", re.I)
OWN = {"Long COVID": re.compile(r"$^"), "ME/CFS": re.compile(r"chronic fatigue|ME/CFS|myalgic", re.I)}
exc = {t: [l for l in v if REL.search(OWN[dc[t]["group"]].sub("", l))] for t, v in exc.items()}
PRI = re.compile(r"diagnos|documented|physician|clinician|doctor|medical record|health record|ICD|U0[89]", re.I)
CLI = re.compile(r"\bclinics?\b|referr|outpatient|recruited (from|at)|patients? (of|at|from|seen)", re.I)
ILL = re.compile(r"long[- ]?covid|PASC|post[- ]?covid|PCS|PCC|post-acute|ME/CFS|chronic fatigue|U0[89]", re.I)
TEST = re.compile(r"PCR|antigen|antibod|positive test|nucleic|swab", re.I)
def text_of(l): return l[1] if isinstance(l, tuple) else l
SCORE = {"PRI": lambda l: 2 * bool(ILL.search(text_of(l))) + bool(PRI.search(text_of(l))) - 2 * bool(TEST.search(text_of(l))),
         "CLI": lambda l: 2 * bool(CLI.search(text_of(l))) + bool(ILL.search(text_of(l))),
         "SLF": lambda l: 2 * bool(SLF.search(text_of(l))) + bool(ILL.search(text_of(l)))}
SLF = re.compile(r"self", re.I)
Q_PRI = "Does this rule require a diagnosis that someone already gave: a clinician, a medical record or a diagnosis code? (A positive COVID test alone does not count.)"
Q_CLI = "Does this rule require being a patient of, or referred by, a particular clinic or center?"
Q_SLF = "Does this rule let people qualify by their own report (self-report) instead of a diagnosis someone else gave?"
Q_EXC = "Does this rule exclude people with a related diagnosis (ME/CFS, fibromyalgia, POTS or dysautonomia, mast cell activation, Ehlers-Danlos or Lyme)? If yes, at any time, or only if it began before COVID?"
pri = lambda r: r["requires_prior_clinician_or_record_diagnosis"] == "1" or r["requires_diagnosis_code"] == "1"
pools = [
 ([(t, l) for t, r in dc.items() if pri(r) for l in inc[t] if PRI.search(l)], 5, Q_PRI, "Yes", "INC"),
 ([(t, l) for t, r in dc.items() if not pri(r) and r["requires_patient_of_or_referral_to_named_clinic"] == "0" and r["accepts_self_report_route"] == "0" for l in inc[t] if PRI.search(l)], 2, Q_PRI, "No", "INC"),
 ([(t, l) for t, r in dc.items() if r["requires_patient_of_or_referral_to_named_clinic"] == "1" for l in inc[t] if CLI.search(l)], 3, Q_CLI, "Yes", "INC"),
 ([(t, l) for t, r in dc.items() if r["requires_patient_of_or_referral_to_named_clinic"] == "0" for l in inc[t] if PRI.search(l)], 1, Q_CLI, "No", "INC"),
 ([(t, l) for t, r in dc.items() if r["accepts_self_report_route"] == "1" for l in inc[t] if SLF.search(l)], 2, Q_SLF, "Yes", "INC"),
 ([(t, l) for t, r in dc.items() if r["accepts_self_report_route"] == "0" and pri(r) for l in inc[t] if PRI.search(l)], 1, Q_SLF, "No", "INC"),
 ([(t, l) for t, r in dc.items() if r["excludes_related_label_any_time"] == "1" for l in exc[t]], 3, Q_EXC, "Yes, at any time", "EXC"),
 ([(t, l) for t, r in dc.items() if r["excludes_related_label_before_infection_only"] == "1" and r["excludes_related_label_any_time"] == "0" for l in exc[t]], 3, Q_EXC, "Yes, only if it began before COVID", "EXC"),
]
ditems, used = [], set()
QKEY = {Q_PRI: "PRI", Q_CLI: "CLI", Q_SLF: "SLF"}
for pool, n, q, ai, tag in pools:
    k = 0
    for t, l in one_per_trial(pool, SCORE.get(QKEY.get(q)) if ai.startswith("Yes") else None):
        if (t, q) in used or k >= n: continue
        used.add((t, q)); ditems.append(dict(trial=t, tag=tag, text=l, q=q, ai=ai)); k += 1

# ---- workbook
TAGS = {"INC": "Must have this to join", "EXC": "Cannot join if this applies", "?": "Rule (section unclear)"}
F = Font(name="Arial", size=11); B = Font(name="Arial", size=11, bold=True)
thin = Side(style="thin", color="808080"); bd = Border(top=thin, bottom=thin, left=thin, right=thin)
wb = Workbook(); key = []
for si, (name, items) in enumerate((("1 Devices and internet", hitems), ("2 Diagnosis rules", ditems))):
    ws = wb.active if si == 0 else wb.create_sheet(); ws.title = name
    ws.append(["Each row is one rule from a registered trial and one question about it. Read the rule, then pick Yes, No or Not sure in the column \"Your answer\" (click the cell; a list appears). A comment is optional. You do not need to know the trial. About 30 seconds a row." + (" This file has 2 tabs; the second is at the bottom left." if si == 0 else "")])
    ws.append([])
    ws.append(["#", "Trial", "Kind of rule", "Rule (as written in the registry)", "Question", "Your answer", "Comment (optional)"])
    opts = ['"Yes,No,Not sure"', '"Yes - at any time,Yes - only if before COVID,No,Not sure"']
    dvs = {o: DataValidation(type="list", formula1=o, allow_blank=True) for o in opts}
    for dv in dvs.values(): ws.add_data_validation(dv)
    for i, it in enumerate(items, 1):
        ws.append([i, it["trial"], TAGS[it["tag"]], it["text"], it["q"], "", ""])
        dvs[opts[1] if it["q"] == Q_EXC else opts[0]].add(f"F{ws.max_row}")
        key.append(dict(tab=name, n=i, trial=it["trial"], question=it["q"], ai_answer=it["ai"], rule=it["text"]))
    for c, w in zip("ABCDEFG", [4, 13, 16, 60, 42, 22, 28]): ws.column_dimensions[c].width = w
    for row in ws.iter_rows():
        for c in row:
            c.font = F; c.alignment = Alignment(wrap_text=True, vertical="top")
            if c.row >= 3: c.border = bd
    for c in ws[3]: c.font = B
    ws.merge_cells("A1:G1"); ws.row_dimensions[1].height = 48; ws.freeze_panes = "A4"
xl = out / "PERSON_CHECK_v2_one_question_per_row.xlsx"; wb.save(xl)
with open(out / "person_check_v2_AI_ANSWERS_key.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(key[0])); w.writeheader(); w.writerows(key)
print(xl, len(hitems), len(ditems))
from collections import Counter
print(Counter((k["tab"][:1], k["question"][:30], k["ai_answer"]) for k in key))
