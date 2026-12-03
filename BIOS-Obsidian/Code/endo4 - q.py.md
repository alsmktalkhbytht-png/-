---
source: BIOS-Obsidian/tools/scripts/endo4/q.py
handouts: [endocrine-lab4-insulin-mcq]
saved: 2026-12-03
tags: [bios, code]
---
# q.py — غدد صماء عملي 4 (الأنسولين): بنك MCQ شامل (42 سؤالًا)

```python
# -*- coding: utf-8 -*-
# Practical Endocrinology — Lab 4: Insulin. Standalone comprehensive MCQ bank.
# The MCQ of the existing handout (endocrine-lab4-insulin) were verified against this same lecture and are
# reused; the three figure-dependent stems are rewritten as plain questions because this file has no figures.
# New questions cover the materials, the nine steps in order, and the three quality-control points.
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bidi import ltr_all
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bac"))
from bal import balance
def Q(en, ar, opts, ans, **k): return dict(en=en, ar=ar, options=[list(o) for o in opts], answer=ans, **k)
O = lambda *o: [(x, y) for x, y in o]
def W(q, en, ar): return dict(q, note_en=en, note_ar=ar)
T = lambda e, a: {"topic_en": e, "topic_ar": a}

old = json.load(open("/home/user/-/endocrine-lab4-insulin/lecture.json"))["questions"]["mcq"]
def take(*starts):
    out = []
    for s in starts:
        hit = [m for m in old if "answer" in m and m["en"].startswith(s)]
        assert len(hit) == 1, (s, len(hit))
        out.append(hit[0])
    return out
def retitle(start, en, ar):
    m = take(start)[0]
    m = {k: v for k, v in m.items() if k not in ("img", "img_h")}   # this file carries no figures
    return dict(m, en=en, ar=ar)

mcq = []
mcq += [T("Insulin — nature and importance", "الأنسولين — طبيعته وأهمّيته")]
mcq += take("Insulin is produced by:", "Chemically, insulin is a:")
mcq += [
 Q("Insulin regulates:", "ينظّم الأنسولين:",
   O(("Glucose metabolism and maintains blood sugar levels", "أيض الغلوكوز ويحافظ على مستوى سكّر الدم"), ("Calcium metabolism", "أيض الكالسيوم"), ("Water balance", "توازن الماء"), ("Thyroid hormone production", "إنتاج هرمونات الدرقية")), "a"),
 retitle("Which is NOT a function of insulin shown in the figure?",
         "Which is NOT a function of insulin?", "أيّها ليس من وظائف الأنسولين؟"),
 retitle("According to this figure, insulin:", "Regarding glucose production in the liver, insulin:",
         "بخصوص إنتاج الغلوكوز في الكبد، الأنسولين:"),
 retitle("In this figure, insulin and glucagon come from the:",
         "Insulin and glucagon are both secreted by the:", "يُفرَز الأنسولين والغلوكاغون كلاهما من:"),
]
mcq += take("Insulin estimation is important in diagnosing:", "Insulin estimation helps in assessing all EXCEPT:")
mcq += [
 W(Q("Insulin estimation helps in assessing:", "يساعد تقدير الأنسولين في تقييم:",
   O(("Insulin resistance, hyperinsulinemia and pancreatic function", "مقاومة الأنسولين وفرط الأنسولين ووظيفة البنكرياس"), ("Thyroid function", "وظيفة الدرقية"), ("Renal function", "وظيفة الكلية"), ("Liver enzymes", "إنزيمات الكبد")), "a"),
   "And it is important in the diagnosis of diabetes mellitus — both type 1 and type 2 — and of other metabolic disorders.",
   "وهو مهمّ في تشخيص الداء السكّري بنوعيه الأوّل والثاني وفي الاضطرابات الأيضية الأخرى."),
]
mcq += [T("Deficiency and excess", "العوز والفرط")]
mcq += take("Which is listed in the lecture as a symptom of insulin deficiency?")
mcq += [
 W(Q("All of the following are listed as symptoms of insulin deficiency EXCEPT:", "كلّ ما يلي من أعراض عوز الأنسولين المذكورة عدا:",
   O(("Weight gain and obesity", "زيادة الوزن والبدانة"), ("Pallor and shakiness", "الشحوب والرُّعاش"), ("Sweating, hunger or nausea", "التعرّق والجوع أو الغثيان"), ("An irregular or fast heartbeat", "خفقان غير منتظم أو سريع")), "a"),
   "The lecture lists: pallor, shakiness, dizziness or lightheadedness, sweating, hunger or nausea, an irregular or fast heartbeat, and weakness with fatigue.",
   "المحاضرة تذكر: الشحوب، والرُّعاش، والدوخة أو الدوار، والتعرّق، والجوع أو الغثيان، وخفقانًا غير منتظم أو سريعًا، والضعف مع التعب."),
 Q("“Feeling weak and having no energy” in the lecture refers to:", "«الشعور بالضعف وانعدام الطاقة» في المحاضرة يشير إلى:",
   O(("Fatigue", "التعب (`fatigue`)"), ("Fever", "الحمّى"), ("Oedema", "الوذمة"), ("Jaundice", "اليرقان")), "a"),
]
mcq += take("When insulin increases, it increases the risk of:", "High insulin also:")
mcq += [
 W(Q("According to the lecture, a rise in insulin decreases:", "حسب المحاضرة، ارتفاع الأنسولين يقلّل:",
   O(("Health span and life expectancy", "المدى الصحّي ومتوسّط العمر المتوقَّع"), ("Body weight", "وزن الجسم"), ("Blood pressure only", "ضغط الدم فقط"), ("The risk of diabetes", "خطر السكّري")), "a"),
   "The four consequences listed are obesity, type 2 diabetes, cardiovascular disease, and a decrease in health span and life expectancy.",
   "النتائج الأربع المذكورة هي البدانة، والسكّري من النوع الثاني، وأمراض القلب والأوعية، ونقص المدى الصحّي ومتوسّط العمر."),
]
mcq += [T("Estimation methods", "طرق التقدير")]
mcq += take("Which is NOT one of the insulin estimation methods in the lecture?")
mcq += [
 Q("How many insulin estimation methods are listed in the lecture?", "كم طريقة لتقدير الأنسولين مذكورة في المحاضرة؟",
   O(("Three", "ثلاث"), ("Two", "اثنتان"), ("Four", "أربع"), ("Five", "خمس")), "a"),
 Q("HPLC stands for:", "`HPLC` اختصار لـ:",
   O(("High-performance liquid chromatography", "كروماتوغرافيا السائل عالية الأداء"), ("High-pressure latex coagulation", "تخثّر اللاتكس بالضغط العالي"), ("Hormone-protein linked chromatography", "كروماتوغرافيا البروتين الهرموني"), ("Heated plasma light counting", "عدّ ضوء البلازما المسخّنة")), "a"),
]
mcq += take("The principle of ELISA couples an antigen-antibody reaction with:",
            "In insulin ELISA, the microplate is first coated with:")
mcq += [
 W(Q("After the serum sample is added and the insulin binds, the next reagent added is:", "بعد إضافة عيّنة المصل وارتباط الأنسولين، الكاشف التالي المضاف هو:",
   O(("An enzyme-conjugated secondary antibody specific to insulin", "ضدّ ثانوي مقترن بإنزيم ونوعي للأنسولين"), ("The substrate", "مادّة الأساس"), ("The wash buffer only", "محلول الغسل فقط"), ("Distilled water", "الماء المقطّر")), "a"),
   "The order is: coating antibody → sample → enzyme conjugate → substrate → reading.",
   "الترتيب: ضدّ التغليف ← العيّنة ← المقترن الإنزيمي ← مادّة الأساس ← القراءة."),
]
mcq += take("The substrate in ELISA is converted by the enzyme into:", "An advantage of ELISA is:",
            "A disadvantage of ELISA compared to RIA is:")
mcq += [T("Normal range", "المدى الطبيعي")]
mcq += take("The normal fasting insulin range is:", "Fasting insulin of 18 - 174 pmol/L corresponds to:",
            "Insulin above 24.9 μU/mL indicates:", "Low insulin level is:")
mcq += [
 W(Q("Elevated insulin in SI units is a level of:", "ارتفاع الأنسولين بالوحدات الدولية هو مستوى:",
   O(("> 174 pmol/L", "`> 174 pmol/L`"), ("< 18 pmol/L", "`< 18 pmol/L`"), ("18–174 pmol/L", "`18–174 pmol/L`"), ("> 24.9 pmol/L", "`> 24.9 pmol/L`")), "a"),
   "Remember the pair: 2.6 μU/mL = 18 pmol/L, and 24.9 μU/mL = 174 pmol/L.",
   "احفظ التقابل: `2.6 μU/mL = 18 pmol/L`، و`24.9 μU/mL = 174 pmol/L`."),
 Q("A low insulin level in SI units is:", "انخفاض الأنسولين بالوحدات الدولية هو:",
   O(("< 18 pmol/L", "`< 18 pmol/L`"), ("< 174 pmol/L", "`< 174 pmol/L`"), ("< 2.6 pmol/L", "`< 2.6 pmol/L`"), ("< 24.9 pmol/L", "`< 24.9 pmol/L`")), "a"),
]
mcq += [T("The ELISA procedure in the laboratory", "إجراء الـ ELISA في المختبر")]
mcq += [
 Q("Which of the following is NOT among the materials needed in the lecture?", "أيّ ممّا يلي ليس من الموادّ اللازمة المذكورة في المحاضرة؟",
   O(("A centrifuge", "جهاز طرد مركزي"), ("A pre-packaged insulin ELISA kit", "عدّة `ELISA` جاهزة للأنسولين"), ("A microplate reader", "قارئ الصفيحة الدقيقة"), ("Distilled water, pipettes and tips", "ماء مقطّر وماصّات ورؤوس")), "a"),
 Q("The samples used in the insulin ELISA are:", "العيّنات المستعملة في `ELISA` الأنسولين هي:",
   O(("Patient serum samples or a standard insulin solution", "عيّنات مصل المريض أو محلول أنسولين قياسي"), ("Whole blood with EDTA", "دم كامل مع `EDTA`"), ("Urine samples", "عيّنات إدرار"), ("Cerebrospinal fluid", "السائل الدماغي الشوكي")), "a"),
 W(Q("The first step of the laboratory procedure is:", "الخطوة الأولى في الإجراء المختبري هي:",
   O(("Preparation of the reagents as per the kit instructions", "تحضير الكواشف حسب تعليمات العدّة"), ("Adding the serum", "إضافة المصل"), ("Washing the plate", "غسل الصفيحة"), ("Reading the plate", "قراءة الصفيحة")), "a"),
   "The nine steps in order: preparation, coating the plate, sample addition, incubation, washing, enzyme conjugate, substrate, measurement, calculation.",
   "الخطوات التسع بالترتيب: التحضير، تغليف الصفيحة، إضافة العيّنة، الحضن، الغسل، المقترن الإنزيمي، مادّة الأساس، القياس، الحساب."),
]
mcq += take("The incubation in the insulin ELISA lab is typically:", "Unbound substances are removed using:",
            "Optical density in insulin ELISA is usually read at:", "The instrument used to read the plate is:",
            "Insulin concentration is calculated using:")
mcq += [
 Q("The washing step comes immediately:", "خطوة الغسل تأتي مباشرةً:",
   O(("After the incubation and before the enzyme conjugate", "بعد الحضن وقبل المقترن الإنزيمي"), ("Before the incubation", "قبل الحضن"), ("After the substrate", "بعد مادّة الأساس"), ("After reading the plate", "بعد قراءة الصفيحة")), "a"),
]
mcq += [T("Quality control", "ضبط الجودة")]
mcq += [
 Q("Calibration in the insulin ELISA means:", "المعايرة في `ELISA` الأنسولين تعني:",
   O(("Using standard insulin solutions to generate a standard curve", "استعمال محاليل أنسولين قياسية لرسم منحنٍ قياسي"), ("Washing the plate twice", "غسل الصفيحة مرّتين"), ("Reading at two wavelengths", "القراءة بطولَي موجة"), ("Repeating the incubation", "إعادة الحضن")), "a"),
 W(Q("Checking the sensitivity of the assay means checking:", "فحص حساسية المقايسة يعني فحص:",
   O(("The lowest detectable concentration of insulin", "أدنى تركيز أنسولين يمكن كشفه"), ("The highest concentration in the kit", "أعلى تركيز في العدّة"), ("The colour of the substrate", "لون مادّة الأساس"), ("The volume of the wash buffer", "حجم محلول الغسل")), "a"),
   "The three quality-control points in the lecture are calibration, sensitivity, and accuracy and precision.",
   "نقاط ضبط الجودة الثلاث في المحاضرة هي المعايرة، والحساسية، والدقّة والضبط."),
]
mcq += take("Replicate tests are done to ensure:")
mcq = balance(mcq, 404)

Qs = {"title_en": "Practical Endocrinology — Lab 4: Insulin",
      "title_ar": "الغدد الصماء العملي — العملي 4: الأنسولين",
      "sub": "Comprehensive", "answers_inline": True, "compact": True, "mcq_per_page": 5,
      "mcq_en": "Comprehensive multiple-choice bank (with answers)",
      "mcq_ar": "بنك أسئلة شامل من متعدّد (مع الحلول)",
      "mcq": ltr_all(mcq), "tf": [], "traps": [], "important": []}
meta = dict(subject_en="Practical Endocrinology", subject_ar="الغدد الصماء العملي", short_ar="غدد صماء",
            instructor="م.م. نور إبراهيم جليل", unit_en="Lab 4", unit_ar="العملي 4", unit_label="LAB", unit_no="4",
            title_en="Insulin — MCQ bank", title_ar="الأنسولين — بنك أسئلة الاختيار من متعدّد",
            kind="Laboratories — عملي", stage="The third stage — الثالثة",
            file_name="BIOS - غدد صماء عملي - بنك أسئلة العملي 4 الأنسولين")
d = "/home/user/-/endocrine-lab4-insulin-mcq"; os.makedirs(d, exist_ok=True)
json.dump({"meta": meta, "questions": Qs}, open(d + "/lecture.json", "w"), ensure_ascii=False, indent=1)
qs = [m for m in mcq if "answer" in m]
from collections import Counter
print("MCQ:", len(qs), dict(sorted(Counter(m["answer"] for m in qs).items())), "| notes:", sum(1 for m in qs if m.get("note_en")))

```
