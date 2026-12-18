---
source: BIOS-Obsidian/tools/scripts/bidicheck/bidiscan.py
handouts: []
saved: 2026-12-18
tags: [bios, code]
---
# bidiscan.py — كشف المقاطع اللاتينية غير المغلّفة داخل النص العربي

```python
"""Flag Arabic strings holding a Latin/number run that bidi will re-order.

A run reverses when it has an internal separator (space, hyphen, dash, slash, dot)
and is NOT wrapped in backticks, which the engine turns into <bdi dir="ltr">.
Proved in Chromium: "1-12" inside rtl renders "12-1"; inside a bdi it renders "1-12".
"""
import json, re, sys

AR = re.compile(r"[\u0600-\u06FF]")
# a Latin/number run with something between two alphanumerics
RUN = re.compile(r"[A-Za-z0-9\u207A-\u207F\u00B5][A-Za-z0-9 .,/+%\u2013\u2014\u207A-\u207F\u00B5-]*[A-Za-z0-9\u207A-\u207F%]")


def strip_ticks(s):
    return re.sub(r"`[^`]*`", "\x00", s)          # blank out what is already protected


def suspects(s):
    out = []
    for m in RUN.finditer(strip_ticks(s)):
        t = m.group().strip()
        if len(t) < 2 or "\x00" in t:
            continue
        if not re.search(r"[A-Za-z0-9][ .,/+\u2013\u2014-]+[A-Za-z0-9]", t):
            continue                               # single token: bidi leaves it alone
        out.append(t)
    return out


def walk(node, path, hits):
    if isinstance(node, str):
        if path.endswith(("_ar", "ar")) or "ar" in path.split("."):
            if AR.search(node) or path.endswith("options"):
                for t in suspects(node):
                    hits.append((path, t, node[:90]))
    elif isinstance(node, dict):
        for k, v in node.items():
            walk(v, path + "." + k, hits)
    elif isinstance(node, list):
        for i, v in enumerate(node):
            walk(v, path, hits)


for f in sys.argv[1:]:
    d = json.load(open(f, encoding="utf8"))
    hits = []
    walk(d.get("blocks", []), "blocks.ar", hits) if False else None
    walk(d, "", hits)
    # also: option Arabic cells that are pure Latin with a space
    for m in d.get("questions", {}).get("mcq", []):
        for o in m.get("options", []):
            if len(o) == 2 and o[0] != o[1] and not AR.search(o[1]) and suspects(o[1]):
                hits.append(("options", o[1], "(no Arabic at all)"))
    print("=" * 70)
    print(f, "->", len(hits), "suspect runs")
    seen = set()
    for p, t, ctx in hits:
        if (p, t) in seen:
            continue
        seen.add((p, t))
        print("  %-28s %-22s | %s" % (p[-28:], t, ctx))
```
