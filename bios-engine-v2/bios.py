"""BIOS handout engine — turns one lecture.json into the BIOS-styled booklet PDF
(and, when the JSON has a "questions" section, the matching question-bank PDF).

usage:  python3 bios-engine/bios.py path/to/lecture.json [--html-only]

Pagination is automatic: every block is measured in Chromium, then packed onto
A4 pages; section and sub-heading bars always stay with the block after them.
"""
import html, json, os, random, re, subprocess, sys

ENGINE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ENGINE)
from art import biohazard, radiation  # noqa: E402

BODY_MM = 240.0                                   # usable height of .body
M = {}                                            # lecture meta, set by load()


# ------------------------------------------------------------------ inline markup
def md(s):
    """**bold**  *italic*  __bold italic species__  `LTR run inside Arabic`
    ^^mark^^  [[cut]] / [[قطع]] = text cut off in the original file."""
    s = html.escape(s or "", quote=False).replace("\\*", "\x00")       # \* = a literal asterisk
    s = re.sub(r"__(.+?)__", r'<i class="sp">\1</i>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r'<b class="t">\1</b>', s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", s)
    s = re.sub(r"`(.+?)`", r'<bdi dir="ltr" class="lt">\1</bdi>', s)
    s = re.sub(r"\^\^(.+?)\^\^", r'<span class="mark">\1</span>', s)
    s = s.replace("[[cut]]", '<span class="cut" dir="ltr">[text cut off in the original file]</span>')
    s = s.replace("[[قطع]]", '<span class="cut" dir="rtl">[النص مقطوع في الملف الأصلي]</span>')
    return s.replace("\x00", "*")


def en(s): return f'<p class="en" dir="ltr">{md(s)}</p>'
def ar(s): return f'<p class="ar" dir="rtl">{md(s)}</p>'


# ------------------------------------------------------------------ components
def sentences(e, a):
    """en/ar may each be one string or a list of sentences (same length): every English
    sentence is followed directly by its Arabic translation."""
    if isinstance(a, list) and not e:           # Arabic-only paragraph split into sentences
        e = [""] * len(a)
    if isinstance(e, list):
        assert isinstance(a, list) and len(a) == len(e), f"en/ar sentence lists differ: {e!r}"
        return list(zip(e, a))
    return [(e, a)]


def card_body(e, a, e_extra="", a_extra=""):
    rows = sentences(e, a)
    out = ""
    for k, (se, sa) in enumerate(rows):
        last = k == len(rows) - 1
        cont = " cont" if k else ""
        has_en = se or (last and e_extra)
        has_ar = sa or (last and a_extra)
        if has_en or not has_ar:
            out += f'<div class="c-en{cont}"><span class="chip">EN</span>{en(se) if se else ""}{e_extra if last else ""}</div>'
        if has_ar or not has_en:
            out += f'<div class="c-ar{cont}"><span class="chip chip-ar">AR</span>{ar(sa) if sa else ""}{a_extra if last else ""}</div>'

    return out


def card(e, a, e_extra="", a_extra="", cls=""):
    return f'<div class="card {cls}">{card_body(e, a, e_extra, a_extra)}</div>'



SHORT = 38   # an EN/AR pair this short sits on one line; longer pairs stack (Arabic under English)


def is_short(e, a, limit=SHORT):
    plain = lambda x: re.sub(r"[*_`^\[\]]", "", x or "")
    le, la = len(plain(e)), len(plain(a))
    return le + la <= 2 * limit and max(le, la) <= 1.3 * limit


def pair(e, a, limit=SHORT):
    """English with its Arabic translation: side by side when short, Arabic underneath when long."""
    lay = "inline" if is_short(e, a, limit) else "stack"
    return f'<div class="pr {lay}">{en(e) if e else ""}{ar(a) if a and a != e else ""}</div>'


def pairs(e, a):
    """One point: a single pair, or (lists) every sentence followed by its own translation."""
    if not isinstance(e, list):
        return pair(e, a)
    return '<div class="prs">' + "".join(pair(se, sa) for se, sa in sentences(e, a)) + "</div>"


def plist(items_en, items_ar, alpha=False, start=1):
    """Numbered (or lettered) points, each followed immediately by its own translation.
    start: first number, so a long list split over two cards keeps counting (4, 5, 6…)."""
    rows = "".join(f'<li><span class="nb">{"ABCDEFGHIJ"[i - 1] if alpha else i}</span>{pairs(e, a)}</li>'
                   for i, (e, a) in enumerate(zip(items_en, items_ar), start))
    return f'<ol class="pl">{rows}</ol>'


def list_head(b):
    return f'<div class="lh"><span dir="ltr">{md(b["head_en"])}</span><span dir="rtl">{md(b["head_ar"])}</span></div>'


def flow(b):
    """A chain of steps. Steps with explanatory text stack vertically with ↓; bare labels run in a row with arrows."""
    head = ""
    if b.get("en") or b.get("ar"):
        head = f'<div class="fl-h"><span dir="ltr">{md(b.get("en", ""))}</span><span dir="rtl">{md(b.get("ar", ""))}</span></div>'
    steps = b["steps"]
    if any(x.get("text_en") for x in steps):
        body = '<div class="fl-v">' + '<div class="fl-ar">↓</div>'.join(
            f'<div class="fl-box"><div class="fl-l"><span dir="ltr">{md(x["en"])}</span><span dir="rtl">{md(x["ar"])}</span></div>'
            f'{pair(x["text_en"], x["text_ar"]) if x.get("text_en") else ""}</div>' for x in steps) + "</div>"
    else:
        rtl = not any(x.get("en") for x in steps)            # Arabic-only chain reads right to left
        body = f'<div class="fl-r{" rtl" if rtl else ""}">' + f'<span class="fl-arr">{"←" if rtl else "→"}</span>'.join(
            f'<span class="fl-p"><b dir="ltr">{md(x["en"])}</b><i dir="rtl">{md(x["ar"])}</i></span>' for x in steps) + "</div>"
    tail = f'<div class="fl-t">{pair(b["tail_en"], b["tail_ar"])}</div>' if b.get("tail_en") else ""
    return f'<div class="card fl">{head}{body}{tail}</div>'


def sec(n, e, a):
    return f'<div class="sec"><span class="sn">{n}</span><div class="sb"><span dir="ltr">{md(e)}</span><span dir="rtl">{md(a)}</span></div></div>'


def h2(e, a): return f'<div class="h2"><span dir="ltr">{md(e)}</span><span dir="rtl">{md(a)}</span></div>'


def unit_title(e, a):
    return (f'<div class="lt-band"><div class="lt-box"><small>{M["unit_label"]}</small><b>{M["unit_no"]}</b></div>'
            f'<span class="lt-en" dir="ltr">{md(e)}</span><span class="lt-ar" dir="rtl">{md(a)}</span></div>')


def rule(n, e, a): return f'<div class="rule"><span class="rn">{n}</span>{card(e, a)}</div>'


def group(b, alt=False):
    sub = ""
    if b.get("sub_en") or b.get("sub_ar"):
        sub = f'<div class="rg-s"><span dir="ltr">{md(b.get("sub_en", ""))}</span><span dir="rtl">{md(b.get("sub_ar", ""))}</span></div>'
    return (f'<div class="rg card"><div class="rg-h{' alt' if alt else ''}"><span dir="ltr">{md(b["title_en"])}</span>'
            f'<span dir="rtl">{md(b["title_ar"])}</span></div>{sub}{card_body(b["en"], b["ar"])}</div>')


def note(e, a, label=("Note", "ملاحظة")):
    body = "".join((en(se) if se else "") + (ar(sa) if sa else "") for se, sa in sentences(e, a))
    return f'<div class="note"><span class="np">{label[0]} &nbsp; <span dir="rtl">{label[1]}</span></span>{body}</div>'


FIG = {"n": 0}


def fig(f, base):
    FIG["n"] += 1
    n = FIG["n"]
    if f.get("symbols"):
        art = {"biohazard": (biohazard, "BIOHAZARD", "خطر بيولوجي"), "radiation": (radiation, "RADIATION HAZARD", "خطر إشعاعي")}
        body = '<div class="sym">' + "".join(
            f'<div>{art[k][0](tri="#d9b45a", fill="#1e1b1c", edge="#1e1b1c")}<div class="l1">{art[k][1]}</div><div class="l2" dir="rtl">{art[k][2]}</div></div>'
            for k in f["symbols"]) + "</div>"
    else:
        src = os.path.join(base, f["src"])
        if f.get("width"):
            st = f'width:{f["width"]};display:block;margin:0 auto'
        elif f.get("hug"):                         # exact height, the frame hugs the picture
            st = f'height:{f["hug"]:.1f}mm;width:auto'
        elif f.get("h"):
            st = f'height:{f["h"]};object-fit:{f.get("fit", "contain")};object-position:center 40%;width:100%'
        else:
            st = "width:100%"
        body = f'<img src="{src}" style="{st}">'
    return (f'<figure class="fig"><div class="fig-c">{body}</div><figcaption><span dir="ltr"><b>Figure {n}.</b> {md(f.get("en", ""))}</span>'
            f'<span dir="rtl"><b>الشكل {n}.</b> {md(f.get("ar", ""))}</span></figcaption></figure>')


def cell(c):
    """A table cell: plain text, or [en, ar] — the English with its own Arabic translation under it."""
    if isinstance(c, list):
        return f'<div class="tc-en" dir="ltr">{md(c[0])}</div><div class="tc-ar" dir="rtl">{md(c[1])}</div>'
    return md(c)


def table(b):
    ar_cols, key_cols = set(b.get("ar_cols", [])), set(b.get("key_cols", []))
    w = b.get("widths", [])
    th = "".join(f'<th{" dir=rtl" if i in ar_cols else ""}{f" style=width:{w[i]}" if i < len(w) and w[i] else ""}>{cell(h)}</th>'
                 for i, h in enumerate(b["head"]))
    rows = ""
    for r in b["rows"]:
        tds = ""
        for i, c in enumerate(r):
            cls = "a" if i in ar_cols else ("k" if i in key_cols else "")
            if b.get("numbered") and i == 0:
                tds += f'<td style="text-align:center;color:var(--red);font-weight:800">{md(c)}</td>'
            else:
                tds += f'<td class="{cls}">{cell(c)}</td>'
        rows += f"<tr>{tds}</tr>"
    t = f'<table class="tb">{"<tr>" + th + "</tr>"}{rows}</table>'
    if b.get("style") == "summary":
        return (f'<div class="sum"><span class="pillh">{md(b.get("label_en", "Summary"))} '
                f'<span dir="rtl">{md(b.get("label_ar", "خلاصة الجدول"))}</span></span>{t}</div>')
    return t


# ------------------------------------------------------------------ blocks → html
def render_block(b, st, base):
    """Return (html, keep_with_next)."""
    t = b["t"]
    if t == "section":
        st["sec"] += 1
        st["rule"] = 0
        top = '<div style="height:2mm"></div>' if st["sec"] > 1 else ""
        return top + sec(st["sec"], b["en"], b["ar"]), True
    if t == "h2":
        return h2(b["en"], b["ar"]), True
    if t == "seg":                                  # a slice of a box that may continue on the next page
        cls = "sg" + (" f" if b.get("first") else "") + (" l" if b.get("last") else "")
        if "head_en" in b:
            return f'<div class="{cls}">{list_head(b)}</div>', True
        if b.get("list_en"):
            return f'<div class="{cls}"><div class="c-list">{plist(b["list_en"], b["list_ar"], start=b.get("start", 1))}</div></div>', False
        body = card_body(b["en"], b["ar"])
        if not b.get("first"):                      # follow-on pairs: no chips, plain divider
            body = body.replace('class="c-en"', 'class="c-en cont"', 1).replace('class="c-ar"', 'class="c-ar cont"', 1)
        return f'<div class="{cls}">{body}</div>', False
    if t == "card" and "head_en" in b:
        return (f'<div class="card">{list_head(b)}<div class="c-list">'
                f'{plist(b["list_en"], b["list_ar"], start=b.get("start", 1))}</div></div>'), False
    if t == "figrow":
        return '<div class="figrow">' + "".join(fig(f, base) for f in b["items"]) + "</div>", False
    if t == "card":
        if not b.get("en") and not b.get("ar"):     # list-only card
            return f'<div class="card"><div class="c-list" style="border-top:0">{plist(b["list_en"], b.get("list_ar", []), b.get("alpha"), b.get("start", 1))}</div></div>', False
        c = card(b["en"], b["ar"])
        if b.get("list_en"):
            c = c[:-len("</div>")] + f'<div class="c-list">{plist(b["list_en"], b.get("list_ar", []), b.get("alpha"), b.get("start", 1))}</div></div>'
        return c, False
    if t == "flow":
        return flow(b), False
    if t == "rule":
        st["rule"] += 1
        return rule(st["rule"], b["en"], b["ar"]), False
    if t == "group":
        st["grp"] += 1
        return group(b, b.get("style") == "light"), False
    if t == "figure":
        return fig(b, base), False
    if t == "eq":                                   # equation image(s), centred, not numbered
        srcs = b["src"] if isinstance(b["src"], list) else [b["src"]]
        imgs = "".join(f'<img src="{os.path.join(base, x)}" style="height:{b.get("h", "14mm")}">' for x in srcs)
        return f'<div class="eq">{imgs}</div>', False
    if t == "figures":
        return '<div class="fig2">' + "".join(fig(f, base) for f in b["items"]) + "</div>", False
    if t == "side":
        inner = "".join(render_block(x, st, base)[0] for x in b["blocks"])
        w = b.get("w", "38mm")
        return f'<div class="sidew"><div class="side" style="grid-template-columns:1fr {w}"><div>{inner}</div>{fig(b["figure"], base)}</div></div>', False
    if t == "table":
        return table(b) + '<div style="height:3.4mm"></div>', False
    if t == "note":
        return note(b["en"], b["ar"], tuple(b.get("label", ("Note", "ملاحظة")))), False
    if t == "spacer":
        return f'<div style="height:{b.get("h", "3mm")}"></div>', False
    if t == "html":
        return b["html"], False
    raise ValueError(f"unknown block type: {t}")


# ------------------------------------------------------------------ page chrome
def margin_rule():
    return (f'<div class="mr"><i class="t"></i><i class="b"></i>'
            f'<span>{M["brand"]} <em>·</em> TELEGRAM <em>·</em> {M["telegram"]}</span></div>')


def header(sub):
    return (f'<div class="hdr"><div class="hp lab"><span>{sub}</span></div>'
            f'<span class="hl" style="left:25%;width:8%"></span>'
            f'<div class="hc"><div class="e">{M["subject_en"]}</div><div class="a" dir="rtl">{M["subject_ar"]}</div></div>'
            f'<span class="hl" style="right:25%;width:8%"></span>'
            f'<div class="hp bios"><span class="bw">{M["brand"]}</span></div></div>')


def footer(n):
    return (f'<div class="ftr"><div class="fx"><span>Telegram</span><b>@{M["telegram"]}</b></div></div>'
            f'<div class="tab">{n}</div>')


def page(content, n, sub, cls=""):
    return (f'<section class="page" data-num="{n}">{margin_rule()}{header(sub)}'
            f'<div class="body{" " + cls if cls else ""}"><div class="content">{content}</div></div>{footer(n)}</section>')


def cover_kind(kind):
    """'Laboratories — عملي' → 'عملي · Practical' (the wording the approved cover uses)."""
    if M.get("kind_ar") and M.get("kind_en"):
        return f'{M["kind_ar"]} · {M["kind_en"]}'
    k = kind or ""
    if "عملي" in k and "نظري" in k:
        return "نظري وعملي · Theory &amp; Practical"
    if "عملي" in k:
        return "عملي · Practical"
    if "نظري" in k:
        return "نظري · Theory"
    return k


ORD_F = ["الأولى", "الثانية", "الثالثة", "الرابعة", "الخامسة", "السادسة", "السابعة", "الثامنة", "التاسعة", "العاشرة",
         "الحادية عشرة", "الثانية عشرة", "الثالثة عشرة", "الرابعة عشرة", "الخامسة عشرة"]
ORD_M = ["الأول", "الثاني", "الثالث", "الرابع", "الخامس", "السادس", "السابع", "الثامن", "التاسع", "العاشر",
         "الحادي عشر", "الثاني عشر", "الثالث عشر", "الرابع عشر", "الخامس عشر"]


def file_name():
    """Arabic file name, only BIOS in English: 'BIOS - مناعة عملي المحاضرة الأولى'."""
    if M.get("file_name"):
        return M["file_name"]
    n = int(M["unit_no"]) if str(M["unit_no"]).isdigit() else 0
    week = M["unit_ar"].startswith("الأسبوع")
    ords = ORD_M if week else ORD_F
    num = ords[n - 1] if 0 < n <= len(ords) else str(M["unit_no"])
    unit = f'{"الأسبوع" if week else "المحاضرة"} {num}'
    kind_ar = cover_kind(M.get("kind")).split(" · ")[0]
    return f'{M["brand"]} - {M.get("short_ar", M["subject_ar"])} {kind_ar} {unit}'


def cover_stage():
    """'The third stage — الثالثة' → 'المرحلة الثالثة'."""
    if M.get("stage_ar"):
        return M["stage_ar"]
    st = M.get("stage") or ""
    ar_part = st.split("—")[-1].strip() if "—" in st else st
    return ("المرحلة " + ar_part) if ar_part and not ar_part.startswith("المرحلة") else ar_part


def cover(title_en, title_ar, kind):
    """The approved cover (1B) — keep it exactly like this for every lecture:
    double frame, logo, subject, the title in a dark box with the number badge on top,
    type and stage chips, a short rule, the instructor, 'BIOS · Telegram' at the bottom."""
    badge = f'{M["unit_en"].upper()} · <span dir="rtl">{M["unit_ar"]}</span>'
    chips = "".join(f'<span class="cb-chip" dir="rtl">{v}</span>' for v in (cover_kind(kind), cover_stage()) if v)
    ins = (f'<div class="cb-rule"></div><div class="cb-ins"><small>INSTRUCTOR · التدريسي</small><b>{M["instructor"]}</b>{"<i>" + M["org_ar"] + "</i>" if M.get("org_ar") else ""}</div>'
           if M.get("instructor") else "")
    return f'''<section class="page cover cb">
<div class="cb-fr"></div><div class="cb-fr2"></div>
<img class="cb-logo" src="{M["_logo"]}">
<div class="cb-subj"><div class="e">{M["subject_en"]}</div><div class="a">{M["subject_ar"]}</div></div>
<div class="cb-low">
 <div class="cb-title"><span class="cb-badge">{badge}</span>
  <div class="a">{title_ar}</div><div class="e">{title_en}</div></div>
 <div class="cb-chips">{chips}</div>
 {ins}
</div>
<div class="cb-foot">{M["brand"]} · Telegram @{M["telegram"]}</div>
</section>'''


def doc(title, pages):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{title}</title>'
            f'<link rel="stylesheet" href="{M["_css"]}"><link rel="stylesheet" href="{M["_theme"]}"><link rel="stylesheet" href="{M["_css"].replace("style.css", "ref.css")}"></head>'
            f'<body class="{"ar-only" if M.get("arabic_only") else ""}">{"".join(pages)}</body></html>')


# ------------------------------------------------------------------ questions
def letters():
    """Option letters: Arabic (أ ب ج د) in Arabic-only documents, otherwise A–F."""
    return "أبجدهو" if M.get("arabic_only") else "ABCDEF"


def key_letter(a):
    return letters()["abcdef".index(a.lower())] if a.lower() in "abcdef" else a.upper()


def mcq(i, q):
    """Options sit two to a row; an option too long for half the width takes a full row."""
    o = ""
    for l, (e, a) in zip(letters(), q["options"]):
        wide = True
        o += (f'<div class="op{" wide" if wide else ""}"><span class="l">{l}</span>'
              f'{pair(e, a, 44 if wide else 22)}</div>')
    img = ""
    if q.get("img"):                          # picture question: the figure sits between question and options
        img = (f'<div class="qimg"><img src="{os.path.join(M["_assets"], q["img"])}" '
               f'style="height:{q.get("img_h", "42mm")}"></div>')
    top = (f'<div class="c-en q"><span class="chip">EN</span><span class="qnum">Q{i}</span>{en(q["en"])}</div>'
           f'<div class="c-ar"><span class="chip chip-ar">AR</span>{ar(f"س{i}. " + q["ar"])}</div>') if q["en"] else \
          f'<div class="c-ar q" style="border-top:0"><span class="qnum">س{i}</span>{ar(q["ar"])}</div>'
    return f'<div class="card qc{" cmp" if CMP["on"] else ""}">{top}{img}<div class="opts">{o}</div>{inline_answer(q) if INLINE["on"] else ""}</div>'


INLINE = {"on": False}   # questions.answers_inline: the answer sits under each MCQ instead of in the key
CMP = {"on": False}      # questions.compact: denser MCQ cards (used with mcq_per_page to pack 4 per page)


def inline_answer(q):
    """Answer line under the options; unsolved and doubtful answers carry a BIOS flag."""
    ans = q.get("answer")
    if ans:
        opts = dict(zip(letters(), q["options"]))
        ks = [k for k in str(ans).upper().replace(" ", "").split(",") if k]
        body = " · ".join(f'<b>{key_letter(k)}</b> {md(opts[key_letter(k)][0]) if key_letter(k) in opts else ""}' for k in ks)
        body_ar = " · ".join(f'<bdi dir="rtl"><b><bdi dir="ltr">{key_letter(k)}</bdi></b> — <bdi dir="rtl">{md(opts[key_letter(k)][1]) if key_letter(k) in opts else ""}</bdi></bdi>' for k in ks)
        line = (f'<div class="qans">' + ('' if M.get("arabic_only") else f'<span dir="ltr">Answer: {body}</span>') +
                f'<span dir="rtl">الحل: {body_ar}</span></div>')
    else:
        line = ('<div class="qans none"><span dir="ltr">⚠ Not solved in the source file</span>'
                '<span dir="rtl">⚠ غير محلول في الملف الأصلي</span></div>')
    if q.get("note_en") or q.get("note_ar"):   # arabic-only banks carry note_ar alone
        line += (f'<div class="qflag"><span class="pill">BIOS</span>{en(q["note_en"]) if q.get("note_en") else ""}{ar(q["note_ar"])}</div>')
    return line


def tfq(i, t):
    tf = '<div class="tfrow" dir="ltr"><span>True · صح</span><span>False · خطأ</span></div>'
    ans = ""
    if INLINE["on"]:                            # answers_inline: the T/F answer under the statement
        ok = t["answer"] == "T"
        ans = (f'<div class="qans"><span dir="ltr">Answer: <b>{"True" if ok else "False"}</b></span>'
               f'<span dir="rtl">الحل: <b>{"صح" if ok else "خطأ"}</b></span></div>')
    if not t["en"]:
        return f'<div class="card"><div class="c-ar tfa q" style="border-top:0"><span class="qnum">{i}</span>{tf}{ar(t["ar"])}</div>{ans}</div>'
    return (f'<div class="card"><div class="c-en q"><span class="chip">EN</span><span class="qnum">{i}</span>{en(t["en"])}</div>'
            f'<div class="c-ar tfa"><span class="chip chip-ar">AR</span>{tf}{ar(t["ar"])}</div>{ans}</div>')


def put_qnum(c, label):
    """Attach the question-number badge to the English row, or to the Arabic row in Arabic-only cards."""
    if 'class="c-en"' in c:
        c = c.replace('<span class="chip">EN</span>', f'<span class="chip">EN</span><span class="qnum">{label}</span>', 1)
        return c.replace('class="c-en"', 'class="c-en q"', 1)
    c = c.replace('<span class="chip chip-ar">AR</span>', f'<span class="chip chip-ar">AR</span><span class="qnum">{label}</span>', 1)
    return c.replace('class="c-ar"', 'class="c-ar q"', 1)


def numbered(i, e, a, lines=False):
    c = put_qnum(card(e, a), i)
    return c[:-len("</div>")] + '<div class="lines" style="margin-top:2mm"></div></div>' if lines else c


def model_answer(i, e, a, q=None, q_ar=None):
    head = f'<div style="font-weight:800;color:var(--key);font-size:9.5pt;margin-bottom:.6mm">{md(q)}</div>' if q else ""
    if not e:                                   # Arabic-only answer: question line above the answer
        return put_qnum(card("", a), i).replace('<div class="c-ar q">', f'<div class="c-ar q"><div dir="rtl">{head}</div>', 1)
    html = put_qnum(card("", a, e_extra=head + en(e)), i)
    if q_ar:                                    # the Arabic question above the Arabic answer
        head_ar = f'<div dir="rtl" style="font-weight:800;color:var(--key);font-size:11pt;margin-bottom:.6mm">{md(q_ar)}</div>'
        html = html.replace('<span class="chip chip-ar">AR</span>', '<span class="chip chip-ar">AR</span>' + head_ar, 1)
    return html


def ending(e, fill):
    """Closing poetry card (verse beside an image, theme colours), sized to fill `fill` mm."""
    rows, w = [], 0.0
    for ln in e.get("poem", []):
        if str(ln).strip() == "":
            rows.append('<div class="psp"></div>'); w += 0.55
        else:
            rows.append(f'<div class="pl">{html.escape(str(ln))}</div>'); w += 1.0
    w = max(w, 1.0)
    lh = min(6.0, max(3.7, (fill - 20.0) / w))            # per-line height (mm), clamped
    fs = min(13.5, max(8.6, lh / 1.5 / 0.3528))           # font size (pt)
    verse = "".join(rows)
    label = html.escape(e.get("label_ar", "أشعار"))
    by = f'<div class="pby">{html.escape(e["by"])}</div>' if e.get("by") else ""
    img = f'<div class="pimg"><img src="{os.path.join(M["_assets"], e["image"])}"></div>' if e.get("image") else ""
    sp = f'<style>.poem .psp{{height:{lh * 0.6:.2f}mm}}</style>'
    return (f'{sp}<div class="poem" style="min-height:{max(fill - 3, 40):.1f}mm">{img}<div class="ptext">'
            f'<div class="plabel">{label}</div><div class="pdiv"></div>'
            f'<div class="pverse" style="font-size:{fs:.1f}pt;line-height:{lh:.2f}mm">{verse}</div>{by}</div></div>')


def _page_heights(items, sub, tmp):
    probe = "".join(f'<div data-m="{i}" style="display:flow-root">{h}</div>' for i, h in enumerate(items))
    open(tmp, "w").write(doc("measure", [page(probe, 1, sub)]))
    H = json.loads(node("measure", tmp))
    return [H[str(i)] for i in range(len(items))]


def attach_ending(e, qpages, sub, tmp):
    """Drop the poetry card into the leftover space of the LAST questions page. If that
    space is too tight for a readable poem, move the last block onto a fresh page so the
    card gets room — an intentional closing page, never a blank poem-only page."""
    w = sum(1.0 if str(l).strip() else 0.55 for l in e.get("poem", [])) or 1.0
    need = 20.0 + w * 4.1
    gap = BODY_MM - sum(_page_heights(qpages[-1], sub, tmp))
    if gap < need and len(qpages[-1]) > 1:
        qpages.append([qpages[-1].pop()])
        gap = BODY_MM - sum(_page_heights(qpages[-1], sub, tmp))
    gap = min(max(gap, need), 150.0)
    qpages[-1].append(ending(e, gap))


def question_items(Q):
    INLINE["on"] = bool(Q.get("answers_inline"))
    CMP["on"] = bool(Q.get("compact"))   # questions.compact: denser MCQ cards
    # compact banks drop the big unit-title box (the cover/running header already name the lecture),
    # so the first question page fills like the rest instead of leaving a header-sized gap.
    out = [] if CMP["on"] else [(unit_title(Q.get("title_en", "Exam & Questions"), Q.get("title_ar", "بنك الأسئلة")), True)]
    n = 0
    forced = set()                       # indexes that must start a new page (kept for callers that need it)
    forced = set()                       # indexes that must start a new page (kept for callers that need it)

    def head(e, a):
        nonlocal n
        n += 1
        out.append(('<div style="height:2mm"></div>' + sec(n, e, a), True))

    mcqs = [q for q in Q.get("mcq", []) if "topic_en" not in q]
    if mcqs:
        if not CMP["on"]:            # compact single-section banks skip the section bar (the title already says MCQs)
            head(Q.get("mcq_en", "Comprehensive MCQs"), Q.get("mcq_ar", "أسئلة اختيار من متعدد شاملة"))
        if Q.get("intro_en"):
            out.append((note(Q["intro_en"], Q["intro_ar"], ("Instructions", "التعليمات")), False))
        i = 0
        for q in Q["mcq"]:
            if "topic_en" in q:                          # a topic heading between questions
                out.append((h2(q["topic_en"], q["topic_ar"]), True))
            else:
                i += 1
                out.append((mcq(i, q), False))
    if Q.get("tf"):
        head("True / False", "صح أو خطأ")
        out += [(tfq(i, t), False) for i, t in enumerate(Q["tf"], 1)]
    if Q.get("traps"):
        head("Exam Traps", "المقالب والأسئلة الخادعة")
        out.append((note("Read each statement carefully — every one hides a small but important detail from the lecture.",
                         "اقرأ كل عبارة بعناية — كل واحدة تخفي تفصيلًا صغيرًا لكنه مهم من المحاضرة.", ("Exam Alert", "تنبيه امتحاني")), False))
        if INLINE["on"]:                        # answers_inline: each trap with its answer right under it
            out += [(model_answer(i, t["answer_en"], t["answer_ar"], t.get("en"), t.get("ar")), False) for i, t in enumerate(Q["traps"], 1)]
        else:
            out += [(numbered(i, t["en"], t["ar"]), False) for i, t in enumerate(Q["traps"], 1)]
    if Q.get("important"):
        head("Important Questions", "أهم الأسئلة للمراجعة")
        if INLINE["on"]:                        # answers_inline: the model answer right under each question
            out += [(model_answer(i, t["answer_en"], t["answer_ar"], t["en"], t.get("ar")), False) for i, t in enumerate(Q["important"], 1)]
        else:
            out += [(numbered(i, t["en"], t["ar"], lines=True), False) for i, t in enumerate(Q["important"], 1)]
    if INLINE["on"]:                            # every answer is already under its question: no key at the end
        return out, forced
    head("Answer Key", "الحلول")
    if mcqs and not INLINE["on"]:
        out.append((h2("MCQ Answers", "إجابات الاختيار من متعدد"), True))
        out.append(('<div class="akey">' + "".join(f'<div><b>{i}</b><span>{key_letter(q["answer"])}</span></div>'
                                                   for i, q in enumerate(mcqs, 1)) + "</div>", False))
        flagged = [(i, q) for i, q in enumerate(mcqs, 1) if q.get("note_en")]
        if flagged:
            out.append((h2("Notes on the answer key", "ملاحظات على الحلول"), True))
            out += [(model_answer(i, q["note_en"], q["note_ar"]), False) for i, q in flagged]
    if Q.get("tf"):
        out.append((h2("True / False Answers", "إجابات صح أو خطأ"), True))
        out.append(('<div class="akey tf">' + "".join(f'<div><b>{i}</b><span>{"True" if t["answer"] == "T" else "False"}</span></div>'
                                                      for i, t in enumerate(Q["tf"], 1)) + "</div>", False))
    for i, t in enumerate(Q.get("traps", []), 1):
        if i == 1:
            out.append((h2("Exam Traps Answers", "إجابات المقالب"), True))
        out.append((model_answer(i, t["answer_en"], t["answer_ar"], t.get("en"), t.get("ar")), False))
    for i, t in enumerate(Q.get("important", []), 1):
        if i == 1:
            out.append((h2("Important Questions — Model Answers", "أهم الأسئلة — إجابات نموذجية"), True))
        out.append((model_answer(i, t["answer_en"], t["answer_ar"], t["en"], t.get("ar")), False))
    return out, forced


# ------------------------------------------------------------------ pagination
def node(*args):
    env = dict(os.environ, NODE_PATH=subprocess.check_output(["npm", "root", "-g"]).decode().strip())
    return subprocess.check_output(["node", os.path.join(ENGINE, "render.js"), *args], env=env).decode()


def paginate(items, html_path, sub, forced, cap=None):
    """items: [(html, keep_with_next)]; forced: indexes that must start a new page.
    cap: at most this many real (non keep-with-next) blocks per page — a page-relative cap
    that packs e.g. 4 questions per page without orphaning the ones a heavy first page pushed off."""
    probe = "".join(f'<div data-m="{i}" style="display:flow-root">{h}</div>' for i, (h, _) in enumerate(items))
    open(html_path, "w").write(doc("measure", [page(probe, 1, sub)]))
    H = json.loads(node("measure", html_path))
    pages, cur, h_cur, n_cur = [], [], 0.0, 0
    for i, (h, keep) in enumerate(items):
        need = H[str(i)]
        j = i
        while keep and j + 1 < len(items):          # heading chain + first real block
            j += 1
            need += H[str(j)]
            if not items[j][1]:
                break
        if cur and (i in forced or h_cur + need > BODY_MM or (cap and not keep and n_cur >= cap)):
            pages.append(cur)
            cur, h_cur, n_cur = [], 0.0, 0
        cur.append(h)
        h_cur += H[str(i)]
        if not keep:
            n_cur += 1
    if cur:
        pages.append(cur)
    return pages


# ------------------------------------------------------------------ main
DEFAULTS = {"brand": "BIOS", "telegram": "BIOS0t", "translation": "بايوس", "instructor_label_ar": "تدريسية المادة", "unit_label": "LAB", "kind": "Laboratories — عملي",
            "questions_kind": "Questions — أسئلة"}


def load(path):
    data = json.load(open(path))
    M.clear()
    M.update(DEFAULTS)
    M.update(data["meta"])
    return data


def build(path, html_only=False):
    data = load(path)
    from layout import arrange                                  # flat lecture blocks → reference layout
    arrange(data, os.path.dirname(os.path.abspath(path)))
    base_dir = os.path.dirname(os.path.abspath(path))
    out_dir = os.path.join(base_dir, ".build")
    os.makedirs(out_dir, exist_ok=True)
    rel = lambda p: os.path.relpath(p, out_dir)
    M["_css"] = rel(os.path.join(ENGINE, "style.css"))
    third = cover_stage() == "المرحلة الثالثة"
    theme = M.get("theme", "blush" if third else "wineoat")      # third stage: the pink palette
    merge = M.get("merge_questions", third)                       # third stage: questions inside the handout
    M["_theme"] = rel(os.path.join(ENGINE, "themes", theme + ".css"))
    logo = os.path.join(ENGINE, "brand", f"logo_{theme}.png")      # transparent cover logo when the theme has one
    M["_logo"] = rel(logo if os.path.exists(logo) else os.path.join(ENGINE, "brand", f"logo_{theme}.jpg"))
    asset_base = rel(base_dir)
    M["_assets"] = asset_base
    sub = M["unit_en"]
    name = file_name()
    outputs = []

    # booklet (skipped for a question bank with no lecture text)
    if not data.get("blocks"):
        data["blocks"] = None
    FIG["n"] = 0
    st = {"sec": 0, "rule": 0, "grp": 0}
    items, forced = [(unit_title(M["title_en"], M["title_ar"]), True)], set()
    for b in data["blocks"] or []:
        if b["t"] == "pagebreak":
            forced.add(len(items))
            continue
        h, keep = render_block(b, st, asset_base)
        items.append((h, keep or b.get("keep", False)))
    merge = merge and bool(data["blocks"]) and bool(data.get("questions"))
    if data["blocks"]:
        tmp = os.path.join(out_dir, "booklet.html")
        pages = paginate(items, tmp, sub, forced)
        FIG["n"] = 0  # numbering already baked into items
        html_pages = [cover(M["title_en"], M["title_ar"], M["kind"])]
        html_pages += [page("".join(p), n, sub) for n, p in enumerate(pages, 1)]
        n_pages = len(pages)
        if merge:                                   # one file: lecture, then its questions
            Q = data["questions"]
            qsub = f'{M["unit_en"]} · {Q.get("sub", "Exam")}'
            qitems, qforced = question_items(Q)
            qpages = paginate(qitems, os.path.join(out_dir, "questions.html"), qsub, qforced, cap=Q.get("mcq_per_page"))
            if Q.get("ending"):
                attach_ending(Q["ending"], qpages, qsub, os.path.join(out_dir, "questions.html"))
            html_pages += [page("".join(p), n_pages + n, qsub, "qj" if (CMP["on"] and n < len(qpages)) else "") for n, p in enumerate(qpages, 1)]
            n_pages += len(qpages)
            stale = os.path.join(base_dir, name + " - الأسئلة.pdf")
            if os.path.exists(stale):
                os.remove(stale)
        open(tmp, "w").write(doc(name, html_pages))
        outputs.append((tmp, os.path.join(base_dir, name + ".pdf"), n_pages))

    # question bank (its own file unless merged above)
    if data.get("questions") and not merge:
        Q = data["questions"]
        qsub = f'{M["unit_en"]} · {Q.get("sub", "Exam")}'
        tmpq = os.path.join(out_dir, "questions.html")
        qitems, qforced = question_items(Q)
        qpages = paginate(qitems, tmpq, qsub, qforced, cap=Q.get("mcq_per_page"))
        if Q.get("ending"):
            attach_ending(Q["ending"], qpages, qsub, tmpq)
        hp = [cover(html.escape(Q.get("title_en", M["title_en"] + " — Exam & Questions")),
                    Q.get("title_ar", M["title_ar"] + " — بنك الأسئلة"), M["kind"])]
        hp += [page("".join(p), n, qsub, "qj" if (CMP["on"] and n < len(qpages)) else "") for n, p in enumerate(qpages, 1)]
        open(tmpq, "w").write(doc(name + " - Questions", hp))
        qname = name + " - الأسئلة" if data["blocks"] else name
        outputs.append((tmpq, os.path.join(base_dir, qname + ".pdf"), len(qpages)))

    for h, pdf, n in outputs:
        if not html_only:
            shots = os.path.join(out_dir, os.path.splitext(os.path.basename(h))[0] + "-pages")
            os.makedirs(shots, exist_ok=True)
            for old in os.listdir(shots):
                os.remove(os.path.join(shots, old))
            print(node("pdf", h, pdf, shots))
        print(f"{pdf}  ({n} pages + cover)")


if __name__ == "__main__":
    build(sys.argv[1], "--html-only" in sys.argv)
