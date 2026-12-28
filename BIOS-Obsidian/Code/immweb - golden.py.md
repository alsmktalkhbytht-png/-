---
source: BIOS-Obsidian/tools/scripts/immweb/golden.py
handouts: [clinimm-all-web]
saved: 2026-12-28
tags: [bios, code]
---
# golden.py

يقرأ 254 سؤال «الصمونة الذهبية» من الـ`PDF` نفسه: إنكليزيٌّ فقط، لأن العربي
يخرج كلماتٍ صحيحة بترتيب خاطئ، والتخمين جملةٌ خاطئة أمام طالب.

> حدّ العمود يُقرَّر بموضع بداية الحقل لا بمحتواه: الإنكليزي يبدأ بين 0 و11،
> والعربي من 41 فصاعدًا. والقطع عند أول حرف عربي لا يكفي، لأن اللاتيني المقتبَس
> داخل العربية يعود مقلوبًا قبله.

Handouts: [[06 فهرس الملازم#clinimm-all-web|clinimm-all-web]]

```python
# -*- coding: utf-8 -*-
"""Read the 254 Golden Loaf questions (lectures 1-6) out of the printed PDF.

The Golden Loaf was built on the user's laptop and its lecture.json is not in the
repo, so the PDF is the only source. It was built with the same engine, so
`pdftotext -layout` keeps its shape: English in the left column, Arabic in the
right, and one row per option.

    EN      <stem>
     A      <option>
     ...
    Answer: A <the key's text>
    BIOS
    <the note, English then Arabic>

**English only.** The Arabic column survives extraction as words but not as order:
PyMuPDF and pdftotext both lay the runs out left to right, so a sentence comes back
with its clauses shuffled (`توصف أضداد ... : بأنها`). Reordering them is guesswork,
and a guess here is a wrong Arabic sentence in front of a student. So the Arabic of
these 254 is left out rather than mangled; the 165 highlighted questions keep theirs,
which come from their own reviewed lecture.json. The English BIOS notes are taken,
and they are what the site shows as the explanation for these questions.
"""
import io
import json
import os
import re
import subprocess

OUT = "/home/user/-/.build/golden.json"   # an intermediate; .build is gitignored
SRC = "/home/user/-/clinimm-all-merged/part1 - الصمونة الذهبية (مبنيّ على اللابتوب).pdf"
AR = re.compile(r"[\u0600-\u06ff\u0750-\u077f\ufb50-\ufdff\ufe70-\ufeff]")
# the Arabic column opens with a bidi control, before its first letter, so the cut
# has to look for those too or an orphan mark lands in the English field
RTL = re.compile(r"[\u0600-\u06ff\u0750-\u077f\ufb50-\ufdff\ufe70-\ufeff\u200e\u200f\u202a-\u202e\u2066-\u2069]")
OPT = re.compile(r"^ {3,9}([A-E])  +(\S.*)$")
BARE = re.compile(r"^ {3,9}([A-E]) *$")        # a tall option: its text is the line above
QNO = re.compile(r"\s+Q\d+$")                   # the question-number chip bleeding in.
# The space before it matters: without it this eats the 2 of HLA-DQ2.
# the page furniture: the vertical side rail, the running head and the footer. These
# are text like any other to pdftotext, and one of them was picked up as a stem.
FURNITURE = re.compile(r"^(BIOS[\u00b7\u2022-]*TELEGRAM[\u00b7\u2022-]*BIOS0t|Telegram@?BIOS0t|ClinicalImmunology)$", re.I)
ANS = re.compile(r"^ *Answer: *([A-E]) *(.*)$")
EN = re.compile(r"^ {2,8}EN(?: +(\S.*))?$")

# the running header of each section, and what to call it
PAPERS = [
    ("Doctor's exams", "P1", "من ملف د. عبير — امتحانات", "Dr. Abeer's exams"),
    ("Lectures 2", "P2", "أسئلة المحاضرات 2-6", "Lecture MCQs, lectures 2-6"),
    ("Candidate questions", "P3", "مرشّحات 2024 — المحاضرات 1-6", "Candidate questions 2024"),
]


COL = 40     # see below


def left(line):
    """The English column of a `pdftotext -layout` line.

    Columns are decided by **where a field starts**, not by content. Measured over
    the whole file, the English column's fields start at columns 0-11 and the Arabic
    column's start at 41 and above, mostly past 130. So a field beginning at or after
    column 40 belongs to the Arabic side, whatever it looks like — and some of it
    looks like English, because Arabic quoting a Latin term comes back reversed
    («:)SLE(»), and the question-number chip rides out there too.

    Cutting at the first right-to-left character is not enough on its own (that
    reversed Latin sits before it), and splitting on the widest gap is wrong as
    well: pdftotext pads columns, so wide gaps also appear inside a long English
    option, and splitting there truncated one mid-word.
    """
    m = RTL.search(line)
    head = line[:m.start()] if m else line
    fields = [f.group().strip() for f in re.finditer(r"\S(?:.*?\S)?(?=\s{5,}|$)", head)
              if f.start() < COL and f.group().strip()]
    keep = []
    for f in fields:
        if not re.search(r"[A-Za-z0-9]", f) or (keep and f == keep[-1]):
            continue
        keep.append(f)
    t = " ".join(keep)
    return "" if FURNITURE.match(t.replace(" ", "")) else t


def paper_of(head):
    for key, pid, ar, en in PAPERS:
        if key.lower() in head.lower():
            return pid
    return None


def parse_page(lines, paper):
    """One page of the printed bank into questions.

    Two passes, because a tall option prints its English on the line ABOVE its
    letter and leaves the letter alone on its own line. A single forward pass would
    hand that text to whatever came before it — usually the stem, which then
    swallowed option A. So: mark every line's role first, then read.
    """
    txt = [left(l) for l in lines]
    role = [None] * len(lines)
    for i, l in enumerate(lines):
        if EN.match(l):
            role[i] = "en"
        elif OPT.match(l):
            role[i] = "opt" if left(OPT.match(l).group(2)) else "bare"
        elif BARE.match(l):
            role[i] = "bare"
        elif ANS.match(l):
            role[i] = "ans"
        elif re.match(r"^ {2,8}BIOS *$", l):
            role[i] = "bios"

    # give each bare letter the nearest unclaimed line of text above it
    taken, lifted = set(), {}
    for i, r in enumerate(role):
        if r != "bare":
            continue
        # a tall option leaves several blank rows between its text and its letter,
        # so the window has to be generous; the role and taken checks keep it from
        # reaching into the option above
        for j in range(i - 1, max(i - 11, -1), -1):
            if role[j] or j in taken or not txt[j]:
                continue
            lifted[i], _ = txt[j], taken.add(j)
            break

    out, cur, mode = [], None, None
    for i, l in enumerate(lines):
        r, t = role[i], txt[i]
        if r == "en":
            if cur:
                out.append(cur)
            m = EN.match(l)
            cur = {"paper": paper, "stem": QNO.sub("", (m.group(1) or "").strip()).strip(),
                   "options": [], "answer": "", "why_en": "", "_en": i}
            mode = "stem"
            continue
        if cur is None:
            continue
        if r == "opt":
            m = OPT.match(l)
            # the letter's own row can hold nothing but the Arabic full stop; then the
            # English is on the line above, exactly as for a letter printed alone
            text = left(m.group(2)) or lifted.get(i, "")
            cur["options"].append([m.group(1), text])
            mode = "opt"
        elif r == "bare":
            cur["options"].append([BARE.match(l).group(1), lifted.get(i, "")])
            mode = "opt"
        elif r == "ans":
            cur["answer"] = ANS.match(l).group(1)
            mode = "ans"
        elif r == "bios":
            mode = "note"
        elif not t or i in taken:
            continue
        elif mode == "stem":
            cur["stem"] = (cur["stem"] + " " + t).strip()
        elif mode == "note":
            cur["why_en"] = (cur["why_en"] + " " + t).strip()
    if cur:
        out.append(cur)

    # the EN chip is centred on its row, so a stem of three lines can print ABOVE it.
    # Those questions come out with an empty stem; their text is the nearest line
    # above the chip that nothing else has claimed.
    for q in out:
        if q["stem"]:
            continue
        for j in range(q["_en"] - 1, max(q["_en"] - 8, -1), -1):
            if role[j] or j in taken or not txt[j]:
                continue
            q["stem"] = QNO.sub("", txt[j]).strip()
            taken.add(j)
            break
    for q in out:
        q.pop("_en", None)
    return out


def main():
    txt = subprocess.run(["pdftotext", "-layout", SRC, "-"],
                         capture_output=True, text=True, check=True).stdout
    out, paper = [], None
    for raw in txt.split("\f"):
        lines = raw.split("\n")
        flat = " ".join(lines).replace(" ", "")
        if "INSTRUCTOR" in flat:
            continue
        head = " ".join(lines[:4])
        p = paper_of(head)
        if p:
            paper = p
        out += parse_page(lines, paper)

    out = [q for q in out if q["answer"] and len(q["options"]) >= 2]
    for q in out:
        # the question-number chip rides along on whichever line it shares; strip it once,
        # at the end, after the stem's continuation lines have been joined
        q["stem"] = QNO.sub("", q["stem"]).strip()
    for i, q in enumerate(out, 1):
        q["id"] = "G%03d" % i
        q["n"] = i
        q["options"].sort(key=lambda o: o[0])
    print("questions %d | with a note %d | papers %s"
          % (len(out), sum(1 for q in out if q["why_en"]),
             {p: sum(1 for q in out if q["paper"] == p) for _k, p, _a, _e in PAPERS}))
    bad = [q["id"] for q in out if not q["stem"] or
           q["answer"] not in [o[0] for o in q["options"]] or
           any(not o[1] for o in q["options"])]
    print("incomplete: %d %s" % (len(bad), bad[:20]))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    io.open(OUT, "w", encoding="utf-8").write(json.dumps(out, ensure_ascii=False, indent=1))
    return out


if __name__ == "__main__":
    main()
```
