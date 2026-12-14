---
source: BIOS-Obsidian/tools/scripts/pathweb/data.py
handouts: [pathology-masakin-web, pathology-masakin-top100]
saved: 2026-12-14
tags: [bios, code, web]
---
# data.py — قراءة «صمونة المساكين» وإخراج questions.json (216 سؤالًا، ومنها 100 مؤشَّرة «أهم 20»)

```python
# -*- coding: utf-8 -*-
"""Parse «صمونة المساكين لضمان الستين» (Pathology, lectures 1-5, 216 MCQ) into
questions.json for the web bank.

The PDF is two-column (English left, Arabic right) and, unlike the Golden Loaf,
puts each option's English text on the line ABOVE its letter, with the Arabic
beside the letter.  pdftotext -layout keeps that shape, so we read a letter line
and take its English text from the line above when the letter line has none.
"""
import io, json, os, re, subprocess, sys

SRC  = "/tmp/claude-0/-home-user-bios-repo/bbbdedfa-3c9f-5150-ab3b-e66c0ade12b5/scratchpad/masakin/raw/src.pdf"
TXT  = "/tmp/claude-0/-home-user-bios-repo/bbbdedfa-3c9f-5150-ab3b-e66c0ade12b5/scratchpad/masakin/all.txt"
OUT  = "/home/user/-/pathology-masakin-web/questions.json"

AR   = re.compile(r"[؀-ۿݐ-ݿﭐ-﷿ﹰ-﻿]")
SIDE = "BIOS · TELEGRAM · BIOS0t"

def col(s, first_only=False):
    s = s.replace(SIDE, " ")
    parts = [p for p in re.split(r"\s{5,}", s.strip()) if p]
    out = []
    for p in parts:
        if AR.search(p): break
        out.append(p)
        if first_only: break
    return re.sub(r"\s+", " ", " ".join(out)).strip()

LECTURES = [
    ("L1", "Lecture 1", "Lung Structure & Atelectasis (Collapse)",
     "المحاضرة الأولى — تركيب الرئة والانخماص", 1, 30),
    ("L2", "Lecture 2", "Acute Lung Injury, ARDS & Emphysema",
     "المحاضرة الثانية — إصابة الرئة الحادة ومتلازمة الضائقة والنفاخ", 31, 62),
    ("L3", "Lecture 3", "Chronic Bronchitis & Asthma",
     "المحاضرة الثالثة — التهاب القصبات المزمن والربو", 63, 112),
    ("L4", "Lecture 4", "Lung Cancer", "المحاضرة الرابعة — سرطان الرئة", 113, 162),
    ("L5", "Lecture 5", "Glomerular Diseases", "المحاضرة الخامسة — أمراض الكبيبات", 163, 216),
]

# The twenty most important questions of each lecture, chosen by reading all 216:
# the definitions, the named numbers, the classifications and the facts the lecture
# itself turns on.  Used by the site (the "أهم 20" set) and by the printed shortlist.
TOP20 = {
    "L1": [2, 3, 4, 7, 9, 10, 11, 12, 14, 15, 17, 18, 21, 23, 24, 25, 26, 27, 28, 29],
    "L2": [31, 32, 34, 36, 37, 39, 40, 41, 43, 44, 48, 49, 50, 51, 52, 54, 55, 56, 60, 61],
    "L3": [65, 66, 72, 76, 79, 80, 81, 83, 86, 88, 90, 91, 95, 99, 100, 102, 103, 104, 106, 110],
    "L4": [113, 115, 117, 118, 121, 129, 130, 135, 136, 137, 138, 142, 143, 145, 146,
           150, 153, 154, 160, 161],
    "L5": [166, 174, 175, 176, 179, 183, 185, 186, 192, 193, 194, 196, 197, 199, 202,
           203, 205, 207, 209, 211],
}
TOPSET = set(n for v in TOP20.values() for n in v)

def lecture_of(n):
    for lid, _t, _e, _a, a, b in LECTURES:
        if a <= n <= b: return lid
    raise ValueError(n)

def parse():
    if not os.path.exists(TXT):
        subprocess.check_call(["pdftotext", "-layout", SRC, TXT])
    lines = io.open(TXT, encoding="utf-8").read().split("\n")
    clean = [ln for ln in lines
             if not ln.strip().startswith(("Telegram @BIOS0t", "Lectures 1-5", "Pathology"))
             and ln.strip() != "AR"            # bare right-column marker
             and not re.fullmatch(r"\s*\d{1,3}\s*", ln)]

    qs, cur, mode, prev_en = [], None, None, ""
    last_line, stem_before = "", ""
    for ln in clean:
        t = ln.strip()
        m = re.match(r"^\s*EN\s*(.*)$", ln)
        if m:
            if cur: qs.append(cur)
            body, num = m.group(1), None
            nm = re.search(r"\bQ(\d+)\s*$", body.replace(SIDE, " ").rstrip())
            if nm:
                num = int(nm.group(1)); body = body[:body.rfind("Q" + nm.group(1))]
            cur = {"n": num, "stem": col(body), "opts": [], "ans": None,
                   "anstext": "", "note": ""}
            mode, prev_en = "stem", ""
            last_line, stem_before = "", cur["stem"]
            continue
        if cur is None: continue

        mo = re.match(r"^\s{3,8}([A-F])\s*(.*)$", ln)
        if mo and mode in ("stem", "opts"):
            txt = col(mo.group(2))
            if not txt:
                if mode == "stem" and last_line:
                    txt = last_line
                    cur["stem"] = stem_before          # that line was the option, not the stem
                else:
                    txt = prev_en
            cur["opts"].append([mo.group(1), txt])
            mode, prev_en = "opts", ""
            continue

        ma = re.match(r"^\s*Answer:\s*([A-F])\s*(.*)$", ln)
        if ma:
            cur["ans"] = ma.group(1); cur["anstext"] = col(ma.group(2))
            mode, prev_en = "ans", ""
            continue

        if t == "BIOS":
            mode = "note"; continue

        if mode == "stem" and t and not AR.search(ln):
            body, nm = ln, re.search(r"\bQ(\d+)\s*$", ln.replace(SIDE, " ").rstrip())
            if nm:
                cur["n"] = int(nm.group(1)); body = ln[:ln.rfind("Q" + nm.group(1))]
            e = col(body)
            if e:
                stem_before = cur["stem"]
                last_line = e
                cur["stem"] = (cur["stem"] + " " + e).strip()
            continue

        if mode == "opts" and t and not AR.search(ln):
            e = col(ln)
            if e: prev_en = (prev_en + " " + e).strip() if prev_en else e
            continue

        if mode == "note" and t:
            e = col(ln)
            if e: cur["note"] = (cur["note"] + " " + e).strip()
            continue
    if cur: qs.append(cur)
    return qs

FLAG = re.compile(r"spell|prints the word|writes “|typo", re.I)

def main():
    qs = parse()
    # the Arabic cell sometimes repeats a Latin option ("50%"), so option A's text
    # is read from the letter line and the line above it stays glued to the stem
    for q in qs:
        if q["opts"]:
            first = q["opts"][0][1]
            # the glued copy can differ in case ("Alpha-1 antitrypsin" / "alpha-1 antitrypsin")
            if first and q["stem"].lower().endswith(" " + first.lower()):
                q["stem"] = q["stem"][:-(len(first) + 1)].strip()
    out = []
    for q in qs:
        n = q["n"]
        letters = [o[0] for o in q["opts"]]
        out.append(dict(id="P%03d" % n, n=n, lecture=lecture_of(n),
                        stem=re.sub(r"\s*:\s*:\s*$", ":", q["stem"]).strip(),
                        options=q["opts"], answer=q["ans"],
                        note=q["note"], top=n in TOPSET,
                        asprinted=bool(FLAG.search(q["note"] or ""))))
    out.sort(key=lambda x: x["n"])
    for i, q in enumerate(out, 1): q["seq"] = i

    lect = [dict(id=l[0], title_en=l[1], name_en=l[2], name_ar=l[3],
                 first=l[4], last=l[5], count=l[5] - l[4] + 1,
                 top=len(TOP20[l[0]])) for l in LECTURES]
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(dict(lectures=lect, questions=out),
              open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    bad = [q for q in out if not q["answer"] or len(q["options"]) < 3 or not q["stem"]
           or q["answer"] not in [o[0] for o in q["options"]]
           or any(not o[1] for o in q["options"])]
    print("questions:", len(out), "| notes:", sum(1 for q in out if q["note"]),
          "| suspect:", len(bad), [q["n"] for q in bad][:20])
    print("missing numbers:", [i for i in range(1, 217) if i not in [q["n"] for q in out]])
    assert all(len(v) == 20 for v in TOP20.values()), "every lecture needs exactly 20"
    assert TOPSET <= set(q["n"] for q in out), "a chosen number is not in the file"
    for lid, v in TOP20.items():
        assert all(lecture_of(n) == lid for n in v), "a chosen number is in another lecture"
    print("top-20 marked:", sum(1 for q in out if q["top"]))

if __name__ == "__main__":
    main()
```
