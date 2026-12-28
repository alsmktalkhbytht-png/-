---
source: BIOS-Obsidian/tools/scripts/immall/caption.py
handouts: [clinimm-all-merged]
saved: 2026-12-28
tags: [bios, code]
---
# immall/caption.py

يولّد كليشة النشر من الملف المبنيّ نفسه، قصيرةً ومفصّلةً وفارغة: الأعداد وأرقام
الصفحات وفاصل الأشعار تُقرأ من الـ`PDF` لا تُكتب باليد.

> كل سطر بيانات يبدأ بكلمة عربية عمدًا: سطرٌ من أرقام وفواصل وحدها لا حرف قويّ فيه،
> فقد يضعه القارئ من اليسار إلى اليمين داخل منشور عربي. وترتيب الكلمات داخل السطور
> مقيسٌ في `Chromium` لا مُفترَض.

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
# the compact caption names each item in a word or two
SHORT = {"من ملف د. عبير": "امتحانات د. عبير", "أسئلة المحاضرات 2-6": "المحاضرات 2-6",
         "مرشّحات 2024": "مرشّحات 2024"}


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
    step = round(sum(gaps) / max(poems, 1))
    head = ["🩸 المناعة السريرية — كل الأسئلة في ملف واحد",
            "المرحلة الرابعة · نظري · د. عبير"]
    tail = ["وكل %d سؤالًا صفحة شعر — %d شعرًا، والصمونة آخرها." % (step, poems), "", "@BIOS0t"]

    # ---- the short caption. Every data line starts with an Arabic word on purpose:
    # a line of digits and separators alone has no strong character, so a reader that
    # guesses direction per line would lay it out left to right inside an Arabic post.
    # With the word in front the line is Arabic, and Chromium keeps the token order
    # (measured, not assumed).
    p1 = " · ".join("%s %d" % (SHORT[k], q) for k, _, q, _ in rows if k in PART1)
    p2 = " · ".join("%s: %d" % (k.split()[-1], q) for k, _, q, _ in rows if k not in PART1)
    short = "\n".join(head + ["",
        "%d %s اختياريًّا، الحل تحت كل سؤال · %d صفحة · ترقيم متّصل 1-%d"
        % (total, qword(total), doc.page_count, last), "",
        "الصمونة الذهبية — " + p1,
        "المؤشَّر فقط — " + p2, ""] + tail)

    # ---- the long one, kept for when the whole breakdown is wanted
    L = head + ["", "%d %s اختياريًّا، والحل تحت كل سؤال." % (total, qword(total)),
                "%d صفحة، ترقيم متّصل من 1 إلى %d، وعلامة مرجعية لكل قسم." % (doc.page_count, last),
                "", "▪️ الصمونة الذهبية — المحاضرات 1-6"]
    for key, line, q, pg in rows:
        if key == rows[len(PART1)][0]:
            L += ["", "▪️ المادة المؤشَّرة فقط — المحاضرات 6-16"]
        L.append("• %s · %d %s · ص %d" % (line, q, qword(q), pg))
    L += [""] + tail
    long = "\n".join(L)

    body = ("# كليشة النشر — المناعة السريرية، كل الأسئلة في ملف واحد\n\n"
            "تُولَّد من الملف المبنيّ بـ`caption.py`، فلا تفارق محتواه. أعد تشغيله بعد كل بناء.\n\n"
            "## الكليشة\n\n```\n" + short + "\n```\n\n"
            "## المفصّلة، إن أردت التفصيل كلّه\n\n```\n" + long + "\n```\n\n"
            "## فارغة، لأي ملزمة أخرى\n\n```\n"
            "🩸 <المادة> — <عنوان الملف>\n<المرحلة> · <نظري/عملي> · <التدريسي>\n\n"
            "<العدد> سؤالًا اختياريًّا، الحل تحت كل سؤال · <الصفحات> صفحة · ترقيم متّصل 1-<الأخير>\n\n"
            "<القسم> — <البند> <العدد> · <البند> <العدد>\n<القسم> — <رقم>: <العدد> · <رقم>: <العدد>\n\n"
            "<سطر إضافي إن وُجد>\n\n@BIOS0t\n```\n\n"
            "> كل سطر بيانات يبدأ بكلمة عربية عمدًا: سطرٌ من أرقام وفواصل وحدها لا حرف قويّ\n"
            "> فيه، فقد يضعه القارئ من اليسار إلى اليمين داخل منشور عربي.\n")
    open(DEST, "w", encoding="utf8").write(body)
    print(short)
    print("\n→", DEST)


if __name__ == "__main__":
    main()
```
