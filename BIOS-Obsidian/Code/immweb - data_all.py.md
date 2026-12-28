---
source: BIOS-Obsidian/tools/scripts/immweb/data_all.py
handouts: [clinimm-all-web]
saved: 2026-12-28
tags: [bios, code]
---
# data_all.py

يدمج الـ254 مع الـ165 في `questions.json` واحد: 419 سؤالًا، 201 بشرح، 165 بعربيّ.

> حدّ العمود يُقرَّر بموضع بداية الحقل لا بمحتواه: الإنكليزي يبدأ بين 0 و11،
> والعربي من 41 فصاعدًا. والقطع عند أول حرف عربي لا يكفي، لأن اللاتيني المقتبَس
> داخل العربية يعود مقلوبًا قبله.

Handouts: [[06 فهرس الملازم#clinimm-all-web|clinimm-all-web]]

```python
# -*- coding: utf-8 -*-
"""questions.json for the whole clinical-immunology web bank — all 419 questions.

Two sources, because the two halves of the printed file have two different origins:

* 254 from «الصمونة الذهبية» (lectures 1-6), read out of its PDF by golden.py.
  English only, and an explanation on the 36 that carry a BIOS note in print.
* 165 from the highlighted bank (lectures 6-16), read from its reviewed lecture.json.
  English and Arabic, and an explanation on every one.

So the site is honest about what it has: every question shows its key, 201 of the 419
also say why, and 165 carry their Arabic. Nothing is written here to fill a gap.
"""
import io
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/user/-"
GOLD = os.path.join(REPO, ".build/golden.json")
HIGH = os.path.join(REPO, "clinimm-lec6-16-highlighted-mcq/lecture.json")
OUT = os.path.join(REPO, "clinimm-all-web/questions.json")
LETTERS = "ABCDE"

PAPERS = [("P1", "امتحانات د. عبير", "من ملف د. عبير — امتحانات", "Dr. Abeer's exams"),
          ("P2", "المحاضرات 2-6", "أسئلة المحاضرات 2-6 — من الملزمة", "Lecture MCQs, lectures 2-6"),
          ("P3", "مرشّحات 2024", "مرشّحات 2024 — المحاضرات 1-6", "Candidate questions 2024")]
LECTURES = [
    ("L6", "المحاضرة 6", "الداء البطني وفقر الدم الخبيث", "Celiac Disease and Pernicious Anemia",
     ["Celiac Disease - Serology and Genetic Testing", "Pernicious Anemia"]),
    ("L7", "المحاضرة 7", "داء الأمعاء الالتهابي والتهاب المعدة بالملوية",
     "Inflammatory Bowel Disease and Helicobacter pylori Gastritis",
     ["Lecture 7 - Inflammatory Bowel Disease: Crohn's Disease",
      "Ulcerative Colitis and the Crohn's / UC Comparison",
      "Helicobacter pylori Gastritis and MALT Lymphoma"]),
    ("L8", "المحاضرة 8", "التهاب الكبد المناعي الذاتي", "Autoimmune Hepatitis",
     ["Lecture 8 - Autoimmune Hepatitis"]),
    ("L9", "المحاضرة 9", "تشمّع الصفراء الأولي", "Primary Biliary Cirrhosis",
     ["Lecture 9 - Primary Biliary Cirrhosis"]),
    ("L1011", "المحاضرتان 10-11", "أمراض الكلى — الكلائية مقابل الكلوية",
     "Renal Diseases - Nephrotic versus Nephritic",
     ["Lectures 10-11 - Renal Diseases: Nephrotic versus Nephritic"]),
    ("L1213", "المحاضرتان 12-13", "التهاب الكبيبات الغشائي", "Membranous Glomerulonephritis",
     ["Lectures 12-13 - Membranous Glomerulonephritis"]),
    ("L14", "المحاضرة 14", "التهاب الكبيبات التالي للعدوى", "Postinfectious Glomerulonephritis",
     ["Lecture 14 - Postinfectious Glomerulonephritis"]),
    ("L15", "المحاضرة 15", "التهاب الكلية الذئبي", "Lupus Nephritis",
     ["Lecture 15 - Lupus Nephritis"]),
    ("L16", "المحاضرة 16", "داء ضد الغشاء القاعدي الكبيبي",
     "Anti-Glomerular Basement Membrane Disease",
     ["Lecture 16 - Anti-Glomerular Basement Membrane Disease"]),
]
OWNER = {h: lid for lid, _s, _a, _e, hs in LECTURES for h in hs}


def clean(s):
    """Drop the bidi isolates the print engine needs; a browser does that job itself."""
    return re.sub(r"[\u2066-\u2069\u200e\u200f\u202a-\u202e]", "", s or "").strip()


def highlighted(n0):
    src = json.load(io.open(HIGH, encoding="utf-8"))["questions"]["mcq"]
    out, lec, topic, n = [], None, None, n0
    for it in src:
        if "topic_en" in it:
            head = it["topic_en"]
            assert head in OWNER, "a heading no lecture owns: " + head
            lec, topic = OWNER[head], clean(it.get("topic_ar", ""))
            continue
        n += 1
        key = it["answer"].strip().upper()
        opts = [[LETTERS[i], clean(o[0]), clean(o[1] if len(o) > 1 else "")]
                for i, o in enumerate(it["options"])]
        assert key in [o[0] for o in opts], "key outside the options at %d" % n
        out.append({"id": "Q%03d" % n, "n": n, "lecture": lec, "topic": topic,
                    "stem": clean(it["en"]), "stem_ar": clean(it.get("ar", "")),
                    "options": opts, "answer": key,
                    "why": clean(it.get("note_ar", "")), "why_en": clean(it.get("note_en", ""))})
    return out


def main():
    subprocess.check_call([sys.executable, "-I", os.path.join(HERE, "golden.py")])
    gold = json.load(io.open(GOLD, encoding="utf-8"))
    out = []
    for i, q in enumerate(gold, 1):
        out.append({"id": "Q%03d" % i, "n": i, "lecture": q["paper"], "topic": "",
                    "stem": q["stem"], "stem_ar": "",
                    "options": [[o[0], o[1], ""] for o in q["options"]],
                    "answer": q["answer"], "why": "", "why_en": q["why_en"]})
    out += highlighted(len(out))

    counts = {}
    for q in out:
        counts[q["lecture"]] = counts.get(q["lecture"], 0) + 1
    groups = [{"id": p, "short": s, "name_ar": a, "name_en": e, "count": counts.get(p, 0)}
              for p, s, a, e in PAPERS]
    groups += [{"id": l, "short": s, "name_ar": a, "name_en": e, "count": counts.get(l, 0)}
               for l, s, a, e, _h in LECTURES]
    assert sum(g["count"] for g in groups) == len(out) == 419, "expected 419, got %d" % len(out)
    why = sum(1 for q in out if q["why"] or q["why_en"])
    ar = sum(1 for q in out if q["stem_ar"])

    site = {
        "title": "المناعة السريرية — كل الأسئلة",
        "nm": "المناعة السريرية", "sub": "كل الأسئلة · المحاضرات 1–16",
        "eyebrow": "المرحلة الرابعة · د. عبير",
        "h1": "%d سؤال اختيار على المناعة السريرية كلها" % len(out),
        "lede": ("الصمونة الذهبية (المحاضرات 1-6) والمادة المؤشَّرة (6-16) في موقع واحد. "
                 "اختر خيارًا يبيّن لك فورًا صح لو غلط، و%d سؤال منهم يفتح معاهم شرح "
                 "يوضّح ليش هذا هو الجواب." % why),
        "meta": ["الأسئلة بالإنكليزي", "%d سؤال معاهم عربي" % ar, "تقدّمك ينحفظ تلقائيًا"],
        "tiles": [[str(len(out)), "سؤال"], [str(len(groups)), "قسم"],
                  [str(why), "شرح"], [None, "جاوبتها"]],
        "foot": ["المناعة السريرية · المرحلة الرابعة", "المحاضرات 1–16 · د. عبير"],
        "key": "bios.clinimm419.v1",
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    io.open(OUT, "w", encoding="utf-8").write(
        json.dumps({"site": site, "lectures": groups, "questions": out},
                   ensure_ascii=False, indent=1))
    print("wrote %s | %d questions | %d with an explanation | %d with Arabic" % (OUT, len(out), why, ar))
    print("  " + " ".join("%s:%d" % (g["id"], g["count"]) for g in groups))


if __name__ == "__main__":
    main()
```
