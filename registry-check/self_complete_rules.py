"""Find eligibility rules about completing questionnaires, diaries or forms oneself
(and reading or literacy rules) in the 610 pilot trials, for hand coding.
Run: python -I self_complete_rules.py
Writes out/self_complete_matched_lines.csv (one row per matching rule line)."""
import csv, pathlib, re

here = pathlib.Path(__file__).resolve().parent
crit = here / 'out' / 'criteria'
OUT = here / 'out' / 'self_complete_matched_lines.csv'

PAT = re.compile(
    r"(complet|fill|answer|respond|perform|participat|undertak|do)\w*\b.{0,60}"
    r"(questionnaire|survey|diar|e-?diar|log\b|logs\b|form\b|forms\b|scale|assessment|PROs?\b|patient.reported|outcome measure|tests?\b|tasks?\b)"
    r"|(questionnaire|survey|diar|assessment)\w*.{0,40}(complet|fill|independen|without (help|assistance))"
    r"|self-?administ|self-?complet|independently"
    r"|\b(il)?litera|able to read|ability to read|read and (write|understand)|reading"
    r"|cognitive\w*.{0,80}(complet|questionnaire|assessment|participat|comply|understand)",
    re.I)

rows = []
for f in sorted(crit.glob('*.txt')):
    text = f.read_text(encoding='utf-8', errors='replace')
    head, _, body = text.partition('\n')
    nct, cond, title = (p.strip() for p in (head.split('|') + ['', ''])[:3])
    section = ''
    for line in body.splitlines():
        s = line.strip()
        if not s:
            continue
        low = s.lower()
        if low.startswith('inclusion criteria'):
            section = 'Inclusion'; continue
        if low.startswith('exclusion criteria'):
            section = 'Exclusion'; continue
        if PAT.search(s):
            rows.append({'nct': nct, 'condition': cond, 'section': section or '?',
                         'rule': re.sub(r'\s+', ' ', s)[:600]})

with OUT.open('w', newline='', encoding='utf-8') as fh:
    w = csv.DictWriter(fh, fieldnames=['nct', 'condition', 'section', 'rule'])
    w.writeheader(); w.writerows(rows)
print(len(rows), 'lines in', len({r['nct'] for r in rows}), 'trials ->', OUT.name)
