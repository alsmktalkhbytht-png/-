---
source: BIOS-Obsidian/tools/scripts/immsplit/split.py
handouts: [clinimm-lec6-16-highlighted-mcq]
saved: 2026-12-28
tags: [bios, code]
---
# immsplit/split.py

يعيد ترتيب بنك المناعة السريرية محاضرةً محاضرة على نظام ملزمة الأنسجة 5-10، ويختم
كل محاضرة بشعر من أشعار المستخدم في الفراغ الباقي من آخر صفحاتها.

> لا تُضف صنف `.poem` إلى `style.css`: الصنف موجود أصلًا وتستعمله ثمانية بنوك طفيليات.
> و`PyMuPDF` يحسب المحور الرأسي من أعلى الصفحة، خلافًا للـ`PDF` نفسه.

Handouts: [[06 فهرس الملازم#clinimm-lec6-16-highlighted-mcq|clinimm-lec6-16-highlighted-mcq]]

```python
"""clinimm-lec6-16-highlighted-mcq — re-arrange the bank the way the user asked
(2026-12-28, pointing at the Histopathology 5-10 bank): one part per lecture, each with
its own cover and its own numbering 1..N, then merged into a single PDF with a bookmark
per lecture. Nothing in the questions themselves is rewritten — the reviewed content is
carried over as it stands; only the grouping, the covers and the numbering change."""
import json, os, shutil, subprocess, sys
from pypdf import PdfWriter, PdfReader

REPO = "/home/user/-"
ENGINE = os.path.join(REPO, "bios-engine")
FOLDER = os.path.join(REPO, "clinimm-lec6-16-highlighted-mcq")
PARTS = os.path.join(FOLDER, ".parts")          # throwaway: built, merged, removed

# topic heading (topic_en) -> the lecture it belongs to, in the order the lectures run
GROUPS = [
    ("6",     "Lecture 6",      "المحاضرة 6",
     "Celiac Disease and Pernicious Anemia", "الداء البطني وفقر الدم الخبيث",
     ["Celiac Disease - Serology and Genetic Testing", "Pernicious Anemia"]),
    ("7",     "Lecture 7",      "المحاضرة 7",
     "Inflammatory Bowel Disease and Helicobacter pylori Gastritis",
     "داء الأمعاء الالتهابي والتهاب المعدة بالملوية البوابية",
     ["Lecture 7 - Inflammatory Bowel Disease: Crohn's Disease",
      "Ulcerative Colitis and the Crohn's / UC Comparison",
      "Helicobacter pylori Gastritis and MALT Lymphoma"]),
    ("8",     "Lecture 8",      "المحاضرة 8",
     "Autoimmune Hepatitis", "التهاب الكبد المناعي الذاتي",
     ["Lecture 8 - Autoimmune Hepatitis"]),
    ("9",     "Lecture 9",      "المحاضرة 9",
     "Primary Biliary Cirrhosis", "تشمّع الصفراء الأولي",
     ["Lecture 9 - Primary Biliary Cirrhosis"]),
    ("10-11", "Lectures 10-11", "المحاضرتان ⁦10-11⁩",
     "Renal Diseases - Nephrotic versus Nephritic",
     "أمراض الكلى — المتلازمة الكلائية مقابل الكلوية",
     ["Lectures 10-11 - Renal Diseases: Nephrotic versus Nephritic"]),
    ("12-13", "Lectures 12-13", "المحاضرتان ⁦12-13⁩",
     "Membranous Glomerulonephritis", "التهاب الكبيبات الغشائي",
     ["Lectures 12-13 - Membranous Glomerulonephritis"]),
    ("14",    "Lecture 14",     "المحاضرة 14",
     "Postinfectious Glomerulonephritis", "التهاب الكبيبات التالي للعدوى",
     ["Lecture 14 - Postinfectious Glomerulonephritis"]),
    ("15",    "Lecture 15",     "المحاضرة 15",
     "Lupus Nephritis", "التهاب الكلية الذئبي",
     ["Lecture 15 - Lupus Nephritis"]),
    ("16",    "Lecture 16",     "المحاضرة 16",
     "Anti-Glomerular Basement Membrane Disease", "داء ضد الغشاء القاعدي الكبيبي",
     ["Lecture 16 - Anti-Glomerular Basement Membrane Disease"]),
]

# 4 cards a page everywhere, except where that leaves a single card alone on the last
# page: lecture 12-13 has 8 questions and splits 4/3/1, so it is capped at 3 (3/3/2).
CAP = {}   # without the BIOS notes the cards are short enough for a plain 4 a page everywhere

# The user asked for the essay questions to be left out (2026-12-28). They stay in
# lecture.json: only the build skips them, so clearing this brings them back.
DROP_ESSAYS = True

# essay question (1-based index in questions.important) -> lecture number
ESSAY = {1: "6", 2: "6", 3: "6", 4: "6", 5: "7", 6: "7", 7: "7",
         8: "8", 9: "8", 10: "9", 11: "10-11", 12: "15", 13: "16"}

STRIP_EN = {"Lecture 7 - Inflammatory Bowel Disease: Crohn's Disease":
            "Inflammatory Bowel Disease: Crohn's Disease"}
STRIP_AR = {"المحاضرة 7 — داء الأمعاء الالتهابي: داء كرون": "داء الأمعاء الالتهابي: داء كرون"}

src = json.load(open(os.path.join(FOLDER, "lecture.json"), encoding="utf8"))
Q = src["questions"]

# a heading entry carries no "answer"; it opens the run of questions that follow it
buckets, order = {}, {}
for g in GROUPS:
    for t in g[5]:
        order[t] = g[0]
    buckets[g[0]] = []
cur = None
for m in Q["mcq"]:
    if "answer" not in m:
        cur = order[m["topic_en"]]
        # keep a sub-heading only where one lecture holds more than one disease
        if len(next(g for g in GROUPS if g[0] == cur)[5]) > 1:
            # the lecture number is on the cover and in the page header, so a sub-heading
            # that repeats it ("Lecture 7 - Crohn's") is trimmed to the disease alone
            m = dict(m)
            m["topic_en"] = STRIP_EN.get(m["topic_en"], m["topic_en"])
            m["topic_ar"] = STRIP_AR.get(m["topic_ar"], m["topic_ar"])
            buckets[cur].append(m)
        continue
    buckets[cur].append(m)

essays = {g[0]: [] for g in GROUPS}
for i, t in enumerate(Q["important"], 1):
    essays[ESSAY[i]].append(t)

shutil.rmtree(PARTS, ignore_errors=True)
os.makedirs(PARTS)
# A poem closes each lecture, in the order the user sent them (2026-12-28): the first
# nine of the fifteen. They are set verbatim — nothing corrected, nothing re-spelled —
# and they drop into the leftover space of the lecture's last page (bios.attach_ending).
# The other six close the merged file; see immall/back.py.
POEMS = {
 "6":     ["شكد أنت عني بعيد", "بس روحي تهواك", "أدفنها حية الروح", "لو مرة تنساك!"],
 "7":     ["اجلب بيك مرة.. يجوز مرتين", "بس الثالثة تكلفك وجودي",
           "وثلاجة الموتى تحسها تموز", "اني ما أنصحك تجرب برودي"],
 "8":     ["بيني وبينك فرق كلش جبير", "أنت عمرك ما صرت مرة حريص",
           "اني كلش مو حلو بس غالي حيل", "وانت كلش حلو بس طبعك رخيص"],
 "9":     ["بعدين أفتهمت السكتة موضوع", "وسكوتك ع الرسائل هم رسالة.."],
 "10-11": ["أنتَ بروحي موجود", "شلون تريد أعوفك ؟", "ما أشوفك بالعيون", "أني بكلبي أشوفك"],
 "12-13": ["أضمهن بالگلب", "بس عيني تحجيهن.."],
 "14":    ["يلوموني و احسك تكبر", "بروحي و يلوموني", "و انا بلا شوفتك", "شينفعن عيوني .."],
 "15":    ["البارحه بس ردت اشوفك", "والبرد وازاني كلش",
           "ولا دفو اليلزم ضلوعي", "ولا چفوفك .."],
 "16":    ["ما متعود اكضي", "ايامي من دونج", "خل يطفالي كلشي", "ولا ضوه عيونج .."],
}

built = []
page_at = 1          # page numbers run on through the whole merged file, covers excepted
for no, unit_en, unit_ar, t_en, t_ar, _ in GROUPS:
    meta = dict(src["meta"])
    meta.update(unit_en=unit_en, unit_ar=unit_ar, unit_no=no,
                title_en=t_en, title_ar=t_ar, page_start=page_at,
                file_name="part-" + no.replace("-", "_"))
    part = {"meta": meta, "blocks": [], "questions": {
        "title_en": t_en, "title_ar": t_ar, "sub": "MCQ",
        "answers_inline": True, "compact": True, "plain_cards": True, "hide_notes": True, "mcq_per_page": CAP.get(no, 4),
        "mcq": buckets[no], "important": [] if DROP_ESSAYS else essays[no],
        "ending": {"label_ar": "أشعار", "poem": POEMS[no]}}}
    d = os.path.join(PARTS, no.replace("-", "_"))
    os.makedirs(d)
    json.dump(part, open(os.path.join(d, "lecture.json"), "w", encoding="utf8"),
              ensure_ascii=False, indent=1)
    r = subprocess.run(["python3", "bios.py", os.path.join(d, "lecture.json")],
                       cwd=ENGINE, capture_output=True, text=True)
    out = os.path.join(d, meta["file_name"] + ".pdf")
    nq = sum(1 for m in buckets[no] if "answer" in m)
    if not os.path.exists(out):
        print("FAILED", no, (r.stdout + r.stderr)[-500:]); sys.exit(1)
    for line in (r.stdout + r.stderr).splitlines():
        if "overflow" in line and "no overflow" not in line:
            print("  ⚠", no, line.strip())
    page_at += len(PdfReader(out).pages) - 1          # the cover carries no number
    ne = 0 if DROP_ESSAYS else len(essays[no])
    built.append((out, unit_ar, t_ar, nq, ne))
    print("%-16s %3d MCQ + %2d SA" % (unit_en, nq, ne))

w = PdfWriter(); at = 0; tq = ts = 0
for pdf, unit_ar, t_ar, nq, ns in built:
    r = PdfReader(pdf)
    w.append(r)
    # 3-10 take the plural genitive ("9 أسئلة"), 11-99 the singular accusative ("12 سؤالًا")
    count = f"{nq} أسئلة" if 3 <= nq <= 10 else f"{nq} سؤالًا"
    # a PDF outline is plain text: the directional isolates belong in HTML, not here
    title = f"{unit_ar} — {t_ar} ({count})".replace("\u2066", "").replace("\u2069", "")
    w.add_outline_item(title, at)
    at += len(r.pages); tq += nq; ts += ns
dest = os.path.join(FOLDER, src["meta"]["file_name"] + ".pdf")
with open(dest, "wb") as f:
    w.write(f)
shutil.rmtree(PARTS)
print("TOTAL %d MCQ + %d SA | %d pages | %d bookmarks" % (tq, ts, at, len(built)))
print(dest)
```
