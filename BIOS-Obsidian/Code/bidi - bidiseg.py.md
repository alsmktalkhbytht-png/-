---
source: BIOS-Obsidian/tools/scripts/bidi/bidiseg.py
handouts: []
saved: 2026-12-28
tags: [bios, code, bidi]
---
# bidi/bidiseg.py

يقطّع المقطع المحصود عند الفاصل الذي يفصل بندين فعلًا، مع استثناء الأسماء العلمية.

جزء من سلسلة فحص اتجاه النص المختلط — انظر `BIOS-Obsidian/tools/scripts/bidi/README.md`.

```python
"""Split a harvested Latin run where '. ' or ', ' really separates two items.

The whole repo yields only 24 runs with such a separator, so the ones that are a
single term are listed by hand rather than guessed at by a regex."""
import re

KEEP_WHOLE = {
    "E. coli", "G. mesnili", "H. influenzae", "Staph. epidermidis",
    "T. pallidum", "T. tenax", "T. vaginalis", "Tech Lab E. histolytica II",
    "E.C. 6.4.1.1", "Score 0, 1, 3",
}
SPLIT = re.compile(r"(?<=[.,])\s+")
# a percent sign or a micro sign counts as part of a token, so "37%–47%" and "20 µL"
# are runs whose two halves can swap, not single tokens
INNER = re.compile(r"[A-Za-z0-9%\u00B5\u207A-\u207F][ .,/+\u2013\u2014-]+[A-Za-z0-9%\u00B5\u207A-\u207F]")


def seg(t):
    """Return the pieces of t that bidi could re-order (single tokens dropped)."""
    parts = [t] if t in KEEP_WHOLE else [p.strip(" .,") for p in SPLIT.split(t)]
    return [p for p in parts if p and INNER.search(p)]
```
