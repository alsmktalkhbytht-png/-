"""Builds lecture.json for Clinical Biochemistry Lab 8 (LH, FSH and the Reproductive Hormones).
English text is copied verbatim from source/gonad.md (converted from the lecture PDF); Arabic is the translation."""
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def C(en, ar, **k): return dict(t="card", en=en, ar=ar, **k)
def L(le, la, en="", ar="", **k): return dict(t="card", en=en, ar=ar, list_en=le, list_ar=la, **k)
def SEC(en, ar): return dict(t="section", en=en, ar=ar)
def H2(en, ar): return dict(t="h2", en=en, ar=ar)
def N(en, ar, label=None):
    b = dict(t="note", en=en, ar=ar)
    if label: b["label"] = label
    return b
def T(head, rows, **k): return dict(t="table", head=head, rows=rows, **k)


# ------------------------------------------------------------------ lecture content
blocks = [
 SEC("Overview", "نظرة عامة"),
 L(["LH (luteinizing hormone) and FSH (follicle-stimulating hormone) are glycoprotein hormones called gonadotropins.",
    "Both are secreted by gonadotroph cells of the anterior pituitary.",
    "Each has an alpha subunit (shared with TSH and hCG) and a specific beta subunit that gives its activity.",
    "Secretion is pulsatile, so a single random sample may not reflect average levels."],
   ["الهرمون الملوتن (`LH`) والهرمون المحفِّز للجريب (`FSH`) هرمونان بروتينيان سكريان (`glycoprotein`) يُسمّيان الموجِّهات التناسلية (`gonadotropins`).",
    "يُفرزهما معًا الخلايا الموجِّهة للغدد التناسلية (`gonadotroph cells`) في الفص الأمامي للنخامية (`anterior pituitary`).",
    "لكلٍّ منهما وحدة ألفا (`alpha subunit`) مشتركة مع `TSH` و`hCG`، ووحدة بيتا (`beta subunit`) خاصة به تمنحه نشاطه.",
    "يكون الإفراز نبضيًّا (`pulsatile`)، لذلك قد لا تعكس عيّنة عشوائية واحدة المستويات المتوسطة."]),

 SEC("Regulation", "التنظيم"),
 C("Hypothalamus (GnRH, ------> Anterior pituitary (LH and FSH) ------> Gonads (testes or ovaries) -> Sex steroids and inhibin, which feed back negatively.",
   "الوطاء (`GnRH`، `------>` النخامية الأمامية (`LH` و`FSH`) `------>` الغدد التناسلية (الخصيتان أو المبيضان) `->` الستيرويدات الجنسية والإنهيبين (`inhibin`)، وهي تُحدث تثبيطًا راجعًا سلبيًّا."),
 L(["GnRH must be released in pulses. Continuous GnRH exposure switches off LH and FSH release.",
    "Hyperprolactinemia suppresses GnRH, causing low LH and FSH, infertility and amenorrhea."],
   ["يجب أن يُفرَز `GnRH` على شكل نبضات. والتعرّض المستمر لـ`GnRH` يوقف إفراز `LH` و`FSH`.",
    "فرط برولاكتين الدم (`Hyperprolactinemia`) يثبّط `GnRH`، مما يسبب انخفاض `LH` و`FSH` والعقم وانقطاع الطمث (`amenorrhea`)."]),

 SEC("Actions in Men", "التأثيرات عند الرجال"),
 T([["Hormone", "الهرمون"], ["Target cell", "الخلية المستهدفة"], ["Main effect", "التأثير الرئيس"]],
   [[["LH", "`LH`"], ["Leydig cells", "خلايا لايديغ (`Leydig cells`)"], ["Testosterone production", "إنتاج التستوستيرون"]],
    [["FSH", "`FSH`"], ["Sertoli cells", "خلايا سرتولي (`Sertoli cells`)"],
     ["Spermatogenesis; inhibin B production", "تكوين النطف (`Spermatogenesis`)؛ إنتاج الإنهيبين `B`"]]],
   mode="col", chunk=2, widths=["14%", "22%", "30%", "34%"]),
 L(["Testosterone gives negative feedback on LH (and GnRH).", "Inhibin B gives negative feedback on FSH."],
   ["يُحدث التستوستيرون تثبيطًا راجعًا سلبيًّا على `LH` (وعلى `GnRH`).", "يُحدث الإنهيبين `B` تثبيطًا راجعًا سلبيًّا على `FSH`."]),

 SEC("Actions in Women", "التأثيرات عند النساء"),
 L(["FSH: stimulates follicle growth and granulosa cell estradiol (E2) production.",
    "LH: stimulates theca cell androgens, triggers ovulation (mid-cycle LH surge) and maintains the corpus luteum, which makes progesterone.",
    "Low to moderate estradiol gives negative feedback. Sustained high estradiol before ovulation gives positive feedback, causing the LH surge.",
    "Progesterone and inhibin give negative feedback in the luteal phase."],
   ["`FSH`: يحفّز نموّ الجريب (`follicle`) وإنتاج الإستراديول (`E2`) من الخلايا الحبيبية (`granulosa cells`).",
    "`LH`: يحفّز إنتاج الأندروجينات من خلايا القراب (`theca cells`)، ويُحفّز الإباضة (`ovulation`) (ذروة `LH` في منتصف الدورة)، ويحافظ على الجسم الأصفر (`corpus luteum`) الذي يُنتج البروجسترون.",
    "يُحدث الإستراديول المنخفض إلى المعتدل تثبيطًا راجعًا سلبيًّا. أما الإستراديول المرتفع المستمر قبل الإباضة فيُحدث تغذية راجعة إيجابية، مما يسبب ذروة `LH`.",
    "يُحدث البروجسترون والإنهيبين تثبيطًا راجعًا سلبيًّا في الطور الأصفري (`luteal phase`)."]),
 H2("Menstrual cycle summary", "ملخص الدورة الطمثية"),
 T([["Phase", "الطور"], ["FSH", "`FSH`"], ["LH", "`LH`"], ["Estradiol", "الإستراديول"], ["Progesterone", "البروجسترون"]],
   [[["Follicular (days 1-13)", "الجريبي (الأيام `1-13`)"], ["Moderate, early rise", "متوسط، مع ارتفاع مبكر"], ["Low", "منخفض"], ["Rising", "في ارتفاع"], ["Low", "منخفض"]],
    [["Mid-cycle (ovulation)", "منتصف الدورة (الإباضة)"], ["Small peak", "ذروة صغيرة"], ["Sharp surge", "ارتفاع حاد"], ["Peak", "ذروة"], ["Starts to rise", "يبدأ بالارتفاع"]],
    [["Luteal (days 15-28)", "الأصفري (الأيام `15-28`)"], ["Low", "منخفض"], ["Low", "منخفض"], ["Second smaller rise", "ارتفاع ثانٍ أصغر"], ["High", "مرتفع"]],
    [["Postmenopause", "ما بعد انقطاع الطمث"], ["Very high", "مرتفع جدًّا"], ["High", "مرتفع"], ["Very low", "منخفض جدًّا"], ["Very low", "منخفض جدًّا"]]],
   mode="mirror", chunk=4, widths=["30%", "18%", "17%", "19%", "16%"]),

 SEC("Typical Reference Values (mIU/mL)", "القيم المرجعية الاعتيادية (`mIU/mL`)"),
 T([["Group", "المجموعة"], ["FSH", "`FSH`"], ["LH", "`LH`"]],
   [[["Adult men", "الرجال البالغون"], "1.5 - 12.4", "1.7 - 8.6"],
    [["Women, follicular", "النساء، الطور الجريبي"], "3.5 - 12.5", "2.4 - 12.6"],
    [["Women, mid-cycle", "النساء، منتصف الدورة"], "4.7 - 21.5", "14 - 95.6"],
    [["Women, luteal", "النساء، الطور الأصفري"], "1.7 - 7.7", "1.0 - 11.4"],
    [["Postmenopausal women", "النساء بعد انقطاع الطمث"], "25.8 - 134.8", "7.7 - 58.5"]], mode="col", chunk=5, widths=["32%", "20%", "20%", "28%"]),
 N("Ranges vary with method and kit. Always use the reference range given by your own laboratory.",
   "تختلف المدَيات باختلاف الطريقة والعُدّة (`kit`). استخدم دائمًا المدى المرجعي الذي يعتمده مختبرك."),

 SEC("Clinical Significance", "الأهمية السريرية"),
 T([["Condition", "الحالة"], ["FSH", "`FSH`"], ["LH", "`LH`"], ["Sex steroid", "الستيرويد الجنسي"], ["Comment", "التعليق"]],
   [[["Primary gonadal failure (e.g. Klinefelter's, Turner's, premature ovarian failure)",
      "الفشل الغدي التناسلي الأولي (مثل متلازمة كلاينفلتر (`Klinefelter's`)، ومتلازمة تيرنر (`Turner's`)، والفشل المبيضي المبكر)"],
     ["High", "مرتفع"], ["High", "مرتفع"], ["Low", "منخفض"], ["Loss of negative feedback", "فقدان التثبيط الراجع السلبي"]],
    [["Menopause", "انقطاع الطمث"], ["High", "مرتفع"], ["High", "مرتفع"], ["Low E2", "`E2` منخفض"],
     ["FSH rises first and is the best marker", "يرتفع `FSH` أولًا وهو أفضل مؤشر"]],
    [["Hypogonadotropic hypogonadism (pituitary or hypothalamic disease, Kallmann's)",
      "قصور الغدد التناسلية بنقص الموجِّهات (`Hypogonadotropic hypogonadism`) (مرض النخامية أو الوطاء، متلازمة كالمان (`Kallmann's`))"],
     ["Low", "منخفض"], ["Low", "منخفض"], ["Low", "منخفض"], ["Also check prolactin, TSH and cortisol", "افحص أيضًا البرولاكتين و`TSH` والكورتيزول"]],
    [["Hyperprolactinemia", "فرط برولاكتين الدم"], ["Low", "منخفض"], ["Low", "منخفض"], ["Low", "منخفض"],
     ["Prolactin suppresses GnRH", "يثبّط البرولاكتين `GnRH`"]],
    [["PCOS", "متلازمة تكيّس المبايض (`PCOS`)"], ["Normal", "طبيعي"], ["Raised, LH:FSH ratio often above 2", "مرتفع، ونسبة `LH:FSH` غالبًا أعلى من 2"],
     ["Raised androgens", "أندروجينات مرتفعة"], ["Anovulation; ratio is supportive, not diagnostic", "انعدام الإباضة؛ النسبة داعمة وليست تشخيصية"]],
    [["Delayed puberty", "البلوغ المتأخر"], ["Low or normal", "منخفض أو طبيعي"], ["Low or normal", "منخفض أو طبيعي"], ["Low", "منخفض"],
     ["Constitutional delay or hypogonadotropic cause", "تأخّر دستوري أو سبب ناجم عن نقص الموجِّهات"]],
    [["Male infertility", "العقم عند الذكور"], ["High if testicular damage", "مرتفع إذا وُجد تلف خصوي"], ["Normal or high", "طبيعي أو مرتفع"],
     ["Testosterone normal or low", "التستوستيرون طبيعي أو منخفض"], ["High FSH suggests spermatogenic failure", "يشير ارتفاع `FSH` إلى فشل تكوين النطف"]]],
   mode="mirror", chunk=3, widths=["30%", "14%", "17%", "16%", "23%"]),

 SEC("Practical: LH or FSH by ELISA", "العملي: قياس `LH` أو `FSH` بطريقة إليزا"),
 C(["**Principle:** solid-phase sandwich ELISA.",
    "Wells are coated with a monoclonal antibody against one site on the hormone.",
    "The sample hormone binds it, then an enzyme (HRP)-labelled antibody against a second site binds to form a sandwich.",
    "The colour produced is proportional to the hormone concentration."],
   ["**المبدأ:** إليزا ساندويتش على طور صلب (`solid-phase sandwich ELISA`).",
    "تُغلَّف الحفر (`Wells`) بجسم مضاد وحيد النسيلة (`monoclonal antibody`) موجَّه ضد موقع واحد على الهرمون.",
    "يرتبط به هرمون العيّنة، ثم يرتبط جسم مضاد موسوم بإنزيم (`HRP`) موجَّه ضد موقع ثانٍ، فيتكوّن ما يشبه الساندويتش.",
    "ويتناسب اللون الناتج طرديًّا مع تركيز الهرمون."]),
 C(["**Specimen:** serum, free from haemolysis, lipaemia and turbidity.",
    "In women, record the cycle day (baseline FSH is usually taken on days 2 to 5).",
    "Store at 2-8 C for short periods, otherwise frozen."],
   ["**العيّنة:** مصل (`serum`) خالٍ من انحلال الدم (`haemolysis`) ومن الدهنية (`lipaemia`) ومن التعكّر (`turbidity`).",
    "تُسجَّل عند النساء يوم الدورة (يؤخذ `FSH` القاعدي عادةً في الأيام من 2 إلى 5).",
    "تُحفظ عند `2-8 C` لفترات قصيرة، وإلا فتُجمَّد."]),
 L(["Bring reagents and samples to room temperature.",
    "Dispense standards, controls and samples into the coated wells.",
    "Add the enzyme conjugate and mix well.",
    "Incubate at room temperature (usually 30 to 60 minutes).",
    "Wash the wells 5 times with distilled water and blot dry.",
    "Add TMB substrate and incubate 10 to 20 minutes, protected from light.",
    "Add stop solution; blue changes to yellow.",
    "Read absorbance at 450 nm within 15 minutes.",
    "Plot the standard curve and read the sample concentrations from it."],
   ["أحضر الكواشف والعيّنات إلى درجة حرارة الغرفة.",
    "وزّع المعايير (`standards`) والضوابط (`controls`) والعيّنات في الحفر المغلَّفة.",
    "أضف المقرون الإنزيمي (`enzyme conjugate`) وامزج جيدًا.",
    "احضن (`Incubate`) في درجة حرارة الغرفة (عادةً من 30 إلى 60 دقيقة).",
    "اغسل الحفر 5 مرات بالماء المقطّر وجفّفها بالتنشيف.",
    "أضف ركيزة `TMB` واحضن من 10 إلى 20 دقيقة مع الحماية من الضوء.",
    "أضف محلول الإيقاف؛ يتحوّل اللون الأزرق إلى الأصفر.",
    "اقرأ الامتصاصية (`absorbance`) عند 450 نانومتر خلال 15 دقيقة.",
    "ارسم المنحنى القياسي واقرأ تراكيز العيّنات منه."],
   en="**Procedure** (volumes and times vary by kit; follow the insert):",
   ar="**طريقة العمل** (تختلف الأحجام والأوقات باختلاف العُدّة؛ اتبع النشرة المرفقة):"),
 L(["Run a standard curve and control samples with every batch.",
    "Mix thoroughly, avoid tap water in washing and avoid residual droplets in the wells.",
    "Very high LH, FSH or hCG levels can cross-react, since they share the alpha subunit.",
    "Interpret with the clinical picture, cycle day and other hormones (testosterone, estradiol, progesterone, prolactin)."],
   ["شغِّل منحنى قياسيًّا وعيّنات ضابطة مع كل دفعة.",
    "امزج جيدًا، وتجنّب ماء الحنفية في الغسل، وتجنّب بقاء القطيرات في الحفر.",
    "قد تحدث تفاعلات متصالبة (`cross-react`) عند المستويات العالية جدًّا من `LH` أو `FSH` أو `hCG`، لأنها تشترك في وحدة ألفا.",
    "فسِّر النتيجة مع الصورة السريرية ويوم الدورة والهرمونات الأخرى (التستوستيرون والإستراديول والبروجسترون والبرولاكتين)."],
   en="**Quality control and pitfalls:**", ar="**ضبط الجودة والمزالق:**"),

 SEC("Key Points", "النقاط الرئيسة"),
 L(["LH and FSH are made by the anterior pituitary under pulsatile GnRH control.",
    "Men: LH acts on Leydig cells (testosterone); FSH acts on Sertoli cells (sperm and inhibin B).",
    "Women: FSH grows the follicle; the LH surge triggers ovulation; the corpus luteum makes progesterone.",
    "High FSH and LH with low sex steroids means a gonadal problem; low FSH and LH with low steroids means a pituitary or hypothalamic problem.",
    "FSH is the key marker for menopause; a raised LH:FSH ratio supports PCOS."],
   ["يُصنَع `LH` و`FSH` في النخامية الأمامية تحت سيطرة `GnRH` النبضي.",
    "الرجال: يؤثر `LH` في خلايا لايديغ (التستوستيرون)؛ ويؤثر `FSH` في خلايا سرتولي (النطف والإنهيبين `B`).",
    "النساء: ينمّي `FSH` الجريب؛ وتُحفّز ذروة `LH` الإباضة؛ ويُنتج الجسم الأصفر البروجسترون.",
    "ارتفاع `FSH` و`LH` مع انخفاض الستيرويدات الجنسية يعني مشكلة في الغدد التناسلية؛ وانخفاض `FSH` و`LH` مع انخفاض الستيرويدات يعني مشكلة في النخامية أو الوطاء.",
    "`FSH` هو المؤشر الرئيس لانقطاع الطمث؛ وارتفاع نسبة `LH:FSH` يدعم تشخيص `PCOS`."]),
]

# ------------------------------------------------------------------ questions (built only from the lecture text)
def Q(en, ar, correct, wrong, idx):
    """correct/wrong are (en, ar) pairs; the correct one is placed at position idx % 4 so answers stay balanced."""
    opts = list(wrong); pos = idx % 4; opts.insert(pos, correct)
    return dict(en=en, ar=ar, options=[list(o) for o in opts], answer="abcd"[pos])


RAW = [
 ("LH and FSH are glycoprotein hormones called:", "الهرمون الملوتن `LH` والهرمون المحفِّز للجريب `FSH` هرمونان بروتينيان سكريان يُسمّيان:",
  ("Gonadotropins", "الموجِّهات التناسلية"), [("Sex steroids", "الستيرويدات الجنسية"), ("Inhibins", "الإنهيبينات"), ("Androgens", "الأندروجينات")]),
 ("LH and FSH are secreted by:", "يُفرز `LH` و`FSH`:",
  ("Gonadotroph cells of the anterior pituitary", "الخلايا الموجِّهة للغدد التناسلية في النخامية الأمامية"),
  [("Granulosa cells", "الخلايا الحبيبية"), ("Leydig cells", "خلايا لايديغ"), ("Sertoli cells", "خلايا سرتولي")]),
 ("The alpha subunit of LH and FSH is shared with:", "وحدة ألفا في `LH` و`FSH` مشتركة مع:",
  ("TSH and hCG", "`TSH` و`hCG`"), [("Prolactin and inhibin", "البرولاكتين والإنهيبين"), ("Testosterone and estradiol", "التستوستيرون والإستراديول"), ("GnRH and prolactin", "`GnRH` والبرولاكتين")]),
 ("Continuous GnRH exposure:", "التعرّض المستمر لـ`GnRH`:",
  ("Switches off LH and FSH release", "يوقف إفراز `LH` و`FSH`"),
  [("Increases LH and FSH release", "يزيد إفراز `LH` و`FSH`"), ("Causes the LH surge", "يسبب ذروة `LH`"), ("Produces inhibin B", "يُنتج الإنهيبين `B`")]),
 ("Hyperprolactinemia causes:", "فرط برولاكتين الدم يسبب:",
  ("Low LH and FSH, infertility and amenorrhea", "انخفاض `LH` و`FSH` والعقم وانقطاع الطمث"),
  [("High LH and FSH", "ارتفاع `LH` و`FSH`"), ("Normal LH and high FSH", "`LH` طبيعي و`FSH` مرتفع"), ("High testosterone", "ارتفاع التستوستيرون")]),
 ("In men, LH acts on:", "عند الرجال يؤثر `LH` في:",
  ("Leydig cells", "خلايا لايديغ"), [("Sertoli cells", "خلايا سرتولي"), ("Granulosa cells", "الخلايا الحبيبية"), ("Theca cells", "خلايا القراب")]),
 ("Inhibin B gives negative feedback on:", "يُحدث الإنهيبين `B` تثبيطًا راجعًا سلبيًّا على:",
  ("FSH", "`FSH`"), [("LH", "`LH`"), ("Testosterone", "التستوستيرون"), ("Estradiol", "الإستراديول")]),
 ("In women, FSH stimulates:", "عند النساء يحفّز `FSH`:",
  ("Follicle growth and granulosa cell estradiol (E2) production", "نموّ الجريب وإنتاج الإستراديول (`E2`) من الخلايا الحبيبية"),
  [("Theca cell androgens", "أندروجينات خلايا القراب"), ("Progesterone production by the corpus luteum", "إنتاج البروجسترون من الجسم الأصفر"), ("Ovulation", "الإباضة")]),
 ("Which hormone triggers ovulation (mid-cycle surge)?", "أي هرمون يُحفّز الإباضة (ذروة منتصف الدورة)؟",
  ("LH", "`LH`"), [("FSH", "`FSH`"), ("Progesterone", "البروجسترون"), ("Inhibin", "الإنهيبين")]),
 ("Sustained high estradiol before ovulation gives:", "الإستراديول المرتفع المستمر قبل الإباضة يُحدث:",
  ("Positive feedback, causing the LH surge", "تغذية راجعة إيجابية تسبب ذروة `LH`"),
  [("Negative feedback", "تثبيطًا راجعًا سلبيًّا"), ("No feedback", "لا تغذية راجعة"), ("A fall in LH to very low levels", "انخفاض `LH` إلى مستويات منخفضة جدًّا")]),
 ("In the luteal phase, negative feedback is given by:", "في الطور الأصفري يُحدث التثبيط الراجع السلبي:",
  ("Progesterone and inhibin", "البروجسترون والإنهيبين"), [("Testosterone and inhibin B", "التستوستيرون والإنهيبين `B`"), ("LH and FSH", "`LH` و`FSH`"), ("GnRH and prolactin", "`GnRH` والبرولاكتين")]),
 ("Progesterone is high in which phase?", "في أي طور يكون البروجسترون مرتفعًا؟",
  ("Luteal (days 15-28)", "الأصفري (الأيام `15-28`)"), [("Follicular (days 1-13)", "الجريبي (الأيام `1-13`)"), ("Postmenopause", "ما بعد انقطاع الطمث"), ("Mid-cycle (ovulation) only", "منتصف الدورة (الإباضة) فقط")]),
 ("In postmenopause the pattern is:", "النمط في ما بعد انقطاع الطمث هو:",
  ("Very high FSH, high LH, very low estradiol", "`FSH` مرتفع جدًّا و`LH` مرتفع والإستراديول منخفض جدًّا"),
  [("Low FSH and low LH", "`FSH` منخفض و`LH` منخفض"), ("High estradiol and high progesterone", "إستراديول مرتفع وبروجسترون مرتفع"), ("Normal FSH and normal LH", "`FSH` طبيعي و`LH` طبيعي")]),
 ("The specimen for LH or FSH ELISA is:", "العيّنة المستعملة في إليزا `LH` أو `FSH` هي:",
  ("Serum free from haemolysis, lipaemia and turbidity", "مصل خالٍ من انحلال الدم والدهنية والتعكّر"),
  [("Haemolysed serum", "مصل منحل"), ("Lipaemic serum", "مصل دهني"), ("Turbid serum", "مصل متعكّر")]),
 ("In the ELISA, the colour produced is:", "في إليزا، اللون الناتج:",
  ("Proportional to the hormone concentration", "يتناسب طرديًّا مع تركيز الهرمون"),
  [("Inversely proportional to the hormone concentration", "يتناسب عكسيًّا مع تركيز الهرمون"), ("Independent of the hormone concentration", "لا يعتمد على تركيز الهرمون"), ("Proportional to the incubation temperature only", "يتناسب مع درجة حرارة الحضن فقط")]),
 ("After adding the stop solution the colour changes:", "بعد إضافة محلول الإيقاف يتغيّر اللون:",
  ("From blue to yellow", "من الأزرق إلى الأصفر"), [("From yellow to blue", "من الأصفر إلى الأزرق"), ("From red to colourless", "من الأحمر إلى عديم اللون"), ("It does not change", "لا يتغيّر")]),
 ("Primary gonadal failure shows:", "الفشل الغدي التناسلي الأولي يُظهر:",
  ("High FSH, high LH and low sex steroid", "`FSH` مرتفع و`LH` مرتفع وستيرويد جنسي منخفض"),
  [("Low FSH, low LH and low sex steroid", "`FSH` منخفض و`LH` منخفض وستيرويد جنسي منخفض"), ("Normal FSH and raised LH", "`FSH` طبيعي و`LH` مرتفع"), ("High FSH and low LH", "`FSH` مرتفع و`LH` منخفض")]),
 ("A raised LH:FSH ratio (often above 2) supports:", "ارتفاع نسبة `LH:FSH` (غالبًا أعلى من 2) يدعم:",
  ("PCOS", "`PCOS`"), [("Menopause", "انقطاع الطمث"), ("Hyperprolactinemia", "فرط برولاكتين الدم"), ("Delayed puberty", "البلوغ المتأخر")]),
 ("Low FSH, low LH and low steroids mean a problem in:", "انخفاض `FSH` و`LH` مع انخفاض الستيرويدات يعني مشكلة في:",
  ("The pituitary or hypothalamus", "النخامية أو الوطاء"), [("The gonads", "الغدد التناسلية"), ("The Leydig cells only", "خلايا لايديغ فقط"), ("The corpus luteum only", "الجسم الأصفر فقط")]),
 ("In hypogonadotropic hypogonadism, also check:", "في قصور الغدد التناسلية بنقص الموجِّهات افحص أيضًا:",
  ("Prolactin, TSH and cortisol", "البرولاكتين و`TSH` والكورتيزول"), [("Inhibin only", "الإنهيبين فقط"), ("Testosterone only", "التستوستيرون فقط"), ("hCG only", "`hCG` فقط")]),
]
mcq = [{"topic_en": "Overview and Regulation", "topic_ar": "نظرة عامة والتنظيم"}]
for i, (e, a, c, w) in enumerate(RAW):
    mcq.append(Q(e, a, c, w, i))

tf = [
 dict(en="LH and FSH are secreted by the anterior pituitary.", ar="يُفرَز `LH` و`FSH` من النخامية الأمامية.", answer="T"),
 dict(en="Continuous GnRH exposure increases LH and FSH release.", ar="التعرّض المستمر لـ`GnRH` يزيد إفراز `LH` و`FSH`.", answer="F"),
 dict(en="In men, LH acts on Sertoli cells.", ar="عند الرجال يؤثر `LH` في خلايا سرتولي.", answer="F"),
 dict(en="Inhibin B gives negative feedback on FSH.", ar="يُحدث الإنهيبين `B` تثبيطًا راجعًا سلبيًّا على `FSH`.", answer="T"),
 dict(en="Sustained high estradiol before ovulation causes the LH surge.", ar="الإستراديول المرتفع المستمر قبل الإباضة يسبب ذروة `LH`.", answer="T"),
 dict(en="Progesterone is high in the follicular phase.", ar="يكون البروجسترون مرتفعًا في الطور الجريبي.", answer="F"),
 dict(en="In postmenopause, FSH is very high and estradiol is very low.", ar="في ما بعد انقطاع الطمث يكون `FSH` مرتفعًا جدًّا والإستراديول منخفضًا جدًّا.", answer="T"),
 dict(en="Hyperprolactinemia causes high LH and FSH.", ar="فرط برولاكتين الدم يسبب ارتفاع `LH` و`FSH`.", answer="F"),
 dict(en="Baseline FSH in women is usually taken on days 2 to 5 of the cycle.", ar="يؤخذ `FSH` القاعدي عند النساء عادةً في الأيام من 2 إلى 5 من الدورة.", answer="T"),
 dict(en="The same reference range applies to every method and kit.", ar="ينطبق المدى المرجعي نفسه على كل طريقة وعُدّة.", answer="F"),
]

traps = [
 dict(en="In men, FSH acts on Leydig cells to make testosterone.", ar="عند الرجال يؤثر `FSH` في خلايا لايديغ لإنتاج التستوستيرون.",
      answer_en="No. LH acts on Leydig cells (testosterone production); FSH acts on Sertoli cells (spermatogenesis; inhibin B production).",
      answer_ar="لا. يؤثر `LH` في خلايا لايديغ (إنتاج التستوستيرون)؛ ويؤثر `FSH` في خلايا سرتولي (تكوين النطف؛ إنتاج الإنهيبين `B`)."),
 dict(en="Giving GnRH continuously strongly raises LH and FSH.", ar="إعطاء `GnRH` بصورة مستمرة يرفع `LH` و`FSH` رفعًا كبيرًا.",
      answer_en="No. GnRH must be released in pulses. Continuous GnRH exposure switches off LH and FSH release.",
      answer_ar="لا. يجب أن يُفرَز `GnRH` على شكل نبضات. والتعرّض المستمر لـ`GnRH` يوقف إفراز `LH` و`FSH`."),
 dict(en="A raised LH:FSH ratio is diagnostic of PCOS.", ar="ارتفاع نسبة `LH:FSH` تشخيصي لـ`PCOS`.",
      answer_en="No. In PCOS: anovulation; ratio is supportive, not diagnostic.",
      answer_ar="لا. في `PCOS`: انعدام الإباضة؛ النسبة داعمة وليست تشخيصية."),
 dict(en="High FSH and LH with low sex steroids means a pituitary problem.", ar="ارتفاع `FSH` و`LH` مع انخفاض الستيرويدات الجنسية يعني مشكلة في النخامية.",
      answer_en="No. High FSH and LH with low sex steroids means a gonadal problem; low FSH and LH with low steroids means a pituitary or hypothalamic problem.",
      answer_ar="لا. ارتفاع `FSH` و`LH` مع انخفاض الستيرويدات الجنسية يعني مشكلة في الغدد التناسلية؛ وانخفاض `FSH` و`LH` مع انخفاض الستيرويدات يعني مشكلة في النخامية أو الوطاء."),
 dict(en="A single random sample always reflects the average LH and FSH levels.", ar="العيّنة العشوائية الواحدة تعكس دائمًا مستويات `LH` و`FSH` المتوسطة.",
      answer_en="No. Secretion is pulsatile, so a single random sample may not reflect average levels.",
      answer_ar="لا. يكون الإفراز نبضيًّا، لذلك قد لا تعكس عيّنة عشوائية واحدة المستويات المتوسطة."),
]

important = [
 dict(en="Describe the regulation of LH and FSH secretion.", ar="صِف تنظيم إفراز `LH` و`FSH`.",
      answer_en=["Hypothalamus (GnRH, ------> Anterior pituitary (LH and FSH) ------> Gonads (testes or ovaries) -> Sex steroids and inhibin, which feed back negatively.",
                 "GnRH must be released in pulses. Continuous GnRH exposure switches off LH and FSH release.",
                 "Hyperprolactinemia suppresses GnRH, causing low LH and FSH, infertility and amenorrhea."],
      answer_ar=["الوطاء (`GnRH`، `------>` النخامية الأمامية (`LH` و`FSH`) `------>` الغدد التناسلية (الخصيتان أو المبيضان) `->` الستيرويدات الجنسية والإنهيبين، وهي تُحدث تثبيطًا راجعًا سلبيًّا.",
                 "يجب أن يُفرَز `GnRH` على شكل نبضات. والتعرّض المستمر لـ`GnRH` يوقف إفراز `LH` و`FSH`.",
                 "فرط برولاكتين الدم يثبّط `GnRH`، مما يسبب انخفاض `LH` و`FSH` والعقم وانقطاع الطمث."]),
 dict(en="Compare the actions of LH and FSH in men.", ar="قارن بين تأثيرَي `LH` و`FSH` عند الرجال.",
      answer_en=["LH: Leydig cells; testosterone production. FSH: Sertoli cells; spermatogenesis; inhibin B production.",
                 "Testosterone gives negative feedback on LH (and GnRH). Inhibin B gives negative feedback on FSH."],
      answer_ar=["`LH`: خلايا لايديغ؛ إنتاج التستوستيرون. `FSH`: خلايا سرتولي؛ تكوين النطف؛ إنتاج الإنهيبين `B`.",
                 "يُحدث التستوستيرون تثبيطًا راجعًا سلبيًّا على `LH` (وعلى `GnRH`). ويُحدث الإنهيبين `B` تثبيطًا راجعًا سلبيًّا على `FSH`."]),
 dict(en="Describe the actions of LH and FSH in women and the feedback in the cycle.", ar="صِف تأثيرَي `LH` و`FSH` عند النساء والتغذية الراجعة في الدورة.",
      answer_en=["FSH: stimulates follicle growth and granulosa cell estradiol (E2) production.",
                 "LH: stimulates theca cell androgens, triggers ovulation (mid-cycle LH surge) and maintains the corpus luteum, which makes progesterone.",
                 "Low to moderate estradiol gives negative feedback. Sustained high estradiol before ovulation gives positive feedback, causing the LH surge.",
                 "Progesterone and inhibin give negative feedback in the luteal phase."],
      answer_ar=["`FSH`: يحفّز نموّ الجريب وإنتاج الإستراديول (`E2`) من الخلايا الحبيبية.",
                 "`LH`: يحفّز إنتاج الأندروجينات من خلايا القراب، ويُحفّز الإباضة (ذروة `LH` في منتصف الدورة)، ويحافظ على الجسم الأصفر الذي يُنتج البروجسترون.",
                 "يُحدث الإستراديول المنخفض إلى المعتدل تثبيطًا راجعًا سلبيًّا. أما الإستراديول المرتفع المستمر قبل الإباضة فيُحدث تغذية راجعة إيجابية، مما يسبب ذروة `LH`.",
                 "يُحدث البروجسترون والإنهيبين تثبيطًا راجعًا سلبيًّا في الطور الأصفري."]),
 dict(en="Explain the principle and the procedure of LH or FSH by ELISA.", ar="اشرح مبدأ قياس `LH` أو `FSH` بإليزا وطريقة العمل.",
      answer_en=["Principle: solid-phase sandwich ELISA. Wells are coated with a monoclonal antibody against one site on the hormone. The sample hormone binds it, then an enzyme (HRP)-labelled antibody against a second site binds to form a sandwich. The colour produced is proportional to the hormone concentration.",
                 "Bring reagents and samples to room temperature. Dispense standards, controls and samples into the coated wells. Add the enzyme conjugate and mix well. Incubate at room temperature (usually 30 to 60 minutes). Wash the wells 5 times with distilled water and blot dry. Add TMB substrate and incubate 10 to 20 minutes, protected from light. Add stop solution; blue changes to yellow. Read absorbance at 450 nm within 15 minutes. Plot the standard curve and read the sample concentrations from it."],
      answer_ar=["**المبدأ:** إليزا ساندويتش على طور صلب. تُغلَّف الحفر بجسم مضاد وحيد النسيلة موجَّه ضد موقع واحد على الهرمون. يرتبط به هرمون العيّنة، ثم يرتبط جسم مضاد موسوم بإنزيم (`HRP`) موجَّه ضد موقع ثانٍ، فيتكوّن ما يشبه الساندويتش. ويتناسب اللون الناتج طرديًّا مع تركيز الهرمون.",
                 "أحضر الكواشف والعيّنات إلى درجة حرارة الغرفة. وزّع المعايير والضوابط والعيّنات في الحفر المغلَّفة. أضف المقرون الإنزيمي وامزج جيدًا. احضن في درجة حرارة الغرفة (عادةً من 30 إلى 60 دقيقة). اغسل الحفر 5 مرات بالماء المقطّر وجفّفها بالتنشيف. أضف ركيزة `TMB` واحضن من 10 إلى 20 دقيقة مع الحماية من الضوء. أضف محلول الإيقاف؛ يتحوّل اللون الأزرق إلى الأصفر. اقرأ الامتصاصية عند 450 نانومتر خلال 15 دقيقة. ارسم المنحنى القياسي واقرأ تراكيز العيّنات منه."]),
 dict(en="How are FSH and LH interpreted in gonadal and pituitary or hypothalamic problems?", ar="كيف تُفسَّر نتائج `FSH` و`LH` في مشاكل الغدد التناسلية ومشاكل النخامية أو الوطاء؟",
      answer_en=["High FSH and LH with low sex steroids means a gonadal problem; low FSH and LH with low steroids means a pituitary or hypothalamic problem.",
                 "FSH is the key marker for menopause; a raised LH:FSH ratio supports PCOS."],
      answer_ar=["ارتفاع `FSH` و`LH` مع انخفاض الستيرويدات الجنسية يعني مشكلة في الغدد التناسلية؛ وانخفاض `FSH` و`LH` مع انخفاض الستيرويدات يعني مشكلة في النخامية أو الوطاء.",
                 "`FSH` هو المؤشر الرئيس لانقطاع الطمث؛ وارتفاع نسبة `LH:FSH` يدعم تشخيص `PCOS`."]),
]

meta = dict(subject_en="Clinical Biochemistry", subject_ar="الكيمياء الحياتية السريرية", short_ar="كيمياء حياتية سريرية",
            unit_en="Lab 8", unit_ar="العملي 8", unit_label="LAB", unit_no="8",
            title_en="LH, FSH and the Reproductive Hormones", title_ar="الهرمون الملوتن والهرمون المحفِّز للجريب والهرمونات التناسلية",
            kind="Practical — عملي", stage="The third stage — الثالثة", instructor="م.م. نور إبراهيم جليل")

qs = [q for q in mcq if "answer" in q]
print(len(qs), dict(Counter(q["answer"] for q in qs)), len(tf), len(traps), len(important))
(HERE / "lecture.json").write_text(json.dumps({"meta": meta, "blocks": blocks,
    "questions": {"mcq": mcq, "tf": tf, "traps": traps, "important": important}}, ensure_ascii=False, indent=1))
