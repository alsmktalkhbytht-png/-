import json, os, sys
# Histopathology practical, lab 6 — "The hematoxylins and eosin" (17 slides, "By: M.S.C AYA WESMII"), third stage
# → blush, questions merged. Rebuilt 2026-12-06 under the strict-content rules: English verbatim, nothing added or cut;
# no summary tables / term lists; source slips corrected in the Arabic + BIOS notes, as the user decided on 2026-12-06.
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..")); from bidi import ltr_all
sys.path.insert(0, os.path.join(HERE, "..", "bac")); from bal import balance

def C(en, ar, **k): return dict(t="card", en=en, ar=ar, **k)
def SEC(en, ar): return dict(t="section", en=en, ar=ar)
def H2(en, ar): return dict(t="h2", en=en, ar=ar)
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
 SEC("Why We Stain?", "لماذا نصبغ؟"),
 C(["The full term is **Hematoxylin and Eosin (H&E) staining**.",
    "It is the **gold standard** for histological examination, used to visualize tissue structure under a microscope.",
    "**Over 80%** of all tissue diagnostics start with an H&E stain."],
   ["الاسم الكامل هو **التصبيغ بالهيماتوكسلين والإيوسين** (`H&E`).",
    "وهو **المعيار الذهبي** للفحص النسيجي، ويُستعمل لإظهار بنية النسيج تحت المجهر.",
    "و**أكثر من `80%`** من كل التشخيصات النسيجية تبدأ بصبغة `H&E`."]),
 F("stain-collage.png", "Why We Stain?", "لماذا نصبغ؟", "38mm"),

 SEC("A. Hematoxylin", "أ. الهيماتوكسلين"),
 C(["A **basic dye** derived from the **logwood tree** (__Haematoxylum campechianum__).",
    "**What it stains**: Acidic (acidophilic) structures.",
    "**Color**: Stains them a **bluish-purple or dark blue**."],
   ["**صبغة قاعدية** مستخلصة من **شجرة البقّم** (`__Haematoxylum campechianum__`).",
    "**ماذا يصبغ**: التراكيب الحامضية (**المحبّة للقاعدة**).",
    "**اللون**: يصبغها **بنفسجيًا مزرقًّا أو أزرق داكنًا**."]),
 N(["The source writes that hematoxylin stains “Acidic (**acidophilic**) structures”. Acidic structures take the **basic** dye, so they are called **basophilic**, not acidophilic.",
    "Strictly, hematoxylin itself is not the dye: it is oxidised to **hematein**, which with a **mordant** (e.g. alum) acts as the basic dye."],
   ["الأصل يكتب أنّ الهيماتوكسلين يصبغ «التراكيب الحامضية (`acidophilic`)». والتراكيب الحامضية تأخذ الصبغة **القاعدية**، لذلك تُسمّى **محبّة للقاعدة** (`basophilic`) لا محبّة للحامض.",
    "وبدقّة: الهيماتوكسلين نفسه ليس هو الصبغة، بل يتأكسد إلى **الهيماتين** (`hematein`) الذي يعمل صبغةً قاعدية مع **مادّة رابطة** (`mordant`) مثل الشبّ."]),
 FF(("hematoxylin-bottle.png", "Hematoxylin", "الهيماتوكسلين", "40mm"),
    ("hematoxylin-section.png", "Hematoxylin", "الهيماتوكسلين", "40mm")),
 L(["**Cell Nucleus** (because DNA/RNA is acidic)", "**Rough Endoplasmic Reticulum**", "**Cartilage**"],
   ["**نواة الخلية** (لأن `DNA/RNA` حامضي)", "**الشبكة الإندوبلازمية الخشنة**", "**الغضروف**"],
   en="**Targets:**", ar="**الأهداف:**"),
 FF(("rer.png", "Rough Endoplasmic Reticulum", "الشبكة الإندوبلازمية الخشنة", "36mm"),
    ("knee-cartilage.png", "Cartilage", "الغضروف", "36mm")),

 SEC("2. Eosin", "ب. الإيوسين"),
 C(["**What it stains**: Basic (basophilic) structures.",
    "**Color**: Stains them shades of **pink, red, or orange**."],
   ["**ماذا يصبغ**: التراكيب القاعدية (**المحبّة للحامض / للإيوسين**).",
    "**اللون**: يصبغها بدرجات من **الوردي أو الأحمر أو البرتقالي**."]),
 N("The source writes that eosin stains “Basic (**basophilic**) structures”. Basic structures take the **acidic** dye eosin, so they are called **acidophilic** (eosinophilic), not basophilic.",
   "الأصل يكتب أنّ الإيوسين يصبغ «التراكيب القاعدية (`basophilic`)». والتراكيب القاعدية تأخذ صبغة الإيوسين **الحامضية**، لذلك تُسمّى **محبّة للحامض / للإيوسين** (`acidophilic / eosinophilic`) لا محبّة للقاعدة."),
 FF(("eosin-bottle.png", "Eosin", "الإيوسين", "40mm"),
    ("eosin-section.png", "Eosin", "الإيوسين", "40mm")),
 L(["**Cytoplasm**", "**Muscle fibers**", "**Collagen**", "**Red blood cells**", "**Keratin**"],
   ["**السايتوبلازم**", "**الألياف العضلية**", "**الكولاجين**", "**كريات الدم الحمر**", "**الكيراتين**"],
   en="**Targets:**", ar="**الأهداف:**"),
 FF(("cytoplasm-cells.png", "Cytoplasm", "السايتوبلازم", "34mm"),
    ("muscle-bundle.png", "Muscle fibers", "الألياف العضلية", "34mm")),
 FF(("collagen.png", "Collagen", "الكولاجين", "34mm"),
    ("rbc.png", "Red blood cells", "كريات الدم الحمر", "34mm")),
 F("keratin-hair.png", "Keratin", "الكيراتين", "34mm"),

 SEC("The Staining Process", "عملية التصبيغ"),
 C("**1- Tissue Preparation**: A thin slice of tissue (a \"section\") is mounted on a glass slide.",
   "**1- تحضير النسيج**: توضع شريحة رقيقة من النسيج («مقطع») على شريحة زجاجية."),
 F("section-on-slide.png", "1- Tissue Preparation", "1- تحضير النسيج", "38mm"),
 C("**2- Hematoxylin**: The slide is immersed in hematoxylin, which stains the **nuclei dark blue**.",
   "**2- الهيماتوكسلين**: تُغمر الشريحة في الهيماتوكسلين الذي يصبغ **الأنوية بالأزرق الداكن**."),
 F("hematoxylin-immersion.png", "2- Hematoxylin", "2- الهيماتوكسلين", "40mm"),
 C("**3- Rinsing**: Excess dye is washed off.",
   "**3- الشطف**: تُغسل الصبغة الزائدة."),
 F("rinsing-scheme.png", "3- Rinsing", "3- الشطف", "50mm"),
 C("**4- \"Bluing\"**: The section is placed in a **weak alkaline solution** (like **ammonia water** or **Scott's tap water**) to turn the hematoxylin a **permanent, crisp blue** color.",
   "**4- «الإزراق»**: يوضع المقطع في **محلول قاعدي ضعيف** (مثل **ماء الأمونيا** أو **ماء سكوت** `Scott's tap water`) لتحويل الهيماتوكسلين إلى لون **أزرق دائم وواضح**."),
 F("nuclei-blue.png", "4- \"Bluing\"", "4- «الإزراق»", "40mm"),
 C("**B. Eosin**: The slide is then immersed in **eosin**, which stains the **cytoplasmic and extracellular components pink**.",
   "**5- الإيوسين**: ثم تُغمر الشريحة في **الإيوسين** الذي يصبغ **المكوّنات السايتوبلازمية وخارج الخلوية بالوردي**."),
 F("eosin-glomerulus.png", "B. Eosin", "5- الإيوسين", "40mm"),
 C("**Dehydration & Mounting**: The slide is **dehydrated** through alcohols, **cleared**, and **sealed with a coverslip** for preservation.",
   "**6- نزع الماء والتحميل**: يُنزع الماء من الشريحة بالكحولات، ثم **تُروَّق**، و**تُغلق بساترة (غطاء الشريحة)** لحفظها."),
 F("coverslip.png", "Dehydration & Mounting", "6- نزع الماء والتحميل", "36mm"),
 N("The source numbers the headings “A. Hematoxylin” then “2. Eosin”, and the steps 1- to 4- then “B. Eosin” and an unnumbered “Dehydration & Mounting”. The correct sequence is **A / B** for the two dyes and steps **1- to 6-** for the process (5- Eosin, 6- Dehydration & Mounting).",
   "الأصل يرقّم العنوانين «`A. Hematoxylin`» ثم «`2. Eosin`»، ويرقّم الخطوات من 1- إلى 4- ثم «`B. Eosin`» ثم «`Dehydration & Mounting`» بلا رقم. والصحيح **أ / ب** للصبغتين، والخطوات **من 1- إلى 6-** (5- الإيوسين، 6- نزع الماء والتحميل)."),

 SEC("The Final Result", "النتيجة النهائية"),
 C(["**The Final Result: A Diagnostic Picture**",
    "Under the microscope, an H&E-stained slide provides a classic and highly informative **color contrast**:"],
   ["**النتيجة النهائية: صورة تشخيصية**",
    "تحت المجهر تعطي الشريحة المصبوغة بـ`H&E` **تباينًا لونيًا** تقليديًا وغنيًا جدًا بالمعلومات:"]),
 L(["**Nuclei**: Dark Blue/Purple", "**Cytoplasm & Connective Tissue**: Pink", "**Muscle Fibers**: Deeper Pink", "**Red Blood Cells**: Bright Orange/Red"],
   ["**الأنوية**: أزرق داكن/بنفسجي", "**السايتوبلازم والنسيج الضامّ**: وردي", "**الألياف العضلية**: وردي أغمق", "**كريات الدم الحمر**: برتقالي/أحمر لامع"]),
 FF(("nuclei-blue.png", "Nuclei: Dark Blue/Purple", "الأنوية: أزرق داكن/بنفسجي", "30mm"),
    ("eosin-glomerulus.png", "Cytoplasm & Connective Tissue: Pink", "السايتوبلازم والنسيج الضامّ: وردي", "30mm")),
 FF(("muscle-pink.png", "Muscle Fibers: Deeper Pink", "الألياف العضلية: وردي أغمق", "30mm"),
    ("rbc.png", "Red Blood Cells: Bright Orange/Red", "كريات الدم الحمر: برتقالي/أحمر لامع", "30mm")),
 C("Thank you for listening.", "شكرًا لحسن الإصغاء."),
]

mcq = [
 {"topic_en": "Why we stain", "topic_ar": "لماذا نصبغ"},
 Q("The full term of H&E is:", "الاسم الكامل لـ`H&E`:", O(("Hematoxylin and Eosin", "الهيماتوكسلين والإيوسين"), ("Hematein and Erythrosin", "الهيماتين والإريثروسين"), ("Histology and Electron", "النسج والإلكترون"), ("Hematoxylin and Ethanol", "الهيماتوكسلين والإيثانول")), "a"),
 Q("H&E staining is described as:", "يُوصف التصبيغ بـ`H&E` بأنه:", O(("The gold standard for histological examination", "المعيار الذهبي للفحص النسيجي"), ("A rarely used stain", "صبغة نادرة الاستعمال"), ("A stain used only for blood films", "صبغة لأفلام الدم فقط"), ("A stain used without a microscope", "صبغة تُستعمل دون مجهر")), "a"),
 Q("H&E is used to visualize:", "يُستعمل `H&E` لإظهار:", O(("Tissue structure under a microscope", "بنية النسيج تحت المجهر"), ("Blood groups", "فصائل الدم"), ("Body temperature", "حرارة الجسم"), ("Urine volume", "حجم الإدرار")), "a"),
 Q("What percentage of all tissue diagnostics start with an H&E stain?", "ما نسبة التشخيصات النسيجية التي تبدأ بصبغة `H&E`؟", O(("Over 80%", "أكثر من `80%`"), ("Under 20%", "أقل من `20%`"), ("About 50%", "نحو `50%`"), ("10%", "`10%`")), "a"),
 {"topic_en": "Hematoxylin", "topic_ar": "الهيماتوكسلين"},
 Q("Hematoxylin is a:", "الهيماتوكسلين:", O(("Basic dye", "صبغة قاعدية"), ("Weak alkaline solution", "محلول قاعدي ضعيف"), ("Alcohol", "كحول"), ("Coverslip", "ساترة")), "a"),
 Q("Hematoxylin is derived from:", "يُستخلص الهيماتوكسلين من:", O(("The logwood tree", "شجرة البقّم"), ("Ammonia water", "ماء الأمونيا"), ("Red blood cells", "كريات الدم الحمر"), ("Keratin", "الكيراتين")), "a"),
 Q("The scientific name of the logwood tree is:", "الاسم العلمي لشجرة البقّم:", O(("Haematoxylum campechianum", "`Haematoxylum campechianum`"), ("Eosin Y", "`Eosin Y`"), ("Scott's tap water", "`Scott's tap water`"), ("Collagen", "`Collagen`")), "a"),
 Q("According to the lecture, hematoxylin stains:", "حسب المحاضرة، يصبغ الهيماتوكسلين:", O(("Acidic structures", "التراكيب الحامضية"), ("Basic structures", "التراكيب القاعدية"), ("Only red blood cells", "كريات الدم الحمر فقط"), ("Only keratin", "الكيراتين فقط")), "a"),
 Q("Hematoxylin stains its targets:", "يصبغ الهيماتوكسلين أهدافه:", O(("Bluish-purple or dark blue", "بنفسجيًا مزرقًّا أو أزرق داكنًا"), ("Pink", "ورديًا"), ("Bright orange/red", "برتقاليًا/أحمر لامعًا"), ("Deeper pink", "ورديًا أغمق")), "a"),
 Q("Which is a target of hematoxylin?", "أيّها من أهداف الهيماتوكسلين؟", O(("Cartilage", "الغضروف"), ("Keratin", "الكيراتين"), ("Collagen", "الكولاجين"), ("Red blood cells", "كريات الدم الحمر")), "a"),
 Q("Which is a target of hematoxylin?", "أيّها من أهداف الهيماتوكسلين؟", O(("Rough Endoplasmic Reticulum", "الشبكة الإندوبلازمية الخشنة"), ("Cytoplasm", "السايتوبلازم"), ("Muscle fibers", "الألياف العضلية"), ("Keratin", "الكيراتين")), "a"),
 Q("The cell nucleus is a target of hematoxylin because:", "نواة الخلية من أهداف الهيماتوكسلين لأن:", O(("DNA/RNA is acidic", "`DNA/RNA` حامضي"), ("It contains keratin", "تحتوي الكيراتين"), ("It contains collagen", "تحتوي الكولاجين"), ("It is pink", "لونها وردي")), "a"),
 Q("Acidic structures stained by hematoxylin are correctly called (BIOS note):", "التراكيب الحامضية التي يصبغها الهيماتوكسلين تُسمّى بدقّة (ملاحظة بايوس):", O(("Basophilic", "محبّة للقاعدة"), ("Acidophilic", "محبّة للحامض"), ("Eosinophilic", "محبّة للإيوسين"), ("Neutral", "متعادلة")), "a"),
 {"topic_en": "Eosin", "topic_ar": "الإيوسين"},
 Q("According to the lecture, eosin stains:", "حسب المحاضرة، يصبغ الإيوسين:", O(("Basic structures", "التراكيب القاعدية"), ("Acidic structures", "التراكيب الحامضية"), ("Only nuclei", "الأنوية فقط"), ("Only cartilage", "الغضروف فقط")), "a"),
 Q("Eosin stains its targets:", "يصبغ الإيوسين أهدافه:", O(("Shades of pink, red, or orange", "بدرجات من الوردي أو الأحمر أو البرتقالي"), ("Dark blue", "أزرق داكنًا"), ("Bluish-purple", "بنفسجيًا مزرقًّا"), ("Black", "أسود")), "a"),
 Q("Which is NOT a target of eosin?", "أيّها **ليس** من أهداف الإيوسين؟", O(("Cell nucleus", "نواة الخلية"), ("Cytoplasm", "السايتوبلازم"), ("Collagen", "الكولاجين"), ("Keratin", "الكيراتين")), "a"),
 Q("Which is a target of eosin?", "أيّها من أهداف الإيوسين؟", O(("Red blood cells", "كريات الدم الحمر"), ("Cartilage", "الغضروف"), ("Rough Endoplasmic Reticulum", "الشبكة الإندوبلازمية الخشنة"), ("Cell nucleus", "نواة الخلية")), "a"),
 Q("Basic structures stained by eosin are correctly called (BIOS note):", "التراكيب القاعدية التي يصبغها الإيوسين تُسمّى بدقّة (ملاحظة بايوس):", O(("Acidophilic (eosinophilic)", "محبّة للحامض (للإيوسين)"), ("Basophilic", "محبّة للقاعدة"), ("Hematoxylinophilic", "محبّة للهيماتوكسلين"), ("Neutral", "متعادلة")), "a"),
 {"topic_en": "The staining process", "topic_ar": "عملية التصبيغ"},
 Q("In tissue preparation, a thin slice of tissue (a \"section\") is mounted on:", "في تحضير النسيج توضع شريحة رقيقة من النسيج («مقطع») على:", O(("A glass slide", "شريحة زجاجية"), ("A coverslip only", "ساترة فقط"), ("Filter paper", "ورق ترشيح"), ("A Petri dish", "طبق بتري")), "a"),
 Q("In step 2, the slide is immersed in hematoxylin, which stains the nuclei:", "في الخطوة 2 تُغمر الشريحة في الهيماتوكسلين الذي يصبغ الأنوية:", O(("Dark blue", "بالأزرق الداكن"), ("Pink", "بالوردي"), ("Orange", "بالبرتقالي"), ("Deeper pink", "بالوردي الأغمق")), "a"),
 Q("In the rinsing step:", "في خطوة الشطف:", O(("Excess dye is washed off", "تُغسل الصبغة الزائدة"), ("Eosin is added", "يُضاف الإيوسين"), ("The slide is sealed with a coverslip", "تُغلق الشريحة بساترة"), ("The tissue is sliced", "يُقطَّع النسيج")), "a"),
 Q("In \"Bluing\", the section is placed in:", "في «الإزراق» يوضع المقطع في:", O(("A weak alkaline solution", "محلول قاعدي ضعيف"), ("A strong acid", "حامض قوي"), ("Eosin", "الإيوسين"), ("Pure alcohol", "كحول نقي")), "a"),
 Q("An example of the bluing solution mentioned in the lecture is:", "من أمثلة محلول الإزراق المذكورة في المحاضرة:", O(("Scott's tap water", "ماء سكوت"), ("Eosin", "الإيوسين"), ("Hematoxylin", "الهيماتوكسلين"), ("Distilled alcohol", "كحول مقطّر")), "a"),
 Q("Bluing turns the hematoxylin:", "يحوّل الإزراق الهيماتوكسلين إلى:", O(("A permanent, crisp blue color", "لون أزرق دائم وواضح"), ("Pink", "وردي"), ("Colorless", "عديم اللون"), ("Bright orange/red", "برتقالي/أحمر لامع")), "a"),
 Q("Eosin stains the cytoplasmic and extracellular components:", "يصبغ الإيوسين المكوّنات السايتوبلازمية وخارج الخلوية بالـ:", O(("Pink", "وردي"), ("Dark blue", "أزرق داكن"), ("Bluish-purple", "بنفسجي مزرق"), ("Black", "أسود")), "a"),
 Q("In the final step, the slide is dehydrated through:", "في الخطوة الأخيرة يُنزع الماء من الشريحة بـ:", O(("Alcohols", "الكحولات"), ("Ammonia water", "ماء الأمونيا"), ("Eosin", "الإيوسين"), ("Hematoxylin", "الهيماتوكسلين")), "a"),
 Q("The slide is sealed with a coverslip for:", "تُغلق الشريحة بساترة من أجل:", O(("Preservation", "الحفظ"), ("Bluing", "الإزراق"), ("Rinsing", "الشطف"), ("Staining the nuclei", "تصبيغ الأنوية")), "a"),
 Q("The correct order of the staining process is:", "الترتيب الصحيح لعملية التصبيغ:", O(("Hematoxylin → rinsing → bluing → eosin", "هيماتوكسلين ← شطف ← إزراق ← إيوسين"), ("Eosin → hematoxylin → bluing → rinsing", "إيوسين ← هيماتوكسلين ← إزراق ← شطف"), ("Bluing → hematoxylin → eosin → rinsing", "إزراق ← هيماتوكسلين ← إيوسين ← شطف"), ("Mounting → hematoxylin → eosin → bluing", "تحميل ← هيماتوكسلين ← إيوسين ← إزراق")), "a"),
 {"topic_en": "The final result", "topic_ar": "النتيجة النهائية"},
 Q("In an H&E-stained slide, nuclei appear:", "في شريحة مصبوغة بـ`H&E` تظهر الأنوية:", O(("Dark Blue/Purple", "زرقاء داكنة/بنفسجية"), ("Pink", "وردية"), ("Bright Orange/Red", "برتقالية/حمراء لامعة"), ("Deeper Pink", "وردية أغمق")), "a"),
 Q("In an H&E-stained slide, cytoplasm & connective tissue appear:", "في شريحة `H&E` يظهر السايتوبلازم والنسيج الضامّ:", O(("Pink", "ورديًا"), ("Dark Blue", "أزرق داكنًا"), ("Purple", "بنفسجيًا"), ("Bright Orange", "برتقاليًا لامعًا")), "a"),
 Q("In an H&E-stained slide, muscle fibers appear:", "في شريحة `H&E` تظهر الألياف العضلية:", O(("Deeper Pink", "وردية أغمق"), ("Dark Blue", "زرقاء داكنة"), ("Bright Orange", "برتقالية لامعة"), ("Purple", "بنفسجية")), "a"),
 Q("In an H&E-stained slide, red blood cells appear:", "في شريحة `H&E` تظهر كريات الدم الحمر:", O(("Bright Orange/Red", "برتقالية/حمراء لامعة"), ("Dark Blue/Purple", "زرقاء داكنة/بنفسجية"), ("Deeper Pink", "وردية أغمق"), ("Bluish-purple", "بنفسجية مزرقّة")), "a"),
 {"topic_en": "Picture questions", "topic_ar": "أسئلة الصور"},
 Q("The structure labelled in this picture is stained by:", "التركيب المؤشَّر في هذه الصورة يصبغه:", O(("Hematoxylin", "الهيماتوكسلين"), ("Eosin", "الإيوسين"), ("Ammonia water", "ماء الأمونيا"), ("Alcohol", "الكحول")), "a", **IMG("rer.png")),
 Q("The structure labelled in this picture is a target of:", "التركيب المؤشَّر في هذه الصورة من أهداف:", O(("Hematoxylin", "الهيماتوكسلين"), ("Eosin", "الإيوسين"), ("Scott's tap water", "ماء سكوت"), ("The coverslip", "الساترة")), "a", **IMG("knee-cartilage.png")),
 Q("In an H&E-stained slide, the cells in this picture appear:", "في شريحة `H&E` تظهر الخلايا في هذه الصورة:", O(("Bright Orange/Red", "برتقالية/حمراء لامعة"), ("Dark Blue/Purple", "زرقاء داكنة/بنفسجية"), ("Bluish-purple", "بنفسجية مزرقّة"), ("Colorless", "عديمة اللون")), "a", **IMG("rbc.png")),
 Q("In this picture the slides are immersed in hematoxylin. It stains the nuclei:", "في هذه الصورة تُغمر الشرائح في الهيماتوكسلين، وهو يصبغ الأنوية:", O(("Dark blue", "بالأزرق الداكن"), ("Pink", "بالوردي"), ("Orange", "بالبرتقالي"), ("Deeper pink", "بالوردي الأغمق")), "a", **IMG("hematoxylin-immersion.png")),
 Q("The step that gives the nuclei in this picture a permanent, crisp blue color is:", "الخطوة التي تعطي الأنوية في هذه الصورة لونًا أزرق دائمًا وواضحًا هي:", O(("Bluing", "الإزراق"), ("Rinsing", "الشطف"), ("Eosin", "الإيوسين"), ("Dehydration", "نزع الماء")), "a", **IMG("nuclei-blue.png")),
 Q("This picture shows the step of:", "تُظهر هذه الصورة خطوة:", O(("Mounting — sealing with a coverslip", "التحميل — الإغلاق بساترة"), ("Rinsing", "الشطف"), ("Bluing", "الإزراق"), ("Immersion in hematoxylin", "الغمر في الهيماتوكسلين")), "a", **IMG("coverslip.png")),
]
mcq = balance(mcq, 66)

tf = [
 TF("H&E is the gold standard for histological examination.", "`H&E` هو المعيار الذهبي للفحص النسيجي.", "T"),
 TF("Over 80% of all tissue diagnostics start with an H&E stain.", "أكثر من `80%` من التشخيصات النسيجية تبدأ بصبغة `H&E`.", "T"),
 TF("Hematoxylin is derived from the logwood tree.", "يُستخلص الهيماتوكسلين من شجرة البقّم.", "T"),
 TF("Hematoxylin stains its targets pink.", "يصبغ الهيماتوكسلين أهدافه بالوردي.", "F"),
 TF("Rough Endoplasmic Reticulum is a target of hematoxylin.", "الشبكة الإندوبلازمية الخشنة من أهداف الهيماتوكسلين.", "T"),
 TF("Cartilage is a target of eosin.", "الغضروف من أهداف الإيوسين.", "F"),
 TF("Keratin is a target of eosin.", "الكيراتين من أهداف الإيوسين.", "T"),
 TF("Bluing uses a weak alkaline solution such as ammonia water.", "يستعمل الإزراق محلولًا قاعديًا ضعيفًا مثل ماء الأمونيا.", "T"),
 TF("Bluing is done after eosin.", "يُجرى الإزراق بعد الإيوسين.", "F"),
 TF("Rinsing washes off excess dye.", "يغسل الشطف الصبغة الزائدة.", "T"),
 TF("The slide is dehydrated through alcohols, cleared, and sealed with a coverslip for preservation.", "يُنزع الماء من الشريحة بالكحولات وتُروَّق وتُغلق بساترة لحفظها.", "T"),
 TF("In H&E, red blood cells appear dark blue.", "في `H&E` تظهر كريات الدم الحمر زرقاء داكنة.", "F"),
 TF("In H&E, muscle fibers appear deeper pink.", "في `H&E` تظهر الألياف العضلية وردية أغمق.", "T"),
]

traps = [
 TR("The slide's brackets: hematoxylin → “acidophilic”, eosin → “basophilic”?", "أقواس الشريحة: الهيماتوكسلين ← «محبّة للحامض»، والإيوسين ← «محبّة للقاعدة»؟",
    "Reversed on the slide (BIOS note). Hematoxylin (basic dye) stains acidic structures → BASOPHILIC; eosin (acidic dye) stains basic structures → ACIDOPHILIC / eosinophilic.",
    "مقلوبة في الشريحة (ملاحظة بايوس). الهيماتوكسلين (صبغة قاعدية) يصبغ التراكيب الحامضية ← **محبّة للقاعدة**؛ والإيوسين (صبغة حامضية) يصبغ التراكيب القاعدية ← **محبّة للحامض / للإيوسين**."),
 TR("Cartilage and collagen — are both eosin targets?", "الغضروف والكولاجين — هل كلاهما من أهداف الإيوسين؟",
    "No. Cartilage is a target of hematoxylin; collagen is a target of eosin.",
    "لا. **الغضروف** من أهداف **الهيماتوكسلين**، أمّا **الكولاجين** فمن أهداف **الإيوسين**."),
 TR("Rough Endoplasmic Reticulum and cytoplasm — do they take the same dye?", "الشبكة الإندوبلازمية الخشنة والسايتوبلازم — هل يأخذان الصبغة نفسها؟",
    "No. Rough Endoplasmic Reticulum is a target of hematoxylin; cytoplasm is a target of eosin.",
    "لا. **الشبكة الإندوبلازمية الخشنة** من أهداف **الهيماتوكسلين**، أمّا **السايتوبلازم** فمن أهداف **الإيوسين**."),
 TR("Does bluing come after eosin?", "هل يأتي الإزراق بعد الإيوسين؟",
    "No. The order is: hematoxylin → rinsing → bluing → eosin → dehydration & mounting.",
    "لا. الترتيب: الهيماتوكسلين ← الشطف ← **الإزراق** ← الإيوسين ← نزع الماء والتحميل."),
 TR("Is the bluing solution acidic?", "هل محلول الإزراق حامضي؟",
    "No. It is a weak alkaline solution (like ammonia water or Scott's tap water).",
    "لا. هو **محلول قاعدي ضعيف** (مثل ماء الأمونيا أو ماء سكوت)."),
 TR("Cytoplasm and muscle fibers — the same pink?", "السايتوبلازم والألياف العضلية — هل الوردي نفسه؟",
    "No. Cytoplasm & connective tissue: pink; muscle fibers: deeper pink.",
    "لا. السايتوبلازم والنسيج الضامّ: **وردي**؛ والألياف العضلية: **وردي أغمق**."),
 TR("Red blood cells — pink like the cytoplasm?", "كريات الدم الحمر — وردية مثل السايتوبلازم؟",
    "No. Red blood cells: bright orange/red.",
    "لا. كريات الدم الحمر: **برتقالي/أحمر لامع**."),
]

important = [
 IM("What is H&E staining and why is it important?", "ما التصبيغ بـ`H&E` ولماذا هو مهم؟",
    "The full term is Hematoxylin and Eosin (H&E) staining. It is the gold standard for histological examination, used to visualize tissue structure under a microscope. Over 80% of all tissue diagnostics start with an H&E stain.",
    "الاسم الكامل هو التصبيغ بالهيماتوكسلين والإيوسين (`H&E`). وهو المعيار الذهبي للفحص النسيجي، ويُستعمل لإظهار بنية النسيج تحت المجهر. وأكثر من `80%` من كل التشخيصات النسيجية تبدأ بصبغة `H&E`."),
 IM("Write about hematoxylin: source, what it stains, color and targets.", "اكتب عن الهيماتوكسلين: مصدره، وما يصبغ، ولونه، وأهدافه.",
    "A basic dye derived from the logwood tree (Haematoxylum campechianum). What it stains: Acidic (acidophilic — BIOS: correctly basophilic) structures. Color: bluish-purple or dark blue. Targets: Cell Nucleus (because DNA/RNA is acidic), Rough Endoplasmic Reticulum, Cartilage.",
    "صبغة قاعدية مستخلصة من شجرة البقّم (`Haematoxylum campechianum`). ماذا يصبغ: التراكيب الحامضية (المحبّة للقاعدة). اللون: بنفسجي مزرق أو أزرق داكن. الأهداف: نواة الخلية (لأن `DNA/RNA` حامضي)، والشبكة الإندوبلازمية الخشنة، والغضروف."),
 IM("Write about eosin: what it stains, color and targets.", "اكتب عن الإيوسين: ما يصبغ، ولونه، وأهدافه.",
    "What it stains: Basic (basophilic — BIOS: correctly acidophilic) structures. Color: shades of pink, red, or orange. Targets: Cytoplasm, Muscle fibers, Collagen, Red blood cells, Keratin.",
    "ماذا يصبغ: التراكيب القاعدية (المحبّة للحامض / للإيوسين). اللون: درجات من الوردي أو الأحمر أو البرتقالي. الأهداف: السايتوبلازم، والألياف العضلية، والكولاجين، وكريات الدم الحمر، والكيراتين."),
 IM("Describe the H&E staining process.", "صف عملية التصبيغ بـ`H&E`.",
    "1- Tissue Preparation: a thin slice of tissue (a \"section\") is mounted on a glass slide. 2- Hematoxylin: the slide is immersed in hematoxylin, which stains the nuclei dark blue. 3- Rinsing: excess dye is washed off. 4- \"Bluing\": the section is placed in a weak alkaline solution (like ammonia water or Scott's tap water) to turn the hematoxylin a permanent, crisp blue color. B. Eosin: the slide is then immersed in eosin, which stains the cytoplasmic and extracellular components pink. Dehydration & Mounting: the slide is dehydrated through alcohols, cleared, and sealed with a coverslip for preservation.",
    "1- تحضير النسيج: توضع شريحة رقيقة من النسيج («مقطع») على شريحة زجاجية. 2- الهيماتوكسلين: تُغمر الشريحة فيه فيصبغ الأنوية بالأزرق الداكن. 3- الشطف: تُغسل الصبغة الزائدة. 4- الإزراق: يوضع المقطع في محلول قاعدي ضعيف (مثل ماء الأمونيا أو ماء سكوت) لتحويل الهيماتوكسلين إلى لون أزرق دائم وواضح. ب. الإيوسين: تُغمر الشريحة في الإيوسين فيصبغ المكوّنات السايتوبلازمية وخارج الخلوية بالوردي. نزع الماء والتحميل: يُنزع الماء بالكحولات وتُروَّق وتُغلق بساترة لحفظها."),
 IM("Give the color of each structure in an H&E-stained slide.", "اذكر لون كل تركيب في شريحة مصبوغة بـ`H&E`.",
    "Nuclei: Dark Blue/Purple. Cytoplasm & Connective Tissue: Pink. Muscle Fibers: Deeper Pink. Red Blood Cells: Bright Orange/Red.",
    "الأنوية: أزرق داكن/بنفسجي. السايتوبلازم والنسيج الضامّ: وردي. الألياف العضلية: وردي أغمق. كريات الدم الحمر: برتقالي/أحمر لامع."),
]

meta = {"subject_en": "Histopathology", "subject_ar": "علم الأمراض النسيجية", "short_ar": "انسجة", "instructor": "م.م. آية وسمي",
        "unit_en": "Lab 6", "unit_ar": "العملي 6", "unit_label": "LAB", "unit_no": "6",
        "title_en": "The hematoxylins and eosin", "title_ar": "الهيماتوكسلينات والإيوسين",
        "kind": "Laboratories — عملي", "stage": "The third stage — الثالثة"}
d = "/home/user/-/histopathology-lab6-he-stain"
json.dump({"meta": meta, "blocks": ltr_all(blocks),
           "questions": {"mcq": ltr_all(mcq), "tf": ltr_all(tf), "traps": ltr_all(traps), "important": ltr_all(important)}},
          open(d + "/lecture.json", "w"), ensure_ascii=False, indent=1)
from collections import Counter
print("hp6:", len([q for q in mcq if "answer" in q]), "MCQ", dict(sorted(Counter(q["answer"] for q in mcq if "answer" in q).items())),
      "| TF", len(tf), "| traps", len(traps), "| SA", len(important))
