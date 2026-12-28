---
source: BIOS-Obsidian/tools/scripts/immweb/data.py
handouts: [clinimm-lec6-16-web]
saved: 2026-12-28
tags: [bios, code]
---
# immweb/data.py

يحوّل بنك المناعة 6-16 إلى `questions.json` للموقع، ومعه شرح كل سؤال المأخوذ من
`note_ar`/`note_en` التي تخفيها الملزمة المطبوعة.

> `assert` يسقط البناء إذا بقي سؤال بلا شرح، أو ظهر عنوان قسم لا تملكه محاضرة.

Handouts: [[06 فهرس الملازم#clinimm-lec6-16-web|clinimm-lec6-16-web]]

```python
# -*- coding: utf-8 -*-
"""questions.json for the clinical-immunology web bank (lectures 6-16, highlighted only).

The source is the reviewed lecture.json of clinimm-lec6-16-highlighted-mcq, which already
carries a BIOS note on every question — the two or three lines that say why the key is the
key. The print hides them (hide_notes); the site is where they belong, revealed the moment
a student picks an option.

Nothing is invented here: stem, options, key and note are copied as they stand, English
verbatim, Arabic as reviewed.
"""
import io
import json
import os
import re

SRC = "/home/user/-/clinimm-lec6-16-highlighted-mcq/lecture.json"
OUT = "/home/user/-/clinimm-lec6-16-web/questions.json"
LETTERS = "ABCD"

# lecture id -> (Arabic short, Arabic title, English title, the topic headings it owns).
# The headings are matched against the source's own topic_en, so a renamed heading fails
# loudly in the assert below instead of quietly dropping its questions.
LECTURES = [
    ("L6", "المحاضرة 6", "الداء البطني وفقر الدم الخبيث",
     "Celiac Disease and Pernicious Anemia",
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
    """Drop the bidi isolates the print engine needs; the browser does that job itself."""
    return re.sub(r"[\u2066-\u2069\u200e\u200f\u202a-\u202e]", "", s or "").strip()


def main():
    src = json.load(io.open(SRC, encoding="utf-8"))
    items = src["questions"]["mcq"]
    out, lec, topic, n = [], None, None, 0
    for it in items:
        if "topic_en" in it:                       # a section heading, not a question
            head = it["topic_en"]
            assert head in OWNER, "a heading no lecture owns: " + head
            lec, topic = OWNER[head], clean(it.get("topic_ar", ""))
            continue
        assert lec, "a question before any heading"
        n += 1
        key = it["answer"].strip().upper()
        opts = [[LETTERS[i], clean(o[0]), clean(o[1] if len(o) > 1 else "")]
                for i, o in enumerate(it["options"])]
        assert key in [o[0] for o in opts], "key outside the options at Q%d" % n
        out.append({
            "id": "Q%03d" % n, "n": n, "lecture": lec, "topic": topic,
            "stem": clean(it["en"]), "stem_ar": clean(it.get("ar", "")),
            "options": opts, "answer": key,
            "why": clean(it.get("note_ar", "")), "why_en": clean(it.get("note_en", "")),
        })

    missing = [q["id"] for q in out if not q["why"]]
    assert not missing, "questions with no explanation: %s" % missing
    counts = {}
    for q in out:
        counts[q["lecture"]] = counts.get(q["lecture"], 0) + 1
    data = {"lectures": [{"id": lid, "short": s, "name_ar": a, "name_en": e,
                          "count": counts.get(lid, 0)} for lid, s, a, e, _h in LECTURES],
            "questions": out}
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    io.open(OUT, "w", encoding="utf-8").write(
        json.dumps(data, ensure_ascii=False, indent=1))
    print("wrote", OUT, "|", len(out), "questions |",
          " ".join("%s:%d" % (lid, counts.get(lid, 0)) for lid, *_ in LECTURES))


if __name__ == "__main__":
    main()
```
