"""Layout hints for the reference style: which cards of Lecture 1 are numbered points (the text itself is untouched)."""
import re
SUB = re.compile(r"^\*[A-Z][a-z]+\*$")          # a line that is only '*Advantages*', '*Uses*'…
LISTS = {9, 11, 13, 31, 45, 71, 116}            # whole card = points
HEADED = {15: (0, 6), 51: (0, 3), 98: (1, 5), 105: (0, 5), 108: (0, 4), 112: (1, 5)}   # (heading, end of its points)

def tweak(blocks):
    lab = lambda s: re.sub(r"^\*([^*]+:)\*", r"**\1**", s)
    lst = lambda e, a, **k: dict(t="card", en=[], ar=[], list_en=e, list_ar=a, **k)
    txt = lambda e, a: dict(t="card", en=e, ar=a)
    out = []
    for n, b in enumerate(blocks):
        if b["t"] != "card":
            out.append(b); continue
        e, a = b["en"], b["ar"]
        e, a = ([e], [a]) if isinstance(e, str) else (e, a)
        e = [lab(x) for x in e]
        if n in LISTS:
            out.append(lst(e, a)); continue
        cuts = [(i, None) for i, x in enumerate(e) if SUB.match(x)]
        if n in HEADED:
            cuts = [HEADED[n]]
        else:
            cuts = [(i, cuts[k + 1][0] if k + 1 < len(cuts) else len(e)) for k, (i, _) in enumerate(cuts)]
        if n == 91:                             # the closing paragraph on composites is not one of the disadvantages
            cuts[-1] = (cuts[-1][0], len(e) - 1)
        pos = 0
        for i, j in cuts:
            if i > pos:
                out.append(txt(e[pos:i], a[pos:i]))
            out.append(lst(e[i + 1:j], a[i + 1:j], head_en=e[i].strip("*") if SUB.match(e[i]) else e[i], head_ar=re.sub(r"^\*+([^*]+)\*+$", r"\1", a[i])))
            pos = j
        if pos < len(e):
            out.append(txt(e[pos:], a[pos:]))
    return out
