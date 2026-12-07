"""Blind person check of the self-completion and reading codes (SELF_COMPLETE_RULES.md).
One rule line and one plain question per row; the AI's answers go to a separate key file.
Run: python -I make_selfcomplete_check.py"""
import csv, random, re, pathlib
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation

here = pathlib.Path(__file__).resolve().parent; out = here / "out"
random.seed(20261207)
rows = list(csv.DictReader(open(out / "self_complete_rules_coded.csv", encoding="utf-8")))

def clean(l):
    l = re.sub(r"^\s*(\*|\d+\\?\.)\s*", "", l).replace("\\<", "<").replace("\\>", ">").replace("\\[", "[").replace("\\]", "]").strip()
    return re.sub(r"^[^A-Za-z0-9<>(\[]+", "", l)

def one_per_trial(pool, n, used):
    by = {}
    for r in pool:
        if r["nct"] not in used: by.setdefault(r["nct"], []).append(r)
    ts = sorted(by); random.shuffle(ts)
    picked = [random.choice(by[t]) for t in ts[:n]]
    used.update(r["nct"] for r in picked)
    return picked

Q_SELF = ("Does this rule shut out someone who cannot fill in the questionnaires, surveys or assessments "
          "on their own? (Count it only if it is about being able. A rule that is only about being willing, "
          "only about knowing a named language, or only about using a phone or computer does not count.)")
Q_READ = ("Does this rule require the person to be able to read or write, or shut out someone with a reading "
          "difficulty, without naming a language? (A rule that names a language, such as \"read English\", does not count.)")

FORMS = re.compile(r"questionnaire|survey|assessment|\bforms?\b|diar", re.I)
READ = re.compile(r"read|literat|writ", re.I)
used = set(); items = []
for pool, n, q, ai in (
    ([r for r in rows if r["code"] == "Q"], 10, Q_SELF, "Yes"),
    ([r for r in rows if r["code"] in ("W", "L", "D") and FORMS.search(r["rule"])], 4, Q_SELF, "No"),
    ([r for r in rows if r["code"] == "R"], 4, Q_READ, "Yes"),
    ([r for r in rows if r["code"] == "L" and READ.search(r["rule"])], 2, Q_READ, "No"),
):
    for r in one_per_trial(pool, n, used):
        items.append(dict(trial=r["nct"], tag=r["section"], text=clean(r["rule"]), q=q, ai=ai, code=r["code"], line=r["line"]))
random.shuffle(items)  # mix Yes and No rows so the order gives nothing away

TAGS = {"Inclusion": "Must have this to join", "Exclusion": "Cannot join if this applies", "?": "Rule (section unclear)"}
F = Font(name="Arial", size=11); B = Font(name="Arial", size=11, bold=True)
thin = Side(style="thin", color="808080"); bd = Border(left=thin, right=thin, top=thin, bottom=thin)
wb = Workbook(); ws = wb.active; ws.title = "Questionnaires and reading"
ws.append(["Each row is one rule from a registered trial and one question about it. Read the rule, then pick Yes, No or "
           "Not sure in the column \"Your answer\" (click the cell; a list appears). A comment is optional. You do not "
           "need to know the trial. About 30 seconds a row. Two kinds of question are mixed; read each row's question."])
ws.append([])
ws.append(["#", "Trial", "Kind of rule", "Rule (as written in the registry)", "Question", "Your answer", "Comment (optional)"])
dv = DataValidation(type="list", formula1='"Yes,No,Not sure"', allow_blank=True); ws.add_data_validation(dv)
key = []
for i, it in enumerate(items, 1):
    ws.append([i, it["trial"], TAGS.get(it["tag"], TAGS["?"]), it["text"], it["q"], "", ""])
    dv.add(f"F{ws.max_row}")
    key.append(dict(n=i, trial=it["trial"], question=("self-completion" if it["q"] == Q_SELF else "reading"),
                    ai_answer=it["ai"], ai_code=it["code"], coded_line=it["line"], rule=it["text"]))
for c, w in zip("ABCDEFG", [4, 13, 16, 60, 46, 22, 28]): ws.column_dimensions[c].width = w
for row in ws.iter_rows():
    for c in row:
        c.font = F; c.alignment = Alignment(wrap_text=True, vertical="top")
        if c.row >= 3: c.border = bd
for c in ws[3]: c.font = B
ws.merge_cells("A1:G1"); ws.row_dimensions[1].height = 62; ws.freeze_panes = "A4"
xl = out / "SELFCOMPLETE_CHECK_one_question_per_row.xlsx"; wb.save(xl)
with open(out / "selfcomplete_check_AI_ANSWERS_key.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(key[0])); w.writeheader(); w.writerows(key)
from collections import Counter
print(xl.name, len(items), Counter((k["question"], k["ai_answer"]) for k in key))
