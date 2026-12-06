# Check of the keyword screen against full-record AI coding (Long COVID and ME/CFS), 2026-12-03

**Sample.** A random sample (seed 20261203) of 40 Long COVID trials and 30 ME/CFS trials, taken from `out/trials_flags.csv` and listed in `out/hand_sample_lc_me.csv`.

**Coding.** A separate Claude agent (claude-opus-5-5) coded every record blind: it read the full eligibility text and did not see the keyword flags. Every code of 1 or "unclear" carries a word-for-word quote, and a script checked each quote against its source. The codes are in `CODED_FULL_LC_ME.csv`.

**Off-topic records.** 11 of the 70 records are not about the target condition. One is in the Long COVID set. Ten are in the ME/CFS set: bodily distress, lymphoma survivors, post-ICU, fibromyalgia-led and mixed imaging studies. Because the registry search pulls these in, the keyword denominators overstate the number of on-topic trials, by about a third for ME/CFS. The rates below count on-topic trials only: 39 Long COVID and 20 ME/CFS.

## Keyword screen vs hand codes (records coded "unclear" left out)

| Rule | Long COVID agreement | ME/CFS agreement | Use the keyword % ? |
|---|---|---|---|
| Excludes ME/CFS or fibromyalgia | 100% (6 of 6 found, no false hits) | n/a | Yes |
| Excludes psychiatric conditions | 89% (misses 4 of 24; no false hits) | 96% | Only as a lower bound |
| Requires a positive COVID test | 82% (3 false hits, 3 misses) | n/a | No; use the hand sample |
| Requires Long COVID diagnosis code or clinic | 88%, but finds 0 of 3 | n/a | No |
| Exercise or walk test | 71% | 90% | No. The keyword screen also searches outcome measures, while the hand coding read only the eligibility text, so the two measure different things |
| Excludes severe, bedbound, or people unable to walk or attend | 73% (misses 10 of 10) | 64% (misses 10 of 11) | No; the keyword screen misses this almost completely |

## Hand-coded rates in on-topic trials (the figures to quote)

| Rule | Long COVID (n = 39) | ME/CFS (n = 20) |
|---|---|---|
| Excludes some psychiatric condition | 24 (62%), plus 2 unclear | 12 (60%), plus 1 unclear |
| ... of these, any psychiatric condition | 11 | 5 |
| Requires a documented positive COVID test | 11 (28%), plus 7 unclear | n/a |
| Excludes ME/CFS or fibromyalgia | 6 (15%), plus 2 unclear | n/a |
| Excludes the most severely ill, or requires the ability to walk or attend sessions | 10 (26%), plus 3 unclear | 5 (25%), plus 1 unclear |
| States an in-person or site-distance requirement | 2, plus 3 unclear | 4, plus 2 unclear |

Examples of severity rules, quoted from the registry:
- "Bedridden and in need of continuous care" (exclusion; NCT05236465).
- "Severe ME/CFS with less than 2 hours of upright activity a day" (NCT05273372).
- "Must be able to sit two hours and do homework tasks" (NCT04151693).
- "able to walk for six minutes" (NCT05289128).
- "Physical illnesses that do not allow attendance at the sessions" (NCT06492590).

## Limits

- **Small samples.** With 39 and 20 trials, a share of about 60% has a 95% interval of roughly ±15 percentage points.
- **Registry text only.** These are registry records, not full protocols, and the full protocols may contain more rules.
- **Wide severity rule.** The "severe or unable to attend" rule covers several kinds of limit: functional-class ceilings, walking requirements, attendance requirements and bedbound exclusions. The notes column of the hand codes gives each case.
- **No yields here.** None of these trials were scored against the Johnson registry. The modeled yields apply to persistent Lyme trials only; see the Lyme coding.
