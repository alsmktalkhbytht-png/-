#!/usr/bin/env python3
"""BIOS lecture engine (compact rebuild): lecture.json -> measured pagination -> HTML -> PDF.
usage: python3 bios.py <folder>/lecture.json [--html-only]
Blocks: section, h2, card, table, note.  Questions: mcq, tf, traps, important.
Stage rules: third stage -> theme blush + questions merged in the booklet;
             fourth stage -> theme wineoat + questions in a separate file."""
import html, json, os, re, subprocess, sys
from pathlib import Path

ENG = Path(__file__).resolve().parent
BODY_MM = 240.0

THEMES = {
    "blush":   dict(dark="#4A2A30", mid="#F2808F", light="#F9E9EF", sand="#E8D6D0", blush="#EEBCC2", key="#A8324A", onmid="#4A2A30"),
    "wineoat": dict(dark="#4A2C34", mid="#C9B4A5", light="#F7F1EE", sand="#E8DCD2", blush="#EFE3DC", key="#6B3A46", onmid="#3A2128"),
}
ORD_F = ["الأولى", "الثانية", "الثالثة", "الرابعة", "الخامسة", "السادسة", "السابعة", "الثامنة", "التاسعة", "العاشرة",
         "الحادية عشرة", "الثانية عشرة", "الثالثة عشرة", "الرابعة عشرة", "الخامسة عشرة"]
DEFAULTS = {"brand": "BIOS", "telegram": "BIOS0t", "unit_label": "LAB", "kind": "Laboratories — عملي"}


# ---------------------------------------------------------------- inline markup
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


def en(s): return f'<p class="en" dir="ltr">{md(s)}</p>' if s else ""
def ar(s): return f'<p class="ar" dir="rtl">{md(s)}</p>' if s else ""
def sents(x): return x if isinstance(x, list) else ([x] if x else [])


# ---------------------------------------------------------------- blocks
def pair(e, a, num=None):
    nb = f'<span class="nb">{num}</span>' if num is not None else ""
    return (f'<div class="pr">{nb}<div class="pc"><div class="c-en"><span class="chip">EN</span>{en(e)}</div>'
            f'<div class="c-ar"><span class="chip chip-ar">AR</span>{ar(a)}</div></div></div>')


def b_card(b):
    """-> list of card html strings (pairs grouped so that long cards can flow across pages)"""
    E, A = sents(b.get("en")), sents(b.get("ar"))
    LE, LA = sents(b.get("list_en")), sents(b.get("list_ar"))
    assert len(E) == len(A), f"en/ar sentence lists differ: {E[:1]}"
    assert len(LE) == len(LA), f"list_en/list_ar differ: {LE[:1]}"
    out = [pair(e, a) for e, a in zip(E, A)]
    for i, (e, a) in enumerate(zip(LE, LA), 1):
        out.append(pair(e, a, "ABCDEFGH"[i - 1] if b.get("alpha") else i))
    n = b.get("per", 2)
    return [f'<div class="card">{"".join(out[i:i + n])}</div>' for i in range(0, len(out), n)]


def cell(c, tag):
    e, a = (c, "") if isinstance(c, str) else c
    if a.replace("`", "") == e: a = ""
    return f'<{tag}><div class="en" dir="ltr">{md(e)}</div>' + (f'<div class="ar" dir="rtl">{md(a)}</div>' if a else "") + f"</{tag}>"


def b_table(head, rows, widths=None, key_cols=(0,)):
    cg = "<colgroup>" + "".join(f'<col style="width:{w}">' if w else "<col>" for w in widths) + "</colgroup>" if widths else ""
    th = "<tr>" + "".join(cell(h, "th") for h in head) + "</tr>"
    body = ""
    for r in rows:
        body += "<tr>" + "".join(cell(c, "td").replace("<td>", '<td class="k">', 1) if j in key_cols else cell(c, "td")
                                 for j, c in enumerate(r)) + "</tr>"
    return f'<table class="tb">{cg}<thead>{th}</thead><tbody>{body}</tbody></table>'


def b_note(b):
    lab = b.get("label", ["Note", "ملاحظة"])
    return (f'<div class="note"><span class="np">{lab[0]} &nbsp; <span dir="rtl">{lab[1]}</span></span>'
            f'{en(b.get("en"))}{ar(b.get("ar"))}</div>')


class Ctx:
    sec_n = 0


def sec(e, a):
    Ctx.sec_n += 1
    return (f'<div class="sec"><span class="sn">{Ctx.sec_n}</span><div class="sb"><span dir="ltr">{md(e)}</span>'
            f'<span dir="rtl">{md(a)}</span></div></div>')


def h2(e, a): return f'<div class="h2"><span dir="ltr">{md(e)}</span><span dir="rtl">{md(a)}</span></div>'


def title_band(M):
    return (f'<div class="lt-band"><div class="lt-box"><small>{M["unit_label"]}</small><b>{M["unit_no"]}</b></div>'
            f'<span class="lt-en" dir="ltr">{M["title_en"]}</span><span class="lt-ar" dir="rtl">{M["title_ar"]}</span></div>')


def blocks_to_items(blocks):
    """-> list of (html, keep_with_next)"""
    items = []
    for b in blocks:
        t = b["t"]
        if t == "section": items.append((sec(b["en"], b["ar"]), True))
        elif t == "h2": items.append((h2(b["en"], b["ar"]), True))
        elif t == "card":
            cs = b_card(b)
            items += [(c, False) for c in cs]
        elif t == "table":
            chunk = b.get("chunk", 3)
            rows = b["rows"]
            for i in range(0, len(rows), chunk):
                items.append((b_table(b["head"], rows[i:i + chunk], b.get("widths"), b.get("key_cols", (0,))), False))
        elif t == "note": items.append((b_note(b), False))
        elif t == "spacer": items.append((f'<div style="height:{b.get("h", "3mm")}"></div>', False))
        else: raise ValueError(t)
    return items


# ---------------------------------------------------------------- questions
def q_mcq(i, q):
    o = "".join(f'<div class="op"><span class="l">{l}</span>{en(e)}{ar(a)}</div>' for l, (e, a) in zip("abcde", q["options"]))
    return (f'<div class="card qc"><div class="c-en q"><span class="chip">EN</span><span class="qnum">Q{i}</span>{en(q["en"])}</div>'
            f'<div class="c-ar"><span class="chip chip-ar">AR</span>{ar(f"س{i}. " + q["ar"])}</div><div class="opts">{o}</div></div>')


def q_tf(i, q):
    return (f'<div class="card"><div class="c-en q"><span class="chip">EN</span><span class="qnum">{i}</span>{en(q["en"])}</div>'
            f'<div class="c-ar tfa"><span class="chip chip-ar">AR</span><div class="tfrow" dir="ltr"><span>True · صح</span><span>False · خطأ</span></div>{ar(q["ar"])}</div></div>')


def q_text(i, q, lines=False, ans=False):
    en_extra = ""
    if ans:
        head = (f'<div class="qh">{md(q["en"])}</div>' if q.get("show_q") else "")
        return (f'<div class="card"><div class="c-en q"><span class="chip">EN</span><span class="qnum">{i}</span>{head}'
                f'{"".join(en(s) for s in sents(q["answer_en"]))}</div>'
                f'<div class="c-ar"><span class="chip chip-ar">AR</span>{"".join(ar(s) for s in sents(q["answer_ar"]))}</div></div>')
    ln = '<div class="lines"></div>' if lines else ""
    return (f'<div class="card"><div class="c-en q"><span class="chip">EN</span><span class="qnum">{i}</span>{en(q["en"])}</div>'
            f'<div class="c-ar"><span class="chip chip-ar">AR</span>{ar(q["ar"])}</div>{ln}</div>')


def question_items(Q):
    out = []
    mcq, tf, traps, imp = Q.get("mcq", []), Q.get("tf", []), Q.get("traps", []), Q.get("important", [])
    qs = [q for q in mcq if "options" in q]
    out.append(("title", '<div class="qtitle"><span dir="ltr">Question Bank</span><span dir="rtl">بنك الأسئلة</span></div>', True))
    out.append(("mcq_h", sec("Multiple Choice Questions", "أسئلة اختيار من متعدد"), True))
    n = 0
    for q in mcq:
        if "options" not in q:
            out.append(("t%d" % len(out), h2(q["topic_en"], q["topic_ar"]), True)); continue
        n += 1; out.append(("q%d" % len(out), q_mcq(n, q), False))
    out.append(("tf_h", sec("True / False", "صح أو خطأ"), True))
    out += [("tf%d" % i, q_tf(i, q), False) for i, q in enumerate(tf, 1)]
    if traps:
        out.append(("tr_h", sec("Exam Traps", "المقالب والأسئلة الخادعة"), True))
        out.append(("tr_n", b_note({"en": "Read each statement carefully; every one hides a small but important detail from the lecture.",
                                    "ar": "اقرأ كل عبارة بعناية؛ كل واحدة تخفي تفصيلًا صغيرًا لكنه مهم من المحاضرة.",
                                    "label": ["Exam Alert", "تنبيه امتحاني"]}), False))
        out += [("tr%d" % i, q_text(i, q), False) for i, q in enumerate(traps, 1)]
    if imp:
        out.append(("im_h", sec("Important Questions", "أهم الأسئلة للمراجعة"), True))
        out += [("im%d" % i, q_text(i, q, lines=True), False) for i, q in enumerate(imp, 1)]
    # answer key
    out.append(("key_h", sec("Answer Key", "الحلول"), True))
    mk = '<div class="akey">' + "".join(f'<div><b>{i}</b><span>{q["answer"].upper()}</span></div>' for i, q in enumerate(qs, 1)) + "</div>"
    out.append(("mk", h2("MCQ Answers", "إجابات الاختيار من متعدد") + mk, False))
    tk = '<div class="akey tf">' + "".join(f'<div><b>{i}</b><span>{"True" if q["answer"] == "T" else "False"}</span></div>' for i, q in enumerate(tf, 1)) + "</div>"
    out.append(("tk", h2("True / False Answers", "إجابات صح أو خطأ") + tk, False))
    for i, q in enumerate(traps, 1):
        out.append(("ta%d" % i, (h2("Exam Traps Answers", "إجابات المقالب") if i == 1 else "") + q_text(i, q, ans=True), False))
    for i, q in enumerate(imp, 1):
        q = dict(q, show_q=True)
        out.append(("ia%d" % i, (h2("Important Questions — Model Answers", "أهم الأسئلة — إجابات نموذجية") if i == 1 else "") + q_text(i, q, ans=True), False))
    return out


# ---------------------------------------------------------------- page furniture
def fonts_css():
    F = (ENG / "fonts").as_posix()
    s = "".join(f"@font-face{{font-family:Mada;src:url(file://{F}/Mada-{n}.ttf);font-weight:{w}}}"
                for n, w in [("Light", 300), ("Regular", 400), ("Medium", 500), ("SemiBold", 600), ("Bold", 700), ("ExtraBold", 800), ("Black", 900)])
    s += f"@font-face{{font-family:AmiriQ;src:url(file://{F}/AmiriQuran-Regular.ttf)}}"
    s += f"@font-face{{font-family:Playfair;src:url(file://{F}/playfair-display-latin-900-italic.woff2);font-weight:900;font-style:italic}}"
    s += f"@font-face{{font-family:Playfair;src:url(file://{F}/playfair-display-latin-700-italic.woff2);font-weight:700;font-style:italic}}"
    return s


CSS = r"""
:root{--dark:%(dark)s;--mid:%(mid)s;--light:%(light)s;--sand:%(sand)s;--blush:%(blush)s;--key:%(key)s;--onmid:%(onmid)s;--ink:#2d2a2b;--muted:#7a7274;--bd:#e4d9d6}
*{box-sizing:border-box;margin:0;padding:0}
@page{size:A4;margin:0}
html,body{background:#ccc}
body{font-family:Mada,sans-serif;color:var(--ink);-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:210mm;height:297mm;position:relative;overflow:hidden;background:#fff;break-after:page}
@media screen{.page{margin:8mm auto}}
.hdr{position:absolute;left:9mm;right:9mm;top:12mm;height:13mm}
.hb{position:absolute;top:0;height:10.5mm;display:flex;align-items:center;border-radius:6mm}
.hb.unit{left:0;background:var(--light);padding:0 5mm 0 8mm;gap:2.4mm;font-weight:800;font-size:8.6pt;color:var(--dark)}
.hb.unit::before{content:"";position:absolute;left:0;top:0;bottom:0;width:4mm;border-radius:6mm 0 0 6mm;background:var(--mid)}
.hb.unit .u2{font-weight:700;color:var(--key);font-size:9pt}
.hb.logo{right:0;background:var(--light);padding:0 8mm 0 5mm;gap:2mm}
.hb.logo::after{content:"";position:absolute;right:0;top:0;bottom:0;width:4mm;border-radius:0 6mm 6mm 0;background:var(--dark)}
.hb.logo .bw{font-family:Playfair;font-style:italic;font-weight:900;font-size:17pt;color:var(--dark);letter-spacing:.02em}
.hc{position:absolute;left:50%%;transform:translateX(-50%%);top:-1mm;text-align:center;width:80mm}
.hc .e{font-weight:700;font-size:10pt;color:#333}
.hc .a{font-weight:600;font-size:8.8pt;color:#666}
.hl{position:absolute;top:5.2mm;height:0;border-top:.45mm solid var(--mid)}
.mr{position:absolute;right:4.5mm;top:31mm;bottom:31mm;width:4mm;border-left:.3mm solid var(--mid)}
.mr span{position:absolute;left:50%%;top:50%%;transform:translate(-50%%,-50%%) rotate(90deg);white-space:nowrap;font-size:6pt;letter-spacing:.3em;color:var(--muted);font-weight:700}
.body{position:absolute;left:17mm;right:17mm;top:31mm;bottom:24mm}
.ftr{position:absolute;left:0;right:0;bottom:6mm;height:6mm;background:var(--dark);border-bottom:1.1mm solid var(--mid)}
.ftr .fx{position:absolute;left:13mm;top:0;bottom:0;display:flex;align-items:center;font-size:7.6pt;color:var(--light);font-weight:600;letter-spacing:.05em}
.tab{position:absolute;bottom:4.9mm;right:14mm;width:18mm;height:10.5mm;background:var(--mid);color:var(--onmid);font-weight:800;font-size:12pt;display:flex;align-items:center;justify-content:center;clip-path:polygon(0 0,100%% 0,100%% 100%%,12%% 100%%)}
.lt-band{display:flex;align-items:center;gap:4mm;min-height:13.5mm;background:var(--light);border:.3mm solid var(--blush);border-radius:2.5mm;overflow:hidden;margin-bottom:5mm}
.lt-box{align-self:stretch;width:17mm;flex:none;background:var(--dark);color:var(--light);display:flex;flex-direction:column;align-items:center;justify-content:center;line-height:1}
.lt-box small{font-size:6pt;letter-spacing:.12em;opacity:.85;margin-bottom:1mm}.lt-box b{font-size:17pt;font-weight:800}
.lt-en{font-weight:700;font-size:11.5pt;color:var(--dark);flex:1;padding:1.5mm 0}
.lt-ar{font-family:AmiriQ,serif;font-weight:400;font-size:13.5pt;color:var(--key);flex:1;text-align:right;padding:1.5mm 5mm 1.5mm 0;line-height:1.5}
.sec{display:flex;align-items:center;gap:2.6mm;margin:0 0 3.6mm;break-inside:avoid}
.sn{width:8.4mm;height:8.4mm;flex:none;border-radius:50%%;background:var(--mid);color:var(--onmid);font-weight:800;font-size:9.5pt;display:flex;align-items:center;justify-content:center}
.sb{flex:1;height:9mm;border-radius:4.5mm;background:var(--dark);display:flex;align-items:center;justify-content:space-between;padding:0 5mm;color:var(--light);font-weight:800;font-size:11.5pt}
.sb [dir=rtl]{font-size:12pt}
.card{border:.3mm solid var(--bd);border-radius:2.6mm;overflow:hidden;background:#fff;margin:0 0 3mm}
.pr{position:relative}
.pr + .pr{border-top:.3mm solid var(--bd)}
.c-en{position:relative;padding:2.2mm 5mm 2mm 13.4mm}
.c-ar{position:relative;padding:1.5mm 13.4mm 1.7mm 5mm;background:var(--light);border-top:.3mm dashed var(--sand)}
.chip{position:absolute;left:4mm;top:3.3mm;font-size:6.4pt;font-weight:800;background:var(--light);color:var(--key);border-radius:1mm;padding:.5mm 1.3mm;line-height:1;border:.25mm solid var(--blush)}
.chip-ar{left:auto;right:4mm;top:3.1mm;background:var(--blush);color:var(--dark);border:0}
.en{font-size:11pt;line-height:1.45;color:#2f2b2c}
.ar{font-family:AmiriQ,serif;font-size:13pt;line-height:1.7;color:#222;text-align:right}
b.t{color:var(--key);font-weight:700}
bdi.lt{unicode-bidi:isolate;font-family:Mada;font-size:.86em}
.ar i{font-family:Mada;font-weight:700;font-style:italic;font-size:.86em}
i.sp{font-weight:700;font-style:italic}
.cut{display:inline-block;font-family:Mada;font-size:7.4pt;font-weight:800;color:#7a5a00;background:#fff4c8;border:.3mm dashed #d8b24c;border-radius:1mm;padding:.2mm 1.4mm;margin:0 1mm}
.nb{position:absolute;left:3.6mm;top:2.6mm;z-index:2;width:5mm;height:5mm;border-radius:50%%;background:var(--dark);color:var(--light);font-size:7pt;font-weight:800;display:flex;align-items:center;justify-content:center}
.pr .nb ~ .pc .c-en .chip{left:10.6mm}
.pr .nb ~ .pc .c-en{padding-left:19.5mm}
table.tb{width:100%%;border-collapse:separate;border-spacing:0;border:.3mm solid var(--mid);border-radius:2.4mm;overflow:hidden;background:#fff;margin:0 0 3.4mm;table-layout:fixed}
table.tb th{background:var(--dark);color:var(--light);padding:1.6mm 2.4mm;text-align:left;vertical-align:top}
table.tb th .en{font-size:9pt;font-weight:800;color:var(--light)}
table.tb th .ar{font-size:10.5pt;color:var(--blush);text-align:right;direction:rtl;margin-top:.4mm}
table.tb td{padding:1.4mm 2.4mm;border-top:.3mm solid var(--bd);vertical-align:top;border-left:.3mm solid var(--bd)}
table.tb td:first-child,table.tb th:first-child{border-left:0}
table.tb td .en{font-size:9.4pt;line-height:1.3}
table.tb td .ar{font-size:11pt;line-height:1.5;margin-top:.5mm;padding-top:.5mm;border-top:.25mm dotted var(--sand);text-align:right;direction:rtl}
table.tb td.k .en{font-weight:700;color:var(--dark)}
table.tb tbody tr:nth-child(even) td{background:var(--light)}
.h2{display:flex;justify-content:space-between;font-weight:800;font-size:10.5pt;color:var(--key);border-bottom:.35mm solid var(--mid);padding-bottom:1mm;margin:1mm 0 3mm}
.note{background:var(--light);border-left:3.4mm solid var(--mid);border-radius:2.6mm;padding:2.6mm 5mm;margin:0 0 3.6mm}
.note .en{font-size:10.2pt;font-style:italic}.note .ar{font-size:12.5pt;line-height:1.65}
.np{display:inline-block;background:var(--dark);color:var(--light);font-weight:800;font-size:7.4pt;border-radius:3mm;padding:.5mm 3mm;margin-bottom:1.2mm}
.qtitle{display:flex;justify-content:space-between;align-items:center;height:13.5mm;background:var(--light);border:.3mm solid var(--blush);border-left:17mm solid var(--dark);border-radius:2.5mm;padding:0 5mm;font-weight:800;font-size:15pt;color:var(--dark);margin-bottom:5mm}
.qc .c-en .en{font-weight:600}.qc .c-ar{padding-top:1mm;padding-bottom:1mm}.qc .c-ar .ar{line-height:1.55}
.opts{display:grid;grid-template-columns:1fr;gap:.9mm;padding:.8mm 4mm 2.2mm;background:#fff;border-top:.3mm dashed var(--sand)}
.op{display:grid;grid-template-columns:6mm 1fr 1fr;gap:3mm;align-items:center;border:.3mm solid var(--bd);border-radius:3mm;padding:.2mm 3mm .2mm 1.4mm}
.op .l{width:5mm;height:5mm;border-radius:50%%;background:var(--blush);color:var(--dark);font-weight:800;font-size:7.6pt;display:flex;align-items:center;justify-content:center}
.op .en{font-size:10pt;line-height:1.3}.op .ar{font-size:12pt;line-height:1.4}
.qnum{position:absolute;right:4mm;top:3.1mm;font-size:6.4pt;font-weight:800;background:var(--dark);color:var(--light);border-radius:1mm;padding:.5mm 1.4mm;line-height:1}
.c-en.q{padding-right:16mm}
.qh{font-weight:800;font-size:10pt;color:var(--key);margin-bottom:.8mm;line-height:1.35}
.tfrow{position:absolute;left:4mm;bottom:2mm;display:flex;gap:2mm}.c-ar.tfa{padding-left:52mm}
.tfrow span{border:.35mm solid var(--mid);border-radius:3mm;padding:.3mm 3mm;font-size:8.6pt;font-weight:800;color:var(--dark);background:#fff}
.lines{height:24mm;margin:1.5mm 5mm 2mm;background:repeating-linear-gradient(to bottom,transparent 0,transparent 7.7mm,#d9cfcb 7.7mm,#d9cfcb 8mm)}
.akey{display:grid;grid-template-columns:repeat(8,1fr);gap:1.4mm;margin:0 0 3.6mm}
.akey div{border:.3mm solid var(--bd);border-radius:1.6mm;background:#fff;text-align:center;font-size:9.5pt;padding:1mm 0}
.akey div b{color:var(--dark);margin-right:1mm}.akey div span{color:var(--key);font-weight:800}
.akey.tf{grid-template-columns:repeat(5,1fr)}
"""

COVER_CSS = r"""
.cover{background:var(--light)}
.cv-f1{position:absolute;inset:8mm;border:.5mm solid var(--dark)}
.cv-f2{position:absolute;inset:10.5mm;border:.25mm solid var(--mid)}
.cv-logo{position:absolute;left:0;right:0;top:24mm;text-align:center}
.cv-logo img{width:92mm}
.cv-s1{position:absolute;left:0;right:0;top:103mm;text-align:center;font-weight:800;font-size:25pt;color:var(--dark)}
.cv-s2{position:absolute;left:0;right:0;top:115mm;text-align:center;font-weight:900;font-size:22pt;color:var(--key)}
.cv-badge{position:absolute;left:50%%;transform:translateX(-50%%);top:136mm;background:var(--mid);color:var(--onmid);font-weight:800;font-size:10pt;padding:1.2mm 6mm;border-radius:4mm;z-index:2;white-space:nowrap}
.cv-box{position:absolute;left:30mm;right:30mm;top:141mm;height:46mm;background:var(--dark);border-radius:3mm;color:var(--light);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2.5mm;padding:6mm 8mm 2mm;text-align:center}
.cv-box .a{font-family:AmiriQ,serif;font-size:19pt;line-height:1.6}
.cv-box .e{font-weight:700;font-size:13pt;line-height:1.3;color:var(--blush)}
.cv-chips{position:absolute;left:0;right:0;top:196mm;display:flex;justify-content:center;gap:6mm}
.cv-chips span{background:#fff;border:.4mm solid var(--mid);border-radius:5mm;padding:1.6mm 6mm;font-weight:800;font-size:10pt;color:var(--dark)}
.cv-line{position:absolute;left:62mm;right:62mm;top:216mm;border-top:.4mm solid var(--mid)}
.cv-ins{position:absolute;left:0;right:0;top:222mm;text-align:center}
.cv-ins .k{font-size:8pt;font-weight:700;letter-spacing:.2em;color:var(--muted)}
.cv-ins .v{font-weight:900;font-size:20pt;color:var(--dark);margin-top:2mm}
.cv-foot{position:absolute;left:0;right:0;bottom:17mm;text-align:center;font-size:8.6pt;font-weight:700;color:var(--muted);letter-spacing:.08em}
"""


def make_logo(theme):
    out = ENG / "brand" / f"logo_{theme}.png"
    if out.exists():
        return out
    import numpy as np
    from PIL import Image
    a = np.asarray(Image.open(ENG / "brand" / "logo_full.jpg").convert("L")).astype(float)
    lo, hi = np.percentile(a, 1), np.percentile(a, 45)
    t = np.clip((a - lo) / (hi - lo), 0, 1)
    t[int(.70 * 900):int(.82 * 900), :] = 1
    alpha = ((1 - t) * 255).astype("uint8")
    h = THEMES[theme]["dark"].lstrip("#"); rgb = [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    ink = np.dstack([np.full(t.shape, c, "uint8") for c in rgb] + [alpha])
    Image.fromarray(ink, "RGBA").crop((90, 150, 810, 640)).save(out)
    return out


def header(M):
    return (f'<div class="hdr"><div class="hb unit"><span>{M["unit_en"]}</span><span class="u2" dir="rtl">{M["unit_ar"]}</span></div>'
            f'<span class="hl" style="left:19%;width:8%"></span>'
            f'<div class="hc"><div class="e">{M["subject_en"]}</div><div class="a" dir="rtl">{M["subject_ar"]}</div></div>'
            f'<span class="hl" style="right:19%;width:8%"></span>'
            f'<div class="hb logo"><span class="bw">BIOS</span></div></div>')


def page(content, n, M):
    return (f'<section class="page" data-num="{n}">{header(M)}<div class="mr"><span>BIOS · TELEGRAM · {M["telegram"]}</span></div>'
            f'<div class="body"><div class="content">{content}</div></div>'
            f'<div class="ftr"><div class="fx">Telegram: {M["telegram"]}</div></div><div class="tab">{n}</div></section>')


def cover(M, theme):
    logo = make_logo(theme)
    stage_ar = M.get("stage_ar") or ("المرحلة " + M["stage"].split("—")[-1].strip() if M.get("stage") else "")
    kind = M["kind"]; ke, ka = [x.strip() for x in kind.split("—")] if "—" in kind else (kind, kind)
    kind_chip = f'{ka} · {ke}'
    chips = f'<span dir="rtl">{kind_chip}</span>' + (f'<span dir="rtl">{stage_ar}</span>' if stage_ar else "")
    ins = (f'<div class="cv-line"></div><div class="cv-ins"><div class="k">INSTRUCTOR · التدريسي</div><div class="v" dir="rtl">{M["instructor"]}</div></div>'
           if M.get("instructor") else "")
    return (f'<section class="page cover"><div class="cv-f1"></div><div class="cv-f2"></div>'
            f'<div class="cv-logo"><img src="file://{logo.as_posix()}"></div>'
            f'<div class="cv-s1">{M["subject_en"]}</div><div class="cv-s2" dir="rtl">{M["subject_ar"]}</div>'
            f'<div class="cv-badge" dir="rtl">{M["unit_label"]} {M["unit_no"]} · {M["unit_ar"]}</div>'
            f'<div class="cv-box"><div class="a" dir="rtl">{M["title_ar"]}</div><div class="e" dir="ltr">{M["title_en"]}</div></div>'
            f'<div class="cv-chips">{chips}</div>{ins}'
            f'<div class="cv-foot">BIOS · Telegram @{M["telegram"]}</div></section>')


def doc(title, pages, theme):
    css = fonts_css() + (CSS % THEMES[theme]) + (COVER_CSS % THEMES[theme])
    return f'<!doctype html><html><head><meta charset="utf-8"><title>{title}</title><style>{css}</style></head><body>{"".join(pages)}</body></html>'


# ---------------------------------------------------------------- build
def node_env():
    return dict(os.environ, NODE_PATH=subprocess.check_output(["npm", "root", "-g"]).decode().strip())


def paginate(items, theme, M, build_dir):
    wrap = "".join(f'<div data-m="{i}" style="display:flow-root">{h}</div>' for i, (h, _) in enumerate(items))
    mh = build_dir / "measure.html"
    mh.write_text(f'<!doctype html><html><head><meta charset="utf-8"><style>{fonts_css()}{CSS % THEMES[theme]}'
                  f'body{{background:#fff}}.w{{width:176mm}}</style></head><body><div class="w">{wrap}</div></body></html>')
    H = json.loads(subprocess.check_output(["node", str(ENG / "measure.js"), str(mh)], env=node_env()))
    pages, cur, h_cur = [], [], 0.0
    for i, (h, keep) in enumerate(items):
        need = H[str(i)]; j = i
        while keep and j + 1 < len(items):
            j += 1; need += H[str(j)]
            if not items[j][1]: break
        if cur and h_cur + need > BODY_MM:
            pages.append(cur); cur, h_cur = [], 0.0
        cur.append(h); h_cur += H[str(i)]
    if cur: pages.append(cur)
    return pages


def file_name(M):
    if M.get("file_name"): return M["file_name"]
    n = int(M["unit_no"]); kind_ar = M["kind"].split("—")[-1].strip()
    return f'{M["brand"]} - {M.get("short_ar", M["subject_ar"])} {kind_ar} المحاضرة {ORD_F[n - 1]}'


def main():
    src = Path(sys.argv[1]).resolve(); D = json.loads(src.read_text())
    M = dict(DEFAULTS, **D["meta"]); folder = src.parent
    third = "الثالثة" in (M.get("stage") or "")
    theme = M.get("theme", "blush" if third else "wineoat")
    merge = M.get("merge_questions", third)
    bd = folder / ".build"; bd.mkdir(exist_ok=True)
    Ctx.sec_n = 0
    items = [(title_band(M), True)] + [(h, k) for h, k in blocks_to_items(D["blocks"])]
    sets = [("booklet", items)]
    if D.get("questions"):
        Ctx.sec_n = 0 if not merge else Ctx.sec_n
        qi = [(h, k) for _, h, k in question_items(D["questions"])]
        if merge: items += qi
        else: sets.append(("questions", qi))
    name = file_name(M); pdfs = []
    for tag, its in sets:
        pgs = paginate(its, theme, M, bd)
        pages = [cover(M, theme)] + [page("".join(f'<div style="display:flow-root">{h}</div>' for h in pg), n, M) for n, pg in enumerate(pgs, 1)]
        hp = bd / f"{tag}.html"; hp.write_text(doc(name, pages, theme))
        if "--html-only" in sys.argv: continue
        out = folder / (name + (" - الأسئلة" if tag == "questions" else "") + ".pdf")
        shots = bd / f"{tag}-pages"; shots.mkdir(exist_ok=True)
        for f in shots.glob("*.png"): f.unlink()
        print(subprocess.check_output(["node", str(ENG / "render.js"), str(hp), str(out), str(shots)], env=node_env()).decode().strip())
        print(out, f"({len(pgs)} pages + cover)")


if __name__ == "__main__":
    main()
