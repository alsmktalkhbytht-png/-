---
source: BIOS-Obsidian/tools/scripts/immexam/q.py
handouts: [clinimm-exam-practical]
saved: 2026-12-08
tags: [bios, code]
---
# q.py — مناعة سريرية: الجزء العملي من الامتحان محلولًا

```python
# -*- coding: utf-8 -*-
# Clinical Immunology — the PRACTICAL part only ("Q B Practical exam") of the 4th-class exam paper.
# Source 2026-12-08: two photographs of two forms of the same paper, with the examiner's circled keys.
# The two forms carry the SAME ten questions in a different order; the circled key agrees on both.
# English verbatim (the paper's typos are kept and explained in BIOS notes). The theory part (Q A)
# of the paper was NOT requested and is not included.
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bidi import ltr_all

def Q(en, ar, opts, ans, **k): return dict(en=en, ar=ar, options=[list(o) for o in opts], answer=ans, **k)
O = lambda *o: [(x, y) for x, y in o]
def W(q, en, ar): return dict(q, note_en=en, note_ar=ar)

mcq = [
 W(Q("Marsh type 4(marsh oberhuber classification) include:",
     "النوع الرابع من مارش (تصنيف مارش–أوبرهوبر) يشمل:",
     O(("hypoplastic lesion", "آفة ناقصة التنسّج"), ("hyperplastic lesion", "آفة مفرطة التنسّج"),
       ("destructive lesion", "آفة هادمة"), ("normal mucosal architucture", "بنية مخاطية طبيعية")), "a"),
   "Marsh type 4 is the **hypoplastic** lesion: total villous atrophy with crypt hypoplasia, irreversible and unresponsive to gluten withdrawal — refractory celiac disease. The other three options name the other types: hyperplastic is type 2, destructive is type 3, and a normal mucosal architecture is type 0 (and type 1). The paper spells the last option “architucture” for **architecture**, in this question and the next.",
   "النوع الرابع من مارش هو الآفة **ناقصة التنسّج**: ضمور تامّ للزغابات مع نقص تنسّج الخبايا، وهو **لا رجعة فيه** ولا يستجيب لسحب الغلوتين — أي الداء البطني العصيّ. والخيارات الثلاثة الأخرى تسمّي الأنواع الأخرى: مفرطة التنسّج هي النوع 2، والهادمة هي النوع 3، والبنية المخاطية الطبيعية هي النوع 0 (والنوع 1). وقد طُبع الخيار الأخير في الورقة «`architucture`» والصواب `architecture`، في هذا السؤال والذي يليه."),

 W(Q("Marsh type 0 include:",
     "النوع صفر من مارش يشمل:",
     O(("hypoplastic lesion", "آفة ناقصة التنسّج"), ("hyperplastic lesion", "آفة مفرطة التنسّج"),
       ("destructive lesion", "آفة هادمة"), ("normal mucosal architucture", "بنية مخاطية طبيعية")), "d"),
   "Type 0 is the **normal stage** of the small-bowel mucosa, so the answer is the normal mucosal architecture. Note that type 1 (infiltrative) also has a **normal mucosal architecture**, but with the villous epithelium infiltrated by intraepithelial lymphocytes; since type 1 is not among the options and the other three name the lesions of types 2, 3 and 4, option **d** is the only possible one here.",
   "النوع صفر هو **الطور الطبيعي** لمخاطية الأمعاء الدقيقة، فالجواب هو البنية المخاطية الطبيعية. وانتبه أنّ النوع 1 (الارتشاحي) له كذلك **بنية مخاطية طبيعية**، لكن مع ارتشاح الظهارة الزغابية باللمفاويات داخل الظهارية؛ ولمّا لم يكن النوع 1 بين الخيارات، وكانت الخيارات الثلاثة الأخرى تسمّي آفات الأنواع 2 و3 و4، لم يبقَ غير الخيار **د**."),

 W(Q("Gold standard” for CD screening",
     "«المعيار الذهبي» لتحرّي الداء البطني",
     O(("AGA", "أضداد الغليادين `AGA`"), ("EMA", "أضداد البطانة العضلية `EMA`"),
       ("anti tTG abs", "أضداد ناقلة الغلوتامين النسيجية `tTG`"), ("anti reticulin abs", "أضداد الشبكين `reticulin`")), "b"),
   "The lecture states it in these very words: **anti-endomysial antibodies (EMA)** are used as the “gold standard” for CD **screening**, because of their high sensitivity and specificity. Do not confuse it with the gold standard for **diagnosis**, which is the **small-bowel biopsy** (histology). The paper prints the words `Gold standard` with a closing quotation mark and no opening one.",
   "تقول المحاضرة ذلك بهذه الألفاظ نفسها: **أضداد البطانة العضلية** (`EMA`) تُستعمل «المعيار الذهبي» لـ**تحرّي** الداء البطني، لارتفاع حساسيتها ونوعيتها. ولا تخلط بينه وبين المعيار الذهبي لـ**التشخيص**، وهو **خزعة الأمعاء الدقيقة** (الفحص النسيجي). وقد طُبعت في الورقة بعد كلمتَي `Gold standard` علامة اقتباس ختامية بلا علامة افتتاحية."),

 W(Q("Antinuclear antibodies test performed in the diagnosis of",
     "فحص الأضداد النووية (`ANA`) يُجرى في تشخيص:",
     O(("systemic lupus erythmatosus", "الذئبة الحمامية الجهازية"), ("rhaumatoid arthritis", "التهاب المفاصل الرثوي"),
       ("acute leukemia", "ابيضاض الدم الحادّ"), ("thyroid disease", "داء الدرقية")), "a"),
   "The antinuclear antibody test is the **screening test of systemic lupus erythematosus**, in which it is positive in almost every patient. It can also be positive in rheumatoid arthritis and in Sjögren's syndrome, but it is not the test by which either of them is diagnosed — those have anti-CCP and anti-Ro/La. The paper spells “**erythmatosus**” for *erythematosus* and “**rhaumatoid**” for *rheumatoid*.",
   "فحص الأضداد النووية هو **فحص تحرّي الذئبة الحمامية الجهازية**، وهو إيجابي فيها عند كلّ المرضى تقريبًا. وقد يكون إيجابيًّا أيضًا في التهاب المفاصل الرثوي ومتلازمة شوغرن، لكنّه ليس الفحص الذي يُشخَّص به أيّ منهما، فلهما `anti-CCP` و`anti-Ro`/`anti-La`. وقد طُبع في الورقة «`erythmatosus`» والصواب `erythematosus`، و«`rhaumatoid`» والصواب `rheumatoid`."),

 W(Q("Schirmer’s test to quantify the amount of tear production in screening of",
     "اختبار شيرمر لقياس كمّية إفراز الدمع في تحرّي:",
     O(("behcet disease", "داء بهجت"), ("sjogren syndrome", "متلازمة شوغرن"),
       ("SLE", "الذئبة الحمامية الجهازية `SLE`"), ("RA", "التهاب المفاصل الرثوي `RA`")), "b"),
   "The lecture gives it as the **first** of the diagnostic tests of Sjögren's syndrome: lachrymal function is assessed by Schirmer's test to quantify the amount of tear production, with a slip of sterile filter paper placed in the lower eyelid. The question itself quotes that sentence word for word.",
   "تذكره المحاضرة **أوّل** الفحوص التشخيصية لمتلازمة شوغرن: تُقيَّم وظيفة الغدّة الدمعية باختبار شيرمر لقياس كمّية إفراز الدمع، بوضع شريط من ورق الترشيح المعقّم في الجفن السفلي. والسؤال نفسه ينقل تلك الجملة حرفيًّا."),

 W(Q("Anti-CCP specific test for diagnoses of",
     "فحص `Anti-CCP` فحص نوعي لتشخيص:",
     O(("rheumatoid arthritis", "التهاب المفاصل الرثوي"), ("SLE", "الذئبة الحمامية الجهازية `SLE`"),
       ("behcet disease", "داء بهجت"), ("celiac disease", "الداء البطني")), "a"),
   "Antibodies to **cyclic citrullinated peptide** are the specific marker of **rheumatoid arthritis**: their specificity is far higher than that of the rheumatoid factor, and they may appear years before the joint disease. The paper writes “diagnoses of” where it means **diagnosis of**.",
   "أضداد **الببتيد السيترولّيني الحلقي** هي الواسم النوعي لـ**التهاب المفاصل الرثوي**: نوعيّتها أعلى بكثير من العامل الرثوي، وقد تظهر قبل مرض المفاصل بسنوات. وقد كُتب في الورقة «`diagnoses of`» والمراد **`diagnosis of`**."),

 W(Q("specific test for diagnosis of SLE",
     "الفحص النوعي لتشخيص الذئبة الحمامية الجهازية:",
     O(("anti Sm", "ضدّ `Sm`"), ("anti Ro", "ضدّ `Ro`"),
       ("anti La", "ضدّ `La`"), ("anti Scl 70", "ضدّ `Scl 70`")), "a"),
   "**Anti-Sm** (anti-Smith) is the antibody specific for systemic lupus erythematosus — present in a minority of patients but almost never in anything else. Anti-Ro (SS-A) and anti-La (SS-B) are the antibodies of **Sjögren's syndrome**, and anti-Scl-70 belongs to **systemic sclerosis**.",
   "**ضدّ `Sm`** (ضدّ سميث) هو الضدّ النوعي للذئبة الحمامية الجهازية — يوجد عند أقلّية من المرضى لكنّه لا يكاد يوجد في غيرها. أمّا `anti-Ro` (`SS-A`) و`anti-La` (`SS-B`) فضدّا **متلازمة شوغرن**، و`anti-Scl-70` ضدّ **التصلّب الجهازي**."),

 W(Q("In celiac disease screen the test used in children below 2 years of age",
     "في تحرّي الداء البطني، الفحص المستعمل عند الأطفال دون السنتين:",
     O(("anti endomyseal antibodies EMA", "أضداد البطانة العضلية `EMA`"),
       ("anti gliadin antibodies AGA", "أضداد الغليادين `AGA`"),
       ("anti tissue transglutaminase tTG", "أضداد ناقلة الغلوتامين النسيجية `tTG`"),
       ("anti reticuline antibodies", "أضداد الشبكين `reticulin`")), "b"),
   "The lecture says that anti-gliadin antibodies are **not specific** for celiac disease, since they are also found in healthy people and in other gastrointestinal diseases — “**except in children younger than 2 years of age, in whom AGA measure is more sensitive test**”. EMA, by contrast, gives **false negatives in young children** and in IgA deficiency, which is exactly why it is not the one used below two years. The paper spells “endomyseal” for *endomysial* and “reticuline” for *reticulin*.",
   "تقول المحاضرة إنّ أضداد الغليادين **غير نوعية** للداء البطني لأنّها توجد كذلك عند الأصحّاء وفي أمراض هضمية أخرى — «**إلّا عند الأطفال دون السنتين، فقياس `AGA` عندهم أكثر حساسية**». أمّا `EMA` فيُعطي **سلبًا كاذبًا عند صغار السنّ** وفي عوز `IgA`، وهذا بعينه سبب عدم استعماله دون السنتين. وقد طُبع في الورقة «`endomyseal`» والصواب `endomysial`، و«`reticuline`» والصواب `reticulin`."),

 W(Q("Indirect immunofluroescence test pattern in Sjogren syndrome",
     "نمط فحص التألّق المناعي غير المباشر في متلازمة شوغرن:",
     O(("homogenous", "متجانس `homogeneous`"), ("speckled", "مرقّط `speckled`"),
       ("nucleolar", "نُوَيْني `nucleolar`"), ("peripheral", "محيطي `peripheral`")), "b"),
   "The lecture states that antinuclear antibodies of the **speckled type** are present in most cases of primary Sjögren's syndrome. The homogeneous pattern points to SLE and drug-induced lupus, the nucleolar pattern to systemic sclerosis, and the peripheral (rim) pattern to anti-dsDNA in SLE. The paper spells “immuno**fluro**escence” for *immunofluorescence* and “homogenous” for *homogeneous*.",
   "تقول المحاضرة إنّ الأضداد النووية من النمط **المرقّط** توجد في أكثر حالات متلازمة شوغرن الأوّلية. أمّا النمط المتجانس فيشير إلى الذئبة والذئبة الدوائية، والنُّوَيْني إلى التصلّب الجهازي، والمحيطي (الحافّي) إلى أضداد `dsDNA` في الذئبة. وقد طُبع في الورقة «`immunofluroescence`» والصواب `immunofluorescence`، و«`homogenous`» والصواب `homogeneous`."),

 W(Q("ELISA is",
     "الـ`ELISA` هو:",
     O(("enzyme linked immunosorbent assay", "المقايسة المناعية الممتزّة المرتبطة بالإنزيم"),
       ("indirect immunofluorescence test", "فحص التألّق المناعي غير المباشر"),
       ("direct immunofluorescence test", "فحص التألّق المناعي المباشر"),
       ("western blot test", "فحص اللطخة الغربية")), "a"),
   "`ELISA` is simply the initials of **E**nzyme **L**inked **I**mmuno**S**orbent **A**ssay; the lecture names it the **most used method** today for the celiac serological tests. The other three options are other techniques, each with its own name.",
   "`ELISA` ليس إلّا الأحرف الأولى من **`Enzyme Linked Immunosorbent Assay`**، أي المقايسة المناعية الممتزّة المرتبطة بالإنزيم؛ وتسمّيها المحاضرة **الطريقة الأكثر استعمالًا** اليوم في الفحوص المصلية للداء البطني. والخيارات الثلاثة الأخرى تقنيات أخرى لكلّ منها اسمه."),
]

INTRO_EN = ("This is the **practical part only** — “Q B Practical exam” — of the Clinical Immunology paper; the theory "
            "part (Q A) is not included. The paper came in **two forms** carrying the **same ten questions in a different "
            "order**: the numbering here follows the first form, and the second form numbers the same questions "
            "**1, 2, 3, 5, 4, 7, 8, 9, 10, 6**. Every answer is the **examiner's own circled key**, identical on both forms "
            "and in agreement with the lectures.")
INTRO_AR = ("هذا **الجزء العملي وحده** — «`Q B Practical exam`» — من ورقة المناعة السريرية؛ والجزء النظري (`Q A`) غير مُدرَج. "
            "وقد جاءت الورقة بـ**نسختين** تحملان **الأسئلة العشرة نفسها بترتيب مختلف**: الترقيم هنا على النسخة الأولى، "
            "وفي النسخة الثانية ترتيبها **`1, 2, 3, 5, 4, 7, 8, 9, 10, 6`**. وكلّ جواب هو **دائرة الأستاذ نفسها**، متطابقة "
            "في النسختين وموافقة للمحاضرات.")

Qs = {"title_en": "Clinical Immunology — Solved practical exam (Q B)",
      "title_ar": "المناعة السريرية — الامتحان العملي محلولًا (Q B)",
      "sub": "Solved", "answers_inline": True, "compact": True, "mcq_per_page": 4,
      "intro_en": INTRO_EN, "intro_ar": INTRO_AR,
      "mcq_en": "The ten practical questions (with the examiner's answers)",
      "mcq_ar": "الأسئلة العملية العشرة (مع حلول الأستاذ)",
      "mcq": ltr_all(mcq), "tf": [], "traps": [], "important": []}

meta = dict(subject_en="Clinical Immunology", subject_ar="المناعة السريرية", short_ar="مناعة سريرية",
            instructor="— (غير مذكور في الورقة)", unit_en="Practical exam", unit_ar="الامتحان العملي",
            unit_label="EXAM", unit_no="B",
            title_en="Practical exam (Q B) — solved",
            title_ar="الامتحان العملي (Q B) محلولًا",
            kind="Practical — عملي", stage="The fourth stage — الرابعة",
            file_name="BIOS - مناعة سريرية - الامتحان العملي محلولًا")
d = "/home/user/-/clinimm-exam-practical"; os.makedirs(d, exist_ok=True)
json.dump({"meta": meta, "questions": Qs}, open(d + "/lecture.json", "w"), ensure_ascii=False, indent=1)
from collections import Counter
qs = [m for m in mcq if "answer" in m]
print("MCQ:", len(qs), dict(sorted(Counter(m["answer"] for m in qs).items())),
      "| notes:", sum(1 for m in qs if m.get("note_en")))
```
