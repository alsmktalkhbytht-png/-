---
source: BIOS-Obsidian/tools/scripts/hp7/h7.py
handouts: [histopathology-lab7-connective-stains]
saved: 2026-12-06
tags: [bios, code]
---
# h7.py — انسجة عملي 7 (الأنسجة الضامّة وصبغاتها + الكربوهيدرات): ملزمة كاملة + أسئلة مدمجة

```python
import json, os, sys
# Histopathology practical, lab 7 — "Connective and other mesenchymal tissues with their stains / Carbohydrates"
# (8 slides, "By: M.S.C AYA WESMII"), third stage → blush, questions merged. Source 2026-12-06.
# Strict-content rules (user's decision 2026-12-06): English verbatim, nothing added from outside the lecture,
# no summary/comparison/terms tables, no in-short boxes; the source's slips are corrected in the Arabic + BIOS notes.
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..")); from bidi import ltr_all
sys.path.insert(0, os.path.join(HERE, "..", "bac")); from bal import balance

def C(en, ar, **k): return dict(t="card", en=en, ar=ar, **k)
def SEC(en, ar): return dict(t="section", en=en, ar=ar)
def L(le, la, en="", ar="", **k): return dict(t="card", en=en, ar=ar, list_en=le, list_ar=la, **k)
def N(en, ar): return dict(t="note", en=en, ar=ar, label=["BIOS note", "ملاحظة بايوس"])
def F(src, en, ar, h): return dict(t="figure", src="assets/" + src, en=en, ar=ar, h=h, fit="contain")
def FF(*items): return dict(t="figures", items=[dict(src="assets/" + s, en=e, ar=a, h=h, fit="contain") for s, e, a, h in items])
def Q(en, ar, opts, ans, **k): return dict(en=en, ar=ar, options=[list(o) for o in opts], answer=ans, **k)
def TF(en, ar, a): return dict(en=en, ar=ar, answer=a)
def TR(en, ar, ae, aa): return dict(en=en, ar=ar, answer_en=ae, answer_ar=aa)
IM = TR
O = lambda *o: list(o)
IMG = lambda f, h="34mm": dict(img="assets/" + f, img_h=h)

blocks = [
 C("By: M.S.C AYA WESMII", "إعداد: م.م. آية وسمي"),

 SEC("Haematoxylin and Eosin (H&E)", "الهيماتوكسلين والإيوسين (`H&E`)"),
 C("The routine stain for visualising fundamental tissue structure.",
   "الصبغة الروتينية لإظهار **بنية النسيج الأساسية**."),
 C("**Principle**: A combination of a **basic dye (Haematoxylin)** and an **acidic dye (Eosin)**.",
   "**المبدأ**: مزيج من **صبغة قاعدية (الهيماتوكسلين)** و**صبغة حامضية (الإيوسين)**."),
 C(["**Haematoxylin Stains**: Acidic components (like nuclear DNA) are stained **blue/purple**.",
    "**Eosin Stains**: Basic components (like cytoplasmic proteins and collagen) are stained in varying shades of **pink/red**."],
   ["**ما يصبغه الهيماتوكسلين**: المكوّنات الحامضية (مثل `DNA` النواة) تُصبغ **أزرق/بنفسجيًا**.",
    "**ما يصبغه الإيوسين**: المكوّنات القاعدية (مثل بروتينات السايتوبلازم والكولاجين) تُصبغ بدرجات من **الوردي/الأحمر**."]),
 F("he-artery.jpg", "H&E: Nuclei (Blue) · Cytoplasm (Pink) · Collagen (Pink)",
   "صبغة `H&E`: الأنوية (أزرق) · السايتوبلازم (وردي) · الكولاجين (وردي)", "62mm"),

 SEC("Differentiating Collagen from Muscle: Masson's Trichrome",
     "تمييز الكولاجين عن العضلة: ملوّن ماسون الثلاثي"),
 C("The classic stain for assessing **fibrosis** and distinguishing **connective tissue from muscle**.",
   "الصبغة التقليدية لتقييم **التليّف** وتمييز **النسيج الضامّ عن العضلة**."),
 C("**Purpose**: To selectively stain collagen, providing a stark contrast with other tissue elements like muscle and cytoplasm.",
   "**الغرض**: تصبيغ الكولاجين انتقائيًا، بما يعطي تباينًا حادًّا مع عناصر النسيج الأخرى كالعضلة والسايتوبلازم."),
 L(["**Collagen**: Blue or Green (depending on the variant)", "**Muscle Fibres**: Red", "**Nuclei**: Dark Brown/Black"],
   ["**الكولاجين**: أزرق أو أخضر (حسب النسخة المستعملة)", "**الألياف العضلية**: أحمر", "**الأنوية**: بنّي داكن/أسود"]),
 C("**Key Applications**: Essential for staging fibrosis in **liver cirrhosis** and **kidney disease**; crucial for distinguishing between tumours of **muscle versus connective tissue** origin.",
   "**التطبيقات المهمّة**: أساسية لتحديد مرحلة التليّف في **تشمّع الكبد** و**أمراض الكلية**، وحاسمة للتفريق بين الأورام ذات المنشأ **العضلي والنسيج الضامّ**."),
 F("masson-liver.jpg", "Masson's Trichrome: Collagen / Fibrosis (Blue) · Hepatocytes / Muscle (Red)",
   "ملوّن ماسون الثلاثي: الكولاجين/التليّف (أزرق) · الخلايا الكبدية/العضلة (أحمر)", "62mm"),

 SEC("An Alternative Palette for Collagen: Van Gieson's Stain",
     "لوحة ألوان بديلة للكولاجين: صبغة فان غيسون"),
 C("A rapid and effective **differential stain** producing a vibrant contrast.",
   "**صبغة تفريقية** سريعة وفعّالة تعطي تباينًا زاهيًا."),
 C("**Purpose**: Similar to Masson's Trichrome, it differentiates collagen from muscle and other tissues.",
   "**الغرض**: شبيهة بملوّن ماسون الثلاثي، تفرّق الكولاجين عن العضلة وبقيّة الأنسجة."),
 L(["**Collagen**: Red", "**Muscle & Cytoplasm**: Yellow", "**Nuclei**: Black/Brown"],
   ["**الكولاجين**: أحمر", "**العضلة والسايتوبلازم**: أصفر", "**الأنوية**: أسود/بنّي"]),
 F("vangieson-artery.jpg", "Van Gieson: Collagen (Red) · Smooth Muscle (Yellow)",
   "فان غيسون: الكولاجين (أحمر) · العضلة الملساء (أصفر)", "62mm"),

 SEC("Revealing the Delicate Scaffolding: Stains for Reticular Fibres",
     "كشف السقالة الدقيقة: صبغات الألياف الشبكية"),
 C("Using **silver** to unveil the fine supportive meshwork of organs.",
   "استعمال **الفضّة** لكشف الشبكة الداعمة الدقيقة في الأعضاء."),
 C("**Stain Type**: Silver Impregnation Stains (e.g., **Gomori's**, **Wilder's**).",
   "**نوع الصبغة**: صبغات **التشرّب بالفضّة** (مثل **غوموري** و**وايلدر**)."),
 C("**Key Applications**: Assessing the delicate architecture of the **liver**, **lymph nodes**, and **spleen**. Crucial for identifying **basement membranes**.",
   "**التطبيقات المهمّة**: تقييم البنية الدقيقة لـ**الكبد** و**العقد اللمفية** و**الطحال**. وحاسمة في تحديد **الأغشية القاعدية**."),
 F("reticular-silver.jpg", "Reticular Fibres (Black)", "الألياف الشبكية (أسود)", "62mm"),

 SEC("Highlighting Elasticity: Stains for Elastic Fibres", "إبراز المرونة: صبغات الألياف المرنة"),
 C("Identifying the resilient fibres critical to the function of **dynamic tissues**.",
   "تحديد الألياف المرنة الحاسمة لوظيفة **الأنسجة المتحرّكة**."),
 L(["**Verhoeff-Van Gieson (WO)**: Elastic fibres stain **black/blue-black**, with collagen counterstained **red** and other tissues **yellow**.",
    "**Orcein or Resorcin-Fuchsin**: Elastic fibres stain **brown or dark purple**."],
   ["**فيرهوف–فان غيسون** (`WO`): الألياف المرنة تُصبغ **أسود/أسود مزرقًّا**، مع تصبيغ مضادّ للكولاجين بـ**الأحمر** ولبقيّة الأنسجة بـ**الأصفر**.",
    "**الأورسين أو الريزورسين–فوكسين**: الألياف المرنة تُصبغ **بنّيًا أو بنفسجيًا داكنًا**."],
   en="**Primary Stains:**", ar="**الصبغات الأساسية:**"),
 N("The source abbreviates Verhoeff-Van Gieson as “(WO)”. The usual abbreviation of this stain is **(VVG)**.",
   "الأصل يختصر فيرهوف–فان غيسون بـ«`WO`»، والاختصار المتعارف عليه لهذه الصبغة هو **`VVG`**."),
 C("**Key Applications**: Studying the integrity of blood vessels in conditions like **aortic aneurysms** and **atherosclerosis**. Assessing tissues in the **lungs** and **skin**",
   "**التطبيقات المهمّة**: دراسة سلامة الأوعية الدموية في حالات مثل **أمهات الدم الأبهرية** و**التصلّب العصيدي**. وتقييم أنسجة **الرئتين** و**الجلد**."),
 FF(("elastic-laminae.jpg", "Elastic Laminae (Black) · Collagen (Red)", "الصفائح المرنة (أسود) · الكولاجين (أحمر)", "46mm"),
    ("solar-elastosis.jpg", "Solar Elastosis (Dark Purple)", "التنكّس المرن الشمسي (بنفسجي داكن)", "46mm")),

 SEC("The Broad-Spectrum Carbohydrate Stain: Periodic Acid-Schiff (PAS)",
     "صبغة الكربوهيدرات واسعة الطيف: حمض البيريوديك–شيف (`PAS`)"),
 C("The essential tool for identifying **glycogen**, **neutral mucins**, and **basement membranes**.",
   "الأداة الأساسية لتحديد **الغلايكوجين** و**الميوسينات المتعادلة** و**الأغشية القاعدية**."),
 C("**The Diastase Control (PAS-D)**: A crucial diagnostic step. Pre-treatment with the **diastase** enzyme digests glycogen. Any remaining PAS-positive staining is therefore due to **mucins or glycoproteins**",
   "**شاهد الدياستاز** (`PAS-D`): خطوة تشخيصية حاسمة. المعالجة المسبقة بإنزيم **الدياستاز** تهضم الغلايكوجين، فأيّ تصبيغ `PAS` إيجابي متبقٍّ يعود إذن إلى **الميوسينات أو البروتينات السكّرية**."),
 C("**key Applications**: **Liver** (glycogen stores), **Kidney** (glomerular basement membranes), **Intestine** (goblet cell mucins).",
   "**التطبيقات المهمّة**: **الكبد** (مخازن الغلايكوجين)، و**الكلية** (الأغشية القاعدية الكبيبية)، و**الأمعاء** (ميوسينات الخلايا الكأسية)."),
 N("The sentence “The essential tool for identifying glycogen, neutral mucins, and basement membranes.” is **written twice** on the slide, and “key Applications” begins with a small k.",
   "جملة «`The essential tool for identifying glycogen, neutral mucins, and basement membranes.`» **مكرّرة مرّتين** في الشريحة، و«`key Applications`» بدأت بحرف `k` صغير."),
 FF(("pas.jpg", "PAS", "`PAS`", "44mm"),
    ("pas-d.jpg", "PAS-D — Glycogen removed by diastase.", "`PAS-D` — أُزيل الغلايكوجين بالدياستاز.", "44mm")),
 C("Thank you.", "شكرًا."),
]

mcq = [
 {"topic_en": "Haematoxylin and Eosin", "topic_ar": "الهيماتوكسلين والإيوسين"},
 Q("H&E is described as the routine stain for visualising:", "يوصف `H&E` بأنه الصبغة الروتينية لإظهار:",
   O(("Fundamental tissue structure", "بنية النسيج الأساسية"), ("Elastic fibres only", "الألياف المرنة فقط"), ("Reticular fibres only", "الألياف الشبكية فقط"), ("Glycogen only", "الغلايكوجين فقط")), "a"),
 Q("The principle of H&E is a combination of:", "مبدأ `H&E` هو مزيج من:",
   O(("A basic dye (Haematoxylin) and an acidic dye (Eosin)", "صبغة قاعدية (الهيماتوكسلين) وصبغة حامضية (الإيوسين)"), ("Two basic dyes", "صبغتين قاعديتين"), ("Two acidic dyes", "صبغتين حامضيتين"), ("A silver salt and an acidic dye", "ملح فضّة وصبغة حامضية")), "a"),
 Q("Haematoxylin stains acidic components such as nuclear DNA:", "يصبغ الهيماتوكسلين المكوّنات الحامضية مثل `DNA` النواة:",
   O(("Blue/purple", "أزرق/بنفسجيًا"), ("Pink/red", "ورديًا/أحمر"), ("Yellow", "أصفر"), ("Black", "أسود")), "a"),
 Q("Eosin stains basic components such as cytoplasmic proteins and collagen:", "يصبغ الإيوسين المكوّنات القاعدية مثل بروتينات السايتوبلازم والكولاجين:",
   O(("In varying shades of pink/red", "بدرجات من الوردي/الأحمر"), ("Blue/purple", "أزرق/بنفسجيًا"), ("Dark brown/black", "بنّيًا داكنًا/أسود"), ("Green", "أخضر")), "a"),
 Q("In the H&E picture of the lecture, the collagen appears:", "في صورة `H&E` في المحاضرة يظهر الكولاجين:",
   O(("Pink", "ورديًا"), ("Blue", "أزرق"), ("Yellow", "أصفر"), ("Black", "أسود")), "a"),

 {"topic_en": "Masson's Trichrome", "topic_ar": "ملوّن ماسون الثلاثي"},
 Q("Masson's Trichrome is the classic stain for:", "ملوّن ماسون الثلاثي هو الصبغة التقليدية لـ:",
   O(("Assessing fibrosis and distinguishing connective tissue from muscle", "تقييم التليّف وتمييز النسيج الضامّ عن العضلة"), ("Identifying glycogen", "تحديد الغلايكوجين"), ("Revealing reticular fibres", "كشف الألياف الشبكية"), ("Staining elastic fibres black", "تصبيغ الألياف المرنة بالأسود")), "a"),
 Q("The purpose of Masson's Trichrome is to:", "الغرض من ملوّن ماسون الثلاثي:",
   O(("Selectively stain collagen, giving a stark contrast with muscle and cytoplasm", "تصبيغ الكولاجين انتقائيًا بتباين حادّ مع العضلة والسايتوبلازم"), ("Digest glycogen before staining", "هضم الغلايكوجين قبل التصبيغ"), ("Impregnate the tissue with silver", "تشريب النسيج بالفضّة"), ("Stain basement membranes only", "تصبيغ الأغشية القاعدية فقط")), "a"),
 Q("In Masson's Trichrome, collagen stains:", "في ملوّن ماسون الثلاثي يُصبغ الكولاجين:",
   O(("Blue or green, depending on the variant", "أزرق أو أخضر حسب النسخة المستعملة"), ("Red", "أحمر"), ("Yellow", "أصفر"), ("Dark brown/black", "بنّيًا داكنًا/أسود")), "a"),
 Q("In Masson's Trichrome, muscle fibres stain:", "في ملوّن ماسون الثلاثي تُصبغ الألياف العضلية:",
   O(("Red", "أحمر"), ("Blue", "أزرق"), ("Yellow", "أصفر"), ("Black", "أسود")), "a"),
 Q("In Masson's Trichrome, nuclei stain:", "في ملوّن ماسون الثلاثي تُصبغ الأنوية:",
   O(("Dark brown/black", "بنّيًا داكنًا/أسود"), ("Blue or green", "أزرق أو أخضر"), ("Red", "أحمر"), ("Yellow", "أصفر")), "a"),
 Q("Masson's Trichrome is essential for staging fibrosis in:", "ملوّن ماسون الثلاثي أساسي لتحديد مرحلة التليّف في:",
   O(("Liver cirrhosis and kidney disease", "تشمّع الكبد وأمراض الكلية"), ("Aortic aneurysms", "أمهات الدم الأبهرية"), ("Goblet cell mucins", "ميوسينات الخلايا الكأسية"), ("Solar elastosis", "التنكّس المرن الشمسي")), "a"),
 Q("Masson's Trichrome is crucial for distinguishing between tumours of:", "ملوّن ماسون الثلاثي حاسم للتفريق بين أورام:",
   O(("Muscle versus connective tissue origin", "المنشأ العضلي مقابل النسيج الضامّ"), ("Epithelial versus nervous origin", "المنشأ الظهاري مقابل العصبي"), ("Liver versus kidney origin", "منشأ الكبد مقابل الكلية"), ("Blood versus lymph origin", "منشأ الدم مقابل اللمف")), "a"),

 {"topic_en": "Van Gieson's stain", "topic_ar": "صبغة فان غيسون"},
 Q("Van Gieson's stain is described as:", "توصف صبغة فان غيسون بأنها:",
   O(("A rapid and effective differential stain producing a vibrant contrast", "صبغة تفريقية سريعة وفعّالة تعطي تباينًا زاهيًا"), ("A silver impregnation stain", "صبغة تشرّب بالفضّة"), ("A carbohydrate stain", "صبغة كربوهيدرات"), ("An enzyme digestion step", "خطوة هضم إنزيمي")), "a"),
 Q("The purpose of Van Gieson's stain is:", "الغرض من صبغة فان غيسون:",
   O(("Similar to Masson's Trichrome — differentiating collagen from muscle and other tissues", "شبيه بملوّن ماسون الثلاثي — تفريق الكولاجين عن العضلة وبقيّة الأنسجة"), ("Identifying basement membranes only", "تحديد الأغشية القاعدية فقط"), ("Digesting glycogen", "هضم الغلايكوجين"), ("Staining reticular fibres black", "تصبيغ الألياف الشبكية بالأسود")), "a"),
 Q("In Van Gieson's stain, collagen is:", "في صبغة فان غيسون يكون الكولاجين:",
   O(("Red", "أحمر"), ("Blue", "أزرق"), ("Yellow", "أصفر"), ("Green", "أخضر")), "a"),
 Q("In Van Gieson's stain, muscle and cytoplasm are:", "في صبغة فان غيسون تكون العضلة والسايتوبلازم:",
   O(("Yellow", "صفراء"), ("Red", "حمراء"), ("Blue", "زرقاء"), ("Black", "سوداء")), "a"),
 Q("In Van Gieson's stain, nuclei are:", "في صبغة فان غيسون تكون الأنوية:",
   O(("Black/brown", "سوداء/بنّية"), ("Red", "حمراء"), ("Yellow", "صفراء"), ("Blue", "زرقاء")), "a"),
 Q("The colour of collagen is the main difference between the two stains. In Masson's Trichrome it is blue or green, while in Van Gieson it is:", "لون الكولاجين هو الفرق الرئيس بين الصبغتين: في ماسون أزرق أو أخضر، وفي فان غيسون:",
   O(("Red", "أحمر"), ("Yellow", "أصفر"), ("Black", "أسود"), ("Brown", "بنّي")), "a"),

 {"topic_en": "Reticular fibres", "topic_ar": "الألياف الشبكية"},
 Q("Reticular fibre stains use:", "تستعمل صبغات الألياف الشبكية:",
   O(("Silver, to unveil the fine supportive meshwork of organs", "الفضّة، لكشف الشبكة الداعمة الدقيقة في الأعضاء"), ("Periodic acid", "حمض البيريوديك"), ("Diastase", "الدياستاز"), ("Orcein", "الأورسين")), "a"),
 Q("The stain type used for reticular fibres is:", "نوع الصبغة المستعمل للألياف الشبكية:",
   O(("Silver impregnation stains", "صبغات التشرّب بالفضّة"), ("Trichrome stains", "الصبغات الثلاثية"), ("Differential acidic stains", "الصبغات الحامضية التفريقية"), ("Carbohydrate stains", "صبغات الكربوهيدرات")), "a"),
 Q("Which are given as examples of silver impregnation stains?", "ما الأمثلة المذكورة على صبغات التشرّب بالفضّة؟",
   O(("Gomori's and Wilder's", "غوموري ووايلدر"), ("Orcein and Resorcin-Fuchsin", "الأورسين والريزورسين–فوكسين"), ("Masson's and Van Gieson's", "ماسون وفان غيسون"), ("PAS and PAS-D", "`PAS` و`PAS-D`")), "a"),
 Q("Silver stains are used for assessing the delicate architecture of:", "تُستعمل صبغات الفضّة لتقييم البنية الدقيقة لـ:",
   O(("The liver, lymph nodes and spleen", "الكبد والعقد اللمفية والطحال"), ("The lungs and skin", "الرئتين والجلد"), ("The aorta only", "الأبهر فقط"), ("The intestine only", "الأمعاء فقط")), "a"),
 Q("Silver impregnation stains are crucial for identifying:", "صبغات التشرّب بالفضّة حاسمة في تحديد:",
   O(("Basement membranes", "الأغشية القاعدية"), ("Glycogen stores", "مخازن الغلايكوجين"), ("Muscle fibres", "الألياف العضلية"), ("Goblet cell mucins", "ميوسينات الخلايا الكأسية")), "a"),
 Q("In the lecture's picture, the reticular fibres appear:", "في صورة المحاضرة تظهر الألياف الشبكية:",
   O(("Black", "سوداء"), ("Red", "حمراء"), ("Blue", "زرقاء"), ("Yellow", "صفراء")), "a"),

 {"topic_en": "Elastic fibres", "topic_ar": "الألياف المرنة"},
 Q("Stains for elastic fibres identify the resilient fibres critical to the function of:", "صبغات الألياف المرنة تحدّد الألياف المرنة الحاسمة لوظيفة:",
   O(("Dynamic tissues", "الأنسجة المتحرّكة"), ("Glandular tissues", "الأنسجة الغدّية"), ("Nervous tissue", "النسيج العصبي"), ("Bone", "العظم")), "a"),
 Q("In Verhoeff-Van Gieson, elastic fibres stain:", "في فيرهوف–فان غيسون تُصبغ الألياف المرنة:",
   O(("Black/blue-black", "أسود/أسود مزرقًّا"), ("Red", "أحمر"), ("Yellow", "أصفر"), ("Brown", "بنّيًا")), "a"),
 Q("In Verhoeff-Van Gieson, collagen is counterstained:", "في فيرهوف–فان غيسون يُصبغ الكولاجين بالتصبيغ المضادّ:",
   O(("Red, with other tissues yellow", "أحمر، وبقيّة الأنسجة صفراء"), ("Yellow, with other tissues red", "أصفر، وبقيّة الأنسجة حمراء"), ("Blue, with other tissues green", "أزرق، وبقيّة الأنسجة خضراء"), ("Black, with other tissues brown", "أسود، وبقيّة الأنسجة بنّية")), "a"),
 Q("With Orcein or Resorcin-Fuchsin, elastic fibres stain:", "بالأورسين أو الريزورسين–فوكسين تُصبغ الألياف المرنة:",
   O(("Brown or dark purple", "بنّيًا أو بنفسجيًا داكنًا"), ("Black/blue-black", "أسود/أسود مزرقًّا"), ("Red", "أحمر"), ("Yellow", "أصفر")), "a"),
 Q("Elastic fibre stains are used to study the integrity of blood vessels in conditions like:", "تُستعمل صبغات الألياف المرنة لدراسة سلامة الأوعية الدموية في حالات مثل:",
   O(("Aortic aneurysms and atherosclerosis", "أمهات الدم الأبهرية والتصلّب العصيدي"), ("Liver cirrhosis and kidney disease", "تشمّع الكبد وأمراض الكلية"), ("Goblet cell hyperplasia", "فرط تنسّج الخلايا الكأسية"), ("Glycogen storage disease", "داء خزن الغلايكوجين")), "a"),
 Q("Besides blood vessels, elastic fibre stains assess tissues in:", "إضافةً إلى الأوعية الدموية، تقيّم صبغات الألياف المرنة أنسجة:",
   O(("The lungs and skin", "الرئتين والجلد"), ("The liver and spleen", "الكبد والطحال"), ("The kidney and intestine", "الكلية والأمعاء"), ("The lymph nodes", "العقد اللمفية")), "a"),
 Q("The usual abbreviation of the Verhoeff-Van Gieson stain is (BIOS note):", "الاختصار المتعارف عليه لصبغة فيرهوف–فان غيسون هو (ملاحظة بايوس):",
   O(("VVG", "`VVG`"), ("WO", "`WO`"), ("PAS", "`PAS`"), ("MT", "`MT`")), "a"),

 {"topic_en": "Periodic Acid-Schiff (PAS)", "topic_ar": "حمض البيريوديك–شيف (PAS)"},
 Q("PAS is described as the broad-spectrum stain for:", "يوصف `PAS` بأنه الصبغة واسعة الطيف لـ:",
   O(("Carbohydrates", "الكربوهيدرات"), ("Elastic fibres", "الألياف المرنة"), ("Reticular fibres", "الألياف الشبكية"), ("Muscle fibres", "الألياف العضلية")), "a"),
 Q("PAS is the essential tool for identifying:", "`PAS` هو الأداة الأساسية لتحديد:",
   O(("Glycogen, neutral mucins and basement membranes", "الغلايكوجين والميوسينات المتعادلة والأغشية القاعدية"), ("Collagen and muscle", "الكولاجين والعضلة"), ("Elastic laminae", "الصفائح المرنة"), ("Nuclei and cytoplasm", "الأنوية والسايتوبلازم")), "a"),
 Q("In the diastase control (PAS-D), the pre-treatment enzyme digests:", "في شاهد الدياستاز (`PAS-D`) يهضم الإنزيم المستعمل في المعالجة المسبقة:",
   O(("Glycogen", "الغلايكوجين"), ("Collagen", "الكولاجين"), ("Elastic fibres", "الألياف المرنة"), ("Basement membranes", "الأغشية القاعدية")), "a"),
 Q("After diastase pre-treatment, any remaining PAS-positive staining is due to:", "بعد المعالجة المسبقة بالدياستاز، أيّ تصبيغ `PAS` إيجابي متبقٍّ يعود إلى:",
   O(("Mucins or glycoproteins", "الميوسينات أو البروتينات السكّرية"), ("Glycogen", "الغلايكوجين"), ("Collagen", "الكولاجين"), ("Reticular fibres", "الألياف الشبكية")), "a"),
 Q("The diastase control is described in the lecture as:", "يوصف شاهد الدياستاز في المحاضرة بأنه:",
   O(("A crucial diagnostic step", "خطوة تشخيصية حاسمة"), ("An optional cosmetic step", "خطوة تجميلية اختيارية"), ("A counterstain", "تصبيغ مضادّ"), ("A mounting medium", "وسط تحميل")), "a"),
 Q("A key application of PAS in the liver is:", "من تطبيقات `PAS` المهمّة في الكبد:",
   O(("Glycogen stores", "مخازن الغلايكوجين"), ("Fibrosis staging", "تحديد مرحلة التليّف"), ("Elastic laminae", "الصفائح المرنة"), ("Reticular meshwork", "الشبكة الشبكية")), "a"),
 Q("A key application of PAS in the kidney is:", "من تطبيقات `PAS` المهمّة في الكلية:",
   O(("Glomerular basement membranes", "الأغشية القاعدية الكبيبية"), ("Smooth muscle", "العضلة الملساء"), ("Collagen fibrosis", "تليّف الكولاجين"), ("Elastic fibres", "الألياف المرنة")), "a"),
 Q("A key application of PAS in the intestine is:", "من تطبيقات `PAS` المهمّة في الأمعاء:",
   O(("Goblet cell mucins", "ميوسينات الخلايا الكأسية"), ("Glycogen stores", "مخازن الغلايكوجين"), ("Basement membranes", "الأغشية القاعدية"), ("Elastic laminae", "الصفائح المرنة")), "a"),

 {"topic_en": "Picture questions", "topic_ar": "أسئلة الصور"},
 Q("The stain used in this picture is:", "الصبغة المستعملة في هذه الصورة:",
   O(("Masson's Trichrome", "ملوّن ماسون الثلاثي"), ("Van Gieson's stain", "صبغة فان غيسون"), ("A silver impregnation stain", "صبغة تشرّب بالفضّة"), ("PAS", "`PAS`")), "a", **IMG("masson-liver.jpg", "40mm")),
 Q("In this picture, the blue material is:", "في هذه الصورة المادّة الزرقاء هي:",
   O(("Collagen / fibrosis", "الكولاجين/التليّف"), ("Hepatocytes", "الخلايا الكبدية"), ("Muscle fibres", "الألياف العضلية"), ("Nuclei", "الأنوية")), "a", **IMG("masson-liver.jpg", "40mm")),
 Q("The stain used in this picture, in which collagen is red and smooth muscle yellow, is:", "الصبغة في هذه الصورة، التي يظهر فيها الكولاجين أحمر والعضلة الملساء صفراء، هي:",
   O(("Van Gieson's stain", "صبغة فان غيسون"), ("Masson's Trichrome", "ملوّن ماسون الثلاثي"), ("Gomori's silver stain", "صبغة غوموري الفضّية"), ("Orcein", "الأورسين")), "a", **IMG("vangieson-artery.jpg", "40mm")),
 Q("The black fibres in this picture are:", "الألياف السوداء في هذه الصورة هي:",
   O(("Reticular fibres", "الألياف الشبكية"), ("Collagen fibres", "ألياف الكولاجين"), ("Muscle fibres", "الألياف العضلية"), ("Goblet cells", "الخلايا الكأسية")), "a", **IMG("reticular-silver.jpg", "40mm")),
 Q("In this picture the elastic laminae are black and the collagen red. The stain is:", "في هذه الصورة الصفائح المرنة سوداء والكولاجين أحمر، فالصبغة:",
   O(("Verhoeff-Van Gieson", "فيرهوف–فان غيسون"), ("Masson's Trichrome", "ملوّن ماسون الثلاثي"), ("PAS-D", "`PAS-D`"), ("Wilder's silver stain", "صبغة وايلدر الفضّية")), "a", **IMG("elastic-laminae.jpg", "40mm")),
 Q("The dark purple material labelled in this skin section is:", "المادّة البنفسجية الداكنة المؤشَّرة في مقطع الجلد هذا هي:",
   O(("Solar elastosis", "التنكّس المرن الشمسي"), ("Glycogen", "الغلايكوجين"), ("Collagen", "الكولاجين"), ("Reticular fibres", "الألياف الشبكية")), "a", **IMG("solar-elastosis.jpg", "40mm")),
 Q("The magenta material in this PAS-stained liver is:", "المادّة الأرجوانية في هذا الكبد المصبوغ بـ`PAS` هي:",
   O(("Glycogen", "الغلايكوجين"), ("Collagen", "الكولاجين"), ("Elastic fibres", "الألياف المرنة"), ("Muscle", "العضلة")), "a", **IMG("pas.jpg", "40mm")),
 Q("Why has the staining disappeared in this section?", "لماذا اختفى التصبيغ في هذا المقطع؟",
   O(("The glycogen was removed by diastase", "أُزيل الغلايكوجين بالدياستاز"), ("The section was not stained at all", "لم يُصبغ المقطع أصلًا"), ("Silver impregnation failed", "فشل التشرّب بالفضّة"), ("The collagen was digested", "هُضم الكولاجين")), "a", **IMG("pas-d.jpg", "40mm")),
]
mcq = balance(mcq, 77)

tf = [
 TF("H&E is the routine stain for visualising fundamental tissue structure.", "`H&E` هو الصبغة الروتينية لإظهار بنية النسيج الأساسية.", "T"),
 TF("In H&E, haematoxylin is the acidic dye and eosin the basic dye.", "في `H&E` الهيماتوكسلين هو الصبغة الحامضية والإيوسين الصبغة القاعدية.", "F"),
 TF("Masson's Trichrome stains collagen blue or green depending on the variant.", "يصبغ ملوّن ماسون الثلاثي الكولاجين أزرق أو أخضر حسب النسخة المستعملة.", "T"),
 TF("In Masson's Trichrome, muscle fibres are yellow.", "في ملوّن ماسون الثلاثي تكون الألياف العضلية صفراء.", "F"),
 TF("Masson's Trichrome is essential for staging fibrosis in liver cirrhosis and kidney disease.", "ملوّن ماسون الثلاثي أساسي لتحديد مرحلة التليّف في تشمّع الكبد وأمراض الكلية.", "T"),
 TF("In Van Gieson's stain, collagen is red and muscle and cytoplasm are yellow.", "في صبغة فان غيسون يكون الكولاجين أحمر والعضلة والسايتوبلازم صفراء.", "T"),
 TF("Reticular fibre stains are silver impregnation stains such as Gomori's and Wilder's.", "صبغات الألياف الشبكية هي صبغات تشرّب بالفضّة مثل غوموري ووايلدر.", "T"),
 TF("Silver stains are crucial for identifying basement membranes.", "صبغات الفضّة حاسمة في تحديد الأغشية القاعدية.", "T"),
 TF("In Verhoeff-Van Gieson, elastic fibres stain yellow.", "في فيرهوف–فان غيسون تُصبغ الألياف المرنة بالأصفر.", "F"),
 TF("Orcein or Resorcin-Fuchsin stain elastic fibres brown or dark purple.", "الأورسين أو الريزورسين–فوكسين يصبغان الألياف المرنة بنّيًا أو بنفسجيًا داكنًا.", "T"),
 TF("Elastic fibre stains are used in aortic aneurysms and atherosclerosis.", "تُستعمل صبغات الألياف المرنة في أمهات الدم الأبهرية والتصلّب العصيدي.", "T"),
 TF("PAS identifies glycogen, neutral mucins and basement membranes.", "يحدّد `PAS` الغلايكوجين والميوسينات المتعادلة والأغشية القاعدية.", "T"),
 TF("Diastase pre-treatment digests collagen.", "المعالجة المسبقة بالدياستاز تهضم الكولاجين.", "F"),
 TF("After diastase, any remaining PAS-positive staining is due to mucins or glycoproteins.", "بعد الدياستاز يعود أيّ تصبيغ `PAS` إيجابي متبقٍّ إلى الميوسينات أو البروتينات السكّرية.", "T"),
]

traps = [
 TR("Collagen — blue or red?", "الكولاجين — أزرق أم أحمر؟",
    "It depends on the stain: Masson's Trichrome → blue or green; Van Gieson → red; Verhoeff-Van Gieson counterstains it red.",
    "يعتمد على الصبغة: ماسون الثلاثي ← **أزرق أو أخضر**؛ فان غيسون ← **أحمر**؛ وفيرهوف–فان غيسون يصبغه بالتصبيغ المضادّ **أحمر**."),
 TR("Muscle — red or yellow?", "العضلة — حمراء أم صفراء؟",
    "Masson's Trichrome → muscle fibres red; Van Gieson → muscle & cytoplasm yellow.",
    "ماسون الثلاثي ← الألياف العضلية **حمراء**؛ فان غيسون ← العضلة والسايتوبلازم **صفراء**."),
 TR("Van Gieson and Verhoeff-Van Gieson — the same stain?", "فان غيسون وفيرهوف–فان غيسون — الصبغة نفسها؟",
    "No. Van Gieson is for collagen (red) versus muscle (yellow); Verhoeff-Van Gieson is a primary stain for elastic fibres (black/blue-black) with the Van Gieson counterstain.",
    "لا. **فان غيسون** للكولاجين (أحمر) مقابل العضلة (أصفر)؛ و**فيرهوف–فان غيسون** صبغة أساسية للألياف المرنة (أسود/أسود مزرق) مع تصبيغ فان غيسون المضادّ."),
 TR("Reticular fibres and basement membranes — which stain?", "الألياف الشبكية والأغشية القاعدية — أيّ صبغة؟",
    "Both appear in the silver impregnation section, but basement membranes are also a PAS target (glomerular basement membranes in the kidney).",
    "كلاهما في قسم التشرّب بالفضّة، لكنّ **الأغشية القاعدية** هدف لـ`PAS` أيضًا (الأغشية القاعدية الكبيبية في الكلية)."),
 TR("PAS-D: does the diastase stain anything?", "`PAS-D`: هل يصبغ الدياستاز شيئًا؟",
    "No. Diastase is an enzyme used as a pre-treatment that digests glycogen; it is a control, not a dye.",
    "لا. الدياستاز **إنزيم** يُستعمل معالجةً مسبقة تهضم الغلايكوجين، فهو **شاهد** لا صبغة."),
 TR("If a PAS-positive structure stays positive after diastase, is it glycogen?", "إذا بقي تركيب `PAS` إيجابي بعد الدياستاز، هل هو غلايكوجين؟",
    "No — the glycogen would have been digested. The remaining positivity is due to mucins or glycoproteins.",
    "لا — الغلايكوجين يكون قد هُضم. والإيجابية المتبقّية تعود إلى **الميوسينات أو البروتينات السكّرية**."),
]

important = [
 IM("What is the principle of H&E, and what does each dye stain?", "ما مبدأ `H&E`، وماذا تصبغ كلّ صبغة؟",
    "H&E is the routine stain for visualising fundamental tissue structure. Principle: a combination of a basic dye (Haematoxylin) and an acidic dye (Eosin). Haematoxylin stains acidic components (like nuclear DNA) blue/purple. Eosin stains basic components (like cytoplasmic proteins and collagen) in varying shades of pink/red.",
    "`H&E` هو الصبغة الروتينية لإظهار بنية النسيج الأساسية. المبدأ: مزيج من صبغة قاعدية (الهيماتوكسلين) وصبغة حامضية (الإيوسين). الهيماتوكسلين يصبغ المكوّنات الحامضية (مثل `DNA` النواة) أزرق/بنفسجيًا، والإيوسين يصبغ المكوّنات القاعدية (مثل بروتينات السايتوبلازم والكولاجين) بدرجات من الوردي/الأحمر."),
 IM("Write about Masson's Trichrome: purpose, colours and key applications.", "اكتب عن ملوّن ماسون الثلاثي: الغرض والألوان والتطبيقات المهمّة.",
    "The classic stain for assessing fibrosis and distinguishing connective tissue from muscle. Purpose: to selectively stain collagen, providing a stark contrast with other tissue elements like muscle and cytoplasm. Collagen: blue or green (depending on the variant); Muscle fibres: red; Nuclei: dark brown/black. Key applications: essential for staging fibrosis in liver cirrhosis and kidney disease; crucial for distinguishing between tumours of muscle versus connective tissue origin.",
    "الصبغة التقليدية لتقييم التليّف وتمييز النسيج الضامّ عن العضلة. الغرض: تصبيغ الكولاجين انتقائيًا بتباين حادّ مع عناصر النسيج الأخرى كالعضلة والسايتوبلازم. الكولاجين: أزرق أو أخضر (حسب النسخة)؛ الألياف العضلية: أحمر؛ الأنوية: بنّي داكن/أسود. التطبيقات: أساسية لتحديد مرحلة التليّف في تشمّع الكبد وأمراض الكلية، وحاسمة للتفريق بين الأورام ذات المنشأ العضلي والنسيج الضامّ."),
 IM("Write about Van Gieson's stain and its colours.", "اكتب عن صبغة فان غيسون وألوانها.",
    "A rapid and effective differential stain producing a vibrant contrast. Purpose: similar to Masson's Trichrome, it differentiates collagen from muscle and other tissues. Collagen: red; Muscle & cytoplasm: yellow; Nuclei: black/brown.",
    "صبغة تفريقية سريعة وفعّالة تعطي تباينًا زاهيًا. الغرض: شبيهة بملوّن ماسون الثلاثي، تفرّق الكولاجين عن العضلة وبقيّة الأنسجة. الكولاجين: أحمر؛ العضلة والسايتوبلازم: أصفر؛ الأنوية: أسود/بنّي."),
 IM("Write about the stains for reticular fibres.", "اكتب عن صبغات الألياف الشبكية.",
    "Using silver to unveil the fine supportive meshwork of organs. Stain type: silver impregnation stains (e.g., Gomori's, Wilder's). Key applications: assessing the delicate architecture of the liver, lymph nodes, and spleen; crucial for identifying basement membranes. Reticular fibres appear black.",
    "استعمال الفضّة لكشف الشبكة الداعمة الدقيقة في الأعضاء. نوع الصبغة: صبغات التشرّب بالفضّة (مثل غوموري ووايلدر). التطبيقات: تقييم البنية الدقيقة للكبد والعقد اللمفية والطحال، وحاسمة في تحديد الأغشية القاعدية. والألياف الشبكية تظهر سوداء."),
 IM("Write about the stains for elastic fibres.", "اكتب عن صبغات الألياف المرنة.",
    "Identifying the resilient fibres critical to the function of dynamic tissues. Primary stains: Verhoeff-Van Gieson (WO) — elastic fibres stain black/blue-black, with collagen counterstained red and other tissues yellow; Orcein or Resorcin-Fuchsin — elastic fibres stain brown or dark purple. Key applications: studying the integrity of blood vessels in conditions like aortic aneurysms and atherosclerosis; assessing tissues in the lungs and skin.",
    "تحديد الألياف المرنة الحاسمة لوظيفة الأنسجة المتحرّكة. الصبغات الأساسية: فيرهوف–فان غيسون (`WO`، والمتعارف عليه `VVG`) — الألياف المرنة أسود/أسود مزرق، مع تصبيغ مضادّ للكولاجين بالأحمر ولبقيّة الأنسجة بالأصفر؛ والأورسين أو الريزورسين–فوكسين — الألياف المرنة بنّية أو بنفسجية داكنة. التطبيقات: دراسة سلامة الأوعية الدموية في حالات مثل أمهات الدم الأبهرية والتصلّب العصيدي، وتقييم أنسجة الرئتين والجلد."),
 IM("Write about PAS and the diastase control (PAS-D).", "اكتب عن `PAS` وشاهد الدياستاز (`PAS-D`).",
    "The broad-spectrum carbohydrate stain: Periodic Acid-Schiff (PAS). The essential tool for identifying glycogen, neutral mucins, and basement membranes. The Diastase Control (PAS-D): a crucial diagnostic step — pre-treatment with the diastase enzyme digests glycogen, so any remaining PAS-positive staining is therefore due to mucins or glycoproteins. Key applications: liver (glycogen stores), kidney (glomerular basement membranes), intestine (goblet cell mucins).",
    "صبغة الكربوهيدرات واسعة الطيف: حمض البيريوديك–شيف (`PAS`). وهي الأداة الأساسية لتحديد الغلايكوجين والميوسينات المتعادلة والأغشية القاعدية. شاهد الدياستاز (`PAS-D`): خطوة تشخيصية حاسمة — المعالجة المسبقة بإنزيم الدياستاز تهضم الغلايكوجين، فأيّ تصبيغ `PAS` إيجابي متبقٍّ يعود إلى الميوسينات أو البروتينات السكّرية. التطبيقات: الكبد (مخازن الغلايكوجين)، والكلية (الأغشية القاعدية الكبيبية)، والأمعاء (ميوسينات الخلايا الكأسية)."),
]

meta = {"subject_en": "Histopathology", "subject_ar": "علم الأمراض النسيجية", "short_ar": "انسجة", "instructor": "م.م. آية وسمي",
        "unit_en": "Lab 7", "unit_ar": "العملي 7", "unit_label": "LAB", "unit_no": "7",
        "title_en": "Connective and other mesenchymal tissues with their stains — Carbohydrates",
        "title_ar": "الأنسجة الضامّة وغيرها من الأنسجة الميزنشيمية وصبغاتها — الكربوهيدرات",
        "kind": "Laboratories — عملي", "stage": "The third stage — الثالثة"}
d = "/home/user/-/histopathology-lab7-connective-stains"
json.dump({"meta": meta, "blocks": ltr_all(blocks),
           "questions": {"mcq": ltr_all(mcq), "tf": ltr_all(tf), "traps": ltr_all(traps), "important": ltr_all(important)}},
          open(d + "/lecture.json", "w"), ensure_ascii=False, indent=1)
from collections import Counter
print("hp7:", len([q for q in mcq if "answer" in q]), "MCQ", dict(sorted(Counter(q["answer"] for q in mcq if "answer" in q).items())),
      "| TF", len(tf), "| traps", len(traps), "| SA", len(important))

```
