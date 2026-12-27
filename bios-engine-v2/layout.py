"""Turns the flat lecture.json (cards, lists, figures one after another) into the approved reference layout:
pictures beside their text or in rows, headed list boxes, boxes that continue over pages, and an MCQ-only bank."""
import importlib.util, os, re, sys
from PIL import Image

ORDER = [1, 3, 0, 2, 2, 0, 3, 1, 0, 2, 1, 3, 3, 1, 2, 0]      # answer positions for the extra questions
FULL, PAD = 176.0, 3.9
plain = lambda s: re.sub(r"[*`_^\[\]]", "", s or "")


def est(e, a, w, lst):
    """Rough height (mm) of one EN/AR pair in a box w mm wide."""
    tw = w - (16.5 if lst else 17)
    ne, na = len(plain(e)), len(plain(a))
    if lst and ne + na <= 76 and max(ne, na) <= 49:
        return 8.5
    return (-(-ne // int(tw / 1.72))) * 5 + (-(-na // int(tw / 1.72))) * 8 + (2 if lst else 6.4)


def rows_of(b):
    return (list(zip(b["list_en"], b["list_ar"])), True) if b.get("list_en") else (list(zip(b["en"], b["ar"])), False)


def as_card(b, rows, lst, head, start=1):
    if not lst:
        return dict(t="card", en=[r[0] for r in rows], ar=[r[1] for r in rows])
    c = dict(t="card", en="", ar="", list_en=[r[0] for r in rows], list_ar=[r[1] for r in rows], start=start)
    if head and "head_en" in b:
        c.update(head_en=b["head_en"], head_ar=b["head_ar"])
    return c


def segs(b, rows, lst, head=True, start=1):
    out = []
    if lst and head and "head_en" in b:
        out.append(dict(t="seg", head_en=b["head_en"], head_ar=b["head_ar"]))
    for i, (e, a) in enumerate(rows):
        out.append(dict(t="seg", list_en=[e], list_ar=[a], start=start + i) if lst else dict(t="seg", en=e, ar=a))
    out[0]["first"] = out[-1]["last"] = True
    return out


def heads(blocks):
    """'Advantages' + list → one box with the heading inside; 'X are:' + points → headed list."""
    out = []
    for b in blocks:
        if b["t"] == "title":
            continue
        b = dict(b)
        if b["t"] == "card":
            for k in ("en", "ar"):
                if not isinstance(b.get(k), list):
                    b[k] = [b[k]] if b.get(k) else []
            if len(b["en"]) >= 3 and plain(b["en"][0]).strip().endswith((":", "namely:")) and not b.get("list_en"):
                b = dict(t="card", en=[], ar=[], list_en=b["en"][1:], list_ar=b["ar"][1:], head_en=b["en"][0], head_ar=b["ar"][0])
            p = out[-1] if out else {}
            if b.get("list_en") and not b["en"] and "head_en" not in b:
                if p.get("t") == "h2" and len(p["en"]) <= 60 or \
                   p.get("t") == "card" and len(p["en"]) == 1 and not p.get("list_en") and plain(p["en"][0]).strip().endswith(":"):
                    out.pop()
                    one = lambda x: x if isinstance(x, str) else x[0]
                    b.update(head_en=one(p["en"]), head_ar=one(p["ar"]))
        out.append(b)
    return out


def arrange(data, folder):
    src = os.path.join(folder, "source", "extra.py")
    ex = None
    if os.path.exists(src):
        spec = importlib.util.spec_from_file_location("extra", src)
        ex = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(ex)
    blocks = data["blocks"]
    if hasattr(ex, "tweak"):
        blocks = ex.tweak(blocks)
    data["blocks"] = figures(heads(blocks), folder)
    # question bank: MCQs only, each with its answer underneath
    old = [q for q in data["questions"]["mcq"] if "answer" in q]
    new = [dict(q) for q in getattr(ex, "extra", [])]
    for n, q in enumerate(new):
        assert len(q["options"]) == 4, q["en"]
        k = ORDER[n % 16]
        q["options"] = q["options"][1:]
        q["options"].insert(k, getattr(ex, "extra")[n]["options"][0])
        q["answer"] = "abcd"[k]
    text, pics = [q for q in old if not q.get("img")], [q for q in old if q.get("img")]
    data["questions"] = dict(mcq=text + new + pics, answers_inline=True)
    data["meta"].setdefault("merge_questions", True)
    data["meta"]["merge_questions"] = True
    print(len(data["questions"]["mcq"]), "MCQs")


def figures(B, folder):
    def asp(f):
        w, h = Image.open(os.path.join(folder, f["src"])).size
        return w / h

    def solo(f):
        a, h = asp(f), float(f.get("h", "46mm")[:-2])
        h = min(h * .88 if h > 55 else h, (150 if a > 2.2 else 118) / a)
        return dict(t="figure", src=f["src"], en=f["en"], ar=f["ar"], hug=h)

    out, i = [], 0
    while i < len(B):
        b = B[i]
        if b["t"] == "figure":
            j = i
            while j < len(B) and B[j]["t"] == "figure":
                j += 1
            run = B[i:j]
            nxt = B[j] if j < len(B) else {}
            p = out[-1] if out else {}
            cap = nxt.get("t") == "card" and re.match(r"\**(fig|figure)\b", plain((nxt.get("en") or [""])[0]).lower())
            if len(run) == 1 and asp(run[0]) < 2.1 and float(run[0].get("h", "46mm")[:-2]) < 60:
                txt = nxt if cap else (p if p.get("t") == "card" and not p.get("cap") else None)
                if txt:
                    f, a = run[0], asp(run[0])
                    w = 58.0 if a > 1.25 else (50.0 if a > .9 else 40.0)
                    hug = (w - PAD) / a
                    if hug > 62:
                        hug, w = 62, 62 * a + PAD
                    rows, lst = rows_of(txt)
                    k, h = 0, (9 if "head_en" in txt else 2)
                    while k < len(rows) and (k == 0 or h < hug + 8):
                        h += est(*rows[k], FULL - 3.6 - w, lst); k += 1
                    if len(rows) - k == 1:                      # never leave a single point behind
                        k += 1
                    if not cap:
                        out.pop()
                    out.append(dict(t="side", w=f"{w:.1f}mm", blocks=[as_card(txt, rows[:k], lst, True)],
                                    figure=dict(src=f["src"], en=f["en"], ar=f["ar"], hug=hug)))
                    if k < len(rows):
                        out.append(dict(as_card(txt, rows[k:], lst, False, k + 1), rest=True, cap=True))
                    i = j + (1 if cap else 0)
                    continue
            # rows of pictures
            k = 0
            while k < len(run):
                grp, tot = [run[k]], asp(run[k])
                while k + len(grp) < len(run) and len(grp) < 4:
                    a = asp(run[k + len(grp)])
                    n = len(grp) + 1
                    if a > 2.3 or grp and asp(grp[0]) > 2.3 or (FULL - 4 * (n - 1) - PAD * n - 4) / (tot + a) < 38:
                        break
                    grp.append(run[k + len(grp)]); tot += a
                n = len(grp)
                if n == 1:
                    out.append(solo(grp[0]))
                else:
                    hug = min((FULL - 4 * (n - 1) - PAD * n - 4) / tot, max(44, max(float(g.get("h", "46mm")[:-2]) for g in grp) * .9))
                    out.append(dict(t="figrow", items=[dict(src=g["src"], en=g["en"], ar=g["ar"], hug=hug) for g in grp]))
                k += n
            i = j
            continue
        out.append(b)
        i += 1
    done = []
    for b in out:
        if b["t"] == "card":
            rows, lst = rows_of(b)
            done += segs(b, rows, lst, start=b.get("start", 1))
        else:
            done.append(b)
    return done
