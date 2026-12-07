---
source: BIOS-Obsidian/tools/scripts/gen5b/g5b.py
handouts: [genetics-lab5-epistatic-interactions]
saved: 2026-12-07
tags: [bios, code]
---
# g5b.py — وراثة عملي 5 (التداخلات فوق الجينية): ملزمة كاملة + أسئلة مدمجة

```python
import json, os, re, sys
# Human Genetics practical, lab 5 — "Epistatic interactions" (Word file, header "Human genetic lab. 5 /
# Noor. M. Fadhil. Stage 3"), no figures, one summary table. Third stage → blush, questions merged.
# Source 2026-12-07. Strict-content rules: English verbatim, nothing added from outside the lecture,
# no invented tables or diagrams; the source's slips stay in the English and are explained in BIOS notes.
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..")); from bidi import ltr_all
sys.path.insert(0, os.path.join(HERE, "..", "bac")); from bal import balance

def C(en, ar, **k): return dict(t="card", en=en, ar=ar, **k)
def SEC(en, ar): return dict(t="section", en=en, ar=ar)
def L(le, la, en="", ar="", **k): return dict(t="card", en=en, ar=ar, list_en=le, list_ar=la, **k)
def N(en, ar): return dict(t="note", en=en, ar=ar, label=["BIOS note", "ملاحظة بايوس"])
def Q(en, ar, opts, ans, **k): return dict(en=en, ar=ar, options=[list(o) for o in opts], answer=ans, **k)
def TF(en, ar, a): return dict(en=en, ar=ar, answer="T" if a is True else "F" if a is False else a)
def TR(en, ar, ae, aa): return dict(en=en, ar=ar, answer_en=ae, answer_ar=aa)
IM = TR
O = lambda *o: list(o)

# Keep a short Latin/number run inside Arabic on one line: "9 : 3 : 4" → "9:3:4" and the
# remaining spaces → NBSP, so a ratio or a genotype pair like "Ii Bb" never breaks across lines.
NB = " "
def tight(s):
    def f(m):
        r = m.group(1)
        if len(r) <= 16 and re.fullmatch(r"[A-Za-z0-9 :×+()\-/.]+", r):
            r = re.sub(r"\s*:\s*", ":", r).replace(" ", NB)
        return "`" + r + "`"
    return re.sub(r"`([^`]*)`", f, s)
def tighten(o):
    if isinstance(o, str): return tight(o)
    if isinstance(o, list): return [tighten(x) for x in o]
    if isinstance(o, dict): return {k: tighten(v) for k, v in o.items()}
    return o

blocks = [
 N("The header of this lecture reads **“Human genetic — lab. 5”** and names **Noor. M. Fadhil**. The subject also has another **lab 5 — Multiple Alleles** from د. فردوس عثمان, already in this series. Each is kept with the number its own source gives it, so the two lab-5 handouts are separate files.",
   "رأس هذه المحاضرة مكتوب فيه «`Human genetic — lab. 5`» وباسم **`Noor. M. Fadhil`**. وفي المادة نفسها **عملي 5 آخر — الأليلات المتعدّدة** للدكتورة فردوس عثمان، وهو موجود أصلًا في السلسلة. وكلّ محاضرة بقيت برقمها كما في مصدرها، فصار عندنا ملزمتان للعملي الخامس منفصلتان."),

 SEC("Epistatic interactions", "التداخلات فوق الجينية (التفوّق الجيني)"),
 C("When in dihybrid crosses, the epistatic interactions occur between two genes, less than four phenotypes appear in F2. Such bigenic (two genes) epistatic interactions may be of following six types:",
   "عندما تحدث **التداخلات فوق الجينية** بين جينين في **التهجين ثنائي الصفة**، يظهر في الجيل `F2` **أقلّ من أربعة طُرُز ظاهرية**. وهذه التداخلات **ثنائية الجين** تكون على **ستّة أنواع**:"),

 SEC("1- Dominant Epistasis (12:3:1)", "1- التفوّق السائد (`12:3:1`)"),
 C("When out of two genes, the dominant allele (e.g., A) of one gene masked the activity of alleles of another gene (e.g., B) and expressed itself phenotypically, then A gene locus is said to be epistatic to the B gene locus. Because, the dominant allele A can express itself only in the presence of either B or b allele, therefore, such type of epistasis is termed as dominant epistasis.",
   "إذا كان **الأليل السائد** لأحد الجينين (مثل `A`) **يحجب** فعل أليلات الجين الآخر (مثل `B`) ويُعبّر عن نفسه ظاهريًّا، قيل إنّ موقع الجين `A` **متفوّق** على موقع الجين `B`. ولأنّ الأليل السائد `A` يستطيع التعبير عن نفسه في وجود الأليل `B` أو `b` على حدّ سواء، سُمّي هذا النوع **التفوّق السائد**."),
 C("The alleles of hypostatic locus or gene B will be able to express themselves phenotypically only when gene locus A may contain two recessive alleles (aa). Thus, the genotype AA BB or Aa Bb and AA bb or Aa bb produce the same phenotype whereas the genotype aa BB or aa Bb and aa bb produce two additional phenotypes. The dominant epistasis modifies the classical ratio of 9: 3: 3: 1 into 12: 3: 1 ratio.",
   "ولا تستطيع أليلات **الموقع الخاضع** (الجين `B`) التعبير عن نفسها ظاهريًّا إلّا عندما يحمل الموقع `A` **أليلين متنحّيين** (`aa`). وعليه فإنّ الطُّرُز `AA BB` أو `Aa Bb` و`AA bb` أو `Aa bb` تُعطي **الطراز الظاهري نفسه**، بينما يُعطي الطرازان `aa BB` أو `aa Bb` و`aa bb` **طرازين ظاهريين إضافيين**. وهكذا يحوّل التفوّق السائد النسبة التقليدية `9 : 3 : 3 : 1` إلى النسبة `12 : 3 : 1`."),
 C("**Example**: Coat colors of dogs depend upon the action of at least two genes. At one locus a dominant epistatic inhibitor of coat color pigment (I-) prevents the expression of color alleles at another independently assorting locus, producing white coat color. When the recessive condition exists at the inhibitor locus (ii), the alleles of the hypostatic locus may be expressed, iiB- producing black and iibb producing brown. When dihybrid white dogs are mated together, determine (a) the phenotypic proportions expected in the progeny, (b) the chance of choosing, from among the white progeny a genotype homozygous at both loci.",
   "**مثال**: تعتمد **ألوان فراء الكلاب** على فعل **جينين على الأقلّ**. ففي أحد المواقع يوجد **مثبِّط متفوّق سائد** لصبغة لون الفراء (`I-`) يمنع تعبير أليلات اللون في موقع آخر **مستقلّ التوزيع**، فينتج **فراء أبيض**. وعندما تكون الحالة **المتنحّية** في موقع المثبِّط (`ii`) تستطيع أليلات الموقع الخاضع أن تُعبّر عن نفسها، فـ`iiB-` تعطي **الأسود** و`iibb` تعطي **البنّي**. فإذا زُوّجت كلاب بيضاء **ثنائية التغاير** فيما بينها، جِد: (أ) **النسب الظاهرية** المتوقّعة في النسل، (ب) **احتمال اختيار** طراز وراثي **متماثل الزيجوت في الموقعين** من بين النسل الأبيض."),
 L(["P1: White (Ii Bb) × White (Ii Bb)",
    "F1: 9/16 (I-B-) and 3/16 (I- bb) = 12/16 white",
    "3/16 (iiB-) = 3/16 black",
    "1/16 (iibb) = 1/16 brown"],
   ["الجيل الأبوي `P1`: أبيض (`Ii Bb`) × أبيض (`Ii Bb`)",
    "الجيل `F1`: `9/16` (`I-B-`) و`3/16` (`I- bb`) = **`12/16` أبيض**",
    "`3/16` (`iiB-`) = **`3/16` أسود**",
    "`1/16` (`iibb`) = **`1/16` بنّي**"],
   "**Solution**:", "**الحلّ**:"),
 N("The question has two parts, but the solution in the lecture answers only part **(a)**; part **(b)** — the chance of picking, among the white progeny, a genotype homozygous at both loci — is **left unanswered**, and nothing has been added here in its place.",
   "السؤال بجزأين، لكنّ الحلّ في المحاضرة يجيب عن الجزء **(أ)** فقط؛ أمّا الجزء **(ب)** — احتمال اختيار طراز متماثل الزيجوت في الموقعين من بين النسل الأبيض — فقد **تُرك بلا جواب**، ولم يُضَف هنا شيء بدلًا عنه."),

 SEC("2- Recessive Epistasis (9: 3:4)", "2- التفوّق المتنحّي (`9 : 3 : 4`)"),
 C("If the recessive genotype at one locus (e.g. aa) suppression of alleles at the A- locus is said to exhibit recessive epistasis over the B- locus. Only if the dominant allele is present at the A- locus can the alleles of the hypostatic B- locus be expressed. The genotypes A-B- and A – bb produce two additional phenotypes. The (9 : 3:3:1) ratio becomes a (9: 3:4) ratio.",
   "إذا كان **الطراز المتنحّي** في أحد المواقع (مثل `aa`) **يكبت** أليلات الموقع الآخر، قيل إنّ الموقع `A` يُظهر **تفوّقًا متنحّيًا** على الموقع `B`. ولا تستطيع أليلات الموقع الخاضع `B` التعبير عن نفسها إلّا بوجود **الأليل السائد** في الموقع `A`. والطرازان `A-B-` و`A-bb` يُعطيان **طرازين ظاهريين**، فتصير النسبة `9 : 3 : 3 : 1` نسبة `9 : 3 : 4`."),
 N("This sentence is **broken in the original**: “if the recessive genotype at one locus (e.g. aa) suppression of alleles at the A- locus…” has no verb, and it says the suppression is at the **A-** locus although what is suppressed is the **B** locus. The meaning intended is: when a locus carries **aa**, it masks the alleles of the **other** (hypostatic) locus, which is why the 9:3:3:1 ratio collapses to 9:3:4 — the `aaB-` and `aabb` classes look alike and add up to **4**.",
   "هذه الجملة **مكسورة في الأصل**: «`suppression of alleles at the A- locus`» بلا فعل، وتقول إنّ الكبت في الموقع `A` مع أنّ المكبوت هو الموقع `B`. والمقصود: حين يحمل الموقع الطراز `aa` فإنّه **يحجب** أليلات الموقع **الآخر** (الخاضع)، ولذلك تنهار النسبة `9 : 3 : 3 : 1` إلى `9 : 3 : 4` — لأنّ الصنفين `aaB-` و`aabb` يتشابهان ظاهريًّا ومجموعهما **4**."),
 C("**Example**: Recessive epistasis in mice. In mice, various types of epistatic genetic interactions have been reported. The most interesting case is of recessive epistasis in coat colors. The common house mouse occurs in a number of coats colors, i.e., agouti, black and albino. The agouti color pattern is commonly occurred one (wild type) and is characterized by color banded hairs in which the part nearest the skin is gray, then a yellow band and finally, the distal part is either black or brown. The albino mouse lacks totally in pigments and has white hairs and pink eyes.",
   "**مثال**: التفوّق المتنحّي في **الفئران**. سُجِّلت في الفئران أنواع شتّى من التداخلات فوق الجينية، وأطرفها حالة **التفوّق المتنحّي في ألوان الفراء**. فالفأر المنزلي الشائع يأتي بعدّة ألوان فراء، هي: **`agouti` (الأغوطي)** و**الأسود** و**الأمهق**. ونمط اللون `agouti` هو الشائع (**الطراز البرّي**) ويتميّز بشعرات **محزّمة اللون**: الجزء الأقرب إلى الجلد رمادي، ثمّ حزمة صفراء، وأخيرًا يكون الجزء البعيد إمّا أسود أو بنّيًا. أمّا **الفأر الأمهق** فيفتقر إلى الأصبغة تمامًا، وشعره أبيض وعيناه ورديّتان."),
 N("This example **stops at the description** — the lecture does not give the cross, the genotypes or the 9:3:4 ratio for the mice, so nothing of that has been added here.",
   "هذا المثال **يقف عند الوصف** — فالمحاضرة لا تذكر التهجين ولا الطُّرُز الوراثية ولا نسبة `9 : 3 : 4` للفئران، ولم يُضَف شيء من ذلك هنا."),

 SEC("3- Duplicate gene with cumulative effect (9:6:1)", "3- الجينات المضاعَفة ذات التأثير التراكمي (`9 : 6 : 1`)"),
 C("Certain phenotypic traits (e.g., coat colouration) depend on the dominant alleles of two gene loci. When the dominant condition (homozygous or heterozygous) at either locus (but not both) produces the same phenotype, the F2 ratio becomes 9: 6: 1.",
   "تعتمد بعض الصفات الظاهرية (مثل **تلوّن الفراء**) على **الأليلات السائدة لموقعين جينيّين**. فإذا أعطت الحالة السائدة (**متماثلة** أو **متغايرة الزيجوت**) في **أيّ من الموقعين** — لا في كليهما معًا — **الطراز الظاهري نفسه**، صارت نسبة الجيل `F2` هي `9 : 6 : 1`."),
 C("**Example**: red color in wheat kernels is produced by the genotype (R-B-), white by the double recessive genotype (rr bb). The genotypes (R-bb) and (rrB-) produce brown kernels. A homozygous red variety is crossed to a white variety. (a) What phenotypic results are expected in the F1 and F2? If the brown F2 is artificially crossed at random (wheat is normally self-fertilized), what phenotype and genotypic proportions are expected in the offspring?",
   "**مثال**: اللون **الأحمر** في **حبوب الحنطة** ينتج عن الطراز `R-B-`، و**الأبيض** عن الطراز **المتنحّي المزدوج** `rr bb`، أمّا الطرازان `R-bb` و`rrB-` فيُعطيان حبوبًا **بنّية**. هُجِّن صنف **أحمر متماثل الزيجوت** مع صنف **أبيض**. (أ) ما النتائج الظاهرية المتوقّعة في `F1` و`F2`؟ وإذا هُجِّنت نباتات `F2` البنّية عشوائيًّا بالتلقيح الاصطناعي (والحنطة عادةً **ذاتية الإخصاب**)، فما النسب **الظاهرية والوراثية** المتوقّعة في النسل؟"),
 L(["P1: red (RRBB) × white (rrbb)",
    "F1: RrBb (red)",
    "F2: 9/16 (R-B-) = 9/16 Red",
    "3/16 (R-bb) and 3/16 (rrB-) = 6/16 brown",
    "1/16 (rrbb) = 1/16 white"],
   ["الجيل الأبوي `P1`: أحمر (`RRBB`) × أبيض (`rrbb`)",
    "الجيل `F1`: `RrBb` (**أحمر**)",
    "الجيل `F2`: `9/16` (`R-B-`) = **`9/16` أحمر**",
    "`3/16` (`R-bb`) و`3/16` (`rrB-`) = **`6/16` بنّي**",
    "`1/16` (`rrbb`) = **`1/16` أبيض**"],
   "**Solution**:", "**الحلّ**:"),
 N("Here too the second half of the question — the proportions expected when the **brown F2 plants are crossed at random** — is **not answered** in the lecture's solution.",
   "هنا أيضًا **لم يُجَب** في حلّ المحاضرة عن النصف الثاني من السؤال، أي النسب المتوقّعة عند **تهجين نباتات `F2` البنّية عشوائيًّا**."),

 SEC("4- Duplicate dominant genes (15:1)", "4- الجينات السائدة المضاعَفة (`15 : 1`)"),
 C("The 9:3:3:1 ratio is modified into a 15:1 ratio if the dominant alleles of both loci each produce the same phenotype without cumulative effect.",
   "تتحوّل النسبة `9 : 3 : 3 : 1` إلى النسبة `15 : 1` إذا كان **الأليل السائد في كلّ من الموقعين** يُعطي **الطراز الظاهري نفسه** **بلا تأثير تراكمي**."),

 SEC("5- Duplicate recessive genes (9:7)", "5- الجينات المتنحّية المضاعَفة (`9 : 7`)"),
 C("In the case where identical phenotypes are produced by both homozygous recessive genotype, the F2 ratio become 9:7. The genotypes (aaB-), (A-bb) and (aabb) produce one phenotype, both dominant alleles, when present together, complement each other and produce a different phenotype.",
   "في الحالة التي يُعطي فيها **الطرازان المتنحّيان المتماثلا الزيجوت** طُرُزًا ظاهرية **متطابقة**، تصير نسبة `F2` هي `9 : 7`. فالطُّرُز `aaB-` و`A-bb` و`aabb` تُعطي **طرازًا ظاهريًّا واحدًا**، أمّا **الأليلان السائدان** فإذا اجتمعا معًا **تكامَلا** وأعطيا **طرازًا ظاهريًّا مختلفًا**."),
 C("**Example**: two white flowered strain of the sweet pea (lathrus odoratus) were crossed, producing an F1 with only purple flowers. Random crossing among the F1 produced 96 progeny plants, 53 exhibiting purple flowers and 43 with white flowers. (a) What phenotypic ratio is approximated by the F2? (b) What are the probable genotypes of the parental strains?",
   "**مثال**: هُجِّنت سلالتان من **البازلاء الحلوة** (`Lathyrus odoratus`) **بيضاوا الأزهار**، فأنتجتا جيلًا `F1` **أزهاره بنفسجية فقط**. وبالتهجين العشوائي بين أفراد `F1` نتج **96 نبتة**، منها **53** ذات أزهار بنفسجية و**43** بيضاء. (أ) ما **النسبة الظاهرية** التي يقاربها الجيل `F2`؟ (ب) ما **الطُّرُز الوراثية** المحتملة للسلالتين الأبويتين؟"),
 L(["P1: white (aaBB) × white (AAbb)",
    "F1: AaBb (purple)",
    "F2: 9/16 (A-B-) = 9/16 purple",
    "3/16 (A- bb), 3/16 (aaB-) and 1/16 (aabb) = 7/16 white"],
   ["الجيل الأبوي `P1`: أبيض (`aaBB`) × أبيض (`AAbb`)",
    "الجيل `F1`: `AaBb` (**بنفسجي**)",
    "الجيل `F2`: `9/16` (`A-B-`) = **`9/16` بنفسجي**",
    "`3/16` (`A- bb`) و`3/16` (`aaB-`) و`1/16` (`aabb`) = **`7/16` أبيض**"],
   "**Solution**:", "**الحلّ**:"),
 N("The scientific name of the sweet pea is written **“lathrus odoratus”** in the lecture; the correct spelling is **__Lathyrus odoratus__**, with a capital initial for the genus. The counts also fit: 9:7 of 96 plants is 54 : 42, and the lecture's observed 53 : 43 is the approximation meant in part (a).",
   "كُتب الاسم العلمي للبازلاء الحلوة في المحاضرة «`lathrus odoratus`»، وصوابه **`Lathyrus odoratus`** بحرف كبير في أوّل اسم الجنس. والأعداد منسجمة أيضًا: نسبة `9 : 7` من 96 نبتة تساوي `54 : 42`، والمُشاهَد في المحاضرة `53 : 43` هو التقريب المقصود في الجزء (أ)."),

 SEC("6- Dominant and recessive interaction (13:3)", "6- التداخل بين السائد والمتنحّي (`13 : 3`)"),
 C("Only two F2 phenotypes result when a dominant genotype at one locus (e.g. A-) and the recessive genotype at the other (bb) produce the same phenotypic effect. Thus (A-B-), (A-bb) and (aabb) produce one phenotype and (aaB-) produce another in the ratio 13:3.",
   "لا ينتج في الجيل `F2` إلّا **طرازان ظاهريان** عندما يُعطي **الطراز السائد في أحد الموقعين** (مثل `A-`) و**الطراز المتنحّي في الموقع الآخر** (`bb`) **الأثر الظاهري نفسه**. وعليه تُعطي الطُّرُز `A-B-` و`A-bb` و`aabb` **طرازًا ظاهريًّا واحدًا**، ويُعطي `aaB-` **طرازًا آخر**، بالنسبة `13 : 3`."),

 SEC("Table: Summary of epistatic Rations", "جدول: خلاصة نسب التفوّق الجيني"),
 dict(t="table", style="summary", label_en="Summary of epistatic Rations", label_ar="خلاصة نسب التفوّق الجيني",
      head=[["Genotype", "نوع التداخل"], ["F2 ratio", "نسبة `F2`"], ["Phenotypic classes", "الأصناف الظاهرية"]],
      widths=["", "26mm", ""],
      rows=[[["Classical ratio", "النسبة التقليدية"], "9 : 3 : 3 : 1",
             ["A-B- = 9 · A-bb = 3 · aaB- = 3 · aabb = 1", "`A-B-` = 9 · `A-bb` = 3 · `aaB-` = 3 · `aabb` = 1"]],
            [["Dominant epistasis", "التفوّق السائد"], "12 : 3 : 1",
             ["(A-B- + A-bb) = 12 · aaB- = 3 · aabb = 1", "(`A-B-` + `A-bb`) = 12 · `aaB-` = 3 · `aabb` = 1"]],
            [["Recessive epistasis", "التفوّق المتنحّي"], "9 : 3 : 4",
             ["A-B- = 9 · A-bb = 3 · (aaB- + aabb) = 4", "`A-B-` = 9 · `A-bb` = 3 · (`aaB-` + `aabb`) = 4"]],
            [["Duplicate genes with cumulative effect", "جينات مضاعَفة ذات تأثير تراكمي"], "9 : 6 : 1",
             ["A-B- = 9 · (A-bb + aaB-) = 6 · aabb = 1", "`A-B-` = 9 · (`A-bb` + `aaB-`) = 6 · `aabb` = 1"]],
            [["Duplicate dominant gene", "جين سائد مضاعَف"], "15 : 1",
             ["(A-B- + A-bb + aaB-) = 15 · aabb = 1", "(`A-B-` + `A-bb` + `aaB-`) = 15 · `aabb` = 1"]],
            [["Duplicate recessive gene", "جين متنحٍّ مضاعَف"], "9 : 7",
             ["A-B- = 9 · (A-bb + aaB- + aabb) = 7", "`A-B-` = 9 · (`A-bb` + `aaB-` + `aabb`) = 7"]],
            [["Dominant and recessive interaction", "تداخل السائد والمتنحّي"], "13 : 3",
             ["(A-B- + A-bb) = 13 · aaB- = 3", "(`A-B-` + `A-bb`) = 13 · `aaB-` = 3"]]]),
 N("Two things about this table. **First**, the original is drawn with four genotype columns (A-B-, A-bb, aaB- and aabb) under the heading **“Genotype”**, which in the original sits over the column of interaction names, and the classes that share a phenotype are **merged cells**; a merged cell cannot be drawn here, so each row names the classes that are joined instead — no number has been changed. **Second**, in the last row the **aabb cell is left empty** in the original, although 13 = 9 (A-B-) + 3 (A-bb) + 1 (aabb), so aabb belongs inside that 13. The heading also reads “Rations” where the word meant is **Ratios**.",
   "أمران على هذا الجدول. **الأوّل**: الأصل مرسوم بأربعة أعمدة للطُّرُز (`A-B-` و`A-bb` و`aaB-` و`aabb`) تحت عنوان «`Genotype`» الذي يقع في الأصل فوق عمود أسماء التداخلات، والأصناف المشتركة في الطراز الظاهري **خلايا مدموجة**؛ ولمّا تعذّر رسم الخلية المدموجة هنا، صار كلّ سطر **يسمّي** الأصناف المضمومة، ولم يُغيَّر أيّ رقم. **والثاني**: في السطر الأخير **تُركت خانة `aabb` فارغة** في الأصل، مع أنّ `13 = 9` (`A-B-`) `+ 3` (`A-bb`) `+ 1` (`aabb`)، فالصنف `aabb` داخل هذا الـ`13`. كما كُتب في العنوان «`Rations`» والمقصود **`Ratios`** (النسب)."),
]

mcq = [
 {"topic_en": "Epistatic interactions — the idea", "topic_ar": "التداخلات فوق الجينية — الفكرة"},
 Q("Epistatic interactions in dihybrid crosses occur between:", "تحدث التداخلات فوق الجينية في التهجين ثنائي الصفة بين:",
   O(("Two genes", "جينين"), ("Two alleles of one gene", "أليلين لجين واحد"), ("Three genes", "ثلاثة جينات"), ("A gene and its environment", "جين وبيئته")), "a"),
 Q("When epistasis occurs, the number of phenotypes appearing in F2 is:", "عند حدوث التفوّق الجيني يكون عدد الطُّرُز الظاهرية في `F2`:",
   O(("Less than four", "أقلّ من أربعة"), ("Exactly four", "أربعة بالضبط"), ("More than four", "أكثر من أربعة"), ("Always two", "اثنان دائمًا")), "a"),
 Q("Bigenic epistatic interactions are said in the lecture to be of:", "التداخلات فوق الجينية ثنائية الجين — كما في المحاضرة — عددها:",
   O(("Six types", "ستّة أنواع"), ("Four types", "أربعة أنواع"), ("Three types", "ثلاثة أنواع"), ("Nine types", "تسعة أنواع")), "a"),
 Q("The word “bigenic” in the lecture means:", "كلمة «`bigenic`» في المحاضرة تعني:",
   O(("Two genes", "جينان"), ("Two alleles", "أليلان"), ("Two phenotypes", "طرازان ظاهريان"), ("Two crosses", "تهجينان")), "a"),
 Q("The classical dihybrid F2 ratio that epistasis modifies is:", "النسبة التقليدية للجيل `F2` في التهجين ثنائي الصفة والتي يُعدّلها التفوّق الجيني:",
   O(("9 : 3 : 3 : 1", "`9 : 3 : 3 : 1`"), ("3 : 1", "`3 : 1`"), ("1 : 2 : 1", "`1 : 2 : 1`"), ("9 : 7", "`9 : 7`")), "a"),

 {"topic_en": "Dominant epistasis (12:3:1)", "topic_ar": "التفوّق السائد"},
 Q("In dominant epistasis, the locus that masks the other is said to be:", "في التفوّق السائد، يُقال عن الموقع الذي يحجب الآخر إنّه:",
   O(("Epistatic to the other locus", "متفوّق على الموقع الآخر"), ("Hypostatic to the other locus", "خاضع للموقع الآخر"), ("Allelic to the other locus", "أليلي للموقع الآخر"), ("Linked to the other locus", "مرتبط بالموقع الآخر")), "a"),
 Q("The locus whose alleles are masked is called:", "الموقع الذي تُحجَب أليلاته يُسمّى:",
   O(("The hypostatic locus", "الموقع الخاضع"), ("The epistatic locus", "الموقع المتفوّق"), ("The dominant locus", "الموقع السائد"), ("The wild-type locus", "موقع الطراز البرّي")), "a"),
 Q("Why is this type called dominant epistasis?", "لماذا سُمّي هذا النوع بالتفوّق السائد؟",
   O(("Because the dominant allele A expresses itself in the presence of either B or b", "لأنّ الأليل السائد `A` يُعبّر عن نفسه في وجود `B` أو `b`"), ("Because both loci are dominant", "لأنّ الموقعين سائدان"), ("Because the recessive allele is dominant", "لأنّ الأليل المتنحّي سائد"), ("Because B is dominant over A", "لأنّ `B` سائد على `A`")), "a"),
 Q("The alleles of the hypostatic gene B can be expressed only when locus A is:", "لا تُعبّر أليلات الجين الخاضع `B` عن نفسها إلّا عندما يكون الموقع `A`:",
   O(("aa (two recessive alleles)", "`aa` (أليلين متنحّيين)"), ("AA only", "`AA` فقط"), ("Aa only", "`Aa` فقط"), ("AA or Aa", "`AA` أو `Aa`")), "a"),
 Q("Dominant epistasis modifies the 9:3:3:1 ratio into:", "يحوّل التفوّق السائد النسبة `9 : 3 : 3 : 1` إلى:",
   O(("12 : 3 : 1", "`12 : 3 : 1`"), ("9 : 3 : 4", "`9 : 3 : 4`"), ("9 : 6 : 1", "`9 : 6 : 1`"), ("13 : 3", "`13 : 3`")), "a"),
 Q("Which genotypes produce the same phenotype in dominant epistasis?", "أيّ الطُّرُز تُعطي الطراز الظاهري نفسه في التفوّق السائد؟",
   O(("AA BB or Aa Bb and AA bb or Aa bb", "`AA BB` أو `Aa Bb` و`AA bb` أو `Aa bb`"), ("aa BB and aa bb only", "`aa BB` و`aa bb` فقط"), ("AA bb and aa BB only", "`AA bb` و`aa BB` فقط"), ("aa Bb and Aa Bb only", "`aa Bb` و`Aa Bb` فقط")), "a"),

 {"topic_en": "The dog coat-colour example", "topic_ar": "مثال لون فراء الكلاب"},
 Q("Coat colours of dogs in the example depend upon the action of:", "تعتمد ألوان فراء الكلاب في المثال على فعل:",
   O(("At least two genes", "جينين على الأقلّ"), ("One gene only", "جين واحد فقط"), ("Three linked genes", "ثلاثة جينات مرتبطة"), ("The environment only", "البيئة فقط")), "a"),
 Q("In the dog example, the dominant epistatic inhibitor (I-) produces:", "في مثال الكلاب، المثبِّط المتفوّق السائد (`I-`) يُنتج:",
   O(("White coat colour", "فراء أبيض"), ("Black coat colour", "فراء أسود"), ("Brown coat colour", "فراء بنّي"), ("Agouti coat colour", "فراء `agouti`")), "a"),
 Q("The inhibitor locus and the colour locus in the dog example are:", "موقع المثبِّط وموقع اللون في مثال الكلاب هما:",
   O(("Independently assorting", "مستقلّا التوزيع"), ("Tightly linked", "مرتبطان بإحكام"), ("Alleles of one gene", "أليلان لجين واحد"), ("On the same chromosome arm", "على الذراع الكروموسومي نفسه")), "a"),
 Q("In the dog example, the genotype iiB- produces:", "في مثال الكلاب، الطراز `iiB-` يُعطي:",
   O(("Black", "الأسود"), ("Brown", "البنّي"), ("White", "الأبيض"), ("Grey", "الرمادي")), "a"),
 Q("In the dog example, the genotype iibb produces:", "في مثال الكلاب، الطراز `iibb` يُعطي:",
   O(("Brown", "البنّي"), ("Black", "الأسود"), ("White", "الأبيض"), ("Yellow", "الأصفر")), "a"),
 Q("The parents crossed in the dog example are:", "الأبوان المهجَّنان في مثال الكلاب هما:",
   O(("Ii Bb × Ii Bb", "`Ii Bb` × `Ii Bb`"), ("II BB × ii bb", "`II BB` × `ii bb`"), ("Ii bb × ii Bb", "`Ii bb` × `ii Bb`"), ("ii Bb × ii Bb", "`ii Bb` × `ii Bb`")), "a"),
 Q("In the solution of the dog example, the proportion of white progeny is:", "في حلّ مثال الكلاب، نسبة النسل الأبيض:",
   O(("12/16", "`12/16`"), ("9/16", "`9/16`"), ("3/16", "`3/16`"), ("1/16", "`1/16`")), "a"),
 Q("The 12/16 white in the dog example is made up of:", "الـ`12/16` الأبيض في مثال الكلاب يتكوّن من:",
   O(("9/16 (I-B-) and 3/16 (I- bb)", "`9/16` (`I-B-`) و`3/16` (`I- bb`)"), ("9/16 (I-B-) and 3/16 (iiB-)", "`9/16` (`I-B-`) و`3/16` (`iiB-`)"), ("3/16 (iiB-) and 9/16 (iibb)", "`3/16` (`iiB-`) و`9/16` (`iibb`)"), ("12/16 (iibb)", "`12/16` (`iibb`)")), "a"),
 Q("The proportion of brown progeny in the dog example is:", "نسبة النسل البنّي في مثال الكلاب:",
   O(("1/16", "`1/16`"), ("3/16", "`3/16`"), ("9/16", "`9/16`"), ("12/16", "`12/16`")), "a"),

 {"topic_en": "Recessive epistasis (9:3:4)", "topic_ar": "التفوّق المتنحّي"},
 Q("Recessive epistasis is shown when the suppressing genotype at a locus is:", "يظهر التفوّق المتنحّي عندما يكون الطراز الكابت في الموقع هو:",
   O(("The recessive genotype (aa)", "الطراز المتنحّي (`aa`)"), ("The dominant homozygote (AA)", "السائد متماثل الزيجوت (`AA`)"), ("The heterozygote (Aa)", "المتغاير (`Aa`)"), ("Any genotype carrying B", "أيّ طراز يحمل `B`")), "a"),
 Q("In recessive epistasis, the alleles of the hypostatic B- locus are expressed only if:", "في التفوّق المتنحّي، لا تُعبَّر أليلات الموقع الخاضع `B` إلّا إذا:",
   O(("The dominant allele is present at the A- locus", "وُجد الأليل السائد في الموقع `A`"), ("The locus A is aa", "كان الموقع `A` هو `aa`"), ("Both loci are recessive", "كان الموقعان متنحّيين"), ("The B locus is bb", "كان الموقع `B` هو `bb`")), "a"),
 Q("The 9:3:3:1 ratio becomes which ratio under recessive epistasis?", "إلى أيّ نسبة تتحوّل `9 : 3 : 3 : 1` في التفوّق المتنحّي؟",
   O(("9 : 3 : 4", "`9 : 3 : 4`"), ("12 : 3 : 1", "`12 : 3 : 1`"), ("9 : 6 : 1", "`9 : 6 : 1`"), ("15 : 1", "`15 : 1`")), "a"),
 Q("In the 9:3:4 ratio, the class of 4 is made of:", "في النسبة `9 : 3 : 4`، يتكوّن الصنف ذو الـ4 من:",
   O(("aaB- and aabb together", "`aaB-` و`aabb` معًا"), ("A-B- and A-bb together", "`A-B-` و`A-bb` معًا"), ("A-bb and aaB- together", "`A-bb` و`aaB-` معًا"), ("aabb alone", "`aabb` وحده")), "a"),
 Q("The coat colours of the common house mouse given in the lecture are:", "ألوان فراء الفأر المنزلي الشائع المذكورة في المحاضرة:",
   O(("Agouti, black and albino", "`agouti` والأسود والأمهق"), ("Black, brown and white", "الأسود والبنّي والأبيض"), ("Agouti, brown and grey", "`agouti` والبنّي والرمادي"), ("White, yellow and black", "الأبيض والأصفر والأسود")), "a"),
 Q("Which mouse coat pattern is the wild type?", "أيّ نمط لفراء الفأر هو الطراز البرّي؟",
   O(("Agouti", "`agouti`"), ("Albino", "الأمهق"), ("Black", "الأسود"), ("Brown", "البنّي")), "a"),
 Q("In an agouti hair, the part nearest the skin is:", "في شعرة `agouti`، الجزء الأقرب إلى الجلد يكون:",
   O(("Gray", "رماديًّا"), ("Yellow", "أصفر"), ("Black", "أسود"), ("White", "أبيض")), "a"),
 Q("In an agouti hair, the band that follows the part nearest the skin is:", "في شعرة `agouti`، الحزمة التي تلي الجزء الأقرب إلى الجلد:",
   O(("Yellow", "صفراء"), ("Gray", "رمادية"), ("Black", "سوداء"), ("Brown", "بنّية")), "a"),
 Q("In an agouti hair, the distal part is:", "في شعرة `agouti`، الجزء البعيد يكون:",
   O(("Either black or brown", "إمّا أسود أو بنّيًا"), ("Always gray", "رماديًّا دائمًا"), ("Always yellow", "أصفر دائمًا"), ("Colourless", "عديم اللون")), "a"),
 Q("The albino mouse is described as:", "يوصف الفأر الأمهق بأنّه:",
   O(("Totally lacking pigments, with white hairs and pink eyes", "يفتقر إلى الأصبغة تمامًا، شعره أبيض وعيناه ورديّتان"), ("Having banded hairs and red eyes", "ذو شعرات محزّمة وعينين حمراوين"), ("Having gray hairs and black eyes", "ذو شعر رمادي وعينين سوداوين"), ("Having yellow hairs and pink eyes", "ذو شعر أصفر وعينين ورديّتين")), "a"),

 {"topic_en": "Duplicate genes with cumulative effect (9:6:1)", "topic_ar": "الجينات المضاعَفة ذات التأثير التراكمي"},
 Q("In duplicate genes with cumulative effect, the same phenotype appears when the dominant condition is present at:", "في الجينات المضاعَفة ذات التأثير التراكمي، يظهر الطراز الظاهري نفسه عند وجود الحالة السائدة في:",
   O(("Either locus but not both", "أيّ من الموقعين لا في كليهما"), ("Both loci together", "الموقعين معًا"), ("Neither locus", "لا في أيّ منهما"), ("The hypostatic locus only", "الموقع الخاضع فقط")), "a"),
 Q("The F2 ratio of duplicate genes with cumulative effect is:", "نسبة `F2` في الجينات المضاعَفة ذات التأثير التراكمي:",
   O(("9 : 6 : 1", "`9 : 6 : 1`"), ("9 : 3 : 4", "`9 : 3 : 4`"), ("12 : 3 : 1", "`12 : 3 : 1`"), ("9 : 7", "`9 : 7`")), "a"),
 Q("In the wheat example, red kernels are produced by the genotype:", "في مثال الحنطة، الحبوب الحمراء ينتجها الطراز:",
   O(("R-B-", "`R-B-`"), ("rr bb", "`rr bb`"), ("R-bb", "`R-bb`"), ("rrB-", "`rrB-`")), "a"),
 Q("In the wheat example, white kernels are produced by:", "في مثال الحنطة، الحبوب البيضاء ينتجها:",
   O(("The double recessive genotype rr bb", "الطراز المتنحّي المزدوج `rr bb`"), ("R-B-", "`R-B-`"), ("R-bb", "`R-bb`"), ("rrB-", "`rrB-`")), "a"),
 Q("In the wheat example, brown kernels are produced by:", "في مثال الحنطة، الحبوب البنّية ينتجها:",
   O(("R-bb and rrB-", "`R-bb` و`rrB-`"), ("R-B- only", "`R-B-` فقط"), ("rr bb only", "`rr bb` فقط"), ("RRBB and rrbb", "`RRBB` و`rrbb`")), "a"),
 Q("The parents of the wheat cross are:", "أبوا تهجين الحنطة هما:",
   O(("RRBB × rrbb", "`RRBB` × `rrbb`"), ("RrBb × RrBb", "`RrBb` × `RrBb`"), ("R-bb × rrB-", "`R-bb` × `rrB-`"), ("RRbb × rrBB", "`RRbb` × `rrBB`")), "a"),
 Q("The F1 of the wheat cross is:", "الجيل `F1` في تهجين الحنطة:",
   O(("RrBb, red", "`RrBb`، أحمر"), ("RrBb, brown", "`RrBb`، بنّي"), ("RrBb, white", "`RrBb`، أبيض"), ("RRBB, red", "`RRBB`، أحمر")), "a"),
 Q("In the wheat F2, the brown fraction is:", "في الجيل `F2` للحنطة، الكسر البنّي:",
   O(("6/16", "`6/16`"), ("9/16", "`9/16`"), ("3/16", "`3/16`"), ("1/16", "`1/16`")), "a"),
 Q("The lecture notes that wheat is normally:", "تذكر المحاضرة أنّ الحنطة عادةً:",
   O(("Self-fertilized", "ذاتية الإخصاب"), ("Cross-fertilized by insects", "تُلقَّح خلطيًّا بالحشرات"), ("Sterile", "عقيمة"), ("Propagated only by cuttings", "تُكاثَر بالعُقَل فقط")), "a"),

 {"topic_en": "Duplicate dominant and duplicate recessive genes", "topic_ar": "الجينات السائدة والمتنحّية المضاعَفة"},
 Q("The 9:3:3:1 ratio becomes 15:1 when:", "تصير النسبة `9 : 3 : 3 : 1` هي `15 : 1` عندما:",
   O(("The dominant alleles of both loci each produce the same phenotype without cumulative effect", "يُعطي الأليل السائد في كلٍّ من الموقعين الطراز الظاهري نفسه بلا تأثير تراكمي"), ("The recessive genotypes produce identical phenotypes", "تُعطي الطُّرُز المتنحّية طُرُزًا ظاهرية متطابقة"), ("One dominant allele masks the other locus", "يحجب أليل سائد الموقع الآخر"), ("The dominant allele acts only with the recessive of the other locus", "يعمل الأليل السائد مع متنحّي الموقع الآخر فقط")), "a"),
 Q("In the 15:1 ratio, the class of 1 is:", "في النسبة `15 : 1`، الصنف ذو الواحد هو:",
   O(("aabb", "`aabb`"), ("A-B-", "`A-B-`"), ("aaB-", "`aaB-`"), ("A-bb", "`A-bb`")), "a"),
 Q("Duplicate recessive genes give an F2 ratio of:", "الجينات المتنحّية المضاعَفة تُعطي نسبة `F2` قدرها:",
   O(("9 : 7", "`9 : 7`"), ("15 : 1", "`15 : 1`"), ("13 : 3", "`13 : 3`"), ("9 : 6 : 1", "`9 : 6 : 1`")), "a"),
 Q("In duplicate recessive genes, which genotypes produce one and the same phenotype?", "في الجينات المتنحّية المضاعَفة، أيّ الطُّرُز تُعطي طرازًا ظاهريًّا واحدًا؟",
   O(("aaB-, A-bb and aabb", "`aaB-` و`A-bb` و`aabb`"), ("A-B- and A-bb", "`A-B-` و`A-bb`"), ("A-B- and aaB-", "`A-B-` و`aaB-`"), ("aabb only", "`aabb` فقط")), "a"),
 Q("In duplicate recessive genes, the two dominant alleles when present together:", "في الجينات المتنحّية المضاعَفة، يُؤدّي اجتماع الأليلين السائدين إلى أن:",
   O(("Complement each other and produce a different phenotype", "يتكاملا ويُعطيا طرازًا ظاهريًّا مختلفًا"), ("Mask each other completely", "يحجب أحدهما الآخر تمامًا"), ("Produce the recessive phenotype", "يُعطيا الطراز المتنحّي"), ("Have no effect at all", "لا يكون لهما أثر إطلاقًا")), "a"),
 Q("The two parental strains of the sweet pea in the example were:", "السلالتان الأبويتان للبازلاء الحلوة في المثال كانتا:",
   O(("Both white flowered", "كلتاهما بيضاء الأزهار"), ("Both purple flowered", "كلتاهما بنفسجية الأزهار"), ("One purple and one white", "واحدة بنفسجية وأخرى بيضاء"), ("Both brown flowered", "كلتاهما بنّية الأزهار")), "a"),
 Q("The F1 of the sweet pea cross had:", "الجيل `F1` في تهجين البازلاء الحلوة كان:",
   O(("Only purple flowers", "أزهاره بنفسجية فقط"), ("Only white flowers", "أزهاره بيضاء فقط"), ("Half purple and half white", "نصفه بنفسجي ونصفه أبيض"), ("Only brown flowers", "أزهاره بنّية فقط")), "a"),
 Q("Random crossing among the sweet pea F1 produced:", "أنتج التهجين العشوائي بين أفراد `F1` للبازلاء الحلوة:",
   O(("96 progeny plants: 53 purple and 43 white", "96 نبتة: 53 بنفسجية و43 بيضاء"), ("96 progeny plants: 43 purple and 53 white", "96 نبتة: 43 بنفسجية و53 بيضاء"), ("53 progeny plants in all", "53 نبتة في المجموع"), ("43 progeny plants in all", "43 نبتة في المجموع")), "a"),
 Q("The probable genotypes of the two white parental strains are:", "الطرازان الوراثيان المحتملان للسلالتين الأبويتين البيضاوين:",
   O(("aaBB and AAbb", "`aaBB` و`AAbb`"), ("AABB and aabb", "`AABB` و`aabb`"), ("AaBb and AaBb", "`AaBb` و`AaBb`"), ("aabb and aabb", "`aabb` و`aabb`")), "a"),
 Q("In the sweet pea F2, the white fraction is:", "في الجيل `F2` للبازلاء الحلوة، الكسر الأبيض:",
   O(("7/16", "`7/16`"), ("9/16", "`9/16`"), ("6/16", "`6/16`"), ("3/16", "`3/16`")), "a"),

 {"topic_en": "Dominant and recessive interaction, and the summary table", "topic_ar": "تداخل السائد والمتنحّي وجدول الخلاصة"},
 Q("In dominant and recessive interaction, the number of F2 phenotypes is:", "في تداخل السائد والمتنحّي، عدد الطُّرُز الظاهرية في `F2`:",
   O(("Two", "اثنان"), ("Three", "ثلاثة"), ("Four", "أربعة"), ("One", "واحد")), "a"),
 Q("In dominant and recessive interaction, which genotypes share one phenotype?", "في تداخل السائد والمتنحّي، أيّ الطُّرُز تشترك في طراز ظاهري واحد؟",
   O(("A-B-, A-bb and aabb", "`A-B-` و`A-bb` و`aabb`"), ("A-B- and aaB-", "`A-B-` و`aaB-`"), ("aaB- and aabb", "`aaB-` و`aabb`"), ("A-bb and aaB-", "`A-bb` و`aaB-`")), "a"),
 Q("In dominant and recessive interaction, the genotype that gives the other phenotype is:", "في تداخل السائد والمتنحّي، الطراز الذي يُعطي الطراز الظاهري الآخر هو:",
   O(("aaB-", "`aaB-`"), ("A-bb", "`A-bb`"), ("aabb", "`aabb`"), ("A-B-", "`A-B-`")), "a"),
 Q("The ratio of dominant and recessive interaction is:", "نسبة تداخل السائد والمتنحّي:",
   O(("13 : 3", "`13 : 3`"), ("15 : 1", "`15 : 1`"), ("9 : 7", "`9 : 7`"), ("12 : 3 : 1", "`12 : 3 : 1`")), "a"),
 Q("Which ratio in the summary table belongs to recessive epistasis?", "أيّ نسبة في جدول الخلاصة تخصّ التفوّق المتنحّي؟",
   O(("9 : 3 : 4", "`9 : 3 : 4`"), ("12 : 3 : 1", "`12 : 3 : 1`"), ("9 : 6 : 1", "`9 : 6 : 1`"), ("13 : 3", "`13 : 3`")), "a"),
 Q("Which interaction in the summary table gives the ratio 9 : 6 : 1?", "أيّ تداخل في جدول الخلاصة يُعطي النسبة `9 : 6 : 1`؟",
   O(("Duplicate genes with cumulative effect", "جينات مضاعَفة ذات تأثير تراكمي"), ("Duplicate dominant gene", "جين سائد مضاعَف"), ("Duplicate recessive gene", "جين متنحٍّ مضاعَف"), ("Dominant epistasis", "التفوّق السائد")), "a"),
 Q("In the summary table, the 15 of the duplicate dominant gene row is made of:", "في جدول الخلاصة، الـ15 في سطر الجين السائد المضاعَف يتكوّن من:",
   O(("A-B-, A-bb and aaB- together", "`A-B-` و`A-bb` و`aaB-` معًا"), ("A-B- and A-bb only", "`A-B-` و`A-bb` فقط"), ("A-bb, aaB- and aabb together", "`A-bb` و`aaB-` و`aabb` معًا"), ("A-B- alone", "`A-B-` وحده")), "a"),
 Q("In the summary table, the classical ratio row shows A-B- = 9, A-bb = 3, aaB- = 3 and:", "في جدول الخلاصة، يُظهر سطر النسبة التقليدية `A-B-` = 9 و`A-bb` = 3 و`aaB-` = 3 و:",
   O(("aabb = 1", "`aabb` = 1"), ("aabb = 4", "`aabb` = 4"), ("aabb = 3", "`aabb` = 3"), ("aabb = 9", "`aabb` = 9")), "a"),
 Q("In the dog example, the inhibitor of coat colour pigment is described as:", "في مثال الكلاب، يوصف مثبِّط صبغة لون الفراء بأنّه:",
   O(("A dominant epistatic inhibitor", "مثبِّط متفوّق سائد"), ("A recessive epistatic inhibitor", "مثبِّط متفوّق متنحٍّ"), ("A hypostatic inhibitor", "مثبِّط خاضع"), ("A cumulative inhibitor", "مثبِّط تراكمي")), "a"),
 Q("In duplicate recessive genes, the identical phenotypes are produced by:", "في الجينات المتنحّية المضاعَفة، الطُّرُز الظاهرية المتطابقة يُنتجها:",
   O(("Both homozygous recessive genotypes", "الطرازان المتنحّيان المتماثلا الزيجوت"), ("Both homozygous dominant genotypes", "الطرازان السائدان المتماثلا الزيجوت"), ("The heterozygote at both loci", "المتغاير في الموقعين"), ("One dominant and one recessive locus", "موقع سائد وآخر متنحٍّ")), "a"),
 Q("In the summary table, the 7 of the duplicate recessive gene row is made of:", "في جدول الخلاصة، الـ7 في سطر الجين المتنحّي المضاعَف يتكوّن من:",
   O(("A-bb, aaB- and aabb together", "`A-bb` و`aaB-` و`aabb` معًا"), ("A-B- and A-bb", "`A-B-` و`A-bb`"), ("aaB- and aabb only", "`aaB-` و`aabb` فقط"), ("aabb alone", "`aabb` وحده")), "a"),
]

tf = [
 TF("Epistatic interactions in dihybrid crosses make more than four phenotypes appear in F2.", "تجعل التداخلات فوق الجينية في التهجين ثنائي الصفة أكثر من أربعة طُرُز ظاهرية تظهر في `F2`.", False),
 TF("The lecture lists six types of bigenic epistatic interactions.", "تذكر المحاضرة ستّة أنواع من التداخلات فوق الجينية ثنائية الجين.", True),
 TF("In dominant epistasis the A gene locus is epistatic to the B gene locus.", "في التفوّق السائد يكون موقع الجين `A` متفوّقًا على موقع الجين `B`.", True),
 TF("In dominant epistasis the hypostatic gene B is expressed only when locus A is aa.", "في التفوّق السائد لا يُعبَّر عن الجين الخاضع `B` إلّا عندما يكون الموقع `A` هو `aa`.", True),
 TF("Dominant epistasis gives an F2 ratio of 9 : 3 : 4.", "يُعطي التفوّق السائد نسبة `F2` قدرها `9 : 3 : 4`.", False),
 TF("In the dog example, iibb produces brown coat colour.", "في مثال الكلاب، `iibb` يُعطي فراءً بنّيًّا.", True),
 TF("In the dog example, the inhibitor locus and the colour locus are independently assorting.", "في مثال الكلاب، موقع المثبِّط وموقع اللون مستقلّا التوزيع.", True),
 TF("In recessive epistasis the ratio 9 : 3 : 3 : 1 becomes 9 : 3 : 4.", "في التفوّق المتنحّي تصير النسبة `9 : 3 : 3 : 1` هي `9 : 3 : 4`.", True),
 TF("The agouti pattern is described as the wild type in the house mouse.", "يوصف نمط `agouti` بأنّه الطراز البرّي في الفأر المنزلي.", True),
 TF("The albino mouse has banded hairs and black eyes.", "الفأر الأمهق ذو شعرات محزّمة وعينين سوداوين.", False),
 TF("In the wheat example, R-bb and rrB- produce brown kernels.", "في مثال الحنطة، `R-bb` و`rrB-` يُعطيان حبوبًا بنّية.", True),
 TF("Duplicate dominant genes give a 15 : 1 ratio with a cumulative effect.", "تُعطي الجينات السائدة المضاعَفة نسبة `15 : 1` مع تأثير تراكمي.", False),
 TF("In duplicate recessive genes, aaB-, A-bb and aabb all produce one phenotype.", "في الجينات المتنحّية المضاعَفة تُعطي `aaB-` و`A-bb` و`aabb` طرازًا ظاهريًّا واحدًا.", True),
 TF("Dominant and recessive interaction gives the ratio 13 : 3.", "يُعطي تداخل السائد والمتنحّي النسبة `13 : 3`.", True),
]

traps = [
 TR("Both dominant epistasis and dominant–recessive interaction have a “12” and a “13” — are they the same thing?", "في التفوّق السائد وتداخل السائد والمتنحّي يوجد «12» و«13» — فهل هما الشيء نفسه؟",
    "No. Dominant epistasis is 12 : 3 : 1, three phenotypes: (A-B- + A-bb) = 12, aaB- = 3, aabb = 1. Dominant and recessive interaction is 13 : 3, only two phenotypes: A-B-, A-bb and aabb share one phenotype and aaB- gives the other.",
    "لا. التفوّق السائد نسبته `12 : 3 : 1` بثلاثة طُرُز ظاهرية: (`A-B-` + `A-bb`) = 12، و`aaB-` = 3، و`aabb` = 1. أمّا تداخل السائد والمتنحّي فنسبته `13 : 3` بطرازين ظاهريين فقط: تشترك `A-B-` و`A-bb` و`aabb` في طراز، ويُعطي `aaB-` الطراز الآخر."),
 TR("“Recessive epistasis” — does it mean the recessive allele is masked?", "«التفوّق المتنحّي» — هل يعني أنّ الأليل المتنحّي هو المحجوب؟",
    "No, the opposite. It is the recessive genotype (aa) that does the masking: only when the dominant allele is present at that locus can the hypostatic B- locus be expressed.",
    "لا، بل العكس. **الطراز المتنحّي** (`aa`) هو الذي **يحجب**: فلا يُعبَّر عن الموقع الخاضع `B` إلّا بوجود **الأليل السائد** في ذلك الموقع."),
 TR("Duplicate dominant genes (15:1) and duplicate genes with cumulative effect (9:6:1) both have two dominant loci — what separates them?", "الجينات السائدة المضاعَفة (`15 : 1`) والجينات المضاعَفة ذات التأثير التراكمي (`9 : 6 : 1`) كلتاهما بموقعين سائدين — فما الفرق؟",
    "The cumulative effect. In 9:6:1 the dominant condition at either locus (but not both) gives the same phenotype, so having both dominants gives a third, stronger class of 9. In 15:1 the dominant alleles give the same phenotype without cumulative effect, so all 15 look alike.",
    "الفرق هو **التأثير التراكمي**. ففي `9 : 6 : 1` تُعطي الحالة السائدة في **أيّ من الموقعين** — لا في كليهما — الطراز نفسه، فيكون اجتماع السائدين صنفًا ثالثًا قدره 9. أمّا في `15 : 1` فالأليلان السائدان يُعطيان الطراز نفسه **بلا تأثير تراكمي**، فتتشابه الـ15 كلّها."),
 TR("The two sweet pea parents were both white — so is white dominant?", "أبوا البازلاء الحلوة كلاهما أبيض — فهل الأبيض سائد؟",
    "No. The parents were aaBB and AAbb; each lacks one of the two dominant alleles, so each is white. Their F1 (AaBb) has both dominants, which complement each other and give purple.",
    "لا. الأبوان كانا `aaBB` و`AAbb`؛ كلّ منهما يفتقر إلى أحد الأليلين السائدين فيكون أبيض. أمّا جيلهما `F1` (`AaBb`) فيحمل السائدَين معًا، فيتكاملان ويُعطيان **البنفسجي**."),
 TR("In the dog example the white dogs are 12/16 — does that mean white is a single genotype?", "في مثال الكلاب، الكلاب البيضاء `12/16` — فهل يعني ذلك أنّ الأبيض طراز وراثي واحد؟",
    "No. The 12/16 white is two genotype classes added together: 9/16 (I-B-) and 3/16 (I- bb). The dominant inhibitor I- gives white whatever the colour locus carries.",
    "لا. الـ`12/16` الأبيض مجموع **صنفين وراثيين**: `9/16` (`I-B-`) و`3/16` (`I- bb`). فالمثبِّط السائد `I-` يُعطي الأبيض مهما كان ما يحمله موقع اللون."),
 TR("The summary table's last row shows only 3 and 13 — is the aabb class missing from that cross?", "السطر الأخير من جدول الخلاصة يُظهر 3 و13 فقط — فهل الصنف `aabb` غائب عن ذلك التهجين؟",
    "No. The aabb cell is simply left empty in the original table. The class is there: 13 = 9 (A-B-) + 3 (A-bb) + 1 (aabb), and the text of the lecture says plainly that A-B-, A-bb and aabb produce one phenotype.",
    "لا. خانة `aabb` **تُركت فارغة** في الجدول الأصلي ليس إلّا. والصنف موجود: `13 = 9` (`A-B-`) `+ 3` (`A-bb`) `+ 1` (`aabb`)، ونصّ المحاضرة يقول صراحةً إنّ `A-B-` و`A-bb` و`aabb` تُعطي طرازًا ظاهريًّا واحدًا."),
]

important = [
 IM("What are epistatic interactions, and how many types does the lecture give?", "ما التداخلات فوق الجينية، وكم نوعًا تذكر المحاضرة؟",
    "When in dihybrid crosses the epistatic interactions occur between two genes, less than four phenotypes appear in F2. Such bigenic (two genes) epistatic interactions may be of six types: dominant epistasis (12:3:1), recessive epistasis (9:3:4), duplicate genes with cumulative effect (9:6:1), duplicate dominant genes (15:1), duplicate recessive genes (9:7), and dominant and recessive interaction (13:3).",
    "عندما تحدث التداخلات فوق الجينية بين جينين في التهجين ثنائي الصفة، يظهر في `F2` أقلّ من أربعة طُرُز ظاهرية. وهذه التداخلات ثنائية الجين ستّة أنواع: التفوّق السائد (`12 : 3 : 1`)، والتفوّق المتنحّي (`9 : 3 : 4`)، والجينات المضاعَفة ذات التأثير التراكمي (`9 : 6 : 1`)، والجينات السائدة المضاعَفة (`15 : 1`)، والجينات المتنحّية المضاعَفة (`9 : 7`)، وتداخل السائد والمتنحّي (`13 : 3`)."),
 IM("Explain dominant epistasis.", "اشرح التفوّق السائد.",
    "When out of two genes the dominant allele (e.g., A) of one gene masks the activity of the alleles of another gene (e.g., B) and expresses itself phenotypically, the A locus is said to be epistatic to the B locus. Because the dominant allele A can express itself in the presence of either B or b, this is called dominant epistasis. The alleles of the hypostatic gene B are expressed only when locus A carries two recessive alleles (aa). AA BB or Aa Bb and AA bb or Aa bb produce the same phenotype, whereas aa BB or aa Bb and aa bb produce two additional phenotypes. The classical 9:3:3:1 becomes 12:3:1.",
    "إذا حجب الأليل السائد لأحد الجينين (مثل `A`) فعل أليلات الجين الآخر (مثل `B`) وعبّر عن نفسه ظاهريًّا، قيل إنّ الموقع `A` متفوّق على الموقع `B`. ولأنّ `A` يُعبّر عن نفسه في وجود `B` أو `b`، سُمّي هذا التفوّق السائد. ولا تُعبَّر أليلات الجين الخاضع `B` إلّا إذا حمل الموقع `A` أليلين متنحّيين (`aa`). فالطُّرُز `AA BB` أو `Aa Bb` و`AA bb` أو `Aa bb` تُعطي الطراز نفسه، بينما يُعطي `aa BB` أو `aa Bb` و`aa bb` طرازين إضافيين. وتتحوّل `9 : 3 : 3 : 1` إلى `12 : 3 : 1`."),
 IM("Solve the dog coat-colour example.", "حُلّ مثال لون فراء الكلاب.",
    "P1: white (Ii Bb) × white (Ii Bb). F1: 9/16 (I-B-) and 3/16 (I- bb) = 12/16 white; 3/16 (iiB-) = 3/16 black; 1/16 (iibb) = 1/16 brown.",
    "الجيل الأبوي: أبيض (`Ii Bb`) × أبيض (`Ii Bb`). والنسل: `9/16` (`I-B-`) و`3/16` (`I- bb`) = `12/16` أبيض؛ و`3/16` (`iiB-`) = `3/16` أسود؛ و`1/16` (`iibb`) = `1/16` بنّي."),
 IM("Explain recessive epistasis and give the mouse example.", "اشرح التفوّق المتنحّي واذكر مثال الفئران.",
    "If the recessive genotype at one locus (aa) suppresses the alleles of the other locus, that locus is said to exhibit recessive epistasis over the B- locus; only if the dominant allele is present at the A- locus can the alleles of the hypostatic B- locus be expressed, and the 9:3:3:1 ratio becomes 9:3:4. Example: in mice the most interesting case is recessive epistasis in coat colours. The common house mouse occurs in agouti, black and albino. Agouti is the wild type, with colour banded hairs: gray nearest the skin, then a yellow band, and a distal part that is either black or brown. The albino mouse lacks pigments totally and has white hairs and pink eyes.",
    "إذا كبت الطراز المتنحّي في أحد المواقع (`aa`) أليلات الموقع الآخر، قيل إنّ ذلك الموقع يُظهر تفوّقًا متنحّيًا على الموقع `B`؛ ولا تُعبَّر أليلات الموقع الخاضع `B` إلّا بوجود الأليل السائد في الموقع `A`، فتصير `9 : 3 : 3 : 1` هي `9 : 3 : 4`. ومثاله: أطرف حالة في الفئران هي التفوّق المتنحّي في ألوان الفراء؛ فالفأر المنزلي الشائع يأتي بألوان `agouti` والأسود والأمهق. و`agouti` هو الطراز البرّي بشعرات محزّمة: رمادية قرب الجلد، ثمّ حزمة صفراء، وجزء بعيد إمّا أسود أو بنّي. أمّا الأمهق فيفتقر إلى الأصبغة تمامًا، شعره أبيض وعيناه ورديّتان."),
 IM("Explain duplicate genes with cumulative effect and solve the wheat example.", "اشرح الجينات المضاعَفة ذات التأثير التراكمي وحُلّ مثال الحنطة.",
    "Certain phenotypic traits depend on the dominant alleles of two gene loci; when the dominant condition at either locus (but not both) produces the same phenotype, the F2 ratio becomes 9:6:1. Wheat: red is R-B-, white is rr bb, and R-bb and rrB- are brown. P1: red RRBB × white rrbb. F1: RrBb, red. F2: 9/16 (R-B-) red; 3/16 (R-bb) and 3/16 (rrB-) = 6/16 brown; 1/16 (rrbb) white.",
    "تعتمد بعض الصفات الظاهرية على الأليلات السائدة لموقعين؛ فإذا أعطت الحالة السائدة في أيّ من الموقعين — لا في كليهما — الطراز نفسه، صارت نسبة `F2` هي `9 : 6 : 1`. وفي الحنطة: الأحمر `R-B-`، والأبيض `rr bb`، و`R-bb` و`rrB-` بنّيان. الجيل الأبوي: أحمر `RRBB` × أبيض `rrbb`. و`F1`: `RrBb` أحمر. و`F2`: `9/16` (`R-B-`) أحمر؛ و`3/16` (`R-bb`) و`3/16` (`rrB-`) = `6/16` بنّي؛ و`1/16` (`rrbb`) أبيض."),
 IM("Explain duplicate dominant genes and duplicate recessive genes.", "اشرح الجينات السائدة المضاعَفة والجينات المتنحّية المضاعَفة.",
    "Duplicate dominant genes (15:1): the 9:3:3:1 ratio is modified into 15:1 if the dominant alleles of both loci each produce the same phenotype without cumulative effect. Duplicate recessive genes (9:7): where identical phenotypes are produced by both homozygous recessive genotypes, the F2 ratio becomes 9:7; the genotypes aaB-, A-bb and aabb produce one phenotype, and both dominant alleles, when present together, complement each other and produce a different phenotype.",
    "الجينات السائدة المضاعَفة (`15 : 1`): تتحوّل `9 : 3 : 3 : 1` إلى `15 : 1` إذا كان الأليل السائد في كلٍّ من الموقعين يُعطي الطراز نفسه بلا تأثير تراكمي. والجينات المتنحّية المضاعَفة (`9 : 7`): حيث يُعطي الطرازان المتنحّيان المتماثلا الزيجوت طُرُزًا متطابقة تصير نسبة `F2` هي `9 : 7`؛ فالطُّرُز `aaB-` و`A-bb` و`aabb` تُعطي طرازًا واحدًا، والأليلان السائدان إذا اجتمعا تكامَلا وأعطيا طرازًا مختلفًا."),
 IM("Solve the sweet pea example.", "حُلّ مثال البازلاء الحلوة.",
    "P1: white (aaBB) × white (AAbb). F1: AaBb, purple. F2: 9/16 (A-B-) = 9/16 purple; 3/16 (A- bb), 3/16 (aaB-) and 1/16 (aabb) = 7/16 white. So the F2 approximates a 9:7 ratio, and the probable parental genotypes are aaBB and AAbb.",
    "الجيل الأبوي: أبيض (`aaBB`) × أبيض (`AAbb`). و`F1`: `AaBb` بنفسجي. و`F2`: `9/16` (`A-B-`) = `9/16` بنفسجي؛ و`3/16` (`A- bb`) و`3/16` (`aaB-`) و`1/16` (`aabb`) = `7/16` أبيض. فالجيل `F2` يقارب النسبة `9 : 7`، والطرازان الأبويان المحتملان هما `aaBB` و`AAbb`."),
 IM("Explain dominant and recessive interaction (13:3).", "اشرح تداخل السائد والمتنحّي (`13 : 3`).",
    "Only two F2 phenotypes result when a dominant genotype at one locus (e.g. A-) and the recessive genotype at the other (bb) produce the same phenotypic effect. Thus A-B-, A-bb and aabb produce one phenotype and aaB- produces another, in the ratio 13:3.",
    "لا ينتج في `F2` إلّا طرازان ظاهريان عندما يُعطي الطراز السائد في أحد الموقعين (مثل `A-`) والطراز المتنحّي في الآخر (`bb`) الأثر الظاهري نفسه. فتُعطي `A-B-` و`A-bb` و`aabb` طرازًا واحدًا، ويُعطي `aaB-` طرازًا آخر، بالنسبة `13 : 3`."),
]

mcq = balance(mcq, 505)

from flowfit import fit

meta = {"subject_en": "Human Genetics", "subject_ar": "الوراثة البشرية", "short_ar": "وراثة",
        "unit_label": "LAB", "kind": "Laboratories — عملي", "stage": "The third stage — الثالثة",
        "instructor": "م.م. نور م. فاضل",
        "unit_en": "Lab 5", "unit_ar": "العملي 5", "unit_no": "5",
        "title_en": "Epistatic interactions", "title_ar": "التداخلات فوق الجينية",
        "file_name": "BIOS - وراثة عملي المحاضرة الخامسة - التداخلات فوق الجينية"}
d = "/home/user/-/genetics-lab5-epistatic-interactions"
json.dump({"meta": meta, "blocks": ltr_all(tighten(blocks)),
           "questions": {"mcq": ltr_all(tighten(mcq)), "tf": ltr_all(tighten(tf)),
                         "traps": ltr_all(tighten(traps)), "important": ltr_all(tighten(important))}},
          open(d + "/lecture.json", "w"), ensure_ascii=False, indent=1)
fit(d, 0.05)
from collections import Counter
print("gen5b:", len([q for q in mcq if "answer" in q]), "MCQ", dict(sorted(Counter(q["answer"] for q in mcq if "answer" in q).items())),
      "| TF", len(tf), "| traps", len(traps), "| SA", len(important))
```
