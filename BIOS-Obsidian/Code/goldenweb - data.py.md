---
source: BIOS-Obsidian/tools/scripts/goldenweb/data.py
handouts: [clinimm-golden-web]
saved: 2026-12-08
tags: [bios, code, web]
---
# data.py — بناء مجموعة أسئلة الصمونة الذهبية (67 لد. عبير + 10 عملي)

```python
# -*- coding: utf-8 -*-
"""Build the merged question set for the Clinical Immunology web bank.

Sources
  1. Dr. Abeer Maulan's own exam file  — 67 MCQ parsed from the Golden Loaf PDF
     (exam 1: Q1-30, exam 2: Q31-60, exam 3 practical: Q61-67).
  2. The 2024 practical exam paper (form Q B) — 10 MCQ, built earlier in
     /home/user/-/clinimm-exam-practical/lecture.json.
The 2024 candidate questions and the lecture-MCQ file are deliberately dropped.
Theory comes first, practical last; every stem, option and answer is verbatim.
"""
import json, os, re, sys

ABEER = "/tmp/claude-0/-home-user-bios-repo/bbbdedfa-3c9f-5150-ab3b-e66c0ade12b5/scratchpad/abeer/abeer.json"
PRACT = "/home/user/-/clinimm-exam-practical/lecture.json"
OUT   = "/home/user/-/clinimm-golden-web/questions.json"

TOPIC = {}
for n in range(1, 6):   TOPIC[n] = "RA"
for n in range(6, 11):  TOPIC[n] = "SLE"
for n in range(11, 16): TOPIC[n] = "AS"
for n in (16, 17):      TOPIC[n] = "Behcet"
for n in range(18, 21): TOPIC[n] = "PsA"
for n in range(21, 24): TOPIC[n] = "Sjogren"
for n in range(24, 31): TOPIC[n] = "Celiac"
for n in range(31, 37): TOPIC[n] = "RA"
for n in range(37, 42): TOPIC[n] = "SLE"
for n in (42, 43, 44, 45, 47): TOPIC[n] = "AS"
TOPIC[46] = "Behcet"
for n in (48, 49, 50): TOPIC[n] = "PsA"
for n in range(51, 55): TOPIC[n] = "Sjogren"
for n in range(55, 61): TOPIC[n] = "Celiac"
TOPIC[61] = "SLE"; TOPIC[62] = "RA"; TOPIC[63] = "RA"; TOPIC[64] = "PsA"
TOPIC[65] = "Celiac"; TOPIC[66] = "Celiac"; TOPIC[67] = "Celiac"

PRACT_TOPIC = ["Celiac", "Celiac", "Celiac", "SLE", "Sjogren", "RA", "SLE", "Celiac", "Sjogren", "Technique"]

PAPERS = {
    "e1": dict(id="e1", part="theory", title="Exam 1",
               full="Clinical immunology, 21 November 2023",
               note="Dr. Abeer Maulan's own paper. 30 questions."),
    "e2": dict(id="e2", part="theory", title="Exam 2",
               full="First exam, clinical immunology, November 2023 (year 2023-2024)",
               note="The same course, the earlier sitting. 30 questions; many repeat exam 1 with new wording."),
    "e3": dict(id="e3", part="practical", title="Exam 3",
               full="Practical immunology, 6 May 2024",
               note="From Dr. Abeer's file, the questions that were not crossed out. Five options each."),
    "qb": dict(id="qb", part="practical", title="Practical exam Q B",
               full="Practical paper, form Q B (photographed exam paper)",
               note="The ten practical questions with the answers circled on the paper. Form Q A carries the same ten in another order."),
}

FLAG = re.compile(r"spell|prints the word|writes “|writes \"|typo", re.I)

def md(s):
    """keep **bold**, `code` and the curly quotes; collapse whitespace"""
    return re.sub(r"\s+", " ", s or "").strip()

def main():
    out = []
    ab = json.load(open(ABEER, encoding="utf-8"))
    for q in ab:
        n = q["n"]
        paper = "e1" if n <= 30 else ("e2" if n <= 60 else "e3")
        opts = [[k, md(v)] for k, v in sorted(q["opts"].items())]
        out.append(dict(
            id="A%02d" % n, paper=paper, n=n, topic=TOPIC[n],
            stem=md(q["stem"]), options=opts, answer=q["ans"],
            note=md(q["note"]), asprinted=bool(FLAG.search(q["note"] or "")),
        ))

    pr = json.load(open(PRACT, encoding="utf-8"))["questions"]["mcq"]
    for i, q in enumerate(pr):
        letters = "ABCDE"
        opts = [[letters[j], md(o[0])] for j, o in enumerate(q["options"])]
        note = md(q.get("note_en", ""))
        out.append(dict(
            id="B%02d" % (i + 1), paper="qb", n=i + 1, topic=PRACT_TOPIC[i],
            stem=md(q["en"]), options=opts, answer=q["answer"].upper(),
            note=note, asprinted=bool(FLAG.search(note)),
        ))

    order = {"e1": 0, "e2": 1, "e3": 2, "qb": 3}
    out.sort(key=lambda q: (order[q["paper"]], q["n"]))
    for i, q in enumerate(out, 1):
        q["seq"] = i

    data = dict(papers=[PAPERS[k] for k in ("e1", "e2", "e3", "qb")], questions=out)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(data, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("questions:", len(out),
          "| theory:", sum(1 for q in out if PAPERS[q["paper"]]["part"] == "theory"),
          "| practical:", sum(1 for q in out if PAPERS[q["paper"]]["part"] == "practical"),
          "| notes:", sum(1 for q in out if q["note"]),
          "->", OUT)

if __name__ == "__main__":
    main()
```
