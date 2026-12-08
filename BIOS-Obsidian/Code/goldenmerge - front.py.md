---
source: BIOS-Obsidian/tools/scripts/goldenmerge/front.py
handouts: [clinimm-golden-merged]
saved: 2026-12-08
tags: [bios, code]
---
# front.py — غلاف وصفحة ملاحظة للملف المدمج

```python
# -*- coding: utf-8 -*-
# Front matter (cover + one note page) for the merged Golden Loaf file.
import json, os, subprocess, sys
W0 = "/tmp/claude-0/-home-user-bios-repo/bbbdedfa-3c9f-5150-ab3b-e66c0ade12b5/scratchpad/work"
sys.path.insert(0, W0)
from bidi import ltr_all

N = lambda en, ar, lab: dict(t="note", en=en, ar=ar, label=lab)

blocks = [
 dict(t="h2", en="What this file is", ar="ما هذا الملف"),

 N("The Golden Loaf cut down to Dr. Abeer Maulan's own papers, with the practical exam merged in. "
   "Her 67 questions are exam 1 (21/11/2023) and exam 2 (11/2023), both theory, and exam 3 "
   "(6/5/2024), practical. The ten questions of the photographed practical paper (form Q B) come last.",
   "«الصمونة الذهبية» بعد قصرها على أوراق الدكتورة عبير مولان نفسها، مع دمج الامتحان العملي معها. "
   "أسئلتها الـ67 هي: الامتحان الأول (21/11/2023) والثاني (11/2023) نظريان، والثالث (6/5/2024) عملي. "
   "وتأتي في الآخر الأسئلة العشرة لورقة الامتحان العملي المصوّرة (النسخة Q B).",
   ["BIOS", "بايوس"]),

 dict(t="table", style="summary",
      label_en="What is inside, in order", label_ar="المحتوى بالترتيب",
      head=[["Section", "القسم"], ["Kind", "النوع"], ["MCQ", "الأسئلة"]],
      widths=["52%", "26%", "22%"], key_cols=[0],
      rows=[
        [["Exam 1 — clinical immunology, 21/11/2023", "الامتحان الأول — المناعة السريرية، 21/11/2023"],
         ["Theory", "نظري"], ["30", ""]],
        [["Exam 2 — first exam, clinical immunology, 11/2023", "الامتحان الثاني — الامتحان الأول للمناعة السريرية، 11/2023"],
         ["Theory", "نظري"], ["30", ""]],
        [["Exam 3 — practical immunology, 6/5/2024", "الامتحان الثالث — المناعة العملي، 6/5/2024"],
         ["Practical", "عملي"], ["7", ""]],
        [["Practical exam, form Q B (photographed paper)", "الامتحان العملي، النسخة Q B (الورقة المصوّرة)"],
         ["Practical", "عملي"], ["10", ""]],
        [["Total", "المجموع"], ["Theory 60 · practical 17", "نظري 60 · عملي 17"], ["77", ""]],
      ]),

 N("Two sections were removed at your request: 38 lecture questions (lectures 2 to 6) and 149 "
   "candidate questions of 2024. Dr. Abeer's own file is untouched — order, wording and the papers' "
   "spelling slips are as printed — and the answer under each question is the one marked on the "
   "paper. Where that answer is open to argument, a BIOS note says so.",
   "حُذف قسمان بناءً على طلبك: 38 سؤالًا من أسئلة المحاضرات (من الثانية إلى السادسة)، و149 سؤالًا من "
   "مرشّحات 2024. وملف الدكتورة عبير لم يُمسّ — الترتيب والصياغة والأخطاء الإملائية كما طُبعت — والحل "
   "تحت كل سؤال هو المؤشَّر على الورقة. وحيثما كان ذلك الحل محلّ نقاش، تنبّه ملاحظة بايوس إلى ذلك.",
   ["Removed · answers", "المحذوف والحلول"]),
]

meta = dict(
    subject_en="Clinical Immunology", subject_ar="المناعة السريرية", short_ar="مناعة سريرية",
    instructor="د. عبير مولان",
    unit_en="Golden Loaf", unit_ar="الصمونة الذهبية", unit_label="FILE", unit_no="G",
    title_en="The Golden Loaf — exams and practical",
    title_ar="الصمونة الذهبية — الامتحانات والعملي",
    kind="Theory + practical — نظري وعملي", stage="The fourth stage — الرابعة",
    file_name="BIOS - مناعة سريرية - الصمونة الذهبية (د. عبير والعملي)",
)

d = "/home/user/-/clinimm-golden-merged"
os.makedirs(d, exist_ok=True)
json.dump(dict(meta=meta, blocks=ltr_all(blocks)),
          open(os.path.join(d, "lecture.json"), "w"), ensure_ascii=False, indent=1)
out = subprocess.run([sys.executable, "/home/user/-/bios-engine/bios.py",
                      os.path.join(d, "lecture.json")],
                     capture_output=True, text=True, cwd="/home/user/-/bios-engine")
print(out.stdout.strip() or out.stderr[-2000:])
```
