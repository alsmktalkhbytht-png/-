---
source: BIOS-Obsidian/tools/scripts/endo5/q.py
handouts: [endocrine-lab5-thyroid-mcq]
saved: 2026-12-03
tags: [bios, code]
---
# q.py — غدد صماء عملي 5 (هرمونات الدرقية): بنك MCQ شامل (57 سؤالًا)

```python
# -*- coding: utf-8 -*-
# Practical Endocrinology — Lab 5: Thyroid hormones. Standalone comprehensive MCQ bank.
# The MCQ of the existing handout (endocrine-lab5-thyroid-hormones) are reused (any img keys stripped),
# and new questions cover the named steps, MIT/DIT, iodine recycling, the actions on each metabolism,
# growth and development, the full TFT table, the causes of hyperthyroidism and the total T3 interval.
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bidi import ltr_all
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bac"))
from bal import balance
def Q(en, ar, opts, ans, **k): return dict(en=en, ar=ar, options=[list(o) for o in opts], answer=ans, **k)
O = lambda *o: [(x, y) for x, y in o]
def W(q, en, ar): return dict(q, note_en=en, note_ar=ar)
T = lambda e, a: {"topic_en": e, "topic_ar": a}

old = json.load(open("/home/user/-/endocrine-lab5-thyroid-hormones/lecture.json"))["questions"]["mcq"]
def take(*starts):
    out = []
    for s in starts:
        hit = [m for m in old if "answer" in m and m["en"].startswith(s)]
        assert len(hit) == 1, (s, len(hit))
        out.append({k: v for k, v in hit[0].items() if k not in ("img", "img_h")})
    return out

mcq = []
mcq += [T("Synthesis and iodine", "التصنيع واليود")]
mcq += [
 Q("Thyroid hormones are synthesized by:", "تُصنَّع هرمونات الدرقية بوساطة:",
   O(("The follicular cells", "الخلايا الجريبية"), ("The parafollicular C cells", "الخلايا جارة الجريبية `C`"), ("The parathyroid cells", "خلايا جارات الدرق"), ("The fibroblasts", "الأرومات الليفية")), "a"),
]
mcq += take("Thyroid hormones are stored in the colloid as part of:")
mcq += [
 W(Q("The first step of thyroid hormone synthesis is called:", "الخطوة الأولى في تصنيع هرمونات الدرقية تُسمّى:",
   O(("Iodide trapping", "احتجاز اليوديد"), ("Organification", "الأقحام العضوي"), ("Coupling", "الاقتران"), ("Oxidation", "الأكسدة")), "a"),
   "The five steps in order: iodide trapping, oxidation, organification, coupling, then storage and release.",
   "الخطوات الخمس بالترتيب: احتجاز اليوديد، والأكسدة، والأقحام العضوي، والاقتران، ثمّ الخزن والتحرير."),
]
mcq += take("Iodide is transported into follicular cells by:", "Iodide is oxidized by TPO using:")
mcq += [
 Q("The step in which iodine binds to tyrosine residues within thyroglobulin is called:", "الخطوة التي يرتبط فيها اليود ببقايا التيروسين داخل الثايروغلوبيولين تُسمّى:",
   O(("Organification", "الأقحام العضوي"), ("Coupling", "الاقتران"), ("Iodide trapping", "احتجاز اليوديد"), ("Proteolysis", "التحلّل البروتيني")), "a"),
 W(Q("MIT and DIT stand for:", "`MIT` و`DIT` تعنيان:",
   O(("Monoiodotyrosine (one iodine) and diiodotyrosine (two iodines)", "أحادي يود التيروسين (ذرّة يود واحدة) وثنائي يود التيروسين (ذرّتان)"), ("Mono- and di-iodothyronine", "أحادي وثنائي يود الثيرونين"), ("Methyl- and dimethyl-tyrosine", "ميثيل وثنائي ميثيل التيروسين"), ("Mono- and di-iodothyroglobulin", "أحادي وثنائي يود الثايروغلوبيولين")), "a"),
   "Count the iodine atoms and the coupling becomes easy: 1 + 2 = T3, and 2 + 2 = T4.",
   "عُدّ ذرّات اليود يسهل عليك الاقتران: `1 + 2 = T3`، و`2 + 2 = T4`."),
]
mcq += take("MIT + DIT gives:", "DIT + DIT gives:")
mcq += [
 Q("The enzyme that catalyzes the coupling reactions is:", "الإنزيم الذي يحفّز تفاعلات الاقتران هو:",
   O(("Thyroid peroxidase (TPO)", "بيروكسيداز الدرقية (`TPO`)"), ("Deiodinase", "نازعة اليود"), ("Lysosomal protease", "البروتياز الليزوزومي"), ("The sodium–iodide symporter", "الناقل المشترك للصوديوم واليوديد")), "a"),
]
mcq += take("The release of T3 and T4 into the blood is stimulated by:")
mcq += [
 W(Q("TSH releases T3 and T4 by stimulating:", "يحرّر `TSH` هرموني `T3` و`T4` بتحفيز:",
   O(("Colloid endocytosis and lysosomal proteolysis", "التقام الغرواني والتحلّل البروتيني الليزوزومي"), ("The sodium–iodide symporter only", "الناقل المشترك للصوديوم واليوديد فقط"), ("Peripheral deiodination", "نزع اليود المحيطي"), ("Thyroglobulin synthesis only", "تصنيع الثايروغلوبيولين فقط")), "a"),
   "The hormone stays attached to thyroglobulin in the colloid until it is needed.",
   "يبقى الهرمون مرتبطًا بالثايروغلوبيولين في الغراء حتى الحاجة إليه."),
 Q("MIT and DIT are deiodinated within the thyroid cells in order to:", "يُنزَع اليود من `MIT` و`DIT` داخل خلايا الدرقية من أجل:",
   O(("Recycle the iodine", "إعادة تدوير اليود"), ("Produce reverse T3", "إنتاج `rT3`"), ("Activate TPO", "تنشيط `TPO`"), ("Release TSH", "تحرير `TSH`")), "a"),
]
mcq += take("The thyroid gland secretes predominantly:", "Recommended adult iodine intake is about:")
mcq += [
 Q("Chronic iodine deficiency may cause:", "قد يسبّب عوز اليود المزمن:",
   O(("Goiter and hypothyroidism", "الدُّراق وقصور الدرقية"), ("Graves disease", "داء غريفز"), ("Toxic adenoma", "الورم الغدّي السمّي"), ("Thyrotoxicosis", "الانسمام الدرقي")), "a"),
]
mcq += take("Excess iodine temporarily inhibits hormone synthesis through:")
mcq += [
 W(Q("Which of the following may alter thyroid function, particularly in susceptible individuals?", "أيّ ممّا يلي قد يغيّر وظيفة الدرقية، خاصّةً عند المهيّئين؟",
   O(("Iodine-containing medications and contrast agents", "الأدوية ووسائط التباين الحاوية على اليود"), ("Vitamin C tablets", "أقراص فيتامين `C`"), ("Oral rehydration salts", "أملاح الإماهة الفموية"), ("Paracetamol", "الباراسيتامول")), "a"),
   "Both act through the iodine load, which is why the Wolff–Chaikoff effect matters clinically.",
   "كلاهما يعمل عبر حمل اليود، ولهذا تكون أهمّية تأثير وولف–تشايكوف سريرية."),
]
mcq += [T("Metabolism and transport", "الأيض والنقل")]
mcq += [
 W(Q("T4 acts as:", "يعمل `T4` بوصفه:",
   O(("A circulating reservoir for the more active T3", "مخزونًا دائرًا للـ`T3` الأنشط"), ("The most active hormone at the receptor", "الهرمون الأنشط على المستقبِل"), ("An inactive metabolite", "مستقلبًا غير فعّال"), ("A binding protein", "بروتينًا ناقلًا")), "a"),
   "Which is why the concentration and the activity of T3 depend on peripheral conversion, not only on thyroid secretion.",
   "ولهذا يعتمد تركيز `T3` وفعاليته على التحويل المحيطي لا على إفراز الدرقية وحده."),
 Q("Outer-ring deiodination of T4 produces:", "نزع اليود من الحلقة الخارجية لـ`T4` ينتج:",
   O(("T3, which is active", "`T3` وهو فعّال"), ("Reverse T3, which is inactive", "`rT3` وهو غير فعّال"), ("MIT", "`MIT`"), ("Thyroglobulin", "الثايروغلوبيولين")), "a"),
]
mcq += take("Inner-ring deiodination of T4 produces:", "T3 is more active than T4 because it:")
mcq += [
 Q("The other metabolic pathways of thyroid hormones produce conjugated metabolites that:", "المسالك الأيضية الأخرى لهرمونات الدرقية تنتج مستقلبات مقترنة:",
   O(("Facilitate elimination", "تسهّل الإطراح"), ("Are more active than T3", "أنشط من `T3`"), ("Bind the receptor", "ترتبط بالمستقبِل"), ("Are stored in the colloid", "تُخزن في الغراء")), "a"),
]
mcq += take("The percentage of thyroid hormones bound to plasma proteins is:",
            "The major high-affinity carrier of thyroid hormones is:",
            "Albumin as a thyroid hormone carrier has:", "Transthyretin is also known as:")
mcq += [
 W(Q("The free fractions FT4 and FT3 are important because they:", "الجزءان الحرّان `FT4` و`FT3` مهمّان لأنّهما:",
   O(("Are the fractions available to the tissues", "الجزءان المتاحان للأنسجة"), ("Are the largest fractions in blood", "الأكبر نسبةً في الدم"), ("Are bound to TBG", "مرتبطان بـ`TBG`"), ("Cannot be measured", "لا يمكن قياسهما")), "a"),
   "Only a small proportion circulates free, and that is the part that acts and the part the tests rely on.",
   "نسبة صغيرة فقط تدور حرّة، وهي الجزء الفاعل والجزء الذي تعتمد عليه الفحوص."),
]
mcq += take("In pregnancy, changes in binding proteins may cause:")
mcq += [
 Q("All of the following can alter thyroid hormone-binding proteins EXCEPT:", "كلّ ما يلي قد يغيّر البروتينات الرابطة لهرمونات الدرقية عدا:",
   O(("Dehydration", "التجفاف"), ("Pregnancy", "الحمل"), ("Estrogen exposure", "التعرّض للإستروجين"), ("Liver disease and some medications", "أمراض الكبد وبعض الأدوية")), "a"),
]
mcq += [T("Physiological actions", "الأفعال الفسيولوجية")]
mcq += take("Thyroid hormones:")
mcq += [
 Q("Regarding carbohydrate metabolism, thyroid hormones:", "بخصوص أيض الكربوهيدرات، هرمونات الدرقية:",
   O(("Increase glucose turnover and influence intestinal absorption, hepatic production and peripheral utilization", "تزيد دوران الغلوكوز وتؤثّر في امتصاصه المعوي وإنتاجه الكبدي واستعماله المحيطي"), ("Have no effect on glucose", "لا تؤثّر في الغلوكوز"), ("Only reduce intestinal absorption", "تقلّل الامتصاص المعوي فقط"), ("Only increase insulin secretion", "تزيد إفراز الأنسولين فقط")), "a"),
 W(Q("Regarding lipid metabolism, thyroid hormones:", "بخصوص أيض الدهون، هرمونات الدرقية:",
   O(("Stimulate lipid turnover and promote hepatic LDL clearance", "تحفّز دوران الدهون وتعزّز تصفية `LDL` الكبدية"), ("Reduce LDL clearance", "تقلّل تصفية `LDL`"), ("Have no effect on cholesterol", "لا تؤثّر في الكوليسترول"), ("Increase LDL synthesis only", "تزيد تصنيع `LDL` فقط")), "a"),
   "This is why hypothyroidism commonly raises total cholesterol and LDL-C: the clearance is reduced.",
   "لهذا يرفع قصور الدرقية عادةً الكوليسترول الكلّي و`LDL-C`، لأنّ التصفية تقلّ."),
]
mcq += take("Hypothyroidism commonly causes:", "Excessive thyroid hormone leads to:")
mcq += [
 Q("Physiological concentrations of thyroid hormones support:", "التراكيز الفسيولوجية لهرمونات الدرقية تدعم:",
   O(("Growth and protein synthesis", "النموّ وتصنيع البروتين"), ("Protein breakdown", "تحطّم البروتين"), ("Muscle wasting", "ضمور العضلات"), ("Fat storage only", "خزن الدهون فقط")), "a"),
 W(Q("Thyroid hormones are essential for:", "هرمونات الدرقية ضرورية لـ:",
   O(("Skeletal maturation, normal childhood growth and brain development", "نضج الهيكل العظمي والنموّ الطبيعي في الطفولة وتطوّر الدماغ"), ("Blood clotting", "تخثّر الدم"), ("Red cell shape", "شكل الكريات الحمر"), ("Urine concentration", "تركيز الإدرار")), "a"),
   "Untreated congenital hypothyroidism can cause severe and potentially irreversible neurodevelopmental impairment — which is why newborn screening exists.",
   "قصور الدرقية الولادي غير المعالَج قد يسبّب أذًى عصبيًّا تطوّريًّا شديدًا وربّما غير قابل للعكس — ولهذا يوجد المسح الولادي."),
 Q("Hypothyroidism may be associated with all of the following EXCEPT:", "قد يرتبط قصور الدرقية بكلّ ما يلي عدا:",
   O(("Improved concentration and alertness", "تحسّن التركيز واليقظة"), ("Poor concentration", "ضعف التركيز"), ("Menstrual irregularities and infertility", "اضطراب الطمث والعقم"), ("Pregnancy complications", "اختلاطات الحمل")), "a"),
]
mcq += [T("Thyroid function tests", "فحوص وظيفة الدرقية")]
mcq += take("The principal tests for thyroid function are:", "TSH ↑ with FT4 ↓ indicates:",
            "TSH ↑ with normal FT4 indicates:")
mcq += [
 Q("TSH ↓ with FT4 ↑ indicates:", "`TSH` منخفض مع `FT4` مرتفع يدلّ على:",
   O(("Primary hyperthyroidism", "فرط الدرقية الأوّلي"), ("Primary hypothyroidism", "قصور الدرقية الأوّلي"), ("Subclinical hypothyroidism", "قصور الدرقية تحت السريري"), ("Central hypothyroidism", "قصور الدرقية المركزي")), "a"),
 Q("TSH ↓ with normal FT4 indicates:", "`TSH` منخفض مع `FT4` طبيعي يدلّ على:",
   O(("Subclinical hyperthyroidism", "فرط الدرقية تحت السريري"), ("Subclinical hypothyroidism", "قصور الدرقية تحت السريري"), ("Primary hyperthyroidism", "فرط الدرقية الأوّلي"), ("Central hypothyroidism", "قصور الدرقية المركزي")), "a"),
]
mcq += take("Low or inappropriately normal TSH with low FT4 indicates:", "FT3 is particularly useful when suspecting:",
            "Thyrotoxicosis means:")
mcq += [
 W(Q("Hyperthyroidism is defined as:", "يُعرَّف فرط الدرقية بأنّه:",
   O(("Excessive synthesis and secretion of thyroid hormones by the thyroid gland", "تصنيع وإفراز مفرطان لهرمونات الدرقية من الغدّة نفسها"), ("Excessive hormone action from any source", "فعل هرموني مفرط من أيّ مصدر"), ("Low hormone availability", "نقص توفّر الهرمون"), ("A normal gland with high TSH", "غدّة طبيعية مع `TSH` مرتفع")), "a"),
   "Thyroiditis and excessive ingestion of thyroid hormone cause thyrotoxicosis without any increase in synthesis — which is the whole point of the distinction.",
   "التهاب الدرقية وابتلاع هرمون الدرقية بإفراط يسبّبان انسمامًا درقيًّا بلا أيّ زيادة في التصنيع — وهذا هو جوهر التفريق."),
]
mcq += [T("Disorders and reference values", "الاضطرابات والقيم المرجعية")]
mcq += take("A cause of hypothyroidism is:")
mcq += [
 Q("Which of the following is NOT listed as a cause of hypothyroidism?", "أيّ ممّا يلي ليس من أسباب قصور الدرقية المذكورة؟",
   O(("Toxic adenoma", "الورم الغدّي السمّي"), ("Hashimoto thyroiditis", "التهاب هاشيموتو"), ("Thyroidectomy or radioactive iodine treatment", "استئصال الدرقية أو العلاج باليود المشعّ"), ("Pituitary or hypothalamic dysfunction", "خلل النخامية أو الوطاء")), "a"),
 W(Q("The common causes of hyperthyroidism are:", "الأسباب الشائعة لفرط الدرقية هي:",
   O(("Graves disease, toxic multinodular goiter and toxic adenoma", "داء غريفز، والدُّراق العديد العقيدات السمّي، والورم الغدّي السمّي"), ("Hashimoto thyroiditis and iodine deficiency", "التهاب هاشيموتو وعوز اليود"), ("Thyroidectomy and radioiodine", "استئصال الدرقية واليود المشعّ"), ("Pituitary dysfunction only", "خلل النخامية فقط")), "a"),
   "Hashimoto thyroiditis is a chronic autoimmune disorder that damages the thyroid tissue, so it belongs to the other list.",
   "التهاب هاشيموتو اضطراب مناعي ذاتي مزمن يتلف نسيج الدرقية، فهو ينتمي إلى القائمة الأخرى."),
]
mcq += take("In Graves disease, antibodies:", "Anti-TPO antibodies are frequently positive in:")
mcq += [
 Q("The laboratory clues of Graves disease are:", "القرائن المختبرية لداء غريفز هي:",
   O(("Suppressed TSH, elevated FT4 and/or FT3, and possibly positive TRAb", "`TSH` مكبوت، و`FT4` و/أو `FT3` مرتفع، وربّما `TRAb` إيجابي"), ("Elevated TSH with positive anti-TPO", "`TSH` مرتفع مع `anti-TPO` إيجابي"), ("Normal TSH with low FT4", "`TSH` طبيعي مع `FT4` منخفض"), ("Elevated TSH with low FT3", "`TSH` مرتفع مع `FT3` منخفض")), "a"),
]
mcq += take("The typical adult reference interval for TSH is:", "The typical adult reference interval for total T4 is:")
mcq += [
 Q("The typical adult reference interval for total T3 is:", "المدى المرجعي النموذجي للبالغين لـ`T3` الكلّي هو:",
   O(("60–180 ng/dL", "`60–180 ng/dL`"), ("4.5–11.2 ng/dL", "`4.5–11.2 ng/dL`"), ("0.5–4.0 ng/dL", "`0.5–4.0 ng/dL`"), ("18–174 ng/dL", "`18–174 ng/dL`")), "a"),
 W(Q("Reference intervals for thyroid tests vary with:", "تتباين المديات المرجعية لفحوص الدرقية بحسب:",
   O(("The laboratory, the analytical method, age and pregnancy status", "المختبر والطريقة التحليلية والعمر وحالة الحمل"), ("The season only", "الفصل فقط"), ("The time of the meal only", "وقت الوجبة فقط"), ("Nothing — they are fixed", "لا شيء، فهي ثابتة")), "a"),
   "The lecture says it plainly: the laboratory's own reference interval should always be used.",
   "المحاضرة تقولها صراحةً: يجب استعمال المدى المرجعي الخاصّ بالمختبر نفسه دائمًا."),
]
mcq = balance(mcq, 505)

Qs = {"title_en": "Practical Endocrinology — Lab 5: Thyroid Hormones",
      "title_ar": "الغدد الصماء العملي — العملي 5: هرمونات الدرقية",
      "sub": "Comprehensive", "answers_inline": True, "compact": True, "mcq_per_page": 5,
      "mcq_en": "Comprehensive multiple-choice bank (with answers)",
      "mcq_ar": "بنك أسئلة شامل من متعدّد (مع الحلول)",
      "mcq": ltr_all(mcq), "tf": [], "traps": [], "important": []}
meta = dict(subject_en="Practical Endocrinology", subject_ar="الغدد الصماء العملي", short_ar="غدد صماء",
            instructor="م.م. نور إبراهيم جليل", unit_en="Lab 5", unit_ar="العملي 5", unit_label="LAB", unit_no="5",
            title_en="Thyroid Hormones — MCQ bank", title_ar="هرمونات الدرقية — بنك أسئلة الاختيار من متعدّد",
            kind="Laboratories — عملي", stage="The third stage — الثالثة",
            file_name="BIOS - غدد صماء عملي - بنك أسئلة العملي 5 هرمونات الدرقية")
d = "/home/user/-/endocrine-lab5-thyroid-mcq"; os.makedirs(d, exist_ok=True)
json.dump({"meta": meta, "questions": Qs}, open(d + "/lecture.json", "w"), ensure_ascii=False, indent=1)
qs = [m for m in mcq if "answer" in m]
from collections import Counter
print("MCQ:", len(qs), dict(sorted(Counter(m["answer"] for m in qs).items())), "| notes:", sum(1 for m in qs if m.get("note_en")))

```
