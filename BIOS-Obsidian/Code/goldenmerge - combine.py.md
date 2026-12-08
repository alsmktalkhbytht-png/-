---
source: BIOS-Obsidian/tools/scripts/goldenmerge/combine.py
handouts: [clinimm-golden-merged]
saved: 2026-12-08
tags: [bios, code]
---
# combine.py — دمج المقدمة + قسم د. عبير + الامتحان العملي بـ pypdf

```python
# -*- coding: utf-8 -*-
"""Build the merged Golden Loaf: BIOS front matter + Dr. Abeer's section of the
source PDF (pages 3-20) + the solved practical exam (form Q B), with bookmarks.

    python3 -I combine.py <source.pdf>
"""
import os, sys
from pypdf import PdfWriter, PdfReader

OUT_DIR = "/home/user/-/clinimm-golden-merged"
FRONT   = os.path.join(OUT_DIR, "BIOS - مناعة سريرية - الصمونة الذهبية (د. عبير والعملي).pdf")
PRACT   = "/home/user/-/clinimm-exam-practical/BIOS - مناعة سريرية - الامتحان العملي محلولًا.pdf"
FINAL   = os.path.join(OUT_DIR, "BIOS - مناعة سريرية - الصمونة الذهبية - د. عبير والعملي.pdf")
ABEER_PAGES = range(2, 20)          # 0-based: PDF pages 3..20

def main(src):
    w = PdfWriter()
    marks = []

    f = PdfReader(FRONT)
    for p in f.pages: w.add_page(p)
    marks.append(("الغلاف والملاحظة — cover & note", 0))

    s = PdfReader(src)
    base = len(w.pages)
    for i in ABEER_PAGES: w.add_page(s.pages[i])
    marks.append(("أسئلة د. عبير — Dr. Abeer's papers", base))
    marks.append(("الامتحان الأول (نظري) — Exam 1", base + 1))      # section cover, then instructions
    marks.append(("الامتحان الثاني (نظري) — Exam 2", base + 8))     # source page 11
    marks.append(("الامتحان الثالث (عملي) — Exam 3", base + 16))    # source page 19

    pr = PdfReader(PRACT)
    base2 = len(w.pages)
    for p in pr.pages: w.add_page(p)
    marks.append(("الامتحان العملي Q B — Practical exam, form Q B", base2))

    for title, page in marks: w.add_outline_item(title, page)
    with open(FINAL, "wb") as fh: w.write(fh)
    print(FINAL, "|", len(w.pages), "pages")

if __name__ == "__main__":
    main(sys.argv[1])
```
