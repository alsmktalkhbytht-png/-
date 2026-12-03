---
source: BIOS-Obsidian/tools/scripts/endo1/q.py
handouts: [endocrine-lab1-elisa-mcq]
saved: 2026-12-03
tags: [bios, code]
---
# q.py — غدد صماء عملي 1 (ELISA): بنك MCQ شامل (55 سؤالًا)

```python
# -*- coding: utf-8 -*-
# Practical Endocrinology (Clinical Biochemistry — Endocrine) — Lab 1: ELISA.
# University of Bilad Al-Rafidain, Medical Lab. Technologies, MSc Nour Ibrahim. Source 2026-12-03: 5-page PDF.
# The ELISA-types table and all the figures are images, so they were read from the page renders.
# Comprehensive MCQ bank, English verbatim; third stage → blush, questions only.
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
 T("Antigens and antibodies", "المستضدات والأضداد"),
 Q("Antigens are macromolecules of:", "المستضدات جزيئات كبيرة ذات منشأ:",
   O(("Natural or synthetic origin", "طبيعي أو اصطناعي"), ("Natural origin only", "طبيعي فقط"), ("Synthetic origin only", "اصطناعي فقط"), ("Mineral origin", "معدني")), "a"),
 Q("Chemically, antigens consist of various polymers; which of the following is NOT one of them?", "كيميائيًّا تتكوّن المستضدات من بوليمرات مختلفة؛ أيّ ممّا يلي ليس منها؟",
   O(("Triglycerides", "الدهون الثلاثية"), ("Proteins and polypeptides", "البروتينات وعديدات الببتيد"), ("Polysaccharides", "السكّريات المتعدّدة"), ("Nucleoproteins", "البروتينات النووية")), "a"),
 W(Q("The two essential properties of an antigen are:", "الخاصّيتان الأساسيتان للمستضد هما:",
   O(("Evoking a specific immune response, and interacting specifically with the products of that response", "استثارة استجابة مناعية نوعية، والتفاعل النوعي مع نواتج تلك الاستجابة"), ("Being large and being coloured", "أن يكون كبيرًا وملوّنًا"), ("Being soluble and being stable", "أن يكون ذوّابًا وثابتًا"), ("Killing the cell and lysing it", "قتل الخلية وتحليلها")), "a"),
   "The immune response may be cellular or humoral, and the products it interacts with are the antibodies or the immunocompetent cells.",
   "الاستجابة المناعية قد تكون خلوية أو خلطية، والنواتج التي يتفاعل معها هي الأضداد أو الخلايا ذات الكفاءة المناعية."),
 Q("A complete antigen is also called:", "المستضد الكامل يُسمّى أيضًا:",
   O(("Immunogen", "مولّد المناعة (`immunogen`)"), ("Hapten", "الناشبة (`hapten`)"), ("Adjuvant", "المساعد المناعي"), ("Epitope", "الحاتمة")), "a"),
 Q("The antigenic determinants carried on the surface of a complete antigen are called:", "المحدّدات المستضدية المحمولة على سطح المستضد الكامل تُسمّى:",
   O(("Epitopes", "الحاتمات (`epitopes`)"), ("Paratopes", "المواقع الرابطة (`paratopes`)"), ("Isotopes", "النظائر"), ("Idiotypes", "النمط الذاتي")), "a"),
 Q("Antibodies are produced by:", "تُنتَج الأضداد بوساطة:",
   O(("Plasma cells resulting from differentiation of B lymphocytes", "الخلايا البلازمية الناتجة من تمايز اللمفاويات البائية"), ("T lymphocytes directly", "اللمفاويات التائية مباشرةً"), ("Macrophages", "البلاعم"), ("Neutrophils", "العدلات")), "a"),
 Q("Differentiation of B lymphocytes into plasma cells follows:", "يحدث تمايز اللمفاويات البائية إلى خلايا بلازمية بعد:",
   O(("Stimulation with antigen", "التنبيه بالمستضد"), ("Exposure to an enzyme", "التعرّض لإنزيم"), ("Exposure to a substrate", "التعرّض لمادّة أساس"), ("Dilution of the serum", "تخفيف المصل")), "a"),
 Q("Chemically, antibodies are a heterogeneous group of:", "كيميائيًّا، الأضداد مجموعة غير متجانسة من:",
   O(("Animal glycoproteins", "البروتينات السكّرية الحيوانية"), ("Plant polysaccharides", "السكّريات المتعدّدة النباتية"), ("Nucleic acids", "الأحماض النووية"), ("Lipids", "الدهون")), "a"),
 Q("The electrophoretic mobility of antibodies is:", "الحركية الكهربائية للأضداد هي:",
   O(("β – γ", "`β – γ`"), ("α1 – α2", "`α1 – α2`"), ("Albumin zone", "منطقة الألبومين"), ("Pre-albumin", "ما قبل الألبومين")), "a"),
 Q("Antibodies are also called:", "تُسمّى الأضداد أيضًا:",
   O(("Immunoglobulins (Ig)", "الغلوبيولينات المناعية (`Ig`)"), ("Immunosorbents", "المواد المازّة المناعية"), ("Immunogens", "مولّدات المناعة"), ("Interleukins", "الإنترلوكينات")), "a"),
 W(Q("Every immunoglobulin molecule contains at least:", "يحتوي كلّ جزيء غلوبيولين مناعي على الأقلّ:",
   O(("Two light (L) and two heavy (H) chains", "سلسلتين خفيفتين (`L`) وسلسلتين ثقيلتين (`H`)"), ("One light and one heavy chain", "سلسلة خفيفة وسلسلة ثقيلة"), ("Four light chains only", "أربع سلاسل خفيفة فقط"), ("Two heavy chains only", "سلسلتين ثقيلتين فقط")), "a"),
   "The chains are connected with disulphide bridges.", "ترتبط السلاسل بجسور ثنائية الكبريتيد."),
 Q("The chains of the immunoglobulin molecule are connected with:", "ترتبط سلاسل جزيء الغلوبيولين المناعي بوساطة:",
   O(("Disulphide bridges", "جسور ثنائية الكبريتيد"), ("Hydrogen bonds only", "روابط هيدروجينية فقط"), ("Covalent carbon bonds", "روابط كربونية تساهمية"), ("Ionic bridges", "جسور أيونية")), "a"),

 T("Principle of ELISA", "مبدأ الـ ELISA"),
 Q("ELISA stands for:", "`ELISA` اختصار لـ:",
   O(("Enzyme Linked Immunosorbent Assay", "المقايسة المناعية الممتزّة المرتبطة بالإنزيم"), ("Enzyme Labelled Immune Serum Assay", "مقايسة المصل المناعي الموسوم بالإنزيم"), ("Electro Linked Immunosorbent Assay", "المقايسة الممتزّة المرتبطة كهربائيًّا"), ("Enzyme Linked Immunoglobulin Serum Analysis", "تحليل مصل الغلوبيولين المناعي المرتبط بالإنزيم")), "a"),
 Q("ELISA can be used for the quantitation of:", "يُستعمل `ELISA` لقياس كمّية:",
   O(("Either antigens or antibodies in patient specimens", "المستضدات أو الأضداد في عيّنات المرضى"), ("Antigens only", "المستضدات فقط"), ("Antibodies only", "الأضداد فقط"), ("Enzymes only", "الإنزيمات فقط")), "a"),
 Q("The method is based on covalently linking an enzyme to:", "تعتمد الطريقة على ربط إنزيم تساهميًّا بـ:",
   O(("A known antigen or antibody", "مستضد أو ضدّ معلوم"), ("The patient's red cells", "كريات المريض الحمر"), ("The plastic well itself", "الحفرة البلاستيكية نفسها"), ("The substrate", "مادّة الأساس")), "a"),
 Q("Enzyme activity in ELISA is assayed by:", "يُقاس فعل الإنزيم في `ELISA` بـ:",
   O(("Adding the substrate of the enzyme", "إضافة مادّة أساس الإنزيم"), ("Adding more antigen", "إضافة مزيد من المستضد"), ("Centrifuging the plate", "طرد الصفيحة مركزيًّا"), ("Freezing the plate", "تجميد الصفيحة")), "a"),
 W(Q("Compared with radioimmunoassay (RIA), ELISA is:", "مقارنةً بالمقايسة المناعية الإشعاعية (`RIA`)، فإنّ `ELISA`:",
   O(("Nearly as sensitive, yet requires no special equipment or radioactive labels", "قريب منها في الحساسية ولا يحتاج أجهزة خاصّة ولا واسمات مشعّة"), ("Much less sensitive and needs radioactive labels", "أقلّ حساسية بكثير ويحتاج واسمات مشعّة"), ("Identical in every respect", "مطابق لها في كلّ شيء"), ("More dangerous to the worker", "أخطر على العامل")), "a"),
   "This is the main practical advantage of ELISA over RIA: the same order of sensitivity without radiation.",
   "هذه هي الميزة العملية الأساسية لـ`ELISA` على `RIA`: الحساسية نفسها تقريبًا بلا إشعاع."),
 Q("The term “enzyme-linked” refers to:", "مصطلح «مرتبط بالإنزيم» يشير إلى:",
   O(("The covalent binding of an enzyme to antibody to human IgG", "الارتباط التساهمي للإنزيم بالضدّ الموجّه ضدّ `IgG` البشري"), ("The binding of the enzyme to its substrate", "ارتباط الإنزيم بمادّة أساسه"), ("The linking of two enzymes together", "ربط إنزيمين معًا"), ("The link between the well and the plate", "الربط بين الحفرة والصفيحة")), "a"),
 Q("In the test for antibody, what is fixed to the surface of the well?", "في اختبار الضدّ، ما الذي يُثبَّت على سطح الحفرة؟",
   O(("Known antigens", "مستضدات معلومة"), ("Known antibodies", "أضداد معلومة"), ("The enzyme", "الإنزيم"), ("The substrate", "مادّة الأساس")), "a"),
 Q("After the wells are incubated with dilutions of the patient's serum, the next step is:", "بعد حضن الحفر مع تخافيف مصل المريض، الخطوة التالية هي:",
   O(("Washing, then reincubation with enzyme-labelled antibody to human IgG", "الغسل ثمّ إعادة الحضن مع ضدّ موسوم بإنزيم موجّه ضدّ `IgG` البشري"), ("Adding the substrate at once", "إضافة مادّة الأساس فورًا"), ("Reading the plate at once", "قراءة الصفيحة فورًا"), ("Adding more serum", "إضافة مزيد من المصل")), "a"),
 Q("An example of the enzyme used to label the antibody to human IgG is:", "من أمثلة الإنزيم المستعمل لوسم الضدّ الموجّه ضدّ `IgG` البشري:",
   O(("Horseradish peroxidase", "بيروكسيداز الفجل الحار"), ("Lactate dehydrogenase", "نازعة هيدروجين اللاكتات"), ("Amylase", "الأميليز"), ("Lipase", "اللايبيز")), "a"),
 Q("The colour reaction in ELISA is estimated in:", "يُقدَّر تفاعل اللون في `ELISA` بوساطة:",
   O(("A spectrophotometer", "مطياف الضوء"), ("A light microscope", "المجهر الضوئي"), ("A centrifuge", "جهاز الطرد المركزي"), ("A water bath", "حمّام مائي")), "a"),
 W(Q("The amount of antibody bound is:", "كمّية الضدّ المرتبط:",
   O(("Proportional to the enzyme activity", "تتناسب طرديًّا مع فعل الإنزيم"), ("Inversely proportional to the enzyme activity", "تتناسب عكسيًّا مع فعل الإنزيم"), ("Independent of the enzyme activity", "لا علاقة لها بفعل الإنزيم"), ("Equal to the substrate concentration", "تساوي تركيز مادّة الأساس")), "a"),
   "More bound antibody carries more enzyme, which converts more substrate and gives a deeper colour.",
   "كلّما زاد الضدّ المرتبط زاد الإنزيم المحمول، فيحوّل كمّية أكبر من مادّة الأساس ويعطي لونًا أعمق."),
 Q("The titer of antibody in the patient's serum is:", "عيار الضدّ في مصل المريض هو:",
   O(("The highest dilution of serum that gives a positive color reaction", "أعلى تخفيف للمصل يعطي تفاعل لون موجبًا"), ("The lowest dilution that gives a colour", "أدنى تخفيف يعطي لونًا"), ("The concentration of the enzyme", "تركيز الإنزيم"), ("The number of wells used", "عدد الحفر المستعملة")), "a"),

 T("The two components of the name", "مكوّنا الاسم"),
 Q("ELISA is so named because of two of its components, which are:", "سُمّي `ELISA` بهذا الاسم بسبب مكوّنين فيه هما:",
   O(("The immunosorbent and the enzyme", "المادّة المازّة المناعية والإنزيم"), ("The antigen and the antibody", "المستضد والضدّ"), ("The plate and the reader", "الصفيحة والقارئ"), ("The serum and the substrate", "المصل ومادّة الأساس")), "a"),
 Q("The immunosorbent is:", "المادّة المازّة المناعية هي:",
   O(("An absorbing material that specifically absorbs the antigen or antibody present in serum", "مادّة مازّة تمتزّ نوعيًّا المستضد أو الضدّ الموجود في المصل"), ("The enzyme that labels the antibody", "الإنزيم الذي يسم الضدّ"), ("The substrate that changes colour", "مادّة الأساس التي تتغيّر لونًا"), ("The washing buffer", "محلول الغسل الدارئ")), "a"),
 Q("Examples of the immunosorbent material are:", "من أمثلة مادّة الامتزاز المناعي:",
   O(("Polystyrene and polyvinyl", "البوليستايرين والبولي فينيل"), ("Glass and quartz", "الزجاج والكوارتز"), ("Agar and gelatin", "الآكار والجيلاتين"), ("Cellulose and starch", "السليلوز والنشا")), "a"),
 Q("In ELISA the enzyme is used to:", "يُستعمل الإنزيم في `ELISA` لـ:",
   O(("Label one of the components of the immunoassay (antigen or antibody)", "وسم أحد مكوّني المقايسة المناعية (المستضد أو الضدّ)"), ("Digest the serum proteins", "هضم بروتينات المصل"), ("Wash the plate", "غسل الصفيحة"), ("Fix the antigen to the well", "تثبيت المستضد في الحفرة")), "a"),
 Q("ELISA is the method of choice in big laboratories because:", "`ELISA` طريقة الاختيار في المختبرات الكبيرة لأنّ:",
   O(("A large number of samples can be tested together using the 96 well microtiter plate", "عددًا كبيرًا من العيّنات يُفحص معًا باستعمال صفيحة الـ`96` حفرة"), ("It needs no antibodies", "لا يحتاج أضدادًا"), ("It gives a result in one minute", "يعطي النتيجة بدقيقة واحدة"), ("It needs no equipment at all", "لا يحتاج أجهزة إطلاقًا")), "a"),
 Q("The microtiter plate used in ELISA has:", "صفيحة المعايرة الدقيقة المستعملة في `ELISA` فيها:",
   O(("96 wells", "`96` حفرة"), ("48 wells", "`48` حفرة"), ("24 wells", "`24` حفرة"), ("12 wells", "`12` حفرة")), "a"),

 T("Time, sensitivity and equipment", "الزمن والحساسية والأجهزة"),
 W(Q("According to the lecture, the ELISA test takes:", "حسب المحاضرة، يستغرق اختبار `ELISA`:",
   O(("2–3 hours, while rapid tests take 10–20 min", "`2–3` ساعات، بينما تستغرق الاختبارات السريعة `10–20` دقيقة"), ("10–20 minutes", "`10–20` دقيقة"), ("24 hours", "`24` ساعة"), ("5 minutes", "`5` دقائق")), "a"),
   "⚠ The lecture lists this line under “not preferred in small laboratories”, although being economical is an advantage; what makes it unsuitable for a small laboratory is the long time and the expensive equipment.",
   "⚠ المحاضرة تضع هذا السطر تحت «غير مفضّل في المختبرات الصغيرة» مع أنّ الاقتصادية ميزة؛ وما يجعله غير مناسب للمختبر الصغير هو طول الزمن وغلاء الأجهزة."),
 Q("ELISA is described in the lecture as:", "يوصَف `ELISA` في المحاضرة بأنّه:",
   O(("The most sensitive immunoassay", "أكثر المقايسات المناعية حساسية"), ("The least sensitive immunoassay", "أقلّ المقايسات المناعية حساسية"), ("Less sensitive than agglutination", "أقلّ حساسية من التلازن"), ("Equal in sensitivity to a slide test", "مساويًا في الحساسية لاختبار الشريحة")), "a"),
 Q("Because it is the most sensitive immunoassay, ELISA is the preferred:", "لأنّه أكثر المقايسات حساسية، فإنّ `ELISA` هو المفضّل:",
   O(("Screening test at blood banks and tertiary care sites", "اختبارًا مسحيًّا في بنوك الدم ومراكز الرعاية الثالثية"), ("Confirmatory test for every disease", "اختبارًا تأكيديًّا لكلّ مرض"), ("Bedside rapid test", "اختبارًا سريعًا بجانب السرير"), ("Test for red cell counting", "اختبارًا لعدّ الكريات الحمر")), "a"),
 Q("The specificity of ELISA has improved with the use of:", "تحسّنت نوعية `ELISA` باستعمال:",
   O(("More purified recombinant and synthetic antigens and monoclonal antibodies", "مستضدات مؤشَّبة واصطناعية أنقى وأضداد وحيدة النسيلة"), ("Larger wells", "حفر أكبر"), ("Longer incubation only", "حضن أطول فقط"), ("Radioactive labels", "واسمات مشعّة")), "a"),
 Q("The expensive equipment needed for ELISA is:", "الأجهزة الغالية التي يحتاجها `ELISA` هي:",
   O(("The ELISA washer and the ELISA reader", "غسّالة `ELISA` وقارئ `ELISA`"), ("A centrifuge and an incubator only", "جهاز طرد مركزي وحاضنة فقط"), ("A microscope and a water bath", "مجهر وحمّام مائي"), ("A gamma counter", "عدّاد غاما")), "a"),
 Q("The ELISA reader works as:", "يعمل قارئ `ELISA` بوصفه:",
   O(("A spectrophotometer", "مطياف ضوء"), ("A centrifuge", "جهاز طرد مركزي"), ("A colorimeter for urine only", "مقياس لون للإدرار فقط"), ("A gamma counter", "عدّاد غاما")), "a"),

 T("Applications of ELISA", "تطبيقات الـ ELISA"),
 Q("ELISA can measure amounts as small as:", "يستطيع `ELISA` قياس كمّيات تصل صغرًا إلى:",
   O(("Nanogram amounts", "كمّيات بالنانوغرام"), ("Kilogram amounts", "كمّيات بالكيلوغرام"), ("Gram amounts", "كمّيات بالغرام"), ("Milligram amounts only", "كمّيات بالملغرام فقط")), "a"),
 W(Q("Which of the following is NOT listed among the applications of ELISA in the lecture?", "أيّ ممّا يلي ليس من تطبيقات `ELISA` المذكورة في المحاضرة؟",
   O(("Counting of blood cells", "عدّ خلايا الدم"), ("Quantity measure for hormones", "قياس كمّية الهرمونات"), ("Pregnancy test (HCG antigen)", "اختبار الحمل (مستضد `HCG`)"), ("Diagnosis of different infectious diseases", "تشخيص أمراض إنتانية مختلفة")), "a"),
   "The seven applications are: nanogram amounts, enzyme immunoassays for antimicrobial antibodies, antigen detection, hormones, drugs, the pregnancy test and the diagnosis of infectious diseases.",
   "التطبيقات السبعة: قياس كمّيات بالنانوغرام، والمقايسات الإنزيمية للأضداد ضدّ الأحياء المجهرية، وكشف المستضدات، والهرمونات، والأدوية، واختبار الحمل، وتشخيص الأمراض الإنتانية."),
 Q("The pregnancy test by ELISA detects:", "يكشف اختبار الحمل بـ`ELISA`:",
   O(("HCG antigen", "مستضد `HCG`"), ("HCG antibody", "ضدّ `HCG`"), ("Estrogen", "الإستروجين"), ("Progesterone", "البروجستيرون")), "a"),
 Q("In the endocrine laboratory, the main use of ELISA is:", "في مختبر الغدد الصمّاء، الاستعمال الأساسي لـ`ELISA` هو:",
   O(("Quantity measure for hormones", "قياس كمّية الهرمونات"), ("Counting of leukocytes", "عدّ الكريات البيض"), ("Measuring haemoglobin", "قياس الهيموغلوبين"), ("Blood grouping", "تنميط فصائل الدم")), "a"),

 T("Types of ELISA", "أنواع الـ ELISA"),
 W(Q("In direct ELISA, the enzyme is labelled on:", "في `ELISA` المباشر يكون الإنزيم موسومًا على:",
   O(("The primary antibody", "الضدّ الأوّلي"), ("The secondary antibody", "الضدّ الثانوي"), ("The antigen", "المستضد"), ("The capture antibody", "الضدّ الآسر")), "a"),
   "Direct ELISA is used for the detection of antigen.", "يُستعمل `ELISA` المباشر لكشف المستضد."),
 Q("Direct ELISA is used for the detection of:", "يُستعمل `ELISA` المباشر لكشف:",
   O(("Antigen", "المستضد"), ("Antibody only", "الضدّ فقط"), ("Cells producing cytokine", "الخلايا المنتجة للسيتوكين"), ("Enzymes", "الإنزيمات")), "a"),
 Q("Indirect ELISA is used for the detection of:", "يُستعمل `ELISA` غير المباشر لكشف:",
   O(("Antibody or antigen", "الضدّ أو المستضد"), ("Antigen only", "المستضد فقط"), ("Cells only", "الخلايا فقط"), ("Enzymes only", "الإنزيمات فقط")), "a"),
 Q("In indirect ELISA the enzyme is labelled on:", "في `ELISA` غير المباشر يكون الإنزيم موسومًا على:",
   O(("The secondary antibody", "الضدّ الثانوي"), ("The primary antibody", "الضدّ الأوّلي"), ("The antigen", "المستضد"), ("The substrate", "مادّة الأساس")), "a"),
 Q("Sandwich ELISA is used for the detection of:", "يُستعمل `ELISA` الشطيري لكشف:",
   O(("Antigen", "المستضد"), ("Antibody", "الضدّ"), ("Cells producing antibody", "الخلايا المنتجة للضدّ"), ("Cytokines in tissue", "السيتوكينات في النسيج")), "a"),
 W(Q("In sandwich ELISA the enzyme is labelled on:", "في `ELISA` الشطيري يكون الإنزيم موسومًا على:",
   O(("The primary antibody in sandwich direct, and the secondary antibody in sandwich indirect", "الضدّ الأوّلي في الشطيري المباشر، والضدّ الثانوي في الشطيري غير المباشر"), ("The primary antibody only", "الضدّ الأوّلي فقط"), ("The secondary antibody only", "الضدّ الثانوي فقط"), ("The capture antibody", "الضدّ الآسر")), "a"),
   "In the sandwich method the plate is coated with the capture antibody first, then the antigen sample is added and incubated with it.",
   "في الطريقة الشطيرية تُغلَّف الصفيحة أوّلًا بالضدّ الآسر، ثمّ تُضاف عيّنة المستضد وتُحضَن معه."),
 Q("Competitive ELISA is used for the detection of:", "يُستعمل `ELISA` التنافسي لكشف:",
   O(("Antigen or antibody", "المستضد أو الضدّ"), ("Antigen only", "المستضد فقط"), ("Antibody only", "الضدّ فقط"), ("Cells producing cytokine", "الخلايا المنتجة للسيتوكين")), "a"),
 Q("In competitive ELISA the enzyme is labelled on:", "في `ELISA` التنافسي يكون الإنزيم موسومًا على:",
   O(("The secondary antibody", "الضدّ الثانوي"), ("The primary antibody", "الضدّ الأوّلي"), ("The antigen", "المستضد"), ("The plate", "الصفيحة")), "a"),
 W(Q("ELISPOT is used for the detection of:", "يُستعمل `ELISPOT` لكشف:",
   O(("Cells producing antibody or cytokine", "الخلايا المنتجة للضدّ أو السيتوكين"), ("Free antigen in serum", "المستضد الحرّ في المصل"), ("Free antibody in serum", "الضدّ الحرّ في المصل"), ("Hormones in urine", "الهرمونات في الإدرار")), "a"),
   "In ELISPOT the enzyme is labelled on the primary antibody.", "في `ELISPOT` يكون الإنزيم موسومًا على الضدّ الأوّلي."),
 Q("According to the note under the table, the primary antibody is:", "حسب الملاحظة تحت الجدول، الضدّ الأوّلي هو:",
   O(("Directed against the antigen", "الموجَّه ضدّ المستضد"), ("Directed against the Fc region of human Ig", "الموجَّه ضدّ منطقة `Fc` للغلوبيولين البشري"), ("Labelled with a radioactive isotope", "الموسوم بنظير مشعّ"), ("Fixed to the plate", "المثبَّت على الصفيحة")), "a"),
 Q("The secondary antibody is an anti-human (or other species) Ig directed against:", "الضدّ الثانوي غلوبيولين مضادّ للـ`Ig` البشري (أو لنوع آخر) موجَّه ضدّ:",
   O(("The Fc region of the Ig", "منطقة `Fc` من الغلوبيولين"), ("The antigen itself", "المستضد نفسه"), ("The enzyme", "الإنزيم"), ("The epitope", "الحاتمة")), "a"),
 Q("The plate in indirect and competitive ELISA (as in the figures) is coated with:", "تُغلَّف الصفيحة في `ELISA` غير المباشر والتنافسي (كما في الأشكال) بـ:",
   O(("Antigen", "المستضد"), ("Antibody", "الضدّ"), ("Enzyme", "الإنزيم"), ("Substrate", "مادّة الأساس")), "a"),
 Q("The plate in sandwich ELISA (as in the figure) is coated with:", "تُغلَّف الصفيحة في `ELISA` الشطيري (كما في الشكل) بـ:",
   O(("Antibody (the capture antibody)", "الضدّ (الضدّ الآسر)"), ("Antigen", "المستضد"), ("Enzyme", "الإنزيم"), ("Serum", "المصل")), "a"),
 W(Q("The four steps of competitive ELISA shown in the figure are:", "خطوات `ELISA` التنافسي الأربع في الشكل هي:",
   O(("Add sample → add antibodies → washing → add substrate", "إضافة العيّنة ← إضافة الأضداد ← الغسل ← إضافة مادّة الأساس"), ("Add substrate → add sample → washing → read", "إضافة مادّة الأساس ← إضافة العيّنة ← الغسل ← القراءة"), ("Washing → add sample → add substrate → add antibodies", "الغسل ← إضافة العيّنة ← إضافة مادّة الأساس ← إضافة الأضداد"), ("Add antibodies → add sample → add substrate → washing", "إضافة الأضداد ← إضافة العيّنة ← إضافة مادّة الأساس ← الغسل")), "a"),
   "Washing always comes before the substrate, so that only what is bound stays in the well.",
   "الغسل يأتي دائمًا قبل مادّة الأساس حتى لا يبقى في الحفرة إلّا ما ارتبط فعلًا."),
 Q("In the microplate ELISA for HIV antibody, the coloured wells indicate:", "في `ELISA` بصفيحة الحفر لضدّ `HIV`، الحفر الملوّنة تدلّ على:",
   O(("Reactivity", "وجود تفاعل (إيجابية)"), ("No reaction", "عدم وجود تفاعل"), ("A contaminated well", "حفرة ملوّثة"), ("An empty well", "حفرة فارغة")), "a"),
]
mcq = balance(mcq, 1301)

Qs = {"title_en": "Practical Endocrinology — Lab 1: ELISA", "title_ar": "الغدد الصماء العملي — العملي 1: ELISA",
      "sub": "Comprehensive", "answers_inline": True, "compact": True, "mcq_per_page": 5,
      "mcq_en": "Comprehensive multiple-choice bank (with answers)",
      "mcq_ar": "بنك أسئلة شامل من متعدّد (مع الحلول)",
      "mcq": ltr_all(mcq), "tf": [], "traps": [], "important": []}
meta = dict(subject_en="Practical Endocrinology", subject_ar="الغدد الصماء العملي", short_ar="غدد صماء",
            instructor="م.م. نور إبراهيم جليل", unit_en="Lab 1", unit_ar="العملي 1", unit_label="LAB", unit_no="1",
            title_en="ELISA (Enzyme Linked Immunosorbent Assay) — MCQ bank",
            title_ar="ELISA — بنك أسئلة الاختيار من متعدّد",
            kind="Laboratories — عملي", stage="The third stage — الثالثة",
            file_name="BIOS - غدد صماء عملي - بنك أسئلة العملي 1 ELISA")
d = "/home/user/-/endocrine-lab1-elisa-mcq"; os.makedirs(d, exist_ok=True)
json.dump({"meta": meta, "questions": Qs}, open(d + "/lecture.json", "w"), ensure_ascii=False, indent=1)
qs = [m for m in mcq if "answer" in m]
from collections import Counter
print("MCQ:", len(qs), dict(sorted(Counter(m["answer"] for m in qs).items())), "| notes:", sum(1 for m in qs if m.get("note_en")))

```
