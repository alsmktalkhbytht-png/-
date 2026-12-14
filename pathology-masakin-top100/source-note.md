# How the hundred were chosen — pathology-masakin-top100

Input: the parsed bank of `pathology-masakin-web/questions.json` — all 216 MCQ of
«صمونة المساكين» (Pathology, lectures 1–5, د. حامد خليل التميمي, fourth stage).

**Twenty from each lecture, 100 in all.** The whole file was read question by question and
each one weighed on four things: does it carry a definition the lecture is built on, a named
number the examiner can ask for, a classification, or a pair of ideas the paper deliberately
confuses? Questions that only repeat another one, or that test a detail the lecture mentions
once in passing, were left out.

| Lecture | Kept | From | What the twenty cover |
|---|---|---|---|
| 1 — Lung structure & atelectasis | 20 | 30 | lobes and bronchi, the alveolar wall, type I/II pneumocytes, pores of Kohn, the definition of atelectasis and its three forms, which one is irreversible |
| 2 — ALI, ARDS & emphysema | 20 | 32 | the ALI definition and what excludes it, DAD, direct vs indirect injury, newborn RDS, 72 hours, 60→40%, the emphysema definition, acinus and lobule, which types obstruct, the PFT pattern |
| 3 — Chronic bronchitis & asthma | 20 | 50 | mucus hypersecretion, smoking, the Reid index and its normal 0.4, the 3-months-in-2-years rule, blue bloaters; the asthma definition, reversibility, eosinophils, atopy, TH2, IL-4 / IL-5 / IL-13, the two phases, 5q |
| 4 — Lung cancer | 20 | 50 | 95% carcinomas, hamartoma and the coin lesion, SCLC vs NSCLC, ~15%, the three cells of origin, 3p early vs TP53/KRAS late, the risk numbers 2 / 5 / 60, P-450, the squamous sequence |
| 5 — Glomerular diseases | 20 | 54 | the renal corpuscle, podocytes and foot processes, primary vs secondary, Bright and Berger, Goodpasture and HSP, the diagnostic biopsy, IgA nephropathy as the commonest GN, nephritic vs nephrotic, 65% in children and 40% in adults, small contracted kidneys |

Nothing is rewritten. Every stem, option and answer is the file's own English, verbatim; the
Arabic is a translation added by BIOS, and under each question a BIOS line says in one
sentence why it is worth memorising and gives its number in the original file (`Qn`).

The same hundred are flagged `top` in `pathology-masakin-web/questions.json`, which is where
the site's «أهم 20» set, filter and exam pool come from — one list, two outputs.

Build: `python3 -I BIOS-Obsidian/tools/scripts/pathtop/build.py`
(the choice lives in `pathweb/data.py` as `TOP20`, the Arabic in `pathtop/ar.py`).
