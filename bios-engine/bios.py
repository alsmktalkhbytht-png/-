#!/usr/bin/env python3
"""BIOS engine: lecture.json -> HTML -> Chromium -> PDF (booklet + optional separate question bank)."""
import html, json, os, re, shutil, subprocess, sys

ENG = os.path.dirname(os.path.abspath(__file__))
BODY_MM = 240.0
DEFAULTS = {"brand": "BIOS", "telegram": "BIOS0t", "unit_label": "LEC", "kind": "Theory — نظري"}
ORD_F = ["الأولى", "الثانية", "الثالثة", "الرابعة", "الخامسة", "السادسة", "السابعة", "الثامنة", "التاسعة", "العاشرة"]
STAGES = {"first": "الأولى", "second": "الثانية", "third": "الثالثة", "fourth": "الرابعة"}


# ------------------------------------------------------------------ inline markup
def md(s):
    s = html.escape(s or "", quote=False).replace("\\*", "\x00")
    s = re.sub(r"__(.+?)__", r'<i class="sp">\1</i>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r'<b class="t">\1</b>', s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", s)
    s = re.sub(r"`(.+?)`", r'<bdi dir="ltr" class="lt">\1</bdi>', s)
    s = re.sub(r"\^\^(.+?)\^\^", r'<span class="mark">\1</span>', s)
    s = s.replace("[[cut]]", '<span class="cut" dir="ltr">[text cut off in the original file]</span>')
    s = s.replace("[[قطع]]", '<span class="cut" dir="rtl">[النص مقطوع في الملف الأصلي]</span>')
    return s.replace("\x00", "*")


def plain(s): return re.sub(r"[*`_^\[\]]", "", s or "")
def as_list(x): return x if isinstance(x, list) else ([x] if x not in (None, "") else [])


# ------------------------------------------------------------------ blocks
class Ctx:
    def __init__(self, M, base):
        self.M, self.base, self.fig, self.sec = M, base, 0, 0

    def src(self, p): return "file://" + os.path.abspath(os.path.join(self.base, p))


def pair(e, a, li=None):
    short = len(plain(e)) <= 46 and len(plain(a)) <= 44 and e and a
    nb_e = f'<span class="nb">{li}</span>' if li else ""
    nb_a = f'<span class="nb">{li}</span>' if li else ""
    return (f'<div class="pr {"short" if short else "long"}{" li" if li else ""}">'
            f'<div class="e" dir="ltr">{nb_e}{md(e)}</div><div class="a" dir="rtl">{nb_a}{md(a)}</div></div>')


def b_card(b, cx):
    en, ar = as_list(b.get("en")), as_list(b.get("ar"))
    assert len(en) == len(ar), f"en/ar sentence lists differ: {en[:1]}"
    rows = [pair(e, a) for e, a in zip(en, ar)]
    le, la = b.get("list_en", []), b.get("list_ar", [])
    assert len(le) == len(la), f"list lengths differ: {le[:1]}"
    for i, (e, a) in enumerate(zip(le, la), 1):
        rows.append(pair(e, a, "ABCDEFGH"[i - 1] if b.get("alpha") else i))
    step = 2  # long cards are cut into chunks so pages fill up (no sentence is dropped)
    return [(f'<div class="card">{"".join(rows[i:i + step])}</div>', False) for i in range(0, len(rows), step)]


def b_section(b, cx):
    cx.sec += 1
    return (f'<div class="sec"><span class="sn">{cx.sec}</span><div class="sb"><span dir="ltr">{md(b["en"])}</span>'
            f'<span dir="rtl">{md(b["ar"])}</span></div></div>'), True


def b_h2(b, cx):
    return f'<div class="h2"><span dir="ltr">{md(b["en"])}</span><span dir="rtl">{md(b["ar"])}</span></div>', True


def b_figure(b, cx):
    cx.fig += 1
    n = cx.fig
    st = f'height:{b["h"]};object-fit:{b.get("fit", "contain")}' if b.get("h") else ""
    return (f'<figure class="fig"><div class="im"><img src="{cx.src(b["src"])}" style="{st}"></div>'
            f'<figcaption><span dir="ltr"><b>Figure {n}.</b> {md(b["en"])}</span>'
            f'<span dir="rtl"><b>الشكل {n}.</b> {md(b["ar"])}</span></figcaption></figure>'), False


def b_table(b, cx):
    w = b.get("widths", [])
    head = "".join(f'<th style="{"width:" + w[i] if i < len(w) and w[i] else ""}">{md(h)}</th>' for i, h in enumerate(b["head"]))
    rows = ""
    for r in b["rows"]:
        cells = ""
        for i, c in enumerate(r):
            cls = "k" if i in b.get("key_cols", []) else ""
            if isinstance(c, list):  # [english, arabic]
                cells += f'<td class="{cls}">{md(c[0])}<span class="x" dir="rtl">{md(c[1])}</span></td>'
            else:
                cells += f'<td class="{cls}">{md(c)}</td>'
        rows += f"<tr>{cells}</tr>"
    return f'<table class="tb"><tr>{head}</tr>{rows}</table>', False


def b_note(b, cx):
    return f'<div class="note">{pair(b["en"], b["ar"])}</div>', False


def b_title(b, cx):
    M = cx.M
    return (f'<div class="tband"><div class="tb1"><small>{M["unit_label"]}</small><b>{M["unit_no"]}</b></div>'
            f'<div class="tb2"><span dir="ltr">{md(M["title_en"])}</span><span dir="rtl">{md(M["title_ar"])}</span></div></div>'), True


BLOCKS = {"card": b_card, "section": b_section, "h2": b_h2, "figure": b_figure, "table": b_table,
          "note": b_note, "title": b_title}


# ------------------------------------------------------------------ questions
def letters(n): return "abcdefgh"[n]


def q_items(Q, cx, M):
    items = []
    n = 0
    H = lambda en, ar: (f'<div class="tband"><div class="tb1" style="width:14mm"><b style="font-size:13pt">Q</b></div>'
                        f'<div class="tb2" style="font-size:12.6pt"><span dir="ltr">{en}</span><span dir="rtl">{ar}</span></div></div>', True)
    items.append((b_title({}, Ctx(dict(M, title_en="Question Bank", title_ar="بنك الأسئلة", unit_label=M["unit_label"]), cx.base))[0], True))
    mcq = Q.get("mcq", [])
    imgq = [q for q in mcq if q.get("img")]
    if mcq:
        items.append(b_section({"en": "Multiple choice", "ar": "اختيار من متعدد"}, cx))
        for q in mcq:
            if "topic_en" in q:
                items.append((f'<div class="h2"><span dir="ltr">{md(q["topic_en"])}</span><span dir="rtl">{md(q["topic_ar"])}</span></div>', True))
                continue
            n += 1
            img = f'<div class="qimg"><img src="{cx.src(q["img"])}" style="height:{q.get("img_h", "36mm")}"></div>' if q.get("img") else ""
            ops = "".join(f'<div class="o" dir="ltr"><span class="l">{letters(i).upper()}</span><span>{md(o[0])}</span></div>'
                          f'<div class="oa"><span class="l">{letters(i).upper()}</span><span>{md(o[1])}</span></div>'
                          for i, o in enumerate(q["options"]))
            items.append((f'<div class="qb"><div class="qh"><span class="qn">{n}</span><div class="qt"><div class="e" dir="ltr">{md(q["en"])}</div>'
                          f'<div class="a" dir="rtl">{md(q["ar"])}</div></div></div>{img}<div class="op">{ops}</div></div>', False))
    tf = Q.get("tf", [])
    if tf:
        items.append(b_section({"en": "True or false", "ar": "صح وخطأ"}, cx))
        for i, q in enumerate(tf, 1):
            items.append((f'<div class="qb"><div class="qh"><span class="qn">{i}</span><div class="qt"><div class="e" dir="ltr">{md(q["en"])}</div>'
                          f'<div class="a" dir="rtl">{md(q["ar"])}</div></div></div><div class="tfa"><span>T — صح</span><span>F — خطأ</span></div></div>', False))
    for key, en, ar, lines in (("traps", "Tricky questions", "أسئلة المقالب", 2), ("important", "Important questions", "الأسئلة المهمة", 5)):
        L = Q.get(key, [])
        if not L: continue
        items.append(b_section({"en": en, "ar": ar}, cx))
        for i, q in enumerate(L, 1):
            items.append((f'<div class="qb"><div class="qh"><span class="qn">{i}</span><div class="qt"><div class="e" dir="ltr">{md(q["en"])}</div>'
                          f'<div class="a" dir="rtl">{md(q["ar"])}</div></div></div>'
                          f'<div class="lines">{"<div></div>" * lines}</div></div>', False))
    # ---- solutions
    items.append(b_section({"en": "Answer key", "ar": "الحلول"}, cx))
    if mcq:
        qs = [q for q in mcq if "answer" in q]
        g = "".join(f'<div><b>{i}</b><span>{q["answer"].upper()}</span></div>' for i, q in enumerate(qs, 1))
        items.append((f'<div class="h2"><span>Multiple choice</span><span dir="rtl">الاختيار من متعدد</span></div>', True))
        items.append((f'<div class="keygrid">{g}</div>', False))
    if tf:
        g = "".join(f'<div><b>{i}</b><span>{q["answer"]}</span></div>' for i, q in enumerate(tf, 1))
        items.append((f'<div class="h2"><span>True or false</span><span dir="rtl">صح وخطأ</span></div>', True))
        items.append((f'<div class="keygrid">{g}</div>', False))
    for key, en, ar in (("traps", "Tricky questions", "أسئلة المقالب"), ("important", "Important questions", "الأسئلة المهمة")):
        L = Q.get(key, [])
        if not L: continue
        items.append((f'<div class="h2"><span>{en}</span><span dir="rtl">{ar}</span></div>', True))
        for i, q in enumerate(L, 1):
            items.append((f'<div class="card">{pair("**" + str(i) + ".** " + q["answer_en"], "**" + str(i) + ".** " + q["answer_ar"])}</div>', False))
    return items


# ------------------------------------------------------------------ pages
def hdr(M, sub):
    return (f'<div class="hdr"><div class="hb u"><span>{sub[0]}</span><span class="sep"></span><i dir="rtl">{sub[1]}</i></div>'
            f'<div class="hc"><div class="e">{M["subject_en"]}</div><div class="a" dir="rtl">{M["subject_ar"]}</div></div>'
            f'<div class="hb w"><b>BIOS</b></div></div><div class="hrule"></div>')


def page(M, content, n, sub):
    return (f'<section class="page">{hdr(M, sub)}<div class="body">{content}</div>'
            f'<div class="mr"><span>BIOS · TELEGRAM · {M["telegram"]}</span></div>'
            f'<div class="ftr"><span class="tg">TELEGRAM <b>@{M["telegram"]}</b></span><span class="pn">{n}</span></div></section>')


def cover(M, cx, kind_label):
    ins = (f'<div class="cv-ins"><div class="k">INSTRUCTOR · التدريسي</div><div class="v" dir="rtl">{M["instructor"]}</div><span class="l"></span></div>'
           if M.get("instructor") else "")
    chips = f'<span class="cv-chip" dir="rtl">{kind_label}</span>' + (f'<span class="cv-chip" dir="rtl">{M["stage_ar"]}</span>' if M.get("stage_ar") else "")
    org = f'<div class="cv-org" dir="rtl">{M["org_ar"]}</div>' if M.get("org_ar") else ""
    return (f'<section class="page cover"><div class="cv-top"></div><div class="cv-f1"></div><div class="cv-f2"></div>'
            f'<div class="cv-logo"><img src="file://{ENG}/brand/logo_{M["theme"]}.png"></div>'
            f'<div class="cv-subj"><div class="e">{M["subject_en"]}</div><div class="a" dir="rtl">{M["subject_ar"]}</div></div>'
            f'{org}<div class="cv-sep"></div>'
            f'<div class="cv-badge"><span dir="ltr">{M["unit_label"]} {M["unit_no"]}</span><span dir="rtl">{M["unit_ar"]}</span></div>'
            f'<div class="cv-box"><div class="a" dir="rtl">{md(M["title_ar"])}</div><div class="e" dir="ltr">{md(M["title_en"])}</div></div>'
            f'<div class="cv-chips">{chips}</div>{ins}'
            f'<div class="cv-foot"><b>BIOS</b><i>·</i><span>Telegram @{M["telegram"]}</span></div></section>')


def fonts():
    f = "".join(f"@font-face{{font-family:Mada;src:url(file://{ENG}/fonts/Mada-{n}.ttf);font-weight:{w}}}"
                for n, w in [("Light", 300), ("Regular", 400), ("Medium", 500), ("SemiBold", 600), ("Bold", 700), ("ExtraBold", 800), ("Black", 900)])
    f += f"@font-face{{font-family:AmiriQ;src:url(file://{ENG}/fonts/AmiriQuran-Regular.ttf)}}"
    f += f"@font-face{{font-family:Playfair;src:url(file://{ENG}/fonts/playfair-display-latin-900-italic.woff2);font-weight:900;font-style:italic}}"
    return f


def doc(M, inner):
    css = fonts() + open(f"{ENG}/themes/{M['theme']}.css").read() + open(f"{ENG}/style.css").read()
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{inner}</body></html>'


def node(*args):
    env = dict(os.environ, NODE_PATH=subprocess.check_output(["npm", "root", "-g"]).decode().strip())
    return subprocess.run(["node", f"{ENG}/render.js", *args], env=env, capture_output=True, text=True, check=True).stdout


def paginate(M, items, build):
    meas = "".join(f'<div class="mb" data-m="{i}">{h}</div>' for i, (h, k) in enumerate(items))
    p = f"{build}/measure.html"
    open(p, "w").write(doc(M, f'<div class="measure">{meas}</div>'))
    H = json.loads(node("measure", p))
    pages, cur, hc = [], [], 0.0
    for i, (h, keep) in enumerate(items):
        need, j = H[str(i)], i
        while keep and j + 1 < len(items):
            j += 1
            need += H[str(j)]
            if not items[j][1]: break
        if cur and hc + need > BODY_MM:
            pages.append(cur); cur, hc = [], 0.0
        cur.append(f'<div class="mb">{h}</div>'); hc += H[str(i)]
    if cur: pages.append(cur)
    return pages


def file_stem(M):
    if M.get("file_name"): return M["file_name"]
    n = int(M["unit_no"]) if str(M["unit_no"]).isdigit() else 0
    kind = "نظري" if "نظري" in M["kind"] else "عملي"
    return f'{M["brand"]} - {M.get("short_ar", M["subject_ar"])} {kind} المحاضرة {ORD_F[n - 1] if 0 < n <= len(ORD_F) else M["unit_no"]}'


def render(M, pages_html, out, build, tag, cx, with_cover):
    allp = ([cover(M, cx, M["kind_ar"])] if with_cover else [])
    sub = (f'{M["unit_en"]}', M["unit_ar"]) if tag == "book" else ("Questions", "الأسئلة")
    for i, pg in enumerate(pages_html, 1):
        allp.append(page(M, "".join(pg), i, sub))
    p = f"{build}/{tag}.html"
    open(p, "w").write(doc(M, "".join(allp)))
    shots = f"{build}/{tag}-pages"
    shutil.rmtree(shots, ignore_errors=True); os.makedirs(shots)
    print(node("pdf", p, out, shots).strip())
    print(out, f"({len(pages_html)} pages{' + cover' if with_cover else ''})")


def build(path):
    d = os.path.dirname(os.path.abspath(path))
    J = json.load(open(path))
    M = {**DEFAULTS, **J["meta"]}
    stage_ar = (M.get("stage") or "").split("—")[-1].strip()
    M["stage_ar"] = f"المرحلة {stage_ar}" if stage_ar else ""
    third = stage_ar == "الثالثة"
    M["theme"] = M.get("theme", "blush" if third else "wineoat")
    merge = M.get("merge_questions", third)
    M["kind_ar"] = "نظري · Theory" if "نظري" in M["kind"] else "عملي · Practical"
    bd = f"{d}/.build"; os.makedirs(bd, exist_ok=True)
    cx = Ctx(M, d)
    items = []
    for b in J["blocks"]:
        r = BLOCKS[b["t"]](b, cx)
        items += r if isinstance(r, list) else [r]
    stem = file_stem(M)
    qitems = q_items(J["questions"], Ctx(M, d), M) if J.get("questions") else []
    if merge and qitems:
        items += qitems; qitems = []
    pages = paginate(M, items, bd)
    render(M, pages, f"{d}/{stem}.pdf", bd, "book", cx, True)
    if qitems:
        qp = paginate(M, qitems, bd)
        render(M, qp, f"{d}/{stem} - الأسئلة.pdf", bd, "questions", cx, False)


if __name__ == "__main__":
    build(sys.argv[1])
