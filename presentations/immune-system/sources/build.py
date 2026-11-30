# -*- coding: utf-8 -*-
import os
D = os.path.dirname(os.path.abspath(__file__)); IMG = "file://" + D + "/img/"
pages = []

def dark(inner, ghost="IMMUNITY", rail="The Human Immune System", fl="", fr=""):
    g = f'<div class="ghost">{ghost}</div>' if ghost else ""
    r = f'<div class="rail"></div><div class="rail-txt">{rail}</div>' if rail else ""
    f = (f'<div class="dfoot"><span class="txt">{fl}</span><i class="line"></i><span class="txt">{fr}</span></div>') if (fl or fr) else ""
    pages.append(f'<section class="page dark"><div class="grid"></div><div class="glow"></div>{g}{r}'
                 f'<div class="corner c1"></div><div class="corner c2"></div>{inner}{f}</section>')

def light(eyebrow, title, body, n, lead=""):
    ld = f'<div class="lead">{lead}</div>' if lead else ""
    pages.append(f'''<section class="page light">
 <div class="hdr"><div class="eyebrow"><i class="sq"></i><span>{eyebrow}</span><i class="ln"></i></div><h2>{title}</h2>{ld}</div>
 <div class="body">{body}</div><div class="lrule"></div>
 <div class="lfoot">The Human Immune System &nbsp;·&nbsp; <b>College of Nursing</b></div><div class="pnum">{n:02d}</div></section>''')

def fig(src, cap="", h="100%", w="100%"):
    c = f"<figcaption>{cap}</figcaption>" if cap else ""
    return (f'<figure style="height:{h};width:{w};display:flex;flex-direction:column">'
            f'<div class="figwrap" style="flex:1"><img class="shot" src="{IMG}{src}"></div>{c}</figure>')

def rows(items, num_cls="", gap=".13in", pad=".13in .2in", tsize="13.5pt"):
    out = [f'<div class="stack" style="gap:{gap}">']
    for i, it in enumerate(items, 1):
        t, d = (it if isinstance(it, tuple) else (it, ""))
        sub = f'<div class="d">{d}</div>' if d else ""
        out.append(f'<div class="card"><div class="row" style="padding:{pad}"><i class="num {num_cls}">{i}</i>'
                   f'<div><div class="t" style="font-size:{tsize}">{t}</div>{sub}</div></div></div>')
    return "".join(out) + "</div>"

# ───────────────── 1 · cover
students = ["Ali Salman Fattah Hameed", "Abdulrahman Hassan", "Yousif Nofal", "Yousif Hassan", "Ibrahim Abdulrasool"]
dark(f'''<div style="position:absolute;left:1.05in;top:0;bottom:0;width:7.1in;display:flex;flex-direction:column;justify-content:center">
 <div style="display:flex;align-items:center;gap:.14in;margin-bottom:.22in">
  <i style="width:.11in;height:.11in;background:var(--teal2);transform:rotate(45deg)"></i>
  <span style="font-size:10pt;letter-spacing:.3em;text-transform:uppercase;color:var(--teal2);font-weight:600">Bilad Al Rafidain University</span>
  <i style="width:1.1in;height:1px;background:linear-gradient(to right,rgba(158,200,206,.55),rgba(158,200,206,0))"></i></div>
 <div style="font-size:12.5pt;color:rgba(238,246,247,.72);margin-bottom:.3in">College of Nursing &nbsp;·&nbsp; Academic Year 2026 – 2027</div>
 <div style="font-family:Playfair;font-weight:900;font-size:1.12in;line-height:1.02;letter-spacing:-.02em">The Human<br>Immune System</div>
 <div style="width:1.6in;height:3px;background:var(--teal2);margin:.3in 0 .22in"></div>
 <div style="font-size:14pt;font-weight:600;color:#fff">Definition · Types · Structure · Response · Disorders · Nursing role</div>
</div>
<div style="position:absolute;right:1.0in;top:1.45in;width:3.5in;display:flex;flex-direction:column;gap:.26in">
 <div style="border-top:1px solid rgba(158,200,206,.45);padding-top:.16in">
  <div style="font-size:9.5pt;letter-spacing:.24em;text-transform:uppercase;color:rgba(158,200,206,.85)">Supervised by</div>
  <div style="font-family:Playfair;font-weight:700;font-size:21pt;color:#fff;margin-top:.06in">Dr. Saja Mohammed</div>
  <div style="font-size:11pt;color:rgba(238,246,247,.65);margin-top:.03in">Lecturer of the subject</div></div>
 <div style="border-top:1px solid rgba(158,200,206,.45);padding-top:.16in">
  <div style="font-size:9.5pt;letter-spacing:.24em;text-transform:uppercase;color:rgba(158,200,206,.85);margin-bottom:.1in">Prepared by the students</div>
  {"".join(f'<div style="display:flex;gap:.14in;align-items:baseline;margin-bottom:.09in"><span style="font-family:Playfair;font-weight:700;font-size:12pt;color:var(--teal2);width:.22in">{i}</span><span style="font-size:12.5pt;color:#fff">{n}</span></div>' for i, n in enumerate(students, 1))}
 </div></div>''', ghost="IMMUNE SYSTEM", rail="Seminar presentation",
 fl="Bilad Al Rafidain University · College of Nursing", fr="The Human Immune System")

def divider(no, title, items, ghost):
    dark(f'''<div style="position:absolute;left:1.05in;top:0;bottom:0;right:1in;display:flex;align-items:center;gap:.8in">
  <div class="div-no">{no}</div>
  <div style="flex:1"><div class="div-ttl">{title}</div>
   <div style="width:1.5in;height:3px;background:var(--teal2);margin:.24in 0 0;position:relative;z-index:2"></div>
   <div class="div-list">{"".join(f"<div><i></i>{x}</div>" for x in items)}</div></div></div>''',
     ghost=ghost, rail=title, fl=f"Part {no}", fr=f"{title} · The Human Immune System")

# ───────────────── 2 · divider I
divider("01", "Understanding<br>immunity", ["What immunity means and the words we use",
        "Why it matters at the bedside", "The three lines of defence"], "DEFENCE")

# ───────────────── 3 · definition
light("Introduction", "What is <em>immunity</em>?", f'''
<div class="card" style="padding:.22in .28in">
 <div class="quote">Immunity is the ability of the body to resist and defend itself against pathogens, foreign substances and abnormal body cells, while leaving its own healthy tissues unharmed.</div></div>
<div style="display:flex;gap:.4in;margin-top:.28in">
 <div style="width:7.1in">
  <div class="kicker" style="margin-bottom:.12in">Key terms</div>
  {rows([("Immune system", "the organs, cells and proteins that carry out this defence"),
         ("Antigen", "any substance the body recognises as foreign and responds to"),
         ("Antibody (immunoglobulin)", "a protein made by B cells that binds one specific antigen"),
         ("Pathogen", "a disease-causing organism: bacteria, virus, fungus or parasite")], gap=".1in", pad=".105in .2in", tsize="13pt")}
 </div>
 <div class="card amber" style="flex:1;padding:.22in .24in">
  <div class="kicker" style="color:var(--amber);margin-bottom:.1in">Why it matters in nursing</div>
  {"".join(f'<div style="display:flex;gap:.12in;margin-top:.11in"><i style="width:.07in;height:.07in;border-radius:50%;background:var(--amber);flex:none;margin-top:.08in"></i><span style="font-size:11.5pt;line-height:1.4">{t}</span></div>'
   for t in ["Most hospital patients are at risk of infection.",
             "Immunization is a core nursing responsibility.",
             "Many diseases come from an immune system that is too weak or too active.",
             "Immunity guides isolation, wound care and patient teaching."])}
 </div></div>''', 3)

# ───────────────── 4 · lines of defence
light("Introduction", "The three lines of defence", f'''
<div style="display:flex;gap:.42in;height:100%">
 <div style="width:3.7in;display:flex;flex-direction:column;justify-content:center">
  {rows([("First line", "skin, mucous membranes, cilia, tears, saliva, gastric acid, normal flora"),
         ("Second line", "phagocytes, natural killer cells, inflammation, fever, complement"),
         ("Third line", "B and T lymphocytes and antibodies — specific, with memory")], gap=".18in", pad=".18in .2in", tsize="14.5pt")}
  <div style="margin-top:.2in;font-size:11.5pt;font-style:italic;color:var(--muted)">The first two lines are innate; the third is adaptive.</div>
 </div>
 <div style="flex:1">{fig("fig1.png")}</div></div>''', 4)

# ───────────────── 5 · divider II
divider("02", "Types, structure<br>and response", ["Innate and adaptive immunity", "Active and passive immunity",
        "Organs and cells of the system", "Antibodies and immunological memory"], "ANTIBODY")

# ───────────────── 6 · innate vs adaptive
light("Types of immunity · 1", "Innate and <em>adaptive</em> immunity", f'''
<div style="height:4.0in">{fig("fig2.png")}</div>
<div class="card" style="margin-top:.26in;padding:.18in .26in">
 <div style="font-size:13pt;font-weight:600;color:var(--deep)">The two systems work together: the innate response holds the infection and calls the adaptive response, which then clears it — and remembers it.</div></div>''', 6)

# ───────────────── 7 · active vs passive
light("Types of immunity · 2", "Active and <em>passive</em> immunity", f'''
<div style="height:3.75in">{fig("fig3.png")}</div>
<div style="display:flex;gap:.3in;margin-top:.22in">
 <div class="card" style="flex:1;padding:.16in .24in"><span style="font-size:12.5pt;font-weight:700;color:var(--teal)">Active:</span>
  <span style="font-size:12.5pt"> the body makes the antibodies itself — slow to start but long-lasting, and it leaves memory.</span></div>
 <div class="card amber" style="flex:1;padding:.16in .24in"><span style="font-size:12.5pt;font-weight:700;color:var(--amber)">Passive:</span>
  <span style="font-size:12.5pt"> ready-made antibodies are given — protection is immediate but short-lived, with no memory.</span></div></div>''', 7)

# ───────────────── 8 · organs
light("Structure", "Organs of the immune system", f'''
<div style="display:flex;gap:.36in;height:100%">
 <div style="width:2.95in;display:flex;flex-direction:column;gap:.2in;justify-content:center">
  <div class="card" style="padding:.2in .22in">
   <div class="kicker" style="margin-bottom:.08in">Primary (central)</div>
   <div style="font-size:12pt;line-height:1.45"><b>Bone marrow</b> — all blood cells form here and B cells mature<br><br><b>Thymus</b> — T cells mature here</div></div>
  <div class="card amber" style="padding:.2in .22in">
   <div class="kicker" style="color:var(--amber);margin-bottom:.08in">Secondary (peripheral)</div>
   <div style="font-size:12pt;line-height:1.45">Lymph nodes · spleen · tonsils and adenoids · MALT of the gut and airways<br><br>Here the lymphocytes meet the antigen and the response begins.</div></div>
 </div>
 <div style="flex:1">{fig("fig4.png")}</div>
 <div style="width:2.5in;display:flex;align-items:center">
  <div class="card w" style="padding:.2in .22in">
   <div class="kicker" style="margin-bottom:.08in">Remember</div>
   <div style="font-size:12pt;line-height:1.45">The lymphatic vessels carry lymph and lymphocytes between these organs — which is why the lymph nodes enlarge during an infection.</div></div>
 </div></div>''', 8)

# ───────────────── 9 · cells
light("Structure", "Cells of the immune system", f'''
<div style="height:4.05in">{fig("fig5.png")}</div>
<div class="card" style="margin-top:.26in;padding:.18in .26in">
 <div style="font-size:13pt;font-weight:600;color:var(--deep)">All of them are white blood cells (leukocytes), and all of them begin in the bone marrow.</div></div>''', 9)

# ───────────────── 10 · antibodies
light("Response", "Antibodies <em>(immunoglobulins)</em>", f'''
<div style="display:flex;gap:.4in;height:100%">
 <div style="width:5.9in">{fig("fig6.png")}</div>
 <div style="flex:1;display:flex;flex-direction:column;justify-content:center">
  {rows([("IgG", "most abundant · crosses the placenta · main antibody of the secondary response"),
         ("IgM", "first antibody produced in a new infection · the largest in size"),
         ("IgA", "in secretions: breast milk, saliva, tears and mucus"),
         ("IgE", "allergy and parasitic infection"),
         ("IgD", "on the surface of B cells · helps to activate them")], gap=".12in", pad=".12in .2in", tsize="13.5pt")}
 </div></div>''', 10)

# ───────────────── 11 · memory
light("Response", "Immune response and <em>memory</em>", f'''
<div style="display:flex;gap:.4in;height:100%">
 <div style="width:7.6in">{fig("fig7.png")}</div>
 <div style="flex:1;display:flex;flex-direction:column;gap:.24in;justify-content:center">
  <div class="card" style="padding:.22in .24in">
   <div class="kicker" style="margin-bottom:.08in">Primary response</div>
   <div style="font-size:12pt;line-height:1.45">First contact with the antigen. It takes one to two weeks, the antibody level is low, and it is mainly IgM.</div></div>
  <div class="card amber" style="padding:.22in .24in">
   <div class="kicker" style="color:var(--amber);margin-bottom:.08in">Secondary response</div>
   <div style="font-size:12pt;line-height:1.45">Memory cells react within hours. The antibody level is much higher, lasts far longer and is mainly IgG — this is the principle behind vaccination and booster doses.</div></div>
 </div></div>''', 11)

# ───────────────── 12 · divider III
divider("03", "Clinical<br>relevance", ["When the immune system fails", "Immunodeficiency, allergy and autoimmunity",
        "The role of the nurse"], "NURSING")

# ───────────────── 13 · disorders
dis = [("Immunodeficiency", "Too weak a response", "Primary (congenital) or secondary: HIV/AIDS, chemotherapy, long-term steroids, malnutrition, diabetes, old age.", "Repeated and opportunistic infections.", ""),
       ("Hypersensitivity", "Too strong a response", "A reaction to a harmless antigen: pollen, food, drugs, latex. The severe form is anaphylaxis.", "Tissue damage and shock.", "a"),
       ("Autoimmune disease", "A response against the self", "The body attacks its own tissue: rheumatoid arthritis, SLE, type 1 diabetes, rheumatic fever.", "Chronic inflammation and organ damage.", "r")]
cls = {"": "", "a": "amber", "r": "rose"}
col = {"": "var(--teal)", "a": "var(--amber)", "r": "var(--rose)"}
light("Disorders", "When the immune system <em>fails</em>", f'''
<div style="display:flex;gap:.34in;height:100%">
 {"".join(f"""<div class="card {cls[c]}" style="flex:1;padding:.26in .26in;display:flex;flex-direction:column">
   <div style="font-family:Playfair;font-weight:700;font-size:21pt;color:{col[c]}">{t}</div>
   <div style="font-size:12.5pt;font-style:italic;font-weight:600;color:var(--deep);margin-top:.06in">{s}</div>
   <div style="font-size:12pt;line-height:1.5;margin-top:.16in;flex:1">{b}</div>
   <div style="border-top:1px solid rgba(13,43,53,.12);padding-top:.12in;font-size:11.5pt;font-weight:600;color:var(--muted)">Result: {r}</div></div>"""
  for t, s, b, r, c in dis)}
</div>''', 13)

# ───────────────── 14 · nurse
light("Nursing", "The role of the <em>nurse</em>", f'''
<div style="height:100%">{fig("fig8.png")}</div>''', 14)

# ───────────────── 15 · thank you
dark('''<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center">
 <div style="font-family:Playfair;font-weight:900;font-size:1.5in;line-height:1">Thank you</div>
 <div style="width:1.2in;height:3px;background:var(--teal2);margin:.32in 0 .2in"></div>
 <div style="font-size:12.5pt;color:rgba(238,246,247,.72);letter-spacing:.2em;text-transform:uppercase">The Human Immune System</div>
 <div style="margin-top:.3in;font-size:11.5pt;color:rgba(238,246,247,.5);font-style:italic">Any questions?</div></div>''',
 ghost="", rail="", fl="", fr="")

open(os.path.join(D, "deck.html"), "w").write(
 '<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="style.css"></head><body>'
 + "".join(pages) + "</body></html>")
print("pages:", len(pages))
