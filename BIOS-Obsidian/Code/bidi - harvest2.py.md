---
source: BIOS-Obsidian/tools/scripts/bidi/harvest2.py
handouts: []
saved: 2026-12-28
tags: [bios, code, bidi]
---
# bidi/harvest2.py

يحصد المقاطع اللاتينية المرشّحة من المواضع نفسها التي يعدّلها المصلح.

جزء من سلسلة فحص اتجاه النص المختلط — انظر `BIOS-Obsidian/tools/scripts/bidi/README.md`.

```python
"""Collect every candidate run from EXACTLY the places bidifix2 would touch,
so nothing the fixer can reach is left untested."""
import json, re, sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bidiseg import seg

RUN = re.compile(r"[A-Za-z0-9\u207A-\u207F\u00B5][A-Za-z0-9 .,/+%\u2013\u2014\u207A-\u207F\u00B5-]*"
                 r"[A-Za-z0-9\u207A-\u207F%]")
LRI, PDI = "\u2066", "\u2069"
PAIR_KEYS = {"options", "rows", "head", "label"}
prose, cells = set(), set()


def grab(s, bucket):
    if not isinstance(s, str):
        return
    safe = [(m.start(), m.end()) for m in
            re.finditer(r"`[^`]*`|" + LRI + r"[^" + PDI + r"]*" + PDI, s)]
    for m in RUN.finditer(s):
        if any(a <= m.start() < b for a, b in safe):
            continue
        for part in seg(m.group()):
            bucket.add(part)


def pairs(node, collapses):
    """collapses=True for MCQ options: pair() hides an Arabic side equal to the English,
    so such a cell never reaches an RTL box and needs no test."""
    if isinstance(node, list):
        if len(node) == 2 and all(isinstance(x, str) for x in node):
            if collapses and node[0] == node[1]:
                return
            bucket = prose if re.search(r"[\u0600-\u06FF]", node[1]) else cells
            grab(node[1], bucket)
            return
        for v in node:
            pairs(v, collapses)


def grab_ar(v):
    """An Arabic value: a string, or a list nested to any depth (list_ar holds sub-lists)."""
    if isinstance(v, str):
        grab(v, prose)
    elif isinstance(v, list):
        for x in v:
            grab_ar(x)
    else:
        walk(v)


def walk(node):
    if isinstance(node, dict):
        for k, v in node.items():
            if k.endswith("_en") or k == "en":
                continue
            if k.endswith("_ar") or k == "ar":
                grab_ar(v)
            elif k in PAIR_KEYS:
                pairs(v, collapses=(k == "options"))
            else:
                walk(v)
    elif isinstance(node, list):
        for v in node:
            walk(v)


for f in sorted(glob.glob(sys.argv[1])):
    walk(json.load(open(f, encoding="utf8")))
print("prose-context candidates:", len(prose), "| bare-cell candidates:", len(cells))
json.dump(sorted(prose), open("h2_prose.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
json.dump(sorted(cells), open("h2_cells.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
```
