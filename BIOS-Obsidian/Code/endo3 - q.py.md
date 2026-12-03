---
source: BIOS-Obsidian/tools/scripts/endo3/q.py
handouts: [endocrine-lab3-growth-hormone-mcq]
saved: 2026-12-03
tags: [bios, code]
---
# q.py — غدد صماء عملي 3 (هرمون النمو): بنك MCQ شامل (58 سؤالًا)

```python
# -*- coding: utf-8 -*-
# Practical Endocrinology — Lab 3: Growth hormone. Standalone comprehensive MCQ bank.
# The 33 MCQ of the existing handout (endocrine-lab3-growth-hormone) were verified against this same
# lecture, so they are reused as they are — except the two picture questions, which are rewritten as
# plain questions because this file carries no figures — and 20 new questions cover the details the
# handout's bank did not ask about (sampling times, children's basal range, suppression cut-offs,
# ectopic source, the cannula step…). Third stage → blush, questions only.
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bidi import ltr_all
def Q(en, ar, opts, ans, **k): return dict(en=en, ar=ar, options=[list(o) for o in opts], answer=ans, **k)
O = lambda *o: [(x, y) for x, y in o]
def W(q, en, ar): return dict(q, note_en=en, note_ar=ar)
T = lambda e, a: {"topic_en": e, "topic_ar": a}

SRC = "/home/user/-/endocrine-lab3-growth-hormone/lecture.json"
old = json.load(open(SRC))["questions"]["mcq"]
def take(*starts):
    out = []
    for s in starts:
        hit = [m for m in old if "answer" in m and m["en"].startswith(s)]
        assert len(hit) == 1, (s, len(hit))
        out.append(hit[0])
    return out

mcq = []
mcq += [T("Growth hormone — nature and secretion", "هرمون النموّ — طبيعته وإفرازه")]
mcq += take("Growth hormone is a peptide hormone of:", "GH is secreted by somatotrophs of the:")
mcq += [
 Q("GH stimulates the growth of:", "يحفّز هرمون النموّ نموّ:",
   O(("Essentially all tissues of the body, including bone", "جميع أنسجة الجسم تقريبًا ومنها العظم"), ("Bone only", "العظم فقط"), ("Muscle only", "العضلات فقط"), ("The liver only", "الكبد فقط")), "a"),
]
mcq += take("GH secretion is stimulated by all EXCEPT:")
_inh = take("In the figure, the hypothalamic hormone that inhibits GH is:")[0]
_inh = dict(_inh, en="The hypothalamic hormone that inhibits GH secretion is:",
            ar="الهرمون الوطائي الذي يثبّط إفراز هرمون النموّ هو:")   # no figures in this file
mcq += [_inh]
mcq += take("GH acts on the liver to produce:")
mcq += [
 W(Q("According to the lecture, GH secretion rises in response to the falling plasma glucose concentration:", "حسب المحاضرة يرتفع إفراز هرمون النموّ استجابةً لانخفاض سكّر الدم:",
   O(("About an hour after meals", "بعد نحو ساعة من الوجبات"), ("Immediately after meals", "مباشرةً بعد الوجبات"), ("Only during fasting for 24 hours", "عند الصيام `24` ساعة فقط"), ("Only before sleep", "قبل النوم فقط")), "a"),
   "The three physiological stimuli in the lecture are exercise, the onset of deep sleep, and the fall of plasma glucose about an hour after a meal.",
   "المنبّهات الفسيولوجية الثلاثة في المحاضرة هي التمرين، وبدء النوم العميق، وانخفاض سكّر البلازما بعد نحو ساعة من الوجبة."),
 Q("GH secretion rises at:", "يرتفع إفراز هرمون النموّ عند:",
   O(("The onset of deep sleep", "بدء النوم العميق"), ("The end of sleep", "نهاية النوم"), ("Light sleep only", "النوم الخفيف فقط"), ("Waking up only", "الاستيقاظ فقط")), "a"),
 W(Q("Outside the periods of stimulation, plasma GH concentrations are:", "خارج فترات التنبيه تكون تراكيز هرمون النموّ في البلازما:",
   O(("Usually very low or undetectable, especially in children", "منخفضة جدًّا أو غير قابلة للكشف عادةً، خاصّةً عند الأطفال"), ("Always high", "مرتفعة دائمًا"), ("Fixed throughout the day", "ثابتة طوال اليوم"), ("Higher at midday", "أعلى عند الظهر")), "a"),
   "This is why a single random sample is almost useless for diagnosis — the secretion is pulsatile.",
   "لهذا تكاد العيّنة العشوائية المفردة لا تنفع للتشخيص، لأنّ الإفراز نبضي."),
]
mcq += [T("Disorders of growth hormone", "اضطرابات هرمون النموّ")]
mcq += take("Excess GH before epiphyseal plate closure causes:", "Acromegaly is excess GH:",
            "The usual cause of GH excess is:", "In children, GH deficiency causes:",
            "In adults, GH deficiency may lead to:")
mcq += [
 Q("Enlargement of the hands, feet and facial features in an adult is typical of:", "تضخّم اليدين والقدمين وملامح الوجه عند البالغ صفة مميّزة لـ:",
   O(("Acromegaly", "ضخامة النهايات (`acromegaly`)"), ("Gigantism", "العملقة"), ("Dwarfism", "القزامة"), ("GH deficiency in adults", "عوز هرمون النموّ عند البالغين")), "a"),
 Q("The causes of GH deficiency include all of the following EXCEPT:", "من أسباب عوز هرمون النموّ كلّ ما يلي عدا:",
   O(("Pituitary adenoma secreting GH", "ورم نخامي غدّي مفرز لهرمون النموّ"), ("Genetic mutations", "الطفرات الوراثية"), ("Pituitary damage", "تأذّي النخامية"), ("Hypothalamic dysfunction", "خلل وظيفة الوطاء")), "a"),
]
mcq += [T("Diagnostic approach", "المقاربة التشخيصية")]
mcq += take("GH stimulation tests are used to assess:", "GH excess is diagnosed with:", "IGF-1 measurement reflects:")
mcq += [
 Q("The factor produced by the liver under the action of GH, which feeds back negatively on GH, is:", "العامل الذي ينتجه الكبد بتأثير هرمون النموّ ويمارس تغذية راجعة سلبية عليه هو:",
   O(("IGF-1", "`IGF-1`"), ("Somatostatin", "السوماتوستاتين"), ("Ghrelin", "الغريلين"), ("Glucagon", "الغلوكاغون")), "a"),
 W(Q("The diagnosis of GH excess requires the measurement of:", "يتطلّب تشخيص فرط هرمون النموّ قياس:",
   O(("GH and IGF-1", "هرمون النموّ و`IGF-1`"), ("GH alone", "هرمون النموّ وحده"), ("IGF-1 alone", "`IGF-1` وحده"), ("Glucose alone", "الغلوكوز وحده")), "a"),
   "It is suggested by the clinical presentation, the biochemical tests and the radiological findings of the pituitary together.",
   "ويُستدلّ عليه بالصورة السريرية والفحوص الكيموحيوية وموجودات تصوير النخامية معًا."),
 Q("Reference ranges for IGF-1 are:", "المديات المرجعية لـ`IGF-1`:",
   O(("Age and method specific", "خاصّة بالعمر وبالطريقة المستعملة"), ("The same at every age", "واحدة في كلّ الأعمار"), ("Independent of the method", "لا تتعلّق بالطريقة"), ("Fixed worldwide", "ثابتة عالميًّا")), "a"),
 W(Q("CT or MRI body scanning may help to find:", "قد يساعد التصوير المقطعي أو الرنين للجسم في إيجاد:",
   O(("An ectopic source of GH or GHRH", "مصدر هاجر لهرمون النموّ أو `GHRH`"), ("A thyroid nodule", "عقدة درقية"), ("A renal stone", "حصاة كلوية"), ("A liver cyst", "كيسة كبدية")), "a"),
   "Pituitary imaging looks for the adenoma; body scanning looks for a tumour elsewhere that secretes GH or GHRH.",
   "تصوير النخامية يبحث عن الورم الغدّي، أمّا تصوير الجسم فيبحث عن ورم في مكان آخر يفرز هرمون النموّ أو `GHRH`."),
]
mcq += take("The more sensitive imaging for the pituitary is:")
mcq += [T("Stimulation tests", "اختبارات التحفيز")]
mcq += [
 Q("The purpose of the insulin tolerance test (ITT) is to evaluate the pituitary GH release in response to:", "الغرض من اختبار تحمّل الأنسولين هو تقييم تحرير النخامية لهرمون النموّ استجابةً لـ:",
   O(("Hypoglycemia", "نقص سكّر الدم"), ("Hyperglycemia", "ارتفاع سكّر الدم"), ("Exercise", "التمرين"), ("Sleep", "النوم")), "a"),
]
mcq += take("In the ITT, the target blood glucose is:")
mcq += [
 W(Q("In the ITT, the insulin is administered:", "في اختبار تحمّل الأنسولين يُعطى الأنسولين:",
   O(("Intravenously, after an overnight fast and baseline samples", "وريديًّا بعد صيام ليلة وأخذ عيّنات أساس"), ("Orally before breakfast", "فمويًّا قبل الفطور"), ("Intramuscularly without fasting", "عضليًّا بلا صيام"), ("Subcutaneously after a meal", "تحت الجلد بعد الوجبة")), "a"),
   "The baseline samples measure both glucose and GH before the insulin is given.",
   "عيّنات الأساس تقيس الغلوكوز وهرمون النموّ معًا قبل إعطاء الأنسولين."),
 W(Q("In the ITT, the arginine test and the clonidine test, the blood samples are collected at:", "في اختبار الأنسولين والأرجينين والكلونيدين تُجمع عيّنات الدم عند:",
   O(("0, 30, 60, 90 and 120 minutes", "`0` و`30` و`60` و`90` و`120` دقيقة"), ("0 and 60 minutes only", "`0` و`60` دقيقة فقط"), ("0, 60 and 180 minutes", "`0` و`60` و`180` دقيقة"), ("Every 10 minutes for an hour", "كلّ `10` دقائق لساعة")), "a"),
   "The glucagon test is the exception: its samples continue to 150 and 180 minutes.",
   "اختبار الغلوكاغون هو الاستثناء، إذ تستمرّ عيّناته إلى `150` و`180` دقيقة."),
]
mcq += take("The ITT is contraindicated in patients with:", "In the arginine test, the dose is:",
            "Arginine should NOT be given to patients with:", "Clonidine is given:",
            "Side effects of the clonidine test are:")
mcq += [
 Q("The clonidine stimulation test stimulates GH secretion via:", "اختبار التحفيز بالكلونيدين يحفّز إفراز هرمون النموّ عبر:",
   O(("The hypothalamus", "الوطاء"), ("The liver", "الكبد"), ("The adrenal cortex", "قشر الكظر"), ("The thyroid gland", "الغدّة الدرقية")), "a"),
 Q("The arginine in the arginine infusion test is given:", "يُعطى الأرجينين في اختبار التسريب:",
   O(("Intravenously after an overnight fast", "وريديًّا بعد صيام ليلة"), ("Orally with a meal", "فمويًّا مع وجبة"), ("Intramuscularly", "عضليًّا"), ("Subcutaneously", "تحت الجلد")), "a"),
]
mcq += take("Glucagon in the stimulation test is given:")
mcq += [
 W(Q("In the glucagon stimulation test, blood samples are taken at:", "في اختبار التحفيز بالغلوكاغون تُؤخذ عيّنات الدم عند:",
   O(("0, 30, 60, 90, 120, 150 and 180 minutes", "`0` و`30` و`60` و`90` و`120` و`150` و`180` دقيقة"), ("0, 30, 60, 90 and 120 minutes", "`0` و`30` و`60` و`90` و`120` دقيقة"), ("0 and 120 minutes only", "`0` و`120` دقيقة فقط"), ("Every hour for six hours", "كلّ ساعة لستّ ساعات")), "a"),
   "The precautions of this test are to monitor for nausea, vomiting or hypoglycemia.",
   "احتياطات هذا الاختبار هي مراقبة الغثيان أو التقيّؤ أو نقص سكّر الدم."),
 Q("The precautions of the glucagon stimulation test are to monitor for:", "احتياطات اختبار الغلوكاغون هي مراقبة:",
   O(("Nausea, vomiting or hypoglycemia", "الغثيان أو التقيّؤ أو نقص سكّر الدم"), ("Drowsiness and hypotension", "النعاس وانخفاض الضغط"), ("Seizures only", "الاختلاجات فقط"), ("Skin rash", "الطفح الجلدي")), "a"),
]
mcq += take("In the glucagon test, a normal peak GH in adults is:", "A normal peak GH in children after stimulation is:")
mcq += [
 W(Q("In the insulin and arginine tests, a normal peak GH level in adults is:", "في اختباري الأنسولين والأرجينين يكون ذروة هرمون النموّ الطبيعي عند البالغين:",
   O(("> 5 ng/mL", "`> 5 ng/mL`"), ("> 3 ng/mL", "`> 3 ng/mL`"), ("> 10 ng/mL", "`> 10 ng/mL`"), ("< 1 ng/mL", "`< 1 ng/mL`")), "a"),
   "Children: > 10 ng/mL in all the tests. Adults: > 5 ng/mL, except the glucagon test where the lecture gives > 3 ng/mL.",
   "الأطفال: `> 10 ng/mL` في كلّ الاختبارات. والبالغون: `> 5 ng/mL`، عدا اختبار الغلوكاغون فالمحاضرة تذكر `> 3 ng/mL`."),
 Q("Levels below the stimulation cut-offs suggest:", "المستويات دون حدود التحفيز تشير إلى:",
   O(("GH deficiency", "عوز هرمون النموّ"), ("GH excess", "فرط هرمون النموّ"), ("A normal response", "استجابة طبيعية"), ("A laboratory error only", "خطأ مختبري فقط")), "a"),
]
mcq += [T("Reference values", "القيم المرجعية")]
mcq += take("Basal GH in adults is:")
mcq += [
 Q("The basal (fasting) GH level in children is:", "مستوى هرمون النموّ الأساسي (صائم) عند الأطفال:",
   O(("0–5 ng/mL", "`0–5 ng/mL`"), ("10–20 ng/mL", "`10–20 ng/mL`"), ("< 1 ng/mL", "`< 1 ng/mL`"), ("> 10 ng/mL", "`> 10 ng/mL`")), "a"),
]
mcq += take("Newborns have higher basal GH (up to 10-20 ng/mL) because of:")
mcq += [
 W(Q("A normal suppressed GH level is:", "مستوى هرمون النموّ المكبوت الطبيعي هو:",
   O(("< 1 ng/mL, ideally < 0.4 ng/mL in some protocols", "`< 1 ng/mL`، ويفضَّل `< 0.4 ng/mL` في بعض البروتوكولات"), ("< 5 ng/mL", "`< 5 ng/mL`"), ("< 10 ng/mL", "`< 10 ng/mL`"), ("> 1 ng/mL", "`> 1 ng/mL`")), "a"),
   "Suppression is what we look for in suspected excess; stimulation is what we look for in suspected deficiency.",
   "الكبت هو المطلوب إثباته عند الشكّ بالفرط، والتحفيز هو المطلوب عند الشكّ بالعوز."),
 Q("Some laboratories use which range as the adult cut-off for a normal stimulated GH?", "بعض المختبرات تستعمل أيّ مدى حدًّا للبالغين لاستجابة هرمون النموّ الطبيعية؟",
   O(("4.1–10 ng/mL", "`4.1–10 ng/mL`"), ("1–2 ng/mL", "`1–2 ng/mL`"), ("10–20 ng/mL", "`10–20 ng/mL`"), ("0–1 ng/mL", "`0–1 ng/mL`")), "a"),
]
mcq += [T("Diagnosis of GH excess", "تشخيص فرط هرمون النموّ")]
mcq += take("Random GH measurements are often not diagnostic because of:", "A random GH below 0.5 μg/L with normal IGF-1:")
mcq += [
 Q("An elevated IGF-1 should prompt further investigation with:", "ارتفاع `IGF-1` يستدعي استقصاءً إضافيًّا بـ:",
   O(("A glucose tolerance test", "اختبار تحمّل الغلوكوز"), ("An insulin tolerance test", "اختبار تحمّل الأنسولين"), ("A clonidine test", "اختبار الكلونيدين"), ("An arginine infusion", "تسريب الأرجينين")), "a"),
 W(Q("Random basal plasma GH in patients with GH excess is:", "هرمون النموّ الأساسي العشوائي في البلازما عند مرضى الفرط:",
   O(("Often very high, but too variable for accurate diagnosis and overlapping with the normal range", "مرتفع جدًّا غالبًا، لكنّه شديد التقلّب فلا يصلح للتشخيص الدقيق ويتداخل مع المدى الطبيعي"), ("Always within the normal range", "ضمن المدى الطبيعي دائمًا"), ("Always undetectable", "غير قابل للكشف دائمًا"), ("Diagnostic on its own", "تشخيصي بذاته")), "a"),
   "The short half-life and the episodic secretion are the reason.",
   "السبب هو قصر عمر النصف والإفراز النوبي."),
]
mcq += take("The ‘gold standard’ for diagnosis of acromegaly is:")
mcq += [
 W(Q("In the glucose suppression test, after the overnight fast the first step is to:", "في اختبار الكبت بالغلوكوز، بعد صيام الليلة الخطوة الأولى هي:",
   O(("Insert an indwelling intravenous cannula and wait at least 30 min before the basal samples", "إدخال قنية وريدية ماكثة والانتظار `30` دقيقة على الأقلّ قبل عيّنات الأساس"), ("Give the glucose at once", "إعطاء الغلوكوز فورًا"), ("Give insulin intravenously", "إعطاء الأنسولين وريديًّا"), ("Take a urine sample", "أخذ عيّنة إدرار")), "a"),
   "The waiting period matters: the stress of the needle itself raises GH, and the basal sample must not be taken during that rise.",
   "مدّة الانتظار مهمّة: كرب الوخز نفسه يرفع هرمون النموّ، ويجب ألّا تُؤخذ عيّنة الأساس أثناء ذلك الارتفاع."),
]
mcq += take("In the glucose suppression test, the glucose load is:")
mcq += [
 Q("In the glucose suppression test, samples for glucose and GH are taken at:", "في اختبار الكبت بالغلوكوز تُؤخذ عيّنات الغلوكوز وهرمون النموّ عند:",
   O(("30, 60, 90 and 120 min after the glucose load", "`30` و`60` و`90` و`120` دقيقة بعد جرعة الغلوكوز"), ("60 min only", "`60` دقيقة فقط"), ("Up to 180 min", "حتى `180` دقيقة"), ("Every 10 min", "كلّ `10` دقائق")), "a"),
]
mcq += take("In normal subjects after the glucose load, plasma GH falls to:", "In acromegaly after a glucose load, GH:")
mcq += [
 W(Q("In acromegaly or gigantism, GH may even increase after the glucose load in about:", "في ضخامة النهايات أو العملقة قد يرتفع هرمون النموّ بعد جرعة الغلوكوز في نحو:",
   O(("30% of patients", "`30%` من المرضى"), ("5% of patients", "`5%` من المرضى"), ("70% of patients", "`70%` من المرضى"), ("All patients", "كلّ المرضى")), "a"),
   "A paradoxical rise instead of the normal fall is itself a positive result.",
   "الارتفاع المتناقض بدل الهبوط الطبيعي هو بذاته نتيجة إيجابية."),
]

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bac"))
from bal import balance
mcq = balance(mcq, 303)

Qs = {"title_en": "Practical Endocrinology — Lab 3: Growth Hormone",
      "title_ar": "الغدد الصماء العملي — العملي 3: هرمون النموّ",
      "sub": "Comprehensive", "answers_inline": True, "compact": True, "mcq_per_page": 5,
      "mcq_en": "Comprehensive multiple-choice bank (with answers)",
      "mcq_ar": "بنك أسئلة شامل من متعدّد (مع الحلول)",
      "mcq": ltr_all(mcq), "tf": [], "traps": [], "important": []}
meta = dict(subject_en="Practical Endocrinology", subject_ar="الغدد الصماء العملي", short_ar="غدد صماء",
            instructor="م.م. نور إبراهيم جليل", unit_en="Lab 3", unit_ar="العملي 3", unit_label="LAB", unit_no="3",
            title_en="Growth Hormone — MCQ bank", title_ar="هرمون النموّ — بنك أسئلة الاختيار من متعدّد",
            kind="Laboratories — عملي", stage="The third stage — الثالثة",
            file_name="BIOS - غدد صماء عملي - بنك أسئلة العملي 3 هرمون النمو")
d = "/home/user/-/endocrine-lab3-growth-hormone-mcq"; os.makedirs(d, exist_ok=True)
json.dump({"meta": meta, "questions": Qs}, open(d + "/lecture.json", "w"), ensure_ascii=False, indent=1)
qs = [m for m in mcq if "answer" in m]
from collections import Counter
print("MCQ:", len(qs), dict(sorted(Counter(m["answer"] for m in qs).items())), "| notes:", sum(1 for m in qs if m.get("note_en")))

```
