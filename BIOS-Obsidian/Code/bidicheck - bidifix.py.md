---
source: BIOS-Obsidian/tools/scripts/bidicheck/bidifix.py
handouts: []
saved: 2026-12-18
tags: [bios, code]
---
# bidifix.py — تغليف المقاطع المُثبَت انعكاسها بـ backticks

```python
"""Wrap every proven-reversing Latin/number run in backticks (-> <bdi dir="ltr">).
Only touches Arabic string fields, never the English, and never inside existing backticks."""
import json, re, sys

RUN = re.compile(r"[A-Za-z0-9\u207A-\u207F\u00B5][A-Za-z0-9 .,/+%\u2013\u2014\u207A-\u207F\u00B5-]*"
                 r"[A-Za-z0-9\u207A-\u207F%]")
AR = re.compile(r"[\u0600-\u06FF]")
BAD = set(json.load(open(sys.argv[1], encoding="utf8")))      # runs proved to reverse


def protect(s):
    """Spans already inside backticks, as (start, end) pairs."""
    return [(m.start(), m.end()) for m in re.finditer(r"`[^`]*`", s)]


def fix(s):
    if not isinstance(s, str) or "`" == s:
        return s, 0
    safe = protect(s)
    edits = []
    for m in RUN.finditer(s):
        if any(a <= m.start() < b for a, b in safe):
            continue
        t = m.group().strip()
        if t in BAD:
            st = m.start() + (len(m.group()) - len(m.group().lstrip()))
            edits.append((st, st + len(t)))
    if not edits:
        return s, 0
    out, prev = [], 0
    for a, b in edits:
        out.append(s[prev:a]); out.append("`" + s[a:b] + "`"); prev = b
    out.append(s[prev:])
    return "".join(out), len(edits)


TOTAL = 0


def walk(node, key=""):
    global TOTAL
    if isinstance(node, dict):
        for k, v in node.items():
            if isinstance(v, str) and (k.endswith("_ar") or k == "ar") and AR.search(v):
                nv, n = fix(v)
                if n:
                    node[k] = nv; TOTAL += n
            else:
                walk(v, k)
    elif isinstance(node, list):
        for i, v in enumerate(node):
            if isinstance(v, str):
                # option / table pairs: index 1 is the Arabic side
                if i == 1 and AR.search(v) and len(node) == 2 and isinstance(node[0], str):
                    nv, n = fix(v)
                    if n:
                        node[i] = nv; TOTAL += n
            else:
                walk(v, key)


for f in sys.argv[2:]:
    TOTAL = 0
    d = json.load(open(f, encoding="utf8"))
    walk(d)
    json.dump(d, open(f, "w", encoding="utf8"), ensure_ascii=False, indent=1)
    print(f, "-> wrapped", TOTAL, "runs")
```
