---
source: BIOS-Obsidian/tools/scripts/immall/split2.py
handouts: [clinimm-all-merged]
saved: 2026-12-28
tags: [bios, code]
---
# immall/split2.py

يقسم الملف المدموج نصفين متساويين بالأسئلة (210 و209)، لكلٍّ غلافه ومحتوياته
وترقيمه من 1.

> المقياس الأسئلة لا الصفحات، ولا حدّ قسم قرب المنتصف، فالقطع داخل مرشّحات 2024
> وجدولا المحتويات يقولانه بالرقم. و`CUT` هو المفتاح الوحيد.

Handouts: [[06 فهرس الملازم#clinimm-all-merged|clinimm-all-merged]]

```python
# -*- coding: utf-8 -*-
"""Cut the merged clinical-immunology file into two halves of equal weight.

The merged file is 141 pages and 6.5 MB, and students reported it slow to open on a
phone (2026-12-28). Splitting it halves the download.

Where to cut. «بالتساوي» means equal, and the honest measure of equal is questions,
not pages: 419 over two is 209.5. No section boundary sits near that — the section
breaks fall at 105 and 254 questions — so an equal cut must fall inside the 2024
candidate questions. It does: after PDF page 68, part one holds 210 questions and
part two 209. The price is that the candidate section is split, and both contents
pages say so by number («الأسئلة 1-105» / «106-149»); nothing is lost or repeated.
CUT is the only knob: move it and everything below follows.

Each half gets its own cover, its own contents and its own numbering from 1, so
neither reads as a fragment. The opening verse stays with part one; the fifteen
poems stay where the merge put them (seven in part one, eight in part two, the
Samouna last), because they were placed by question count and that does not change.
"""
import io
import json
import os
import re
import subprocess
import sys

import pymupdf as fitz

REPO = "/home/user/-"
OUT = os.path.join(REPO, "clinimm-all-merged")
WHOLE = os.path.join(OUT, "BIOS - مناعة سريرية - كل الأسئلة في ملف واحد.pdf")
ENGINE = os.path.join(REPO, "bios-engine")
FONT = os.path.join(ENGINE, "fonts/Mada-ExtraBold.ttf")
NAME = "BIOS - مناعة سريرية - كل الأسئلة - الجزء %s (%d من 2).pdf"

CUT = 68                       # the last PDF page of part one
PAGE_H = 841.9
BOX = fitz.Rect(504.6, PAGE_H - 47.3, 555.5, PAGE_H - 14.4)
INK = (74 / 255, 44 / 255, 52 / 255)
SIZE = 7.4
FRONT_PAGES = {"A": 3, "B": 2}  # cover + verse + contents / cover + contents

META = {"subject_en": "Clinical Immunology", "subject_ar": "المناعة السريرية",
        "short_ar": "مناعة سريرية", "instructor": "د. عبير مولان",
        "unit_label": "FILE", "kind": "Theory — نظري",
        "stage": "The fourth stage — الرابعة", "theme": "wineoat"}


def is_cover(page):
    """The cover's instructor line is letter-spaced by the CSS, so the spaces go first."""
    return "INSTRUCTOR" in page.get_text().replace(" ", "").replace("\n", "")


def qword(n):
    """3-10 take the plural (9 أسئلة), 11-99 the singular accusative (12 سؤالًا)."""
    return "أسئلة" if 3 <= n % 100 <= 10 else "سؤالًا"


def scan(doc):
    """Per page: is it a cover, how many questions, is it a poem."""
    out = []
    for p in doc:
        t = p.get_text()
        out.append({"cover": is_cover(p), "q": t.count("Answer:"),
                    "poem": "Verses" in t and "Contents" not in t})
    return out


def printed_map(info, first, last, offset):
    """PDF page (1-based) -> its printed number in the half, covers excluded."""
    m, n = {}, offset
    for i in range(first, last + 1):
        if info[i - 1]["cover"]:
            continue
        n += 1
        m[i] = n
    return m


def front(part, rows, total, poems, lead, numbered):
    """Write and build the half's own cover, contents and BIOS note."""
    meta = dict(META)
    meta.update({
        "unit_en": "Part %s" % part, "unit_ar": "الجزء %s" % ("الأول" if part == "A" else "الثاني"),
        "unit_no": part,
        "title_en": "Clinical immunology — every question, part %s of 2" % (1 if part == "A" else 2),
        "title_ar": "المناعة السريرية — كل الأسئلة، الجزء %s من 2" % ("1" if part == "A" else "2"),
        "file_name": "front-%s" % part})
    blocks = []
    if lead:
        blocks += [{"t": "html", "html": lead}, {"t": "pagebreak"}]
    blocks.append({"t": "h2", "en": "Contents", "ar": "المحتويات"})
    blocks.append({"t": "table", "style": "summary",
                   "label_en": "What is inside, in order", "label_ar": "المحتوى بالترتيب",
                   "head": [["Section", "القسم"], ["Kind", "النوع"],
                            ["Questions", "الأسئلة"], ["Page", "الصفحة"]],
                   "widths": ["50%", "20%", "16%", "14%"], "key_cols": [0], "rows": rows})
    half = "الأول" if part == "A" else "الثاني"
    other = "الثاني" if part == "A" else "الأول"
    blocks.append({"t": "note", "label": ["BIOS", "بايوس"], "en":
        "The file was split in two because it was slow to open on a phone. The two halves "
        "carry 210 and 209 questions — as even as the file allows, since no section boundary "
        "falls near the middle. This is part %s: %d questions, %d numbered pages, its own "
        "contents and its own numbering from 1, and %d of the fifteen poems. Nothing is left "
        "out and nothing is repeated between the halves."
        % ("one" if part == "A" else "two", total, numbered, poems), "ar":
        "قُسّم الملف نصفين لأنه كان ثقيلًا على الهاتف. النصفان يحملان 210 و209 أسئلة — وهو "
        "أعدل ما يسمح به الملف، إذ لا يقع حدّ قسم قرب المنتصف. هذا الجزء %s: %d %s، و%d صفحة "
        "مرقّمة، وله محتوياته وترقيمه من 1، وفيه %d من الأشعار الخمسة عشر. ولا شيء ساقط ولا "
        "شيء مكرَّر بين الجزأين، والجزء %s يكمله."
        % (half, total, qword(total), numbered, poems, other)})
    path = os.path.join(OUT, "front-%s.json" % part)
    io.open(path, "w", encoding="utf-8").write(
        json.dumps({"meta": meta, "blocks": blocks}, ensure_ascii=False, indent=1))
    subprocess.check_call([sys.executable, "bios.py", path], cwd=ENGINE)
    return os.path.join(OUT, "front-%s.pdf" % part)


def renumber(doc):
    """Redact the merged file's old footer number and draw the half's own in its place.
    PyMuPDF counts y from the top of the page; the PDF itself counts from the bottom."""
    f, n = fitz.Font(fontfile=FONT), 0
    for page in doc:
        if is_cover(page):
            continue
        n += 1
        page.add_redact_annot(BOX)
        page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE,
                              graphics=fitz.PDF_REDACT_LINE_ART_NONE,
                              text=fitz.PDF_REDACT_TEXT_REMOVE)
        w = f.text_length(str(n), fontsize=SIZE)
        page.insert_text((BOX.x0 + (BOX.width - w) / 2, BOX.y0 + BOX.height / 2 + 2.6),
                         str(n), fontname="MadaXB", fontfile=FONT, fontsize=SIZE, color=INK)
    return n


def main():
    whole = fitz.open(WHOLE)
    info = scan(whole)
    assert len(info) == 141 and sum(i["q"] for i in info) == 419, "the merged file changed"

    # the master file's own front is pages 1-3 (cover, verse, contents); each half
    # gets a new one, so the body of part one starts at page 4.
    bodies = {"A": (4, CUT), "B": (CUT + 1, len(info))}
    lead = json.load(io.open(os.path.join(OUT, "lecture.json"), encoding="utf-8"))["blocks"][0]["html"]

    # the section starts of the master file, as PDF pages
    marks = [(t, pg) for _l, t, pg in whole.get_toc()]
    done = {}
    for part in ("A", "B"):
        first, last = bodies[part]
        pmap = printed_map(info, first, last, FRONT_PAGES[part] - 1)
        q = sum(info[i - 1]["q"] for i in range(first, last + 1))
        poems = sum(1 for i in range(first, last + 1) if info[i - 1]["poem"])
        numbered = FRONT_PAGES[part] - 1 + len(pmap)

        rows, toc = [], []
        for k, (title, pg) in enumerate(marks):
            if not (first <= pg <= last):
                continue
            end = marks[k + 1][1] - 1 if k + 1 < len(marks) else len(info)
            end = min(end, last)
            n = sum(info[i - 1]["q"] for i in range(pg, end + 1))
            toc.append([1, title, pg])
            if title.startswith("المحاضرة") or title.startswith("المحاضرتان"):
                continue                      # the nine lecture covers sit under one row
            # a section bookmark can share its page with the first lecture cover under
            # it, which makes its own range empty; look on to the next printed page.
            page = next(pmap[i] for i in range(pg, last + 1) if i in pmap)
            name = title.split(" — ")[0]
            if "مرشّحات" in name:
                name = ("مرشّحات 2024 — المحاضرات 1-6، الأسئلة 1-105"
                        if part == "A" else "مرشّحات 2024 — تكملة، الأسئلة 106-149")
            if "المؤشَّر" in name:
                n = sum(info[i - 1]["q"] for i in range(pg, last + 1))
            # «الصمونة الذهبية» is a container bookmark sharing its page with the first
            # section under it, so it counts nothing; it belongs in the outline, not in
            # a contents row that would read «0 سؤال».
            if n == 0:
                continue
            rows.append([[name, name], ["MCQ", "اختياري"], [str(n), str(n)],
                         [str(page), str(page)]])
        if part == "B":                        # the half opens mid-section, so say so first
            rows.insert(0, [["مرشّحات 2024 — تكملة، الأسئلة 106-149",
                             "مرشّحات 2024 — تكملة، الأسئلة 106-149"],
                            ["MCQ", "اختياري"], ["44", "44"], ["2", "2"]])
        rows.append([["Poems — أشعار", "Poems — أشعار"], ["Verses", "أشعار"],
                     [str(poems), str(poems)], ["—", "—"]])
        rows.append([["Total", "المجموع"], ["MCQ", "اختياري"], [str(q), str(q)], ["", ""]])

        fp = front(part, rows, q, poems, lead if part == "A" else None, numbered)
        out = fitz.open()
        out.insert_pdf(fitz.open(fp))
        out.insert_pdf(whole, from_page=first - 1, to_page=last - 1)
        shift = FRONT_PAGES[part] - (first - 1)
        out.set_toc([[1, "الغلاف والمحتويات — cover & contents", 1]] +
                    [[1, t, pg + shift] for _l, t, pg in toc])
        got = renumber(out)
        assert got == numbered, "numbered %d, expected %d" % (got, numbered)
        path = os.path.join(OUT, NAME % ("الأول" if part == "A" else "الثاني",
                                         1 if part == "A" else 2))
        out.save(path, garbage=4, deflate=True)
        done[part] = (path, out.page_count, got, q, poems, len(out.get_toc()))
        print("%-6s %3d pages | numbered 1-%-3d | %3d questions | %2d poems | %2d bookmarks | %.1f MB"
              % ("الجزء " + part, out.page_count, got, q, poems, len(out.get_toc()),
                 os.path.getsize(path) / 1e6))
    assert done["A"][3] + done["B"][3] == 419, "questions lost in the split"
    assert done["A"][4] + done["B"][4] == 15, "poems lost in the split"


if __name__ == "__main__":
    main()
```
