#!/usr/bin/env python3
"""BIOS lecture engine (compact rebuild, third-stage layout matched to the team's reference file).
usage: python3 bios.py <folder>/lecture.json [--html-only]
lecture.json = {"meta":{...}, "blocks":[...], "questions":{...}}
Blocks: section, h2, card, table, note, spacer.
Stage rules: third stage -> theme blush, questions merged in the same file after the lecture ("Exam" part);
             fourth stage -> theme wineoat, questions in a separate file."""
import html, json, os, re, subprocess, sys
from pathlib import Path

ENG = Path(__file__).resolve().parent
BODY_MM = 241.5

THEMES = {
    "blush":   dict(dark="#3F2026", mid="#F2808F", light="#F9E9EF", sand="#CCB7B3", blush="#EEBCC2", line="#F4C3CA", onmid="#3F2026"),
    "wineoat": dict(dark="#4A2C34", mid="#C9B4A5", light="#F7F1EE", sand="#E8DCD2", blush="#EFE3DC", line="#E3D6CC", onmid="#3A2128"),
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


# ---------------------------------------------------------------- lecture blocks
def pair(e, a, num=None):
    nb = f'<span class="nb">{num}</span>' if num is not None else ""
    return (f'<div class="pr {"num" if nb else ""}">{nb}<div class="c-en"><span class="chip">EN</span>{en(e)}</div>'
            f'<div class="c-ar"><span class="chip chip-ar">AR</span>{ar(a)}</div></div>')


def b_card(b):
    E, A = sents(b.get("en")), sents(b.get("ar"))
    LE, LA = sents(b.get("list_en")), sents(b.get("list_ar"))
    assert len(E) == len(A), f"en/ar sentence lists differ: {E[:1]}"
    assert len(LE) == len(LA), f"list_en/list_ar differ: {LE[:1]}"
    out = [pair(e, a) for e, a in zip(E, A)]
    for i, (e, a) in enumerate(zip(LE, LA), 1):
        out.append(pair(e, a, "ABCDEFGH"[i - 1] if b.get("alpha") else i))
    n = b.get("per", 2)
    return [f'<div class="card">{"".join(out[i:i + n])}</div>' for i in range(0, len(out), n)]


def b_table(b):
    """modes: 'col'    -> EN columns + one Arabic column (head/rows: [en, ar] pairs; Arabic cells are joined with ' — ')
              'mirror' -> EN table followed by an Arabic (RTL) table of the same shape."""
    head, rows, mode = b["head"], b["rows"], b.get("mode", "col")
    pr = lambda c: (c, "") if isinstance(c, str) else (c[0], c[1])
    eh = [pr(h)[0] for h in head]; ah = [pr(h)[1] for h in head]
    chunk = b.get("chunk", 4); widths = b.get("widths"); out = []
    cg = "<colgroup>" + "".join(f'<col style="width:{w}">' for w in widths) + "</colgroup>" if widths else ""
    cells = lambda r: "".join((f'<td class="k">{md(c)}</td>' if j == 0 else f"<td>{md(c)}</td>") for j, c in enumerate(r))
    for i in range(0, len(rows), chunk):
        part = rows[i:i + chunk]
        er = [[pr(c)[0] for c in r] for r in part]; arr = [[pr(c)[1] for c in r] for r in part]
        if mode == "col":
            joined = lambda lst, e_lst: " — ".join(a for a, e in zip(lst, e_lst) if a and a.replace("`", "") != e)
            th = "".join(f"<th>{md(h)}</th>" for h in eh) + f'<th dir="rtl">{md(joined(ah, eh))}</th>'
            body = "".join("<tr>" + cells(e_row) + f'<td class="a" dir="rtl">{md(joined(a_row, e_row))}</td></tr>' for e_row, a_row in zip(er, arr))
            out.append(f'<table class="tb">{cg}<thead><tr>{th}</tr></thead><tbody>{body}</tbody></table>')
        else:
            th = "".join(f"<th>{md(h)}</th>" for h in eh)
            t1 = f'<table class="tb">{cg}<thead><tr>{th}</tr></thead><tbody>{"".join("<tr>" + cells(r) + "</tr>" for r in er)}</tbody></table>'
            ath = "".join(f"<th>{md(h)}</th>" for h in ah)
            t2 = (f'<table class="tb ar-tb" dir="rtl">{cg}<thead><tr>{ath}</tr></thead>'
                  f'<tbody>{"".join("<tr>" + cells(r) + "</tr>" for r in arr)}</tbody></table>')
            out.append(t1 + t2)
    return out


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


def title_band(M, en_t, ar_t):
    return (f'<div class="lt-band"><div class="lt-box"><small>{M["unit_label"]}</small><b>{M["unit_no"]}</b></div>'
            f'<span class="lt-en" dir="ltr">{md(en_t)}</span><span class="lt-ar" dir="rtl">{md(ar_t)}</span></div>')


def blocks_to_items(blocks):
    items = []
    for b in blocks:
        t = b["t"]
        if t == "section": items.append((sec(b["en"], b["ar"]), True))
        elif t == "h2": items.append((h2(b["en"], b["ar"]), True))
        elif t == "card": items += [(c, False) for c in b_card(b)]
        elif t == "table": items += [(c, False) for c in b_table(b)]
        elif t == "note": items.append((b_note(b), False))
        elif t == "spacer": items.append((f'<div style="height:{b.get("h", "3mm")}"></div>', False))
        else: raise ValueError(t)
    return items


# ---------------------------------------------------------------- questions
def q_mcq(i, q):
    short = all(len(e) <= 30 for e, _ in q["options"])
    o = "".join(f'<div class="op"><span class="l">{l}</span><span class="oe" dir="ltr">{md(e)}</span><span class="oa" dir="rtl">{md(a)}</span></div>'
                for l, (e, a) in zip("ABCDE", q["options"]))
    return (f'<div class="card qc"><div class="c-en"><span class="chip">EN</span><span class="qnum">Q{i}</span>{en(q["en"])}</div>'
            f'<div class="c-ar"><span class="chip chip-ar">AR</span>{ar(f"س{i}. " + q["ar"])}</div>'
            f'<div class="opts{" two" if short else ""}">{o}</div></div>')


def q_tf(i, q):
    return (f'<div class="card"><div class="c-en"><span class="chip">EN</span><span class="qnum">{i}</span>{en(q["en"])}</div>'
            f'<div class="c-ar tfa"><span class="chip chip-ar">AR</span>{ar(q["ar"])}'
            f'<div class="tfrow" dir="ltr"><span>True · صح</span><span>False · خطأ</span></div></div></div>')


def q_text(i, q, lines=False, ans=False, show_q=False):
    if ans:
        head = f'<div class="qh">{md(q["en"])}</div>' if show_q else ""
        return (f'<div class="card"><div class="c-en"><span class="chip">EN</span><span class="qnum">{i}</span>{head}'
                f'{"".join(en(s) for s in sents(q["answer_en"]))}</div>'
                f'<div class="c-ar"><span class="chip chip-ar">AR</span>{"".join(ar(s) for s in sents(q["answer_ar"]))}</div></div>')
    ln = '<div class="lines"><i></i><i></i><i></i></div>' if lines else ""
    return (f'<div class="card"><div class="c-en"><span class="chip">EN</span><span class="qnum">{i}</span>{en(q["en"])}</div>'
            f'<div class="c-ar"><span class="chip chip-ar">AR</span>{ar(q["ar"])}</div>{ln}</div>')


def question_items(Q, M):
    Ctx.sec_n = 0
    mcq, tf, traps, imp = Q.get("mcq", []), Q.get("tf", []), Q.get("traps", []), Q.get("important", [])
    qs = [q for q in mcq if "options" in q]
    out = [(title_band(M, "Exam & Questions", "بنك الأسئلة"), True), (sec("Comprehensive MCQs", "أسئلة اختيار من متعدد شاملة"), True)]
    n = 0
    for q in mcq:
        if "options" not in q: out.append((h2(q["topic_en"], q["topic_ar"]), True)); continue
        n += 1; out.append((q_mcq(n, q), False))
    out.append((sec("True / False", "صح أو خطأ"), True))
    out += [(q_tf(i, q), False) for i, q in enumerate(tf, 1)]
    if traps:
        out.append((sec("Exam Traps", "المقالب والأسئلة الخادعة"), True))
        out.append((b_note({"en": "Read each statement carefully; every one hides a small but important detail from the lecture.",
                            "ar": "اقرأ كل عبارة بعناية؛ كل واحدة تخفي تفصيلًا صغيرًا لكنه مهم من المحاضرة.",
                            "label": ["Exam Alert", "تنبيه امتحاني"]}), True))
        out += [(q_text(i, q), False) for i, q in enumerate(traps, 1)]
    if imp:
        out.append((sec("Important Questions", "أهم الأسئلة للمراجعة"), True))
        out += [(q_text(i, q, lines=True), False) for i, q in enumerate(imp, 1)]
    out.append((sec("Answer Key", "الحلول"), True))
    mk = '<div class="akey">' + "".join(f'<div><b>{i}</b><span>{q["answer"].upper()}</span></div>' for i, q in enumerate(qs, 1)) + "</div>"
    out.append((h2("MCQ Answers", "إجابات الاختيار من متعدد") + mk, False))
    tk = '<div class="akey tf">' + "".join(f'<div><b>{i}</b><span>{"True" if q["answer"] == "T" else "False"}</span></div>' for i, q in enumerate(tf, 1)) + "</div>"
    out.append((h2("True / False Answers", "إجابات صح أو خطأ") + tk, False))
    for i, q in enumerate(traps, 1):
        out.append(((h2("Exam Traps Answers", "إجابات المقالب") if i == 1 else "") + q_text(i, q, ans=True), False))
    for i, q in enumerate(imp, 1):
        out.append(((h2("Important Questions — Model Answers", "أهم الأسئلة — إجابات نموذجية") if i == 1 else "") + q_text(i, q, ans=True, show_q=True), False))
    return out


# ---------------------------------------------------------------- styles
def fonts_css():
    F = (ENG / "fonts").as_posix()
    s = "".join(f"@font-face{{font-family:Mada;src:url(file://{F}/Mada-{n}.ttf);font-weight:{w}}}"
                for n, w in [("Light", 300), ("Regular", 400), ("Medium", 500), ("SemiBold", 600), ("Bold", 700), ("ExtraBold", 800), ("Black", 900)])
    s += f"@font-face{{font-family:AmiriQ;src:url(file://{F}/AmiriQuran-Regular.ttf)}}"
    s += f"@font-face{{font-family:Playfair;src:url(file://{F}/playfair-display-latin-900-italic.woff2);font-weight:900;font-style:italic}}"
    s += f"@font-face{{font-family:Playfair;src:url(file://{F}/playfair-display-latin-700-italic.woff2);font-weight:700;font-style:italic}}"
    return s


CSS = r"""
:root{--dark:%(dark)s;--mid:%(mid)s;--light:%(light)s;--sand:%(sand)s;--blush:%(blush)s;--line:%(line)s;--onmid:%(onmid)s;--ink:#2d2a2b}
*{box-sizing:border-box;margin:0;padding:0}
@page{size:A4;margin:0}
html,body{background:#ccc}
body{font-family:Mada,sans-serif;color:var(--ink);-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:210mm;height:297mm;position:relative;overflow:hidden;background:#fff;break-after:page}
@media screen{.page{margin:8mm auto}}
.hdr{position:absolute;left:9mm;right:9mm;top:12mm;height:13mm}
.hb{position:absolute;top:0;height:10.5mm;display:flex;align-items:center;border-radius:6mm;background:var(--light)}
.hb.unit{left:0;padding:0 6mm 0 8mm;font-weight:800;font-size:8.6pt;color:var(--dark);white-space:nowrap}
.hb.unit::before{content:"";position:absolute;left:0;top:0;bottom:0;width:4mm;border-radius:6mm 0 0 6mm;background:var(--mid)}
.hb.logo{right:0;padding:0 9mm 0 6mm}
.hb.logo::after{content:"";position:absolute;right:0;top:0;bottom:0;width:4mm;border-radius:0 6mm 6mm 0;background:var(--mid)}
.hb.logo .bw{font-family:Playfair;font-style:italic;font-weight:900;font-size:17pt;color:var(--mid);letter-spacing:.02em}
.hc{position:absolute;left:50%%;transform:translateX(-50%%);top:0;text-align:center;width:70mm}
.hc .e{font-weight:800;font-size:9.6pt;color:var(--dark)}
.hc .a{font-weight:700;font-size:7.6pt;color:var(--dark)}
.hl{position:absolute;top:5mm;width:15mm;height:0;border-top:.3mm solid var(--mid)}
.hl::before,.hl::after{content:"";position:absolute;top:-1.1mm;height:2.2mm;border-left:.3mm solid var(--mid)}
.hl::before{left:0}.hl::after{right:0}
.mr{position:absolute;right:8mm;top:31mm;bottom:31mm;width:0;border-left:.3mm solid var(--mid)}
.mr::before,.mr::after{content:"";position:absolute;left:-1.5mm;width:3mm;border-top:.3mm solid var(--mid)}
.mr::before{top:0}.mr::after{bottom:0}
.mr span{position:absolute;left:50%%;top:50%%;transform:translate(-50%%,-50%%) rotate(90deg);white-space:nowrap;background:#fff;padding:0 3mm;font-size:6pt;letter-spacing:.32em;color:var(--mid);font-weight:700}
.body{position:absolute;left:17mm;right:17mm;top:31mm;bottom:24mm}
.ftr{position:absolute;left:0;right:0;bottom:5mm;height:7mm;background:var(--mid);border-top:.8mm solid var(--light)}
.ftr .fx{position:absolute;left:17mm;top:0;bottom:0;display:flex;align-items:center;font-size:8pt;color:var(--dark);font-weight:800}
.tab{position:absolute;bottom:4mm;right:14mm;width:19mm;height:11.5mm;background:var(--blush);border:.5mm solid var(--mid);border-radius:2.6mm 2.6mm 0 0;color:var(--dark);font-weight:800;font-size:12pt;display:flex;align-items:center;justify-content:center}
.lt-band{display:flex;align-items:center;gap:4mm;height:13.5mm;background:var(--light);border:.3mm solid var(--line);border-radius:2.6mm;overflow:hidden;margin-bottom:5mm}
.lt-box{align-self:stretch;width:17mm;flex:none;background:var(--mid);color:var(--dark);display:flex;flex-direction:column;align-items:center;justify-content:center;line-height:1}
.lt-box small{font-size:6pt;letter-spacing:.12em;margin-bottom:.8mm}.lt-box b{font-size:17pt;font-weight:800}
.lt-en{font-weight:800;font-size:12.5pt;color:var(--dark);flex:1;padding:1.5mm 0}
.lt-ar{font-weight:800;font-size:12.5pt;color:var(--dark);flex:1;text-align:right;padding:1.5mm 5mm 1.5mm 0;line-height:1.5}
.sec{display:flex;align-items:center;gap:2.6mm;margin:0 0 3.6mm}
.sn{width:8.4mm;height:8.4mm;flex:none;border-radius:50%%;background:var(--mid);color:var(--dark);font-weight:800;font-size:8.6pt;display:flex;align-items:center;justify-content:center}
.sb{flex:1;height:8.6mm;border-radius:4.3mm;background:var(--mid);display:flex;align-items:center;justify-content:space-between;padding:0 5mm;color:var(--dark);font-weight:800;font-size:10pt}
.sb [dir=rtl]{font-size:10.6pt}
.card{border:.3mm solid var(--line);border-radius:3mm;overflow:hidden;background:#fff;margin:0 0 2.8mm}
.pr{position:relative}.pr + .pr{border-top:.3mm solid var(--line)}
.c-en{position:relative;padding:2.2mm 5mm 2mm 13mm}
.c-ar{position:relative;padding:1.4mm 13mm 1.6mm 5mm;background:var(--light);border-top:.3mm dashed var(--line)}
.chip{position:absolute;left:4mm;top:3.3mm;font-size:6pt;font-weight:800;background:#f4eaec;color:#5b4a4e;border:.25mm solid #e6d6da;border-radius:1.2mm;padding:.5mm 1.5mm;line-height:1}
.chip-ar{left:auto;right:4mm;top:3.1mm}
.en{font-size:10.6pt;line-height:1.42;color:#2f2b2c}
.ar{font-family:AmiriQ,serif;font-size:13.6pt;line-height:1.62;color:#1f1c1d;text-align:right}
b.t{font-weight:800;color:#1b1415;text-decoration:underline;text-decoration-color:var(--mid);text-decoration-thickness:.35mm;text-underline-offset:.9mm}
.ar b.t{font-family:Mada;font-size:.84em}
bdi.lt{unicode-bidi:isolate;font-family:Mada;font-size:.84em}
.ar i{font-family:Mada;font-weight:700;font-style:italic;font-size:.84em}
i.sp{font-weight:700;font-style:italic}
.cut{display:inline-block;font-family:Mada;font-size:7.4pt;font-weight:800;color:#7a5a00;background:#fff4c8;border:.3mm dashed #d8b24c;border-radius:1mm;padding:.2mm 1.4mm;margin:0 1mm}
.nb{position:absolute;left:3.6mm;top:2.8mm;z-index:2;width:5mm;height:5mm;border-radius:50%%;background:var(--mid);color:var(--dark);font-size:7pt;font-weight:800;display:flex;align-items:center;justify-content:center}
.pr.num .c-en{padding-left:19.5mm}.pr.num .c-en .chip{left:10.6mm}
table.tb{width:100%%;border-collapse:separate;border-spacing:0;border:.3mm solid var(--line);border-radius:3mm;overflow:hidden;background:#fff;margin:0 0 3.4mm;table-layout:fixed}
table.tb th{background:var(--mid);color:var(--dark);font-weight:800;font-size:8.6pt;padding:2mm 2.4mm;text-align:center;vertical-align:middle}
table.tb td{padding:1.6mm 2.4mm;border-top:.3mm solid var(--line);vertical-align:middle;font-size:8.8pt;line-height:1.35}
table.tb td.k{font-weight:800;color:#1b1415}
table.tb td.a{font-weight:600;font-size:9pt;text-align:right}
table.tb td b.t{font-family:Mada;font-size:1em}
table.tb tbody tr:nth-child(odd) td{background:var(--light)}
table.ar-tb{margin-top:-1.4mm}
table.ar-tb td{font-family:Mada;font-weight:600;font-size:9pt;text-align:right}
table.ar-tb th{font-size:9pt}
.h2{display:flex;justify-content:space-between;font-weight:800;font-size:9.6pt;color:var(--dark);border-bottom:.3mm solid #8d8587;padding-bottom:1mm;margin:1mm 0 3mm}
.note{background:var(--light);border:.3mm solid var(--line);border-left:3.2mm solid var(--mid);border-radius:3mm;padding:2.4mm 5mm;margin:0 0 3.6mm}
.note .en{font-size:9.8pt}.note .ar{font-size:12.4pt;line-height:1.65}
.np{display:inline-block;background:var(--blush);color:var(--dark);font-weight:800;font-size:6.8pt;border-radius:3mm;padding:.4mm 3mm;margin-bottom:1.2mm}
.qnum{position:absolute;right:4mm;top:3.1mm;font-size:6.2pt;font-weight:800;background:var(--mid);color:var(--dark);border-radius:1.2mm;padding:.5mm 1.5mm;line-height:1}
.card .c-en{padding-right:16mm}
.qc .c-en .en{font-weight:700;font-size:10.2pt}
.qc .c-ar .ar{font-size:13.2pt;line-height:1.6}
.opts{display:grid;grid-template-columns:1fr;gap:1.4mm;padding:2mm 4mm 2.6mm;background:#fff}
.opts.two{grid-template-columns:1fr 1fr}
.op{display:flex;align-items:center;gap:2.4mm;border:.3mm solid var(--line);border-radius:4.5mm;padding:.7mm 3mm .7mm 1.4mm;min-height:6.6mm}
.op .l{flex:none;width:4.6mm;height:4.6mm;border-radius:50%%;border:.3mm solid var(--mid);background:var(--light);color:var(--dark);font-weight:800;font-size:6.8pt;display:flex;align-items:center;justify-content:center}
.op .oe{flex:1;font-size:9.2pt;line-height:1.3;text-align:left}
.op .oa{flex:1;font-family:AmiriQ,serif;font-size:11.8pt;line-height:1.35;text-align:right}
.qh{font-weight:800;font-size:9.8pt;color:var(--dark);margin-bottom:.8mm;line-height:1.35}
.c-ar.tfa{padding-bottom:9mm}
.tfrow{position:absolute;left:4mm;bottom:1.8mm;display:flex;gap:2mm}
.tfrow span{border:.3mm solid var(--mid);border-radius:3mm;padding:.3mm 3mm;font-size:8pt;font-weight:800;color:var(--dark);background:#fff}
.lines{margin:1.5mm 5mm 2mm}.lines i{display:block;height:8mm;border-bottom:.3mm solid #d9c9cd}
.akey{display:grid;grid-template-columns:repeat(8,1fr);gap:1.4mm;margin:0 0 3.6mm}
.akey div{border:.3mm solid var(--line);border-radius:1.6mm;background:#fff;text-align:center;font-size:9.4pt;padding:1mm 0}
.akey div b{color:var(--dark);margin-right:1mm}.akey div span{color:var(--dark);font-weight:800}
.akey.tf{grid-template-columns:repeat(5,1fr)}
"""

COVER_CSS = r"""
.cover{background:var(--light)}
.cv-f{position:absolute;inset:11mm;border:.3mm solid var(--line)}
.cv-logo{position:absolute;left:0;right:0;top:29mm;text-align:center}
.cv-logo img{width:92mm}
.cv-s1{position:absolute;left:0;right:0;top:101mm;text-align:center;font-weight:800;font-size:19pt;color:var(--dark)}
.cv-s2{position:absolute;left:0;right:0;top:114mm;text-align:center;font-weight:900;font-size:16pt;color:var(--dark)}
.cv-badge{position:absolute;left:50%%;transform:translateX(-50%%);top:142mm;background:#ead9d9;color:var(--dark);font-weight:800;font-size:8.6pt;padding:1.1mm 6mm;border-radius:4mm;z-index:2;white-space:nowrap;border:.3mm solid #d9c4c4}
.cv-box{position:absolute;left:30mm;right:30mm;top:147mm;height:38mm;background:var(--mid);border-radius:4mm;color:var(--dark);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2mm;padding:4mm 8mm 0;text-align:center}
.cv-box .a{font-family:AmiriQ,serif;font-size:15pt;line-height:1.5}
.cv-box .e{font-weight:800;font-size:8.8pt;line-height:1.3}
.cv-chips{position:absolute;left:0;right:0;top:199mm;display:flex;justify-content:center;gap:6mm}
.cv-chips span{background:#fff;border:.3mm solid var(--line);border-radius:5mm;padding:1.5mm 6mm;font-weight:800;font-size:8.6pt;color:var(--dark)}
.cv-line{position:absolute;left:60mm;right:60mm;top:221mm;border-top:.3mm solid var(--sand)}
.cv-ins{position:absolute;left:0;right:0;top:226mm;text-align:center}
.cv-ins .k{font-size:6.4pt;font-weight:700;letter-spacing:.2em;color:#666}
.cv-ins .v{font-weight:900;font-size:19pt;color:var(--dark);margin-top:1.6mm}
.cv-foot{position:absolute;left:0;right:0;bottom:19mm;text-align:center;font-size:6.6pt;font-weight:800;color:#6b6063}
"""


def make_logo(theme):
    out = ENG / "brand" / f"logo_{theme}.png"
    if out.exists(): return out
    import numpy as np
    from PIL import Image
    a = np.asarray(Image.open(ENG / "brand" / "logo_full.jpg").convert("L")).astype(float)
    lo, hi = np.percentile(a, 1), np.percentile(a, 45)
    t = np.clip((a - lo) / (hi - lo), 0, 1)
    t[int(.70 * 900):int(.82 * 900), :] = 1
    alpha = ((1 - t) * 255).astype("uint8")
    h = THEMES[theme]["mid"].lstrip("#"); rgb = [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    ink = np.dstack([np.full(t.shape, c, "uint8") for c in rgb] + [alpha])
    logo = Image.fromarray(ink, "RGBA").crop((90, 150, 810, 640))
    bgh = THEMES[theme]["light"].lstrip("#"); bg = Image.new("RGBA", logo.size, tuple(int(bgh[i:i + 2], 16) for i in (0, 2, 4)) + (255,))
    Image.alpha_composite(bg, logo).convert("RGB").save(out)
    return out


# ---------------------------------------------------------------- page furniture
def header(M, label):
    unit = M["unit_en"] + (f" · {label}" if label else "")
    return (f'<div class="hdr"><div class="hb unit">{unit}</div>'
            f'<span class="hl" style="left:44mm"></span>'
            f'<div class="hc"><div class="e">{M["subject_en"]}</div><div class="a" dir="rtl">{M["subject_ar"]}</div></div>'
            f'<span class="hl" style="right:44mm"></span>'
            f'<div class="hb logo"><span class="bw">BIOS</span></div></div>')


def page(content, n, M, label=""):
    return (f'<section class="page" data-num="{n}">{header(M, label)}<div class="mr"><span>BIOS · TELEGRAM · {M["telegram"]}</span></div>'
            f'<div class="body"><div class="content">{content}</div></div>'
            f'<div class="ftr"><div class="fx">Telegram &nbsp;@{M["telegram"]}</div></div><div class="tab">{n}</div></section>')


def cover(M, theme):
    logo = make_logo(theme)
    stage_ar = M.get("stage_ar") or ("المرحلة " + M["stage"].split("—")[-1].strip() if M.get("stage") else "")
    ke, ka = [x.strip() for x in M["kind"].split("—")] if "—" in M["kind"] else (M["kind"], M["kind"])
    chips = f'<span dir="rtl">{ka} · {ke}</span>' + (f'<span dir="rtl">{stage_ar}</span>' if stage_ar else "")
    ins = (f'<div class="cv-line"></div><div class="cv-ins"><div class="k">INSTRUCTOR · التدريسي</div><div class="v" dir="rtl">{M["instructor"]}</div></div>'
           if M.get("instructor") else "")
    return (f'<section class="page cover"><div class="cv-f"></div>'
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


def paginate(items, theme, build_dir):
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
    lec = [(title_band(M, M["title_en"], M["title_ar"]), True)] + blocks_to_items(D["blocks"])
    exam = question_items(D["questions"], M) if D.get("questions") else []
    name = file_name(M)
    jobs = [("booklet", [(lec, ""), (exam, "Exam")] if merge else [(lec, "")])]
    if exam and not merge: jobs.append(("questions", [(exam, "Exam")]))
    for tag, groups in jobs:
        pages, n = [cover(M, theme)], 0
        for its, label in groups:
            if not its: continue
            for pg in paginate(its, theme, bd):
                n += 1; pages.append(page("".join(f'<div style="display:flow-root">{h}</div>' for h in pg), n, M, label))
        hp = bd / f"{tag}.html"; hp.write_text(doc(name, pages, theme))
        if "--html-only" in sys.argv: continue
        out = folder / (name + (" - الأسئلة" if tag == "questions" else "") + ".pdf")
        shots = bd / f"{tag}-pages"; shots.mkdir(exist_ok=True)
        for f in shots.glob("*.png"): f.unlink()
        print(subprocess.check_output(["node", str(ENG / "render.js"), str(hp), str(out), str(shots)], env=node_env()).decode().strip())
        print(out, f"({n} pages + cover)")


if __name__ == "__main__":
    main()
