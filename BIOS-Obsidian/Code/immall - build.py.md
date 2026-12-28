---
source: BIOS-Obsidian/tools/scripts/immall/build.py
handouts: [clinimm-all-merged]
saved: 2026-12-28
tags: [bios, code]
---
# immall/build.py

يدمج «الصمونة الذهبية» وبنك 6-16 وصفحات الأشعار الختامية في ملف واحد، ويعيد
ترقيم الصفحات ترقيمًا متّصلًا 1 ← 119 بحذف الرقم القديم ورسم الجديد مكانه.

> لا تُضف صنف `.poem` إلى `style.css`: الصنف موجود أصلًا وتستعمله ثمانية بنوك طفيليات.
> و`PyMuPDF` يحسب المحور الرأسي من أعلى الصفحة، خلافًا للـ`PDF` نفسه.

Handouts: [[06 فهرس الملازم#clinimm-all-merged|clinimm-all-merged]]

```python
# -*- coding: utf-8 -*-
"""Clinical immunology, every question in one file.

    BIOS front (cover + contents + note)
  + the Golden Loaf, without its own cover and contents page
  + the highlighted-material bank of lectures 6-16

The two source files were built apart and each started its page numbers again at 1
in every section, so the merged file is renumbered here. The old number is *removed*
from the page (a redaction, not a patch over it, so it is gone from the text layer
too), the footer box it sat in is left untouched, and the new number is drawn in its
place in the same font, size and colour. Covers carry no number and are skipped.

    python3 -I build.py [golden-loaf.pdf]

The Golden Loaf was built on the laptop and is not reproducible from this repo, so
the file itself is kept beside the output and is the default input.
"""
import os, sys
import pymupdf as fitz

REPO  = "/home/user/-"
OUT   = os.path.join(REPO, "clinimm-all-merged")
FRONT = os.path.join(OUT, "front.pdf")
PART2 = os.path.join(REPO, "clinimm-lec6-16-highlighted-mcq",
                     "BIOS - مناعة سريرية - المؤشَّر فقط - بنك أسئلة شامل (محاضرات 6-16).pdf")
BACK  = os.path.join(OUT, "back.pdf")          # the closing verse pages, built by back.py
FINAL = os.path.join(OUT, "BIOS - مناعة سريرية - كل الأسئلة في ملف واحد.pdf")
FONT  = os.path.join(REPO, "bios-engine/fonts/Mada-ExtraBold.ttf")

# The footer number box, measured off the rendered page. PyMuPDF counts y from the
# TOP of the page, so the measurement (14.4 to 47.3 points up from the bottom of an
# A4 page) is turned round here. Getting this wrong puts the number in the header.
PAGE_H = 841.9
BOX = fitz.Rect(504.6, PAGE_H - 47.3, 555.5, PAGE_H - 14.4)
INK = (74 / 255, 44 / 255, 52 / 255)        # #4a2c34, what .np carries in the wineoat theme
SIZE = 7.4                                  # .np font-size
DROP = {1, 2}                               # the Golden Loaf's own cover and contents page
LECTURES = ["6", "7", "8", "9", "10-11", "12-13", "14", "15", "16"]


def is_cover(page):
    """A cover carries the instructor line and no footer bar, so no page number.
    The line is letter-spaced in the CSS, so the spaces go before the match."""
    return "INSTRUCTOR" in page.get_text().replace(" ", "").replace("\n", "")


def dual(no):
    """Arabic has a dual: one lecture is المحاضرة, a pair of them المحاضرتان."""
    return "المحاضرتان" if "-" in no else "المحاضرة"


def main(golden):
    doc = fitz.open()
    toc = []                                 # [level, title, 1-based page]

    f = fitz.open(FRONT)
    toc.append([1, "الغلاف والمحتويات — cover & contents", 1])
    doc.insert_pdf(f)

    g = fitz.open(golden)
    toc.append([1, "الصمونة الذهبية — the Golden Loaf", doc.page_count + 1])
    for i in range(1, g.page_count + 1):
        if i in DROP:
            continue
        title = {3:  "من ملف د. عبير — Dr. Abeer's exams",
                 21: "أسئلة المحاضرات 2-6 — lecture MCQs 2-6",
                 32: "مرشّحات 2024، المحاضرات 1-6 — candidates 2024"}.get(i)
        if title:
            toc.append([2, title, doc.page_count + 1])
        doc.insert_pdf(g, from_page=i - 1, to_page=i - 1)

    s = fitz.open(PART2)
    toc.append([1, "المؤشَّر فقط، المحاضرات 6-16 — highlighted, lectures 6-16", doc.page_count + 1])
    lec = iter(LECTURES)
    for i in range(s.page_count):
        if is_cover(s[i]):
            no = next(lec)
            toc.append([2, "%s %s — lecture %s" % (dual(no), no, no), doc.page_count + 1])
        doc.insert_pdf(s, from_page=i, to_page=i)

    b = fitz.open(BACK)                           # the six closing poems, cover dropped
    toc.append([1, "أشعار الختام — closing verses", doc.page_count + 1])
    doc.insert_pdf(b, from_page=1, to_page=b.page_count - 1)

    n = 0
    for page in doc:
        if is_cover(page):
            continue
        n += 1
        page.add_redact_annot(BOX)                       # take the old number out
        page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE,
                              graphics=fitz.PDF_REDACT_LINE_ART_NONE,
                              text=fitz.PDF_REDACT_TEXT_REMOVE)
        w = fitz.Font(fontfile=FONT).text_length(str(n), fontsize=SIZE)
        # insert_text takes the baseline, also measured from the top
        page.insert_text((BOX.x0 + (BOX.width - w) / 2, BOX.y0 + BOX.height / 2 + 2.6),
                         str(n), fontname="MadaXB", fontfile=FONT, fontsize=SIZE, color=INK)

    doc.set_toc(toc)
    doc.save(FINAL, garbage=4, deflate=True)
    print("%s | %d pages | numbered 1-%d | %d bookmarks"
          % (FINAL, doc.page_count, n, len(toc)))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1
         else os.path.join(OUT, "part1 - الصمونة الذهبية (مبنيّ على اللابتوب).pdf"))
```
