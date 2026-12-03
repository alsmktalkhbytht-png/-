---
source: BIOS-Obsidian/tools/scripts/endo2/q.py
handouts: [endocrine-lab2-hypothalamus-pituitary-mcq]
saved: 2026-12-03
tags: [bios, code]
---
# q.py — غدد صماء عملي 2 (الوطاء والنخامية): بنك MCQ شامل (39 سؤالًا)

```python
# -*- coding: utf-8 -*-
# Practical Endocrinology (Clinical Biochemistry — Endocrine) — Lab 2: Hypothalamus and pituitary gland.
# University of Bilad Al-Rafidain, MSc Nour Ibrahim. Source 2026-12-03: 3-page PDF (the hormone map on page 1
# is an image, read from the page render). Comprehensive MCQ bank; third stage → blush, questions only.
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bidi import ltr_all
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bac"))
from bal import balance
def Q(en, ar, opts, ans, **k): return dict(en=en, ar=ar, options=[list(o) for o in opts], answer=ans, **k)
O = lambda *o: [(x, y) for x, y in o]
def W(q, en, ar): return dict(q, note_en=en, note_ar=ar)
T = lambda e, a: {"topic_en": e, "topic_ar": a}

mcq = [
 T("Introduction and relationship", "المقدّمة والعلاقة"),
 Q("The hypothalamus and pituitary gland work together to regulate all of the following EXCEPT:", "يعمل الوطاء والغدّة النخامية معًا لتنظيم كلّ ما يلي عدا:",
   O(("Blood clotting", "تخثّر الدم"), ("Growth and metabolism", "النموّ والأيض"), ("Reproduction and stress responses", "التكاثر والاستجابة للكرب"), ("Water balance", "توازن الماء")), "a"),
 Q("The hypothalamus controls pituitary hormone secretion through:", "يتحكّم الوطاء بإفراز هرمونات النخامية عبر:",
   O(("Releasing and inhibiting hormones, neural connections and feedback mechanisms", "هرمونات محرّرة ومثبّطة، واتّصالات عصبية، وآليات تغذية راجعة"), ("Neural connections only", "الاتّصالات العصبية فقط"), ("Releasing hormones only", "الهرمونات المحرّرة فقط"), ("Direct contact with the target gland", "التماسّ المباشر مع الغدّة الهدف")), "a"),
 Q("Pituitary disorders may result in:", "قد تؤدّي اضطرابات النخامية إلى:",
   O(("Either excessive or deficient hormone secretion", "إفراز هرموني زائد أو ناقص"), ("Excessive secretion only", "إفراز زائد فقط"), ("Deficient secretion only", "إفراز ناقص فقط"), ("No change in secretion", "لا تغيّر في الإفراز")), "a"),
 Q("The pituitary gland consists of:", "تتكوّن الغدّة النخامية من:",
   O(("Two functionally distinct parts", "جزأين متمايزين وظيفيًّا"), ("Three lobes of the same function", "ثلاثة فصوص بالوظيفة نفسها"), ("One single lobe", "فصّ واحد"), ("Four functional zones", "أربع مناطق وظيفية")), "a"),
 Q("Another name for the anterior pituitary is:", "الاسم الآخر للنخامية الأمامية هو:",
   O(("Adenohypophysis", "النخامية الغدّية (`adenohypophysis`)"), ("Neurohypophysis", "النخامية العصبية (`neurohypophysis`)"), ("Infundibulum", "القمع"), ("Pineal body", "الجسم الصنوبري")), "a"),
 Q("Another name for the posterior pituitary is:", "الاسم الآخر للنخامية الخلفية هو:",
   O(("Neurohypophysis", "النخامية العصبية (`neurohypophysis`)"), ("Adenohypophysis", "النخامية الغدّية (`adenohypophysis`)"), ("Hypophyseal stalk", "ساق النخامى"), ("Median eminence", "البارزة الوسطى")), "a"),
 W(Q("The releasing and inhibiting hormones reach the anterior pituitary through:", "تصل الهرمونات المحرّرة والمثبّطة إلى النخامية الأمامية عبر:",
   O(("The hypothalamic–pituitary portal system", "جهاز الوطاء–النخامية البابي"), ("The systemic arterial circulation", "الدوران الشرياني الجهازي"), ("Direct nerve fibres", "ألياف عصبية مباشرة"), ("The cerebrospinal fluid", "السائل الدماغي الشوكي")), "a"),
   "This is the difference between the two lobes: the anterior lobe is reached by blood through the portal system, while the posterior lobe is reached by the nerve axons themselves.",
   "هذا هو الفرق بين الفصّين: الفصّ الأمامي يصله الدم عبر الجهاز البابي، أمّا الخلفي فتصله محاور الأعصاب نفسها."),
 W(Q("The posterior pituitary:", "النخامية الخلفية:",
   O(("Stores and releases hormones synthesized in the hypothalamus", "تخزن وتحرّر هرمونات تُصنَّع في الوطاء"), ("Synthesizes its own hormones", "تصنّع هرموناتها بنفسها"), ("Produces releasing hormones", "تنتج الهرمونات المحرّرة"), ("Has no hormonal function", "ليس لها وظيفة هرمونية")), "a"),
   "So the posterior pituitary is a store, not a factory — the hormone itself is made in the hypothalamus.",
   "إذن النخامية الخلفية مخزن لا مصنع — فالهرمون نفسه يُصنَع في الوطاء."),

 T("Anterior pituitary hormones", "هرمونات النخامية الأمامية"),
 Q("The hormone that stimulates body growth and regulates metabolism is:", "الهرمون الذي يحفّز نموّ الجسم وينظّم الأيض هو:",
   O(("Growth hormone (GH)", "هرمون النموّ (`GH`)"), ("Prolactin (PRL)", "البرولاكتين (`PRL`)"), ("ACTH", "`ACTH`"), ("TSH", "`TSH`")), "a"),
 W(Q("The hormone that stimulates milk production is:", "الهرمون الذي يحفّز إنتاج الحليب هو:",
   O(("Prolactin (PRL)", "البرولاكتين (`PRL`)"), ("Oxytocin", "الأوكسيتوسين"), ("FSH", "`FSH`"), ("LH", "`LH`")), "a"),
   "Be careful not to confuse them: prolactin produces the milk, while oxytocin ejects it.",
   "انتبه إلى عدم الخلط: البرولاكتين يُنتج الحليب، والأوكسيتوسين يُدرّه (يقذفه)."),
 Q("Adrenocorticotropic hormone (ACTH) stimulates:", "الهرمون الموجّه لقشر الكظر (`ACTH`) يحفّز:",
   O(("Cortisol secretion from the adrenal cortex", "إفراز الكورتيزول من قشر الكظر"), ("Thyroid hormone production", "إنتاج هرمونات الدرقية"), ("Milk production", "إنتاج الحليب"), ("Water reabsorption", "إعادة امتصاص الماء")), "a"),
 Q("Thyroid-stimulating hormone (TSH) stimulates:", "الهرمون المحفّز للدرقية (`TSH`) يحفّز:",
   O(("Thyroid hormone production", "إنتاج هرمونات الغدّة الدرقية"), ("Cortisol secretion", "إفراز الكورتيزول"), ("Ovulation", "الإباضة"), ("Body growth", "نموّ الجسم")), "a"),
 Q("Follicle-stimulating hormone (FSH) regulates:", "الهرمون المنبّه للجريب (`FSH`) ينظّم:",
   O(("Follicular development and spermatogenesis", "تطوّر الجريبات وتكوّن النطاف"), ("Ovulation and sex hormone production", "الإباضة وإنتاج الهرمونات الجنسية"), ("Milk ejection", "إدرار الحليب"), ("Cortisol secretion", "إفراز الكورتيزول")), "a"),
 Q("Luteinizing hormone (LH) regulates:", "الهرمون الملوتن (`LH`) ينظّم:",
   O(("Ovulation and sex hormone production", "الإباضة وإنتاج الهرمونات الجنسية"), ("Follicular development and spermatogenesis", "تطوّر الجريبات وتكوّن النطاف"), ("Thyroid hormone production", "إنتاج هرمونات الدرقية"), ("Water balance", "توازن الماء")), "a"),
 Q("How many major anterior pituitary hormones are listed in the lecture?", "كم عدد هرمونات النخامية الأمامية الرئيسة المذكورة في المحاضرة؟",
   O(("Six", "ستّة"), ("Two", "اثنان"), ("Four", "أربعة"), ("Eight", "ثمانية")), "a"),
 Q("Which of the following is NOT an anterior pituitary hormone?", "أيّ ممّا يلي ليس من هرمونات النخامية الأمامية؟",
   O(("Oxytocin", "الأوكسيتوسين"), ("Prolactin", "البرولاكتين"), ("ACTH", "`ACTH`"), ("LH", "`LH`")), "a"),

 T("Posterior pituitary hormones", "هرمونات النخامية الخلفية"),
 Q("Antidiuretic hormone (ADH) is also called:", "الهرمون المضادّ للإدرار (`ADH`) يُسمّى أيضًا:",
   O(("AVP (arginine vasopressin)", "`AVP` (الفازوبريسين)"), ("Oxytocin", "الأوكسيتوسين"), ("Somatostatin", "السوماتوستاتين"), ("Dopamine", "الدوبامين")), "a"),
 W(Q("ADH increases water reabsorption in the:", "يزيد `ADH` إعادة امتصاص الماء في:",
   O(("Collecting ducts of the kidney", "الأنابيب الجامعة في الكلية"), ("Glomerulus", "الكبيبة"), ("Proximal tubule only", "النبيب القريب فقط"), ("Loop of Henle only", "عروة هنلي فقط")), "a"),
   "In the figure of the lecture the arrow of vasopressin (ADH) points to the kidneys.",
   "في شكل المحاضرة يشير سهم الفازوبريسين (`ADH`) إلى الكليتين."),
 Q("Oxytocin promotes:", "يعزّز الأوكسيتوسين:",
   O(("Milk ejection and uterine contractions", "إدرار الحليب وتقلّصات الرحم"), ("Milk production only", "إنتاج الحليب فقط"), ("Water reabsorption", "إعادة امتصاص الماء"), ("Cortisol release", "تحرير الكورتيزول")), "a"),
 Q("How many hormones are released from the posterior pituitary according to the lecture?", "كم عدد الهرمونات المحرَّرة من النخامية الخلفية حسب المحاضرة؟",
   O(("Two", "اثنان"), ("Six", "ستّة"), ("One", "واحد"), ("Four", "أربعة")), "a"),

 T("Hypothalamic control factors", "عوامل التحكّم الوطائية"),
 Q("GHRH stands for:", "`GHRH` اختصار لـ:",
   O(("Growth-hormone-releasing hormone", "الهرمون المحرّر لهرمون النموّ"), ("Growth-hormone-restraining hormone", "الهرمون الكابح لهرمون النموّ"), ("Gonadal-hormone-releasing hormone", "الهرمون المحرّر للهرمون القندي"), ("Glucagon-releasing hormone", "الهرمون المحرّر للغلوكاغون")), "a"),
 Q("The hypothalamic factor that stimulates GH secretion is:", "العامل الوطائي الذي يحفّز إفراز هرمون النموّ هو:",
   O(("GHRH", "`GHRH`"), ("Somatostatin", "السوماتوستاتين"), ("Dopamine", "الدوبامين"), ("CRH", "`CRH`")), "a"),
 W(Q("The hypothalamic factor that inhibits GH secretion is:", "العامل الوطائي الذي يثبّط إفراز هرمون النموّ هو:",
   O(("Somatostatin", "السوماتوستاتين"), ("GHRH", "`GHRH`"), ("TRH", "`TRH`"), ("GnRH", "`GnRH`")), "a"),
   "Somatostatin and dopamine are the only two inhibiting factors in the table; the rest are stimulating.",
   "السوماتوستاتين والدوبامين هما العاملان المثبّطان الوحيدان في الجدول، وما عداهما محفّز."),
 Q("Prolactin secretion is inhibited by:", "يُثبَّط إفراز البرولاكتين بوساطة:",
   O(("Dopamine", "الدوبامين"), ("Somatostatin", "السوماتوستاتين"), ("TRH", "`TRH`"), ("CRH", "`CRH`")), "a"),
 Q("CRH stimulates the secretion of:", "يحفّز `CRH` إفراز:",
   O(("ACTH", "`ACTH`"), ("TSH", "`TSH`"), ("GH", "`GH`"), ("Prolactin", "البرولاكتين")), "a"),
 Q("TRH stimulates the secretion of:", "يحفّز `TRH` إفراز:",
   O(("TSH", "`TSH`"), ("ACTH", "`ACTH`"), ("FSH and LH", "`FSH` و`LH`"), ("GH", "`GH`")), "a"),
 Q("GnRH stimulates the secretion of:", "يحفّز `GnRH` إفراز:",
   O(("FSH and LH", "`FSH` و`LH`"), ("TSH only", "`TSH` فقط"), ("ACTH only", "`ACTH` فقط"), ("Prolactin", "البرولاكتين")), "a"),
 Q("Which of the following pairs is correct?", "أيّ الأزواج الآتية صحيح؟",
   O(("Dopamine — inhibits prolactin", "الدوبامين — يثبّط البرولاكتين"), ("Somatostatin — stimulates GH", "السوماتوستاتين — يحفّز هرمون النموّ"), ("TRH — stimulates ACTH", "`TRH` — يحفّز `ACTH`"), ("CRH — stimulates TSH", "`CRH` — يحفّز `TSH`")), "a"),
 Q("How many hypothalamic factors are listed in the control table?", "كم عاملًا وطائيًّا مذكورًا في جدول التحكّم؟",
   O(("Six", "ستّة"), ("Three", "ثلاثة"), ("Four", "أربعة"), ("Eight", "ثمانية")), "a"),

 T("Negative feedback", "التغذية الراجعة السلبية"),
 Q("In the negative feedback mechanism, the hormones released by the target endocrine glands:", "في آلية التغذية الراجعة السلبية، الهرمونات المحرَّرة من الغدد الصمّاء الهدف:",
   O(("Inhibit further secretion from the hypothalamus and pituitary gland", "تثبّط المزيد من الإفراز من الوطاء والنخامية"), ("Stimulate more secretion from the pituitary", "تحفّز مزيدًا من الإفراز من النخامية"), ("Have no effect on the hypothalamus", "لا تؤثّر في الوطاء"), ("Destroy the pituitary cells", "تدمّر خلايا النخامية")), "a"),
 W(Q("The example given in the lecture is that increased circulating T3 and T4 suppress:", "المثال المذكور في المحاضرة هو أنّ ارتفاع `T3` و`T4` في الدوران يثبّط:",
   O(("TRH and TSH secretion", "إفراز `TRH` و`TSH`"), ("GHRH and GH secretion", "إفراز `GHRH` و`GH`"), ("CRH and ACTH secretion", "إفراز `CRH` و`ACTH`"), ("GnRH, FSH and LH secretion", "إفراز `GnRH` و`FSH` و`LH`")), "a"),
   "The same loop explains the laboratory picture: in primary hypothyroidism T3 and T4 fall, the brake is released and TSH rises.",
   "الحلقة نفسها تفسّر الصورة المختبرية: في قصور الدرقية الأوّلي ينخفض `T3` و`T4` فيزول الكبح ويرتفع `TSH`."),
 Q("Negative feedback acts on:", "تعمل التغذية الراجعة السلبية على:",
   O(("Both the hypothalamus and the pituitary gland", "الوطاء والنخامية معًا"), ("The pituitary gland only", "النخامية فقط"), ("The hypothalamus only", "الوطاء فقط"), ("The target gland only", "الغدّة الهدف فقط")), "a"),

 T("Target organs (from the figure)", "الأعضاء الهدف (من الشكل)"),
 Q("According to the figure, growth hormone acts mainly on:", "حسب الشكل، يؤثّر هرمون النموّ أساسًا في:",
   O(("Bones, muscles and organs", "العظام والعضلات والأعضاء"), ("The breast", "الثدي"), ("The kidneys", "الكليتين"), ("The thyroid gland", "الغدّة الدرقية")), "a"),
 Q("According to the figure, the target of prolactin is:", "حسب الشكل، هدف البرولاكتين هو:",
   O(("The breast", "الثدي"), ("The adrenal glands", "الغدّتان الكظريتان"), ("The kidneys", "الكليتان"), ("The testes", "الخصيتان")), "a"),
 Q("According to the figure, ACTH acts on the adrenal glands to produce:", "حسب الشكل، يؤثّر `ACTH` في الغدّتين الكظريتين لإنتاج:",
   O(("Cortisol", "الكورتيزول"), ("Testosterone", "التستوستيرون"), ("Thyroid hormones", "هرمونات الدرقية"), ("Estrogen", "الإستروجين")), "a"),
 Q("According to the figure, the ovaries respond to LH and FSH by producing:", "حسب الشكل، يستجيب المبيضان لـ`LH` و`FSH` بإنتاج:",
   O(("Estrogen and progesterone", "الإستروجين والبروجستيرون"), ("Testosterone", "التستوستيرون"), ("Cortisol", "الكورتيزول"), ("Oxytocin", "الأوكسيتوسين")), "a"),
 Q("According to the figure, the testes produce:", "حسب الشكل، تنتج الخصيتان:",
   O(("Testosterone", "التستوستيرون"), ("Estrogen", "الإستروجين"), ("Progesterone", "البروجستيرون"), ("Prolactin", "البرولاكتين")), "a"),
 Q("According to the figure, oxytocin acts on:", "حسب الشكل، يؤثّر الأوكسيتوسين في:",
   O(("The uterus and ovaries", "الرحم والمبيضين"), ("The kidneys", "الكليتين"), ("Bones and muscles", "العظام والعضلات"), ("The adrenal cortex", "قشر الكظر")), "a"),
 Q("According to the figure, TSH acts on the thyroid gland to produce:", "حسب الشكل، يؤثّر `TSH` في الغدّة الدرقية لإنتاج:",
   O(("Thyroid hormones", "هرمونات الدرقية"), ("Cortisol", "الكورتيزول"), ("Vasopressin", "الفازوبريسين"), ("Prolactin", "البرولاكتين")), "a"),
]
mcq = balance(mcq, 2402)

Qs = {"title_en": "Practical Endocrinology — Lab 2: Hypothalamus and Pituitary Gland",
      "title_ar": "الغدد الصماء العملي — العملي 2: الوطاء والغدّة النخامية",
      "sub": "Comprehensive", "answers_inline": True, "compact": True, "mcq_per_page": 5,
      "mcq_en": "Comprehensive multiple-choice bank (with answers)",
      "mcq_ar": "بنك أسئلة شامل من متعدّد (مع الحلول)",
      "mcq": ltr_all(mcq), "tf": [], "traps": [], "important": []}
meta = dict(subject_en="Practical Endocrinology", subject_ar="الغدد الصماء العملي", short_ar="غدد صماء",
            instructor="م.م. نور إبراهيم جليل", unit_en="Lab 2", unit_ar="العملي 2", unit_label="LAB", unit_no="2",
            title_en="Hypothalamus and Pituitary Gland — MCQ bank",
            title_ar="الوطاء والغدّة النخامية — بنك أسئلة الاختيار من متعدّد",
            kind="Laboratories — عملي", stage="The third stage — الثالثة",
            file_name="BIOS - غدد صماء عملي - بنك أسئلة العملي 2 الوطاء والنخامية")
d = "/home/user/-/endocrine-lab2-hypothalamus-pituitary-mcq"; os.makedirs(d, exist_ok=True)
json.dump({"meta": meta, "questions": Qs}, open(d + "/lecture.json", "w"), ensure_ascii=False, indent=1)
qs = [m for m in mcq if "answer" in m]
from collections import Counter
print("MCQ:", len(qs), dict(sorted(Counter(m["answer"] for m in qs).items())), "| notes:", sum(1 for m in qs if m.get("note_en")))

```
