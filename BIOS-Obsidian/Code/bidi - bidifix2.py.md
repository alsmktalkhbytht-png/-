---
source: BIOS-Obsidian/tools/scripts/bidi/bidifix2.py
handouts: []
saved: 2026-12-28
tags: [bios, code, bidi]
---
# bidi/bidifix2.py

يلفّ المقاطع المثبت انعكاسها؛ لا يمسّ النص الإنكليزي أبدًا.

جزء من سلسلة فحص اتجاه النص المختلط — انظر `BIOS-Obsidian/tools/scripts/bidi/README.md`.

```python
"""Isolate every Latin/number run that Chromium was measured to re-order inside RTL text.

Two wrappers, because the engine has two rendering paths:
  * ordinary Arabic fields go through md(), which turns `x` into <bdi dir="ltr">x</bdi>;
  * the three cover fields (meta.title_ar, meta.unit_ar, questions.title_ar) are
    interpolated raw by cover(), so backticks would print literally. They get the
    Unicode isolates U+2066 (LRI) ... U+2069 (PDI), which pass through md() unchanged
    and work on both paths.

Only Arabic-side strings are touched; the English is never altered.
"""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bidiseg import seg

RUN = re.compile(r"[A-Za-z0-9\u207A-\u207F\u00B5][A-Za-z0-9 .,/+%\u2013\u2014\u207A-\u207F\u00B5-]*"
                 r"[A-Za-z0-9\u207A-\u207F%]")
AR = re.compile(r"[\u0600-\u06FF]")
BAD = set(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "bad_all.json"),
                        encoding="utf8")))
LRI, PDI = "\u2066", "\u2069"
COVER_KEYS = {"meta.title_ar", "meta.unit_ar", "questions.title_ar"}

N = 0


def fix(s, cover=False):
    """Wrap every proven-reversing segment of s; return (new, count)."""
    global N
    if not isinstance(s, str):
        return s, 0
    safe = [(m.start(), m.end()) for m in re.finditer(r"`[^`]*`|" + LRI + r"[^" + PDI + r"]*" + PDI, s)]
    spans = []
    for m in RUN.finditer(s):
        if any(a <= m.start() < b for a, b in safe):
            continue
        base, txt = m.start(), m.group()
        cur = 0
        for part in seg(txt):
            i = txt.find(part, cur)
            if i < 0:
                continue
            cur = i + len(part)
            if part in BAD:
                spans.append((base + i, base + i + len(part)))
    if not spans:
        return s, 0
    o, c = (LRI, PDI) if cover else ("`", "`")
    out, prev = [], 0
    for a, b in spans:
        out.append(s[prev:a]); out.append(o + s[a:b] + c); prev = b
    out.append(s[prev:])
    N += len(spans)
    return "".join(out), len(spans)


PAIR_KEYS = {"options", "rows", "head", "label"}   # [english, arabic] cells
# note() prints a block's label raw, exactly as cover() does, so that one takes isolates
RAW_PAIR = {"label"}


def fix_pairs(node, raw=False):
    """Inside options/rows/head/label: fix index 1 of every [english, arabic] cell."""
    if isinstance(node, list):
        if len(node) == 2 and all(isinstance(x, str) for x in node):
            node[1] = fix(node[1], cover=raw)[0]
            return
        for v in node:
            fix_pairs(v, raw)


def fix_ar(node, p):
    """An *_ar / ar value: a string, or a list of Arabic strings."""
    if isinstance(node, str):
        return fix(node, cover=(p in COVER_KEYS))[0]
    if isinstance(node, list):
        return [fix_ar(v, p) for v in node]
    walk(node, p)
    return node


def walk(node, path):
    if isinstance(node, dict):
        for k, v in list(node.items()):
            p = path + "." + k if path else k
            if k.endswith("_en") or k == "en":
                continue                      # the English is verbatim: never touched
            if k.endswith("_ar") or k == "ar":
                node[k] = fix_ar(v, p)
            elif k in PAIR_KEYS:
                fix_pairs(v, raw=(k in RAW_PAIR))
            else:
                walk(v, p)
    elif isinstance(node, list):
        for v in node:
            walk(v, path)



# ---------------------------------------------------------------- safety pass
# Only three renderers hide the Arabic side when it matches the English:
# pair() for MCQ options, for a flow step's text_* / tail_*, and plist()'s list_* items.
# Everywhere else (card_body, note, tcell, model_answer) both sides are always printed,
# so an Arabic copy identical to the English still lands in an RTL box and still needs
# isolating. Put back only the three that collapse.

COLLAPSING = {"list_ar": "list_en", "text_ar": "text_en", "tail_ar": "tail_en"}


def restore_collapsing(orig, new):
    if isinstance(orig, dict) and isinstance(new, dict):
        for k, ov in orig.items():
            if k == "options":
                for a, b in zip(ov, new.get(k, [])):
                    if isinstance(a, list) and len(a) == 2 and a[0] == a[1]:
                        b[1] = b[0]
            elif k in COLLAPSING and COLLAPSING[k] in orig:
                oe = orig[COLLAPSING[k]]
                if isinstance(ov, str) and ov == oe:
                    new[k] = new[COLLAPSING[k]]
                elif isinstance(ov, list) and isinstance(oe, list) and len(ov) == len(oe):
                    for i, (x, y) in enumerate(zip(ov, oe)):
                        if isinstance(x, str) and x == y:
                            new[k][i] = new[COLLAPSING[k]][i]
            else:
                restore_collapsing(ov, new.get(k))
    elif isinstance(orig, list) and isinstance(new, list) and len(orig) == len(new):
        for a, b in zip(orig, new):
            restore_collapsing(a, b)


for f in sys.argv[1:]:
    N = 0
    raw = open(f, encoding="utf8").read()
    d = json.loads(raw)
    orig = json.loads(raw)
    walk(d, "")
    restore_collapsing(orig, d)
    if d != orig:
        json.dump(d, open(f, "w", encoding="utf8"), ensure_ascii=False, indent=1)
        print("%-46s %3d" % (f, N))
```
