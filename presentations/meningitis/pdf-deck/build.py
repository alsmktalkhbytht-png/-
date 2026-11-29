# -*- coding: utf-8 -*-
import os
D = os.path.dirname(os.path.abspath(__file__))
IMG = "file://" + D + "/img/"
pages = []

def dark(inner, ghost="MENINGITIS", rail="World Health Organization", fl="", fr="", cls=""):
    g = f'<div class="ghost">{ghost}</div>' if ghost else ""
    r = f'<div class="rail"></div><div class="rail-txt">{rail}</div>' if rail else ""
    f = (f'<div class="dfoot"><span class="txt">{fl}</span><i class="line"></i>'
         f'<span class="txt">{fr}</span></div>') if (fl or fr) else ""
    pages.append(f'<section class="page dark {cls}"><div class="grid"></div><div class="glow"></div>'
                 f'{g}{r}<div class="corner c1"></div><div class="corner c2"></div>{inner}{f}</section>')

def light(eyebrow, title, body, n, lead=""):
    ld = f'<div class="lead">{lead}</div>' if lead else ""
    pages.append(f'''<section class="page light">
 <div class="hdr"><div class="eyebrow"><i class="sq"></i><span>{eyebrow}</span><i class="ln"></i></div>
  <h2>{title}</h2>{ld}</div>
 <div class="body">{body}</div>
 <div class="lrule"></div><div class="lfoot">Meningitis &nbsp;·&nbsp; <b>Update 2026</b></div>
 <div class="pnum">{n:02d}</div></section>''')

def rows(items, w="100%", num_cls="", gap=".13in", pad=".15in .22in", tsize="14.5pt"):
    out = [f'<div class="stack" style="width:{w};gap:{gap}">']
    for i, it in enumerate(items, 1):
        t, d = (it if isinstance(it, tuple) else (it, ""))
        sub = f'<div class="d">{d}</div>' if d else ""
        out.append(f'<div class="card"><div class="row" style="padding:{pad}">'
                   f'<i class="num {num_cls}">{i}</i><div><div class="t" style="font-size:{tsize}">{t}</div>{sub}</div></div></div>')
    out.append("</div>")
    return "".join(out)

# ───────────────────────── 1 · title
dark(f'''<div style="position:absolute;left:1.05in;top:0;bottom:0;width:6.7in;display:flex;flex-direction:column;justify-content:center">
 <div style="display:flex;align-items:center;gap:.14in;margin-bottom:.26in">
  <i style="width:.11in;height:.11in;background:var(--oat);transform:rotate(45deg)"></i>
  <span style="font-size:10pt;letter-spacing:.3em;text-transform:uppercase;color:var(--oat);font-weight:600">A clinical overview</span>
  <i style="width:1.5in;height:1px;background:linear-gradient(to right,rgba(201,180,165,.55),rgba(201,180,165,0))"></i></div>
 <div style="font-family:Playfair;font-weight:900;font-size:1.46in;line-height:.95;letter-spacing:-.02em">Meningitis</div>
 <div style="width:1.6in;height:3px;background:var(--oat);margin:.3in 0 .24in"></div>
 <div style="font-size:15.5pt;font-weight:600">Clinical presentation · Diagnosis · Treatment · Precautions</div>
 <div style="margin-top:.5in;font-size:11.5pt;color:rgba(247,241,238,.72)">Prepared by: <b style="color:var(--oat);font-weight:600">Ghaith Muayid</b></div></div>
<div style="position:absolute;right:1.0in;top:1.55in;width:3.3in;display:flex;flex-direction:column;gap:.24in">
 {"".join(f'''<div style="border-top:1px solid rgba(201,180,165,.4);padding-top:.17in">
   <div style="font-family:Playfair;font-weight:700;font-size:15pt;color:var(--oat)">{a}</div>
   <div style="font-size:14pt;font-weight:600;margin-top:.04in">{b}</div>
   <div style="font-size:10.5pt;color:rgba(247,241,238,.6);margin-top:.03in">{c}</div></div>'''
  for a,b,c in [("01","Diagnosis","Clinical · LP · CSF · Blood · Urine"),
                ("02","Treatment","Empirical antibiotics · Supportive care"),
                ("03","Precautions","Isolation · Prophylaxis · Vaccination")])}
</div>''', ghost="MENINGITIS", rail="Meningitis · 2026", fl="A clinical overview", fr="Meningitis · Update 2026")

# ───────────────────────── 2 · update 2026
dark(f'''<div style="position:absolute;inset:.34in .72in .5in 1.05in;display:flex;flex-direction:column;align-items:center">
 <div style="display:flex;align-items:center;gap:.14in;margin-bottom:.14in">
  <i style="width:1.1in;height:1px;background:linear-gradient(to left,rgba(201,180,165,.55),rgba(201,180,165,0))"></i>
  <i style="width:.11in;height:.11in;background:var(--oat);transform:rotate(45deg)"></i>
  <span style="font-size:10pt;letter-spacing:.3em;text-transform:uppercase;color:var(--oat);font-weight:600">Meningitis</span>
  <i style="width:.11in;height:.11in;background:var(--oat);transform:rotate(45deg)"></i>
  <i style="width:1.1in;height:1px;background:linear-gradient(to right,rgba(201,180,165,.55),rgba(201,180,165,0))"></i></div>
 <div style="display:flex;align-items:baseline;gap:.2in;font-family:Playfair;font-weight:900;line-height:1">
  <span style="font-size:1.04in">Update</span><span style="font-size:1.04in;color:var(--oat)">2026</span></div>
 <div style="width:1.7in;height:3px;background:var(--oat);margin:.16in 0 .14in"></div>
 <div style="font-size:14.5pt;font-weight:600">The current reference page on meningitis</div>
 <div style="margin-top:.07in;font-size:11.5pt;color:rgba(247,241,238,.72)">Source: <b style="color:var(--oat);font-weight:600">World Health Organization</b> · who.int</div>
 <div style="position:relative;width:3.78in;margin-top:.17in">
  <div style="position:absolute;inset:.13in -.13in -.13in .13in;border-radius:.17in;background:rgba(201,180,165,.22)"></div>
  <div style="position:absolute;inset:-.11in .11in .11in -.11in;border:1px solid rgba(201,180,165,.5);border-radius:.17in"></div>
  <div style="position:relative;background:#fff;border-radius:.15in;padding:.2in .2in .22in;box-shadow:0 .28in .7in rgba(20,8,12,.5)">
   <img src="{IMG}who_logo.png" style="height:.3in;display:block;margin:0 0 .14in .02in">
   <img src="{IMG}who_photo.jpg" style="width:100%;display:block;border-radius:.08in">
   <div style="display:flex;justify-content:space-between;align-items:center;margin-top:.14in;border-top:1px solid #ece3de;padding-top:.1in">
    <span style="font-size:9pt;font-weight:700;color:var(--wine)">Meningitis — WHO fact page</span>
    <span style="font-size:8pt;color:#9c8a84;letter-spacing:.06em;text-transform:uppercase">screenshot</span></div></div></div>
</div>''', ghost="MENINGITIS", rail="World Health Organization",
     fl="World Health Organization · who.int", fr="Meningitis · Update 2026")

# ───────────────────────── 3 · divider 01
def divider(no, title, items, ghost):
    dark(f'''<div style="position:absolute;left:1.05in;top:0;bottom:0;right:1in;display:flex;align-items:center;gap:.9in">
  <div class="div-no">{no}</div>
  <div style="flex:1"><div class="div-ttl">{title}</div>
   <div style="width:1.5in;height:3px;background:var(--oat);margin:.26in 0 0"></div>
   <div class="div-list">{"".join(f"<div><i></i>{x}</div>" for x in items)}</div></div></div>''',
     ghost=ghost, rail=title, fl=f"Part {no}", fr=f"{title} · Meningitis")

divider("01", "Diagnosis", ["Clinical picture in adults and in babies",
                            "Lumbar puncture — and what must come before it",
                            "CSF findings: bacterial vs viral",
                            "Blood and urine investigations",
                            "Differential diagnosis"], "DIAGNOSIS")

# ───────────────────────── 4 · misconceptions
light("Before we start", "Common misconceptions", f'''
<div style="display:flex;gap:.46in;height:100%">
 <div style="width:5.75in;display:flex;flex-direction:column;justify-content:center;gap:.3in">
  <div class="card" style="padding:.3in .32in"><div style="display:flex;gap:.2in;align-items:flex-start">
   <i class="num">1</i><div style="font-size:17.5pt;font-weight:600;color:var(--wine);line-height:1.34">Meningitis is not a new disease; it has existed for a long time.</div></div></div>
  <div class="card" style="padding:.3in .32in"><div style="display:flex;gap:.2in;align-items:flex-start">
   <i class="num">2</i><div style="font-size:17.5pt;font-weight:600;color:var(--wine);line-height:1.34">It seems to have become more of a social media trend than a reflection of its actual prevalence.</div></div></div>
 </div>
 <div style="flex:1;display:flex;flex-direction:column;gap:.26in;justify-content:center">
  <figure class="frame"><img class="shot" src="{IMG}hist.jpg" style="height:2.08in;object-fit:contain;background:#fff"></figure>
  <figure class="frame"><img class="shot" src="{IMG}social.jpg" style="height:2.42in;object-fit:contain;background:#fff"></figure>
 </div></div>''', 4)

# ───────────────────────── 5 · clinical adults
light("Diagnosis · 1", "Clinical — signs &amp; symptoms", f'''
<div style="display:flex;gap:.45in;height:100%">
 <div style="width:6.1in;display:flex;flex-direction:column">
  <div class="kicker" style="margin-bottom:.14in">More common in adults</div>
  {rows(["Fever","Severe headache","Neck stiffness","Photophobia","Nausea and vomiting","Altered mental status"],
        gap=".1in", pad=".105in .22in", tsize="14.5pt")}
  <div class="card alert" style="margin-top:.17in;padding:.14in .22in;display:flex;align-items:center;gap:.14in">
   <i class="dot" style="background:var(--red)"></i>
   <span style="font-size:12.5pt;font-weight:600;color:var(--red)">Absence of some of these does <b>not</b> exclude meningitis</span></div>
 </div>
 <div style="flex:1;display:flex;flex-direction:column;justify-content:center">
  <figure class="frame"><img class="shot" src="{IMG}signs.jpg" style="height:4.05in;object-fit:contain;background:#fff">
   <figcaption>Kernig &amp; Brudzinski signs</figcaption></figure></div></div>''', 5)

# ───────────────────────── 6 · babies
light("Diagnosis · 1", "Clinical picture <em>in babies</em>", f'''
<div style="display:flex;gap:.45in;height:100%">
 <div style="width:6.3in">
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:.15in">
   {"".join(f'<div class="card"><div class="row" style="padding:.14in .18in"><i class="num">{i}</i><div class="t" style="font-size:13.5pt">{t}</div></div></div>'
            for i,t in enumerate(["Bulging fontanelle","Poor feeding","Excessive irritability","High-pitched crying","Lethargy","Seizures"],1))}
  </div>
  <div class="card alert" style="margin-top:.24in;padding:.22in .26in">
   <div style="font-size:13pt;font-weight:600;color:var(--red);line-height:1.42">Doctors must maintain a high index of suspicion for meningitis, especially in infants and young children, as classical symptoms may be absent.</div></div>
 </div>
 <div style="flex:1;display:flex;align-items:center">
  <figure class="frame" style="width:100%"><img class="shot" src="{IMG}baby.jpg" style="height:3.55in"></figure></div></div>''', 6)

# ───────────────────────── 7 · lumbar puncture
light("Diagnosis · 2", "Lumbar puncture", f'''
<div style="display:flex;gap:.45in;height:100%;align-items:center">
 <figure class="frame" style="width:7.5in"><img class="shot" src="{IMG}lp.jpg" style="height:4.5in"></figure>
 <div style="flex:1;display:flex;flex-direction:column;gap:.26in">
  <div class="card" style="padding:.26in .28in">
   <div style="font-family:Playfair;font-weight:700;font-size:19pt;color:var(--wine)">What it is</div>
   <div style="font-size:12.5pt;color:#4b3a3d;line-height:1.5;margin-top:.1in">A needle is introduced into the lumbar subarachnoid space to obtain cerebrospinal fluid (CSF) for analysis.</div></div>
  <div class="card calm" style="padding:.26in .28in">
   <div style="font-family:Playfair;font-weight:700;font-size:19pt;color:var(--sage)">Why it matters</div>
   <div style="font-size:12.5pt;color:#4b3a3d;line-height:1.5;margin-top:.1in">It is the test that confirms the diagnosis and separates bacterial from viral meningitis through analysis of the fluid.</div></div>
 </div></div>''', 7)

# ───────────────────────── 8 · before LP
light("Diagnosis · 2", "Before the lumbar puncture", f'''
<div class="card alert" style="padding:.26in .32in;display:flex;align-items:center;gap:.28in">
 <div class="quote" style="flex:1">“If you do a lumbar puncture — you kill the patient.”</div>
 <div style="width:3.3in;font-size:11.5pt;color:#7a3b45;line-height:1.45">A puncture in the presence of raised intracranial pressure may cause brain herniation.</div></div>
<div style="display:flex;gap:.45in;margin-top:.3in">
 <div style="width:7.1in">
  <div style="font-family:Playfair;font-weight:700;font-size:23pt;color:var(--wine);margin-bottom:.18in">Must do a neurological examination first</div>
  {rows([("Fundoscopic examination","looking for papilledema"),("CT-scan","before the puncture")], gap=".18in", pad=".22in .24in", tsize="18pt")}
 </div>
 <figure class="frame" style="flex:1"><img class="shot" src="{IMG}neuro.jpg" style="height:3.2in"></figure></div>''', 8)

# ───────────────────────── 9 · CSF table
csf = [("Appearance","Cloudy or turbid","Clear"),
       ("Opening pressure","Increased","Normal or slightly increased"),
       ("WBC count (cells/µL)","Increased (typically 1,000–5,000)","Increased (typically 10–1,000)"),
       ("Predominant WBC type","Neutrophils (PMNs)","Lymphocytes"),
       ("Protein (mg/dL)","Increased (typically &gt;100)","Normal or slightly increased (40–100)"),
       ("Glucose (mg/dL)","Decreased (typically &lt;40)","Usually normal (typically ≥45)"),
       ("CSF-to-blood glucose ratio","Decreased (usually &lt;0.4)","Usually normal (≥0.6)"),
       ("Gram stain","May be positive (bacteria seen)","Negative"),
       ("Bacterial culture","May be positive (identifies the organism)","Negative")]
light("Diagnosis · 3", "CSF findings — <em>bacterial vs viral</em>", f'''
<table><thead><tr><th style="width:3.2in">CSF parameter</th><th>Bacterial meningitis</th><th>Viral meningitis</th></tr></thead>
<tbody>{"".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a,b,c in csf)}</tbody></table>''', 9)

# ───────────────────────── 10 · blood
def group(title, color, items):
    lis = "".join(f'<div style="display:flex;align-items:center;gap:.14in;margin-top:.17in">'
                  f'<i class="dot" style="background:{color}"></i>'
                  f'<span style="font-size:14.5pt;font-weight:600;color:var(--wine)">{t}</span></div>' for t in items)
    return (f'<div class="card plain" style="flex:1;border-color:{color};padding:.22in">'
            f'<div class="statlabel" style="background:{color}">{title}</div>{lis}</div>')
light("Diagnosis · 4", "Blood investigations", f'''
<div style="display:flex;gap:.3in;height:3.4in">
 {group("Decreased ↓","#8c5a6a",["Leukopenia","Thrombocytopenia","Hypoalbuminemia","Hypocalcemia"])}
 {group("Increased ↑","#4a2c34",["Leukocytosis","Elevated ESR","Elevated CRP"])}
 {group("Metabolic","#6e7f74",["Metabolic acidosis"])}
</div>
<div class="card" style="margin-top:.34in;padding:.24in .3in">
 <span style="font-size:14pt;font-weight:700;color:var(--wine)">Why ESR and CRP rise:</span>
 <span style="font-size:14pt;color:#4b3a3d"> because of the infection — both are acute-phase markers, not specific to meningitis.</span></div>''', 10)

# ───────────────────────── 11 · urine
light("Diagnosis · 5", "Urine examination", f'''
<div style="display:flex;gap:.4in;align-items:center">
 <div style="width:6.0in;display:flex;flex-direction:column;gap:.2in">
  <div class="card"><div class="row" style="padding:.22in .26in"><i class="num">1</i><div class="t" style="font-size:21pt">Hematuria</div></div></div>
  <div class="card"><div class="row" style="padding:.22in .26in"><i class="num">2</i><div class="t" style="font-size:21pt">Proteinuria</div></div></div>
 </div>
 <div style="font-size:30pt;color:var(--oat)">→</div>
 <div class="card alert" style="flex:1;padding:.42in .3in;text-align:center">
  <div style="font-family:Playfair;font-weight:900;font-size:26pt;color:var(--red)">Kidney damage</div></div></div>
<div style="display:flex;gap:.3in;margin-top:.36in;align-items:stretch">
 <figure class="frame" style="width:2.2in"><img class="shot" src="{IMG}urine.jpg" style="height:1.85in;object-fit:cover"></figure>
 <div class="card" style="flex:1;display:flex;align-items:center;padding:.24in .3in">
  <div style="font-size:13.5pt;color:#4b3a3d;line-height:1.5">Both findings are part of the systemic involvement of severe infection; they point to renal injury and are followed with the rest of the laboratory work-up.</div></div></div>''', 11)

# ───────────────────────── 12 · differential
light("Diagnosis · 6", "Differential diagnosis", f'''
<div style="display:flex;flex-direction:column;gap:.26in;justify-content:center;height:100%">
 {"".join(f'''<div class="card" style="padding:.26in .3in;display:flex;gap:.24in;align-items:flex-start">
   <i class="num {c}">{i}</i><div><div style="font-family:Playfair;font-weight:700;font-size:21pt;color:var(--wine)">{t}</div>
   <div style="font-size:12.5pt;color:#6b5a58;margin-top:.07in;font-style:italic">{d}</div></div></div>'''
  for i,(t,d,c) in enumerate([("Meningitis caused by other bacteria","Gram-negative bacteria · Streptococcus pneumoniae · Staphylococcus aureus · Group A Streptococcus",""),
                              ("Tubercular meningitis","Tuberculous involvement of the meninges","r"),
                              ("Viral meningitis","Usually a milder, self-limiting course","s")],1))}
</div>''', 12)

# ───────────────────────── 13 · divider 02
divider("02", "Treatment", ["Empirical antibiotic therapy and its doses",
                            "When ampicillin must be added",
                            "Corticosteroids — timing is everything",
                            "Blood pressure, cerebral edema and seizures"], "TREATMENT")

# ───────────────────────── 14 · antibiotics
light("Treatment · 1", "Empirical antibiotic therapy", f'''
<div style="display:flex;gap:.45in;height:100%">
 <div style="width:8.0in;display:flex;flex-direction:column;gap:.17in">
  {"".join(f'''<div class="card" style="padding:.17in .24in;display:flex;align-items:center;gap:.2in">
    <i class="num">{i}</i><div style="font-family:Playfair;font-weight:700;font-size:21pt;color:var(--wine);width:2.6in">{d}</div>
    <span class="pill" style="flex:1">{s}</span></div>'''
   for i,(d,s) in enumerate([("Cefotaxime","200 mg/kg/24 h"),("Ceftriaxone","100 mg/kg/24 h"),
                             ("Vancomycin","15–20 mg/kg every 8–12 h"),("Penicillin G","250,000–400,000 U/kg/24 h")],1))}
  <div class="card calm" style="padding:.2in .26in;margin-top:.04in">
   <span style="font-size:14pt;font-weight:700;color:var(--sage)">Add ampicillin</span>
   <span style="font-size:13.5pt;color:#4b3a3d"> for &lt; 1 month and &gt; 50 years — to cover <i>Listeria monocytogenes</i></span></div>
 </div>
 <div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:.14in">
  <div class="kicker">Age group</div>
  <div style="font-family:Playfair;font-weight:900;font-size:27pt;color:var(--wine);line-height:1.05">1 month<br>– 49 years</div>
  <figure class="frame" style="margin-top:.2in"><img class="shot" src="{IMG}cefo.jpg" style="height:2.3in;object-fit:contain;background:#fff"></figure>
 </div></div>''', 14)

# ───────────────────────── 15 · supportive
light("Treatment · 2", "Supportive treatment", f'''
<div style="display:flex;gap:.4in;height:100%">
 <div style="width:8.0in;display:flex;flex-direction:column;gap:.17in">
  <div class="card" style="padding:.22in .26in">
   <div style="font-family:Playfair;font-weight:700;font-size:20pt;color:var(--wine)">1 · Corticosteroids — dexamethasone</div>
   <div style="display:flex;gap:.5in;margin-top:.13in;font-size:13.5pt;color:#4b3a3d">
    <div><b style="color:var(--wine)">Adults:</b> 10 mg every 6 h for 4 days</div>
    <div><b style="color:var(--wine)">Children:</b> 0.15 mg/kg every 6 h for 4 days</div></div>
   <div class="card alert" style="margin-top:.16in;padding:.12in .18in;display:flex;align-items:center;gap:.12in">
    <i class="dot" style="background:var(--red)"></i>
    <span style="font-size:12.5pt;font-weight:600;color:var(--red)">Give it before or with the first dose of antibiotics — never after</span></div></div>
  {"".join(f'''<div class="card" style="padding:.17in .26in">
    <div style="font-size:16pt;font-weight:700;color:var(--wine)">{t}</div>
    <div style="font-size:12.5pt;color:#6b5a58;margin-top:.04in">{d}</div></div>'''
   for t,d in [("2 · Maintenance of blood pressure","IV fluids · Vasopressors"),
               ("3 · Reduction of cerebral edema","Mannitol · Steroids"),
               ("4 · Anticonvulsant therapy","For seizure control")])}
 </div>
 <div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:.22in">
  <figure class="frame"><img class="shot" src="{IMG}dexa.jpg" style="height:2.35in;object-fit:contain;background:#fff"></figure>
  <div class="card calm" style="padding:.2in .22in">
   <div style="font-size:13pt;font-weight:700;color:var(--sage);line-height:1.35">Watch fluid balance to prevent SIADH</div>
   <div style="font-size:10.5pt;color:#6b5a58;font-style:italic;margin-top:.06in">syndrome of inappropriate antidiuretic hormone secretion</div></div>
 </div></div>''', 15)

# ───────────────────────── 16 · divider 03
divider("03", "Precautions", ["Droplet precautions and isolation",
                              "Personal protective measures",
                              "Chemoprophylaxis for close contacts",
                              "Vaccination"], "PREVENTION")

# ───────────────────────── 17 · precautions
light("Precautions", "Especially <em>meningococcal</em> meningitis", f'''
<div style="display:flex;gap:.42in;height:100%">
 <div style="width:7.6in">
  {rows(["Droplet precautions",
         "Patient isolation until 24 h after starting effective antibiotics",
         "Surgical mask",
         "Hand hygiene — wash and sanitize regularly",
         "Avoid sharing personal items",
         "Chemoprophylaxis for close contacts — rifampicin, ciprofloxacin or ceftriaxone",
         "Vaccination — meningococcal, pneumococcal and Hib"], gap=".088in", pad=".105in .22in", tsize="13pt")}
 </div>
 <div style="flex:1;display:flex;align-items:center">
  <figure class="frame" style="width:100%"><img class="shot" src="{IMG}precaution.jpg" style="height:2.6in"></figure></div></div>''', 17)

# ───────────────────────── 18 · thank you
dark('''<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center">
 <div style="font-family:Playfair;font-weight:900;font-size:1.55in;line-height:1">Thank you</div>
 <div style="width:1.2in;height:3px;background:var(--oat);margin:.34in 0 .2in"></div>
 <div style="font-size:13pt;color:rgba(247,241,238,.7);letter-spacing:.2em;text-transform:uppercase">Meningitis · Update 2026</div></div>''',
 ghost="", rail="", fl="", fr="")

html = ('<!doctype html><html><head><meta charset="utf-8">'
        '<link rel="stylesheet" href="style.css"></head><body>' + "".join(pages) + "</body></html>")
open(os.path.join(D, "deck.html"), "w").write(html)
print("pages:", len(pages))
