---
source: BIOS-Obsidian/tools/scripts/immall/caption.py
handouts: [clinimm-all-merged]
saved: 2026-12-28
tags: [bios, code]
---
# immall/caption.py

يولّد كليشة النشر من الملف المبنيّ نفسه: الأعداد وأرقام الصفحات وفواصل الأشعار
تُقرأ من الـ`PDF` لا تُكتب باليد، فلا تفارق الكليشةُ الملفَ الذي تصفه.

> `قسم المحتويات يحمل كلمة` Verses `أيضًا في صفّ عدّ الأشعار، فيُستثنى بالاسم`.
> والعدد العربي يُعرَب بآخر رقمين: 3-10 جمع مجرور (9 أسئلة)، و11-99 مفرد منصوب (12 سؤالًا).

Handouts: [[06 فهرس الملازم#clinimm-all-merged|clinimm-all-merged]]

```python
# -*- coding: utf-8 -*-
"""The Telegram caption for the merged clinical-immunology file.

The user asked for a tidy, reusable caption built on each lecture's question count
(2026-12-28). Nothing here is typed by hand: the counts, the page numbers and the
poem spacing are all read back out of the finished PDF, so the caption cannot drift
from the file it describes. Re-run it after every build.

    python3 -I caption.py      # writes «كليشة النشر.md» beside the PDF and prints it

Layout note: a dotted leader does not line up in Telegram (proportional font, mixed
direction), so the fields are separated by « · » instead. Digits sit between Arabic
words on purpose — a count or a page number at the end of a line flips.
"""
import os
import re

import pymupdf as fitz

REPO = "/home/user/-"
OUT = os.path.join(REPO, "clinimm-all-merged")
PDF = os.path.join(OUT, "BIOS - مناعة سريرية - كل الأسئلة في ملف واحد.pdf")
DEST = os.path.join(OUT, "كليشة النشر.md")

# bookmark title -> the line to print. Keys are matched by their leading Arabic part.
TITLES = {
    "من ملف د. عبير": "من ملف د. عبير — امتحانات",
    "أسئلة المحاضرات 2-6": "أسئلة المحاضرات 2-6",
    "مرشّحات 2024": "مرشّحات 2024 — المحاضرات 1-6",
    "المحاضرة 6": "المحاضرة 6 · الداء البطني وفقر الدم الخبيث",
    "المحاضرة 7": "المحاضرة 7 · داء الأمعاء الالتهابي والتهاب المعدة بالملوية",
    "المحاضرة 8": "المحاضرة 8 · التهاب الكبد المناعي الذاتي",
    "المحاضرة 9": "المحاضرة 9 · تشمّع الصفراء الأوّلي",
    "المحاضرتان 10-11": "المحاضرتان 10-11 · أمراض الكلى، الكلائية مقابل الكلوية",
    "المحاضرتان 12-13": "المحاضرتان 12-13 · التهاب الكبيبات الغشائي",
    "المحاضرة 14": "المحاضرة 14 · التهاب الكبيبات التالي للعدوى",
    "المحاضرة 15": "المحاضرة 15 · التهاب الكلية الذئبي",
    "المحاضرة 16": "المحاضرة 16 · داء ضد الغشاء القاعدي الكبيبي",
}
PART1 = ("من ملف د. عبير", "أسئلة المحاضرات 2-6", "مرشّحات 2024")


def qword(n):
    """Arabic counts the counted noun by the last two digits: 3-10 take the plural
    genitive (9 أسئلة), 11-99 the singular accusative (12 سؤالًا)."""
    return "أسئلة" if 3 <= n % 100 <= 10 else "سؤالًا"


def is_cover(page):
    return "INSTRUCTOR" in page.get_text().replace(" ", "").replace("\n", "")


def read(doc):
    """[(key, line, questions, first printed page)] in file order, plus the totals."""
    printed, n = {}, 0
    for i, p in enumerate(doc, 1):
        if is_cover(p):
            continue
        n += 1
        printed[i] = n
    marks = [(t, pg) for _, t, pg in doc.get_toc()]
    rows, poems, gap, gaps, seen = [], 0, 0, [], 0
    for k, (t, pg) in enumerate(marks):
        end = marks[k + 1][1] - 1 if k + 1 < len(marks) else doc.page_count
        key = next((x for x in TITLES if t.startswith(x)), None)
        if not key:
            continue
        q = sum(doc[i - 1].get_text().count("Answer:") for i in range(pg, end + 1))
        first = next((printed[i] for i in range(pg, end + 1) if i in printed), None)
        rows.append((key, TITLES[key], q, first))
    for p in doc:
        t = p.get_text()
        if is_cover(p):
            continue
        seen += t.count("Answer:")
        # the running chip of a poem page. The contents page carries the word too,
        # in the row that counts the poems, so it has to be ruled out by name.
        if "Verses" in t and "Contents" not in t:
            gaps.append(seen - gap); gap = seen; poems += 1
    return rows, printed[max(printed)], poems, gaps


def main():
    doc = fitz.open(PDF)
    rows, last, poems, gaps = read(doc)
    total = sum(r[2] for r in rows)
    L = ["🩸 المناعة السريرية — كل الأسئلة في ملف واحد",
         "المرحلة الرابعة · نظري · د. عبير", "",
         "%d %s اختياريًّا، والحل تحت كل سؤال." % (total, qword(total)),
         "%d صفحة، ترقيم متّصل من 1 إلى %d، وعلامة مرجعية لكل قسم." % (doc.page_count, last),
         "", "▪️ الصمونة الذهبية — المحاضرات 1-6"]
    for key, line, q, pg in rows:
        if key not in PART1 and L[-1] != "▪️ المادة المؤشَّرة فقط — المحاضرات 6-16":
            if key == rows[len(PART1)][0]:
                L += ["", "▪️ المادة المؤشَّرة فقط — المحاضرات 6-16"]
        L.append("• %s · %d %s · ص %d" % (line, q, qword(q), pg))
    L += ["", "وكل %d سؤالًا تقريبًا صفحة شعر — %d شعرًا، والصمونة آخرها." %
          (round(sum(gaps) / max(poems, 1)), poems),
          "", "@BIOS0t"]
    caption = "\n".join(L)
    body = ("# كليشة النشر — المناعة السريرية، كل الأسئلة في ملف واحد\n\n"
            "تُولَّد من الملف المبنيّ بـ`caption.py`، فلا تفارق محتواه. أعد تشغيله بعد كل بناء.\n\n"
            "```\n" + caption + "\n```\n\n"
            "## الكليشة فارغة، لأي ملزمة أخرى\n\n```\n"
            "🩸 <المادة> — <عنوان الملف>\n<المرحلة> · <نظري/عملي> · <التدريسي>\n\n"
            "<العدد> سؤالًا اختياريًّا، والحل تحت كل سؤال.\n"
            "<الصفحات> صفحة، ترقيم متّصل من 1 إلى <الأخير>، وعلامة مرجعية لكل قسم.\n\n"
            "▪️ <اسم القسم>\n• <المحاضرة> · <العنوان> · <العدد> سؤالًا · ص <الصفحة>\n"
            "• …\n\n<سطر إضافي إن وُجد: أشعار، ملاحظات، مصادر>\n\n@BIOS0t\n```\n")
    open(DEST, "w", encoding="utf8").write(body)
    print(caption)
    print("\n→", DEST)


if __name__ == "__main__":
    main()
```
