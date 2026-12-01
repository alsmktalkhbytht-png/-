---
source: BIOS-Obsidian/tools/scripts/btexam/q.py
handouts: [bloodbank-first-exam]
saved: 2026-12-01
tags: [bios, code]
---
# q.py — نقل الدم: الامتحان الأول محلولًا (40 سؤالًا، حلول بايوس)

```python
# -*- coding: utf-8 -*-
# Blood Transfusion — First exam, 2023-2024 (Bilad AlRafidain University College, Dept. Medical Lab.
# Technologies, examiner Dr. Ghadeer Noori, 14/12/2023). Source 2026-12-01: 2 photographs of the paper.
# The paper carries NO answer key, so every answer here is a BIOS answer. English verbatim (typos kept).
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bidi import ltr_all
def Q(en, ar, opts, ans, **k): return dict(en=en, ar=ar, options=[list(o) for o in opts], answer=ans, **k)
O = lambda *o: [(x, y) for x, y in o]
def W(q, en, ar): return dict(q, note_en=en, note_ar=ar)

mcq = [
 W(Q("Patient with blood group O has:", "المريض من فصيلة O لديه:",
   O(("Anti", "ضدّ (الخيار ناقص في الأصل)"), ("Anti A & B", "ضدّ A وضدّ B"), ("Anti A & An", "`Anti A & An` (كما في الأصل)"), ("A Ag & B Ag", "مستضد A ومستضد B")), "b"),
   "Group O red cells carry neither A nor B antigen, and the serum carries both anti-A and anti-B. ⚠ Options a and c are printed incomplete in the paper.",
   "كريات الفصيلة O لا تحمل مستضد A ولا B، ومصلها يحمل ضدّ A وضدّ B معًا. ⚠ الخياران a وc مطبوعان ناقصَين في الورقة."),
 W(Q("Forward grouping mean:", "التنميط الأمامي يعني:",
   O(("Ab detection test", "اختبار كشف الأضداد"), ("Ab & Ag detection test", "اختبار كشف الأضداد والمستضدات"), ("Ag detection by using Ab", "كشف المستضد باستعمال ضدّ معلوم"), ("None of the above", "لا شيء ممّا سبق")), "c"),
   "Forward (cell) grouping uses known anti-A and anti-B sera to detect the antigens on the patient's red cells. Reverse grouping does the opposite — known cells to detect the antibodies in the serum.",
   "التنميط الأمامي (الخلوي) يستعمل أمصالًا معلومة ضدّ A وضدّ B لكشف المستضدات على كريات المريض. أمّا التنميط العكسي فيستعمل كريات معلومة لكشف الأضداد في المصل."),
 W(Q("Which of the following situation will lead to intravascular hemolysis?", "أيّ الحالات الآتية تؤدّي إلى انحلال دم داخل الأوعية؟",
   O(("Group O RBC to Group A recipient", "كريات O إلى مستلم A"), ("Group O RBC to Group AB recipient", "كريات O إلى مستلم AB"), ("Group A RBC to group O recipient", "كريات A إلى مستلم O"), ("Group O RBC to Group B", "كريات O إلى مستلم B")), "c"),
   "The O recipient already has anti-A and anti-B, so transfused A cells are destroyed at once. Group O red cells are the universal red-cell donor and are safe for A, B and AB recipients.",
   "المستلم O يحمل أصلًا ضدّ A وضدّ B، فتُدمَّر كريات A المنقولة فورًا. وكريات الفصيلة O هي المتبرّع الشامل للكريات وآمنة لمستلمي A وB وAB."),
 Q("All donor blood testing must include:", "يجب أن تشمل فحوص دم المتبرّع:",
   O(("anti-CMV testing", "فحص ضدّ الفيروس المضخّم للخلايا"), ("coombs test", "اختبار كومبس"), ("serological test for syphilis", "الفحص المصلي للزهري"), ("test for typhoid fever", "فحص حمّى التيفوئيد")), "c"),
 Q("Prior to skin puncture, skin must be cleaned with:", "قبل وخز الجلد يجب تنظيفه بـ:",
   O(("hypochlorite", "الهيبوكلورايت"), ("isopropyle alcohol 70%", "كحول الأيزوبروبيل `70%`"), ("isopropyle alcohol 90%", "كحول الأيزوبروبيل `90%`"), ("iodine complex", "مركّب اليود")), "b"),
 W(Q("The minimum Hb concentration from a male donor is:", "أدنى تركيز هيموغلوبين للمتبرّع الذكر هو:",
   O(("12.0 g/dl", "`12.0 g/dl`"), ("12.5 g/dl", "`12.5 g/dl`"), ("13.5 g/dl", "`13.5 g/dl`"), ("15.0 g/dl", "`15.0 g/dl`")), "c"),
   "13.5 g/dl for the male donor against 12.5 g/dl for the female — see question 39.",
   "`13.5 g/dl` للمتبرّع الذكر مقابل `12.5 g/dl` للأنثى — قارن بالسؤال 39."),
 Q("Storage Temp for plat. concentrates is:", "درجة خزن مركّزات الصفيحات هي:",
   O(("20-24 c", "`20–24` °م"), ("1-6 c", "`1–6` °م"), ("-18 c", "`-18` °م"), ("37 c", "`37` °م")), "a"),
 Q("The expiration time for plat. Concentrates is:", "مدّة صلاحية مركّزات الصفيحات هي:",
   O(("7 days", "`7` أيّام"), ("5 days", "`5` أيّام"), ("5 hrs", "`5` ساعات"), ("35 days", "`35` يومًا")), "b"),
 W(Q("Cryoprecipitate has a shelf life of:", "مدّة حفظ الراسب القرّي (`Cryoprecipitate`) هي:",
   O(("21 days", "`21` يومًا"), ("12 months", "`12` شهرًا"), ("6 months", "`6` أشهر"), ("35 days", "`35` يومًا")), "b"),
   "12 months while it is kept frozen at −18 °C or colder; once thawed it must be used within 4–6 hours.",
   "`12` شهرًا ما دام مجمّدًا عند `-18` °م أو أبرد، وبعد الإذابة يجب استعماله خلال `4–6` ساعات."),
 W(Q("which of following would be cause for permanent deferral:", "أيّ ممّا يلي يُعدّ سببًا للتأجيل الدائم:",
   O(("History of hepatitis", "قصّة التهاب كبد فيروسي"), ("syphilis", "الزهري"), ("diabetic", "السكّري"), ("all of the above", "جميع ما ذُكر")), "a"),
   "A history of viral hepatitis is a permanent deferral. Treated syphilis is a temporary deferral (commonly 12 months) and diet- or tablet-controlled diabetes does not by itself prevent donation — compare with question 15.",
   "قصّة التهاب الكبد الفيروسي تأجيل دائم. أمّا الزهري المعالَج فتأجيل مؤقّت (عادةً `12` شهرًا)، والسكّري المسيطر عليه بالحمية أو الحبوب لا يمنع التبرّع بذاته — قارن بالسؤال 15."),
 W(Q("Which of the following donor is acceptable?", "أيّ المتبرّعين الآتين مقبول؟",
   O(("Syphilis", "مصاب بالزهري"), ("Lymphoma", "مصاب بلمفوما"), ("hepatitis", "مصاب بالتهاب الكبد"), ("young with 40% hct", "شابّ بمكداس `40%`")), "d"),
   "A haematocrit of 40% is within the accepted range (≥38%). Lymphoma and a history of hepatitis are permanent deferrals, and syphilis is at least a temporary one.",
   "المكداس `40%` ضمن المدى المقبول (`≥38%`). أمّا اللمفوما وقصّة التهاب الكبد فتأجيل دائم، والزهري تأجيل مؤقّت على الأقلّ."),
 Q("The western blot is a confirmatory test of:", "اللطخة الغربية اختبار تأكيدي لـ:",
   O(("CMV antibody", "ضدّ الفيروس المضخّم للخلايا"), ("anti-HIV", "ضدّ فيروس العوز المناعي البشري"), ("HBsAg", "المستضد السطحي لالتهاب الكبد B"), ("HAV", "التهاب الكبد A")), "b"),
 W(Q("Donor blood must be tested for the following except:", "يجب فحص دم المتبرّع لما يلي عدا:",
   O(("syphilis", "الزهري"), ("ABO", "`ABO`"), ("Rh", "`Rh`"), ("CMV", "`CMV`")), "d"),
   "Anti-CMV is not part of the routine screen; it is requested only for special recipients such as premature babies and immunocompromised or transplant patients.",
   "فحص ضدّ `CMV` ليس من الفحوص الروتينية، وإنما يُطلب لمستلمين خاصّين كالخدّج وناقصي المناعة ومرضى الزرع."),
 W(Q("The interval between 2 whole blood donation is:", "الفاصل بين تبرّعين بالدم الكامل هو:",
   O(("2 months", "شهران"), ("4 months", "`4` أشهر"), ("6 weeks", "`6` أسابيع"), ("7 weeks", "`7` أسابيع")), "a"),
   "Eight weeks, that is about two months — which gives the four donations a year for a male donor in question 16.",
   "ثمانية أسابيع أي نحو شهرين، وهذا ما يعطي أربع تبرّعات سنويًّا للذكر في السؤال 16."),
 Q("Causes of permanent rejection are except:", "أسباب الرفض الدائم جميعها عدا:",
   O(("unit of blood donated last 2 month", "تبرّع بوحدة دم قبل شهرين"), ("AIDS", "الإيدز"), ("SLE", "الذئبة الحمامية الجهازية"), ("thalassemia major", "الثلاسيميا الكبرى")), "a"),
 W(Q("The frequency of donation is:", "تواتر التبرّع هو:",
   O(("4 times/y for female", "`4` مرّات سنويًّا للأنثى"), ("3 times/y for male", "`3` مرّات سنويًّا للذكر"), ("3 times/y for female", "`3` مرّات سنويًّا للأنثى"), ("2 times/y for female", "مرّتان سنويًّا للأنثى")), "c"),
   "Four times a year for the male donor and three for the female. Options a and b swap the two.",
   "أربع مرّات سنويًّا للذكر وثلاث للأنثى. والخياران a وb يعكسان الاثنين."),
 Q("screening test for syphilis is:", "اختبار المسح للزهري هو:",
   O(("VDRL", "`VDRL`"), ("NAT", "`NAT`"), ("ELISA", "`ELISA`"), ("western blot", "اللطخة الغربية")), "a"),
 W(Q("The only component can transmit syphilis is:", "المكوّن الوحيد الذي يستطيع نقل الزهري هو:",
   O(("Platelet", "الصفيحات"), ("whole blood", "الدم الكامل"), ("packed RBC", "الكريات الحمر المرصوصة"), ("cryo", "الراسب القرّي")), "a"),
   "Treponema pallidum does not survive refrigeration, and the platelet concentrate is the only component kept at 20–24 °C — see question 19.",
   "اللولبية الشاحبة لا تعيش بالتبريد، ومركّز الصفيحات هو المكوّن الوحيد المحفوظ عند `20–24` °م — انظر السؤال 19."),
 Q("syphilis can not survive at 1-6c for more than:", "لا يعيش الزهري عند `1–6` °م أكثر من:",
   O(("3 days", "`3` أيّام"), ("5 days", "`5` أيّام"), ("2 days", "يومين"), ("7 days", "`7` أيّام")), "a"),
 Q("confirmatory test for HBV is:", "الاختبار التأكيدي لفيروس التهاب الكبد B هو:",
   O(("NAT", "`NAT` (اختبار الحمض النووي)"), ("western blot", "اللطخة الغربية"), ("VDLR", "`VDRL`"), ("ELISA", "`ELISA`")), "a"),
 Q("Screening test for HBV is:", "اختبار المسح لفيروس التهاب الكبد B هو:",
   O(("latex agglutination", "تلازن اللاتكس"), ("radio immunoassay", "المقايسة المناعية الإشعاعية"), ("enzyme immunoassay", "المقايسة المناعية الإنزيمية"), ("PCR", "`PCR`")), "c"),
 W(Q("Patient on aspirin and plavix drugs should be deferred from donation for:", "المريض الذي يتناول الأسبرين والبلافكس يُؤجَّل عن التبرّع:",
   O(("48hrs and 14 days respectively", "`48` ساعة و`14` يومًا على التوالي"), ("14 days and 48hrs respectively", "`14` يومًا و`48` ساعة على التوالي"), ("2 days and 5 days respectively", "يومان و`5` أيّام على التوالي"), ("2 hrs and 14 days respectively", "ساعتان و`14` يومًا على التوالي")), "a"),
   "Both drugs block the platelets, so the donor may still give whole blood but not a platelet component during that period.",
   "كلا الدواءين يثبّط الصفيحات، فيستطيع المتبرّع إعطاء دم كامل خلال المدّة لكن لا تُؤخذ منه صفيحات."),
 Q("In plateletpheresis, plat. count should be at least:", "في فصادة الصفيحات يجب ألّا يقلّ عدد الصفيحات عن:",
   O(("150,000/mL", "`150,000/mL`"), ("200,000/mL", "`200,000/mL`"), ("250,000/mL", "`250,000/mL`"), ("300,000/mL", "`300,000/mL`")), "c"),
 W(Q("For temporary deferral:", "من التأجيل المؤقّت:",
   O(("tooth extraction for 1wk", "قلع سنّ لمدّة أسبوع"), ("brucellosis for 6 months", "الحمّى المالطية `6` أشهر"), ("Major surgery for 3 months", "عملية كبرى `3` أشهر"), ("mumps infection for 4 wks", "إصابة النكاف `4` أسابيع")), "a"),
   "Dental extraction defers the donor for one week. Brucellosis is two years (question 26), major surgery is usually six to twelve months, and the two-week period belongs to the mumps vaccine (question 36).",
   "قلع السنّ يؤجّل المتبرّع أسبوعًا. أمّا الحمّى المالطية فسنتان (السؤال 26)، والعملية الكبرى عادةً `6–12` شهرًا، ومدّة الأسبوعين هي للقاح النكاف (السؤال 36)."),
 Q("Age of donor should be between:", "يجب أن يكون عمر المتبرّع بين:",
   O(("18-65 y", "`18–65` سنة"), ("20-30 y", "`20–30` سنة"), ("10-40 y", "`10–40` سنة"), ("18-25 y", "`18–25` سنة")), "a"),
 Q("Donors with brucellosis are deferred for:", "المتبرّعون المصابون بالحمّى المالطية يُؤجَّلون:",
   O(("2 y", "سنتان"), ("3 y", "`3` سنوات"), ("5 y", "`5` سنوات"), ("permanently", "دائمًا")), "a"),
 W(Q("donor with history of malaria deferred for:", "المتبرّع ذو قصّة ملاريا يُؤجَّل:",
   O(("3 y", "`3` سنوات"), ("2 y", "سنتان"), ("permanently", "دائمًا"), ("2 weeks", "أسبوعان")), "a"),
   "Three years after full recovery and the end of treatment, for someone who had the disease; a traveller to an endemic area who did not fall ill is deferred for twelve months.",
   "ثلاث سنوات بعد الشفاء التامّ وانتهاء العلاج لمن أصيب فعلًا، أمّا المسافر إلى منطقة موبوءة ولم يمرض فيُؤجَّل `12` شهرًا."),
 Q("donor who takes aspirin would be deferred for:", "المتبرّع الذي يتناول الأسبرين يُؤجَّل:",
   O(("3 days", "`3` أيّام"), ("28hrs", "`28` ساعة"), ("48hrs", "`48` ساعة"), ("1 months", "شهر واحد")), "c"),
 Q("Pretransfusion testing:", "فحوص ما قبل نقل الدم:",
   O(("Detect most errors in the ABO grouping", "تكشف معظم أخطاء تنميط `ABO`"), ("testing patient serum and donor rbc", "فحص مصل المريض مع كريات المتبرّع"), ("detect Ab that not detected in Ab screening", "تكشف أضدادًا لم يكشفها مسح الأضداد"), ("all the above", "جميع ما ذُكر")), "d"),
 W(Q("About AHG cross match:", "بخصوص التصالب بمضادّ الغلوبيولين البشري:",
   O(("detect IgA Ab & need incubation at 37c", "يكشف أضداد `IgA` ويحتاج حضنًا عند `37` °م"), ("detect IgG Ab and significant Ab", "يكشف أضداد `IgG` والأضداد المهمّة سريريًّا"), ("hemolysis mean ABO compatible between donor and patient", "الانحلال يعني توافق `ABO`"), ("not required in pretransfusion testing", "غير مطلوب في فحوص ما قبل النقل")), "b"),
   "The antihuman globulin phase detects the clinically significant IgG antibodies that do not agglutinate in saline. Haemolysis in any phase means incompatibility, not compatibility.",
   "طور مضادّ الغلوبيولين البشري يكشف أضداد `IgG` المهمّة سريريًّا التي لا تُحدث تلازنًا في المحلول الملحي. والانحلال في أيّ طور يعني عدم التوافق لا التوافق."),
 W(Q("Selection of donor unit:", "اختيار وحدة المتبرّع:",
   O(("give group specific ABO, if no available, give group o+", "تُعطى الفصيلة المطابقة، وإذا لم تتوفّر تُعطى `O+`"), ("Rh +ve can be used in emergency instead of RH -", "يمكن استعمال `Rh` موجب بدل السالب في الطوارئ"), ("ABO compatibility not important in transfusion", "توافق `ABO` غير مهمّ"), ("none of the above", "لا شيء ممّا سبق")), "a"),
   "⚠ The rule is group-specific first, and group O when it is not available — but the O unit should be O negative, especially for a girl or a woman of childbearing age, because an Rh-negative patient who receives Rh-positive blood may be sensitised.",
   "⚠ القاعدة: الفصيلة المطابقة أوّلًا، وعند عدم توفّرها تُعطى `O` — لكن يجب أن تكون `O` سالبة، خصوصًا للفتيات والنساء في سنّ الإنجاب، لأنّ المريضة السالبة قد تتحسّس إذا أُعطيت دمًا موجبًا."),
 Q("The function of immediate spin cross match is:", "وظيفة التصالب بالطرد الفوري هي:",
   O(("determine ABO compatibility between donor and patients", "تحديد توافق `ABO` بين المتبرّع والمريض"), ("need 37 c incubation", "يحتاج حضنًا عند `37` °م"), ("detect mostly IgG Ab", "يكشف غالبًا أضداد `IgG`"), ("detect IgA Ab", "يكشف أضداد `IgA`")), "a"),
 W(Q("donor with EVB deferred for:", "المتبرّع المصاب بفيروس إبشتاين–بار يُؤجَّل:",
   O(("3 y", "`3` سنوات"), ("1 months", "شهر واحد"), ("2 months", "شهران"), ("1 y", "سنة واحدة")), "b"),
   "⚠ Confirm this one with the lecturer. The general rule for infectious mononucleosis is to defer until the donor has fully recovered — many references say about one month, others six months; the paper offers neither clearly.",
   "⚠ تأكّد من هذا السؤال مع الأستاذة. القاعدة العامّة في داء وحيدات النوى العدوائي هي التأجيل حتى الشفاء التامّ، وكثير من المراجع تذكر نحو شهر وأخرى ستّة أشهر، والورقة لا تعرض أيًّا منهما بوضوح."),
 W(Q("Mild reaction after blood donation include:", "من التفاعلات الخفيفة بعد التبرّع:",
   O(("nausea & vomiting", "الغثيان والتقيّؤ"), ("convulsion", "الاختلاج"), ("loss of consciousness", "فقدان الوعي"), ("hyperventilation", "فرط التهوية")), "a"),
   "Mild: pallor, sweating, dizziness, nausea and vomiting. Moderate: a transient loss of consciousness and hyperventilation. Severe: convulsions and cardiac problems.",
   "الخفيف: الشحوب والتعرّق والدوخة والغثيان والتقيّؤ. والمتوسّط: فقدان وعي عابر وفرط تهوية. والشديد: الاختلاجات والمشاكل القلبية."),
 Q("moderat reaction include:", "من التفاعلات المتوسّطة:",
   O(("convulsion", "الاختلاج"), ("nausea only", "الغثيان فقط"), ("vomiting only", "التقيّؤ فقط"), ("transient loss of consiousness", "فقدان وعي عابر")), "d"),
 Q("2 wks is the period of deferrel for:", "أسبوعان هي مدّة التأجيل في حالة:",
   O(("mumps vaccination", "لقاح النكاف"), ("rubella vaccination", "لقاح الحصبة الألمانية"), ("malaria", "الملاريا"), ("EBV", "فيروس إبشتاين–بار")), "a"),
 Q("4wks is the period of deferrel for:", "أربعة أسابيع هي مدّة التأجيل في حالة:",
   O(("rubella vaccination", "لقاح الحصبة الألمانية"), ("mumps", "النكاف"), ("malaria", "الملاريا"), ("tooth extraction", "قلع السنّ")), "a"),
 W(Q("Donor with hypertention is:", "المتبرّع المصاب بارتفاع ضغط الدم:",
   O(("not accepted", "غير مقبول"), ("accepted", "مقبول"), ("deferred for 1 month", "يُؤجَّل شهرًا"), ("deferred for 2 y", "يُؤجَّل سنتين")), "b"),
   "Accepted as long as the pressure is controlled and within the donation limits — systolic 90–180 and diastolic 50–100 mmHg at the time of donation.",
   "مقبول ما دام الضغط مسيطَرًا عليه وضمن حدود التبرّع: الانقباضي `90–180` والانبساطي `50–100` ملم زئبق وقت التبرّع."),
 W(Q("Female with Hb 13 g/dl:", "أنثى بهيموغلوبين `13 g/dl`:",
   O(("accepted for donation", "مقبولة للتبرّع"), ("not accepted", "غير مقبولة"), ("should be at least Hb 14g/dl", "يجب ألّا يقلّ عن `14 g/dl`"), ("at least 16g/dl", "لا يقلّ عن `16 g/dl`")), "a"),
   "The minimum for a female donor is 12.5 g/dl, so 13 g/dl is accepted — compare with question 6.",
   "الحدّ الأدنى للأنثى `12.5 g/dl`، فـ`13 g/dl` مقبول — قارن بالسؤال 6."),
 Q("weight accepted for donation is:", "الوزن المقبول للتبرّع هو:",
   O(("at least 50kg", "`50` كغم فأكثر"), ("40kg", "`40` كغم"), ("70 kg", "`70` كغم"), ("60kg", "`60` كغم")), "a"),
]

Qs = {"title_en": "Blood Transfusion — Solved First Exam",
      "title_ar": "نقل الدم — الامتحان الأول محلولًا",
      "sub": "Solved", "answers_inline": True, "compact": True, "mcq_per_page": 5,
      "mcq_en": "Multiple-choice questions (with BIOS answers)",
      "mcq_ar": "أسئلة الاختيار من متعدّد (مع حلول بايوس)",
      "mcq": ltr_all(mcq), "tf": [], "traps": [], "important": []}
meta = dict(subject_en="Blood Transfusion", subject_ar="نقل الدم", short_ar="نقل الدم",
            instructor="د. غدير نوري", unit_en="First Exam", unit_ar="الامتحان الأول", unit_label="EXAM",
            unit_no="1", title_en="Solved First Exam — 2023–2024", title_ar="الامتحان الأول محلولًا — 2023–2024",
            kind="Theory — نظري", stage="The fourth stage — الرابعة",
            file_name="BIOS - نقل الدم - الامتحان الأول محلولًا")
d = "/home/user/-/bloodbank-first-exam"; os.makedirs(d, exist_ok=True)
json.dump({"meta": meta, "questions": Qs}, open(d + "/lecture.json", "w"), ensure_ascii=False, indent=1)
qs = [m for m in mcq if "answer" in m]
from collections import Counter
print("MCQ:", len(qs), dict(sorted(Counter(m["answer"] for m in qs).items())), "| notes:", sum(1 for m in qs if m.get("note_en")))

```
