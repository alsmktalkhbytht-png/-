---
source: BIOS-Obsidian/tools/scripts/gen7/g7.py
handouts: [genetics-lab7-sex-linked-inheritance]
saved: 2026-12-07
tags: [bios, code]
---
# g7.py — وراثة عملي 7 (الوراثة المرتبطة بالجنس): ملزمة كاملة + أسئلة مدمجة

```python
import json, os, re, sys
# Human Genetics practical, lab 7 — "Sex linked inheritance"
# (Word file, header "Human genetic lab. 7 / Noor. M. Fadhil. Stage 3"), no figures.
# The genotype/phenotype list is laid out in the source as aligned text, not as a drawn table.
# Third stage → blush, questions merged. Source 2026-12-07.
# Strict-content rules: English verbatim (the source's slips stay and are explained in BIOS notes),
# nothing added from outside the lecture. Q2–Q6 are given with no answers, so each is followed by a
# block labelled "BIOS solution", worked only from the lecture's own rules (as in lab 8).
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..")); from bidi import ltr_all
sys.path.insert(0, os.path.join(HERE, "..", "bac")); from bal import balance

def C(en, ar, **k): return dict(t="card", en=en, ar=ar, **k)
def SEC(en, ar): return dict(t="section", en=en, ar=ar)
def H2(en, ar): return dict(t="h2", en=en, ar=ar)
def L(le, la, en="", ar="", **k): return dict(t="card", en=en, ar=ar, list_en=le, list_ar=la, **k)
def N(en, ar): return dict(t="note", en=en, ar=ar, label=["BIOS note", "ملاحظة بايوس"])
def S(en, ar): return dict(t="note", en=en, ar=ar, label=["BIOS solution", "حلّ بايوس"])
def Q(en, ar, opts, ans, **k): return dict(en=en, ar=ar, options=[list(o) for o in opts], answer=ans, **k)
def TF(en, ar, a): return dict(en=en, ar=ar, answer="T" if a is True else "F" if a is False else a)
def TR(en, ar, ae, aa): return dict(en=en, ar=ar, answer_en=ae, answer_ar=aa)
IM = TR
O = lambda *o: list(o)

XC, XR, XRr, XH, XHh = "Xᶜ", "Xᴿ", "Xʳ", "Xᴴ", "Xʰ"

# Keep a short Latin run inside Arabic on one line: "9 : 3 : 4" → "9:3:4" and the remaining
# spaces → NBSP, so a ratio or a genotype pair like "Xᶜ Y" never breaks across lines.
NB = " "
def tight(s):
    def f(m):
        r = m.group(1)
        if len(r) <= 26 and r.count(" ") <= 3 and re.fullmatch(r"[A-Za-zᶜᴿʳᴴʰ0-9 :×+()\-–—/.,?’⁄]+", r):
            r = re.sub(r"\s*:\s*", ":", r).replace(" ", NB).replace("-", "\u2011")
        return "`" + r + "`"
    return re.sub(r"`([^`]*)`", f, s)
def tighten(o):
    if isinstance(o, str): return tight(o)
    if isinstance(o, list): return [tighten(x) for x in o]
    if isinstance(o, dict): return {k: tighten(v) for k, v in o.items()}
    return o

_SUP = "\u1d3f\u1d34\u1d9c\u02b3\u02b0"          # \u1d3f \u1d34 \u1d9c \u02b3 \u02b0 — dominant first, then recessive, then a bare X
_ORD = {c: i for i, c in enumerate(_SUP)}
def _g(a, b):
    """Combine two gametes; the X carrying the dominant/marked allele is written first."""
    if a == "Y": a, b = b, a
    if b == "Y": return a + b
    return a + b if _ORD.get(a[-1], 9) <= _ORD.get(b[-1], 9) else b + a
def PS(g1, g2, label_en="", label_ar=""):
    """rows = gametes of the first parent, columns = gametes of the second."""
    head = [["Gametes", "الأمشاج"]] + ["`%s`" % g for g in g2]
    rows = [["`%s`" % a] + ["`%s`" % _g(a, b) for b in g2] for a in g1]
    w = round(100.0 / (len(g2) + 1.5))
    return dict(t="table", head=head, rows=rows, key_cols=[0], style="summary",
                widths=["%d%%" % round(w * 1.5)] + ["%d%%" % w] * len(g2),
                label_en=label_en, label_ar=label_ar)

blocks = [
 SEC("Sex linked inheritance", "الوراثة المرتبطة بالجنس"),
 C("**Sex linked inheritance**: A genetic trait, having to do with the X and Y sex chromosomes. Genes that are carried by either sex chromosome are said to be sex linked. The inheritance of a trait that is determined by a gene located on sex chromosome, i.e., X and Y chromosome.",
   "**الوراثة المرتبطة بالجنس**: صفة وراثية لها علاقة بالكروموسومين الجنسيين `X` و`Y`. والجينات التي يحملها أيّ من الكروموسومين الجنسيين يُقال عنها إنّها **مرتبطة بالجنس**. وهي وراثة صفة يحدّدها جين يقع على كروموسوم جنسي، أي الكروموسوم `X` أو `Y`."),
 L(["Genes that control body characters are located on X chromosomes, are called as X-linked gene.",
    "The phenotypes controlled by X-linked genes are called X-linked characters and inheritance is called X-linked inheritance, e.g. Hemophilia, Color blindness, etc.",
    "Genes that control body characters are located on Y chromosomes, are called as Y-linked gene.",
    "The phenotypes controlled by Y-linked genes are called Y-linked characters and inheritance is called Y-linked inheritance, e.g. Hypertrichosis."],
   ["الجينات التي تتحكّم في صفات الجسم وتقع على الكروموسوم `X` تُسمّى **الجين المرتبط بـ`X`**.",
    "والطُّرُز الظاهرية التي تتحكّم فيها الجينات المرتبطة بـ`X` تُسمّى **الصفات المرتبطة بـ`X`**، وتُسمّى وراثتها **الوراثة المرتبطة بـ`X`**، ومثالها **الهيموفيليا** و**عمى الألوان** وغيرهما.",
    "والجينات التي تتحكّم في صفات الجسم وتقع على الكروموسوم `Y` تُسمّى **الجين المرتبط بـ`Y`**.",
    "والطُّرُز الظاهرية التي تتحكّم فيها الجينات المرتبطة بـ`Y` تُسمّى **الصفات المرتبطة بـ`Y`**، وتُسمّى وراثتها **الوراثة المرتبطة بـ`Y`**، ومثالها **كثرة الشعر** (`Hypertrichosis`)."]),
 N("The four bullets are written in the source with a comma where a relative pronoun is meant — “Genes that control body characters are located on X chromosomes, **are called as** X-linked gene” — and the meaning is: genes that control body characters **and are** located on the X chromosome are called X-linked genes. The same wording is repeated for the Y chromosome.",
   "البنود الأربعة مكتوبة في المصدر بفاصلة في موضع الاسم الموصول — «`are called as`» — والمقصود: الجينات التي تتحكّم في صفات الجسم **وتقع** على الكروموسوم `X` تُسمّى جينات مرتبطة بـ`X`. والصياغة نفسها مكرّرة مع الكروموسوم `Y`."),

 SEC("Color Vision Deficiency (CVD) or Color Blindness", "قصور رؤية الألوان أو عمى الألوان"),
 L(["Color blind individual cannot distinguish between red and green color.",
    "Red blindness is called protonopia and green blindness is called deutronopia.",
    "Color blindness is a recessive character caused by gene cc located on X chromosome.",
    "Normal person contain genes AA or Aa or A alone (Male & Female).",
    "Since it is X-linked, male possess only one gene, i.e., male is hemizygote for color blindness."],
   ["الشخص المصاب بعمى الألوان **لا يستطيع التمييز بين اللونين الأحمر والأخضر**.",
    "ويُسمّى **عمى الأحمر** `protonopia` و**عمى الأخضر** `deutronopia`.",
    "وعمى الألوان **صفة متنحّية** يسبّبها الجين `cc` الواقع على الكروموسوم `X`.",
    "أمّا الشخص الطبيعي فيحمل الجينات `AA` أو `Aa` أو `A` وحده (الذكر والأنثى).",
    "ولأنّها مرتبطة بـ`X`، فإنّ الذكر يملك **جينًا واحدًا فقط**، أي أنّه **أحادي الزيجوت** (`hemizygote`) لعمى الألوان."]),
 N("Two spellings and one symbol to watch. The names are printed “**protonopia**” and “**deutronopia**”; the standard spellings are **__protanopia__** (red blindness) and **__deuteranopia__** (green blindness). And “caused by gene **cc**” names the **genotype**, not the gene: the gene is `c`, and `cc` is the colour-blind genotype of a female. The lecture then writes the normal allele as **A** (`AA`, `Aa`, `A`) although the colour-blind allele was called `c`, so the two letters in these lines do not belong to one pair; the table below drops the letters altogether and marks the carrier chromosome as `Xᶜ`.",
   "إملاءان ورمزٌ ينبغي الانتباه إليها. الاسمان مطبوعان «`protonopia`» و«`deutronopia`»، والإملاء القياسي **`protanopia`** (عمى الأحمر) و**`deuteranopia`** (عمى الأخضر). وقولُه «`caused by gene cc`» يسمّي **الطراز الوراثي** لا الجين: فالجين هو `c`، و`cc` هو طراز الأنثى المصابة. ثمّ تكتب المحاضرة الأليل الطبيعي بحرف **`A`** (`AA` و`Aa` و`A`) مع أنّ أليل عمى الألوان سُمّي `c`، فالحرفان في هذين السطرين ليسا من زوج واحد؛ والجدول أدناه يترك الحروف أصلًا ويضع العلامة على الكروموسوم نفسه `Xᶜ`."),
 C("Color vision deficiency gene is X-linked and recessive.", "جين قصور رؤية الألوان **مرتبط بـ`X` ومتنحٍّ**."),
 dict(t="table", style="summary", label_en="Genotype and phenotype in colour blindness",
      label_ar="الطراز الوراثي والطراز الظاهري في عمى الألوان",
      head=[["Genotype", "الطراز الوراثي"], ["Phenotype", "الطراز الظاهري"]],
      key_cols=[0], widths=["32%", "68%"],
      rows=[["`X X`", ["Female with normal vision", "أنثى سليمة البصر"]],
            ["`Xᶜ X`", ["Carrier female with normal vision", "أنثى حاملة سليمة البصر"]],
            ["`Xᶜ Xᶜ`", ["Color blind female", "أنثى مصابة بعمى الألوان"]],
            ["`X Y`", ["Male with normal vision", "ذكر سليم البصر"]],
            ["`Xᶜ Y`", ["Color blind male", "ذكر مصاب بعمى الألوان"]]]),
 N("In the source this list is not a drawn table: it is two columns of **aligned text** under the words “Genotype” and “Phenotype”. It is set as a table here so that each genotype stays beside its phenotype; no entry has been changed. The letter `c` is printed in the source as a **raised** letter on the X — `Xᶜ` — which marks the X chromosome that carries the colour-blindness allele; a plain X carries the normal allele.",
   "هذه القائمة في المصدر **ليست جدولًا مرسومًا**، وإنّما عمودان من **النصّ المحاذى** تحت كلمتَي «`Genotype`» و«`Phenotype`». ووُضعت هنا جدولًا ليبقى كلّ طراز وراثي بإزاء طرازه الظاهري، ولم يُغيَّر أيّ محتوى. والحرف `c` مطبوع في المصدر **مرفوعًا** فوق الـ`X` — `Xᶜ` — وهو يدلّ على الكروموسوم `X` الحامل لأليل عمى الألوان، أمّا الـ`X` المجرّدة فتحمل الأليل الطبيعي."),
 N("The table is the whole rule of an X-linked recessive trait: a **female** needs the allele **twice** (`Xᶜ Xᶜ`) to show it, and with one copy (`Xᶜ X`) she is a **carrier** with normal vision. A **male** has one X only, so a single `Xᶜ` makes him colour blind — this is what the lecture means by calling him a **hemizygote**.",
   "الجدول يجمع قاعدة الصفة المتنحّية المرتبطة بـ`X` كلّها: فالأنثى تحتاج الأليل **مرّتين** (`Xᶜ Xᶜ`) حتى تُظهر الصفة، وبنسخة واحدة (`Xᶜ X`) تكون **حاملة** سليمة البصر. أمّا الذكر فليس عنده إلّا `X` واحدة، فيكفيه `Xᶜ` واحد ليكون مصابًا — وهذا ما تعنيه المحاضرة بوصفه **أحادي الزيجوت**."),

 SEC("Hemophilia", "الهيموفيليا (الناعور)"),
 L(["It is known as Bleeder’s disease due to delayed blood clotting.",
    "Delayed clotting is because of the absence of antihemophilic globulin.",
    "In normal healthy individual, blood clots in 2 – 8 min but in hemophiliac individual, it is delayed for 20 min to 24 h resulting in continuous bleeding from the wound",
    "It is a sex-linked recessive character caused by recessive gene represented as hh and normal condition is due to dominant gene H.",
    "It is also X-linked and therefore male is hemizygote follows criss-cross inheritance."],
   ["تُعرف بـ**داء النزّافين** (`Bleeder’s disease`) بسبب **تأخّر تخثّر الدم**.",
    "وتأخّر التخثّر سببه **غياب الغلوبيولين المضادّ للهيموفيليا** (`antihemophilic globulin`).",
    "ففي الشخص السليم يتخثّر الدم خلال **`2 – 8` دقائق**، أمّا في المصاب بالهيموفيليا فيتأخّر من **20 دقيقة إلى 24 ساعة**، فينتج عن ذلك **نزف مستمرّ من الجرح**.",
    "وهي **صفة متنحّية مرتبطة بالجنس** يسبّبها جين متنحٍّ يُرمز له بـ`hh`، والحالة الطبيعية سببها الجين السائد `H`.",
    "وهي كذلك **مرتبطة بـ`X`**، ولذلك يكون الذكر **أحادي الزيجوت**، وتتبع **الوراثة المتصالبة** (`criss-cross inheritance`)."]),
 N("Here too “recessive gene represented as **hh**” names the **genotype**: the recessive allele is `h` and `hh` is the genotype of an affected female, while an affected male is `Xʰ Y`. **Criss-cross inheritance** is the pattern the lecture names twice: the father passes his X to his **daughters** and the mother passes an X to her **sons**, so the trait of a father appears in his grandsons through his daughters.",
   "هنا أيضًا قولُه «`represented as hh`» يسمّي **الطراز الوراثي**: فالأليل المتنحّي `h`، و`hh` طراز الأنثى المصابة، أمّا الذكر المصاب فطرازه `Xʰ Y`. و**الوراثة المتصالبة** هي النمط الذي تسمّيه المحاضرة مرّتين: الأب يُورث الـ`X` **لبناته**، والأمّ تُورث `X` **لأبنائها**، فتظهر صفة الأب في أحفاده من بناته."),

 SEC("Questions", "الأسئلة"),
 N("The lecture ends with six questions. **Q1** is answered in its own text; **Q2 to Q6 are given with no answers**, so each of them is followed by a block headed “BIOS solution”. These solutions are **our own working**, not part of the source, and they use nothing but the lecture's own rules: the colour-blindness and haemophilia alleles are X-linked and recessive, and a male is a hemizygote.",
   "تنتهي المحاضرة بستّة أسئلة. **السؤال 1** مُجاب عنه في نصّه؛ أمّا **الأسئلة 2 إلى 6 فبلا أجوبة**، فأُتبع كلّ واحد منها بكتلة عنوانها «حلّ بايوس». وهذه الحلول **من عملنا نحن** لا من المصدر، ولم نستعمل فيها غير قواعد المحاضرة نفسها: أليلا عمى الألوان والهيموفيليا مرتبطان بـ`X` ومتنحّيان، والذكر أحادي الزيجوت."),

 H2("Q1", "السؤال 1"),
 C("**Q 1- (i)** Marriage between color-blind man and normal vision woman. When color-blind man marries with a normal vision woman, then they will produce normal vision male and female individuals in F1. The marriage between a F1 normal vision woman and normal vision male will produce in F2 two normal vision female, one normal vision male and one color-blind male.",
   "**س1، الفرع (i)** زواج بين **رجل مصاب بعمى الألوان** و**امرأة سليمة البصر**. فعندما يتزوّج رجل مصاب بعمى الألوان من امرأة سليمة البصر يُنتجان في الجيل `F1` **ذكورًا وإناثًا سليمي البصر**. وزواج **امرأة سليمة البصر من `F1`** من **رجل سليم البصر** يُنتج في الجيل `F2`: **أنثيين سليمتَي البصر، وذكرًا سليم البصر، وذكرًا مصابًا بعمى الألوان**."),
 PS([XC, "Y"], ["X", "X"], "F1: colour-blind man Xᶜ Y × normal woman X X", "الجيل `F1`: رجل مصاب `Xᶜ Y` × امرأة سليمة `X X`"),
 PS([XC, "X"], ["X", "Y"], "F2: carrier woman Xᶜ X × normal man X Y", "الجيل `F2`: امرأة حاملة `Xᶜ X` × رجل سليم `X Y`"),
 S("The two squares show what the lecture states in words. In F1 the daughters are `Xᶜ X` — carriers with normal vision — and the sons are `X Y`, normal; so every F1 individual has normal vision. When the F1 carrier woman marries a normal man, the F2 is `X X` and `Xᶜ X` (two females with normal vision), `X Y` (one normal male) and `Xᶜ Y` (one colour-blind male). This is criss-cross inheritance: the allele of the grandfather reappears in his grandson through his daughter.",
   "المربّعان يُظهران ما قالته المحاضرة بالكلام. ففي `F1` تكون البنات `Xᶜ X` — حاملات سليمات البصر — والأبناء `X Y` سليمون؛ فكلّ أفراد `F1` سليمو البصر. وحين تتزوّج المرأة الحاملة من `F1` رجلًا سليمًا يكون `F2`: `X X` و`Xᶜ X` (أنثيان سليمتا البصر)، و`X Y` (ذكر سليم)، و`Xᶜ Y` (ذكر مصاب). وهذه هي **الوراثة المتصالبة**: أليل الجدّ يعود للظهور في حفيده عن طريق ابنته."),
 N("The question is numbered “Q 1- **(i)**” in the source, but no part (ii) follows it.",
   "السؤال مرقّم في المصدر «`Q 1- (i)`»، لكن لا يوجد بعده جزء (`ii`)."),

 H2("Q2", "السؤال 2"),
 C("**Q2-** If red eye male fruit fly Drosophila (`XᴿY`) crosses with white-eyed female fruit fly (`XʳXʳ`), then what will be genotypes and phenotypic ratio of their offspring?",
   "**س2-** إذا هُجِّن **ذكر ذبابة الفاكهة الأحمر العين** (`XᴿY`) مع **أنثى ذبابة فاكهة بيضاء العين** (`XʳXʳ`)، فما **الطُّرُز الوراثية والنسبة الظاهرية** لنسلهما؟"),
 PS([XR, "Y"], [XRr, XRr], "Q2: XᴿY × XʳXʳ", "س2: `XᴿY` × `XʳXʳ`"),
 S("The father gives `Xᴿ` to every daughter and `Y` to every son; the mother gives `Xʳ` to all. The genotypes are 1 `XᴿXʳ` : 1 `XʳY`, that is **all the females `XᴿXʳ` and all the males `XʳY`**. In the phenotype every female is **red-eyed** (red is dominant) and every male is **white-eyed**, a ratio of **1 red-eyed female : 1 white-eyed male**, or 50% red to 50% white. This is criss-cross inheritance again: the daughters take the father's eye colour and the sons the mother's.",
   "الأب يُعطي `Xᴿ` لكلّ بنت و`Y` لكلّ ابن، والأمّ تُعطي `Xʳ` للجميع. فالطُّرُز `1 XᴿXʳ` : `1 XʳY`، أي أنّ **كلّ الإناث `XᴿXʳ` وكلّ الذكور `XʳY`**. وفي الطراز الظاهري تكون كلّ أنثى **حمراء العين** (لأنّ الأحمر سائد) وكلّ ذكر **أبيض العين**، فالنسبة **`1` أنثى حمراء : `1` ذكر أبيض**، أي `50%` أحمر و`50%` أبيض. وهذه هي الوراثة المتصالبة مرّة أخرى: البنات يأخذن لون عين الأب والأبناء لون عين الأمّ."),

 H2("Q3", "السؤال 3"),
 C("**Q3-** A female Drosophila of unknown genotype was crossed with a white-eyed male fly of genotype (`XʳY`). Half of the male and half of the female offspring were red-eyed, and half of the male and half of the female offspring were white eyed. What was the genotype of? the female fly?",
   "**س3-** هُجِّنت **أنثى ذبابة فاكهة مجهولة الطراز** مع **ذكر أبيض العين** طرازه (`XʳY`). فكان **نصف الذكور ونصف الإناث** في النسل **حمر العيون**، و**نصف الذكور ونصف الإناث** **بيض العيون**. فما طراز الأنثى الوراثي؟"),
 L(["a. `XᴿY`", "b. `XᴿXᴿ`", "C. `XʳY`", "d. `XᴿXʳ`"],
   ["أ. `XᴿY`", "ب. `XᴿXᴿ`", "ج. `XʳY`", "د. `XᴿXʳ`"]),
 PS([XR, XRr], [XRr, "Y"], "Q3: XᴿXʳ × XʳY", "س3: `XᴿXʳ` × `XʳY`"),
 S("The answer is **d — `XᴿXʳ`**. A heterozygous female gives `Xᴿ` to half her offspring and `Xʳ` to the other half, so the daughters are half `XᴿXʳ` (red) and half `XʳXʳ` (white), and the sons are half `XᴿY` (red) and half `XʳY` (white) — exactly the result described. A `XᴿXᴿ` female (option b) would give **all** red-eyed offspring, and options a and C are **male** genotypes, which cannot belong to a female fly.",
   "الجواب **د — `XᴿXʳ`**. فالأنثى المتغايرة تُعطي `Xᴿ` لنصف نسلها و`Xʳ` للنصف الآخر، فتكون البنات نصفهنّ `XᴿXʳ` (حمر) ونصفهنّ `XʳXʳ` (بيض)، والأبناء نصفهم `XᴿY` (حمر) ونصفهم `XʳY` (بيض) — وهو عين ما وُصف. أمّا الأنثى `XᴿXᴿ` (الخيار ب) فتُعطي نسلًا **كلّه أحمر العين**، والخياران أ وج **طرازان ذكريان** لا يصحّان لأنثى."),
 N("Options **a** (`XᴿY`) and **C** (`XʳY`) carry a Y chromosome, so they are the genotypes of **males**, although the question asks for the genotype of a **female** fly. The last sentence also carries a **question mark in its middle** — “the genotype **of?** the female fly?” — where the line simply breaks in the file; the option letters are printed a, b, **C**, d, with the third one capital; and the second option is followed by two stray marks in the file.",
   "الخياران **أ** (`XᴿY`) و**ج** (`XʳY`) يحملان كروموسوم `Y`، فهما طرازا **ذكرين**، مع أنّ السؤال يطلب طراز **أنثى**. وفي الجملة الأخيرة كذلك **علامة استفهام في وسطها** — «`the genotype of?`» — في موضع انكسار السطر في الملف؛ وطُبعت حروف الخيارات `a` و`b` و**`C`** و`d`، الثالث بحرف كبير؛ وبعد الخيار الثاني علامتان زائدتان في الملف."),

 H2("Q4", "السؤال 4"),
 C("**Q4.** Hemophilia in humans is due to an X-chromosome mutation. What will be the results of mating between a normal (non-carrier) female and a hemophiliac male?",
   "**س4.** الهيموفيليا في الإنسان سببها **طفرة في الكروموسوم `X`**. فما نتائج التزاوج بين **أنثى طبيعية (غير حاملة)** و**ذكر مصاب بالهيموفيليا**؟"),
 PS([XH, XH], [XHh, "Y"], "Q4: normal non-carrier female XᴴXᴴ × hemophiliac male XʰY", "س4: أنثى طبيعية غير حاملة `XᴴXᴴ` × ذكر مصاب `XʰY`"),
 S("The mother gives `Xᴴ` to every child and the father gives `Xʰ` to his daughters and `Y` to his sons. So every daughter is `Xᴴ Xʰ` — **normal but a carrier** — and every son is `Xᴴ Y`, **normal and not a carrier**, since his X comes from the mother. **No child is a haemophiliac**, yet the disease can reappear in the next generation through the daughters: this is the criss-cross pattern the lecture mentions.",
   "الأمّ تُعطي `Xᴴ` لكلّ ولد، والأب يُعطي `Xʰ` لبناته و`Y` لأبنائه. فكلّ بنت `Xᴴ Xʰ` — **طبيعية لكنّها حاملة** — وكلّ ابن `Xᴴ Y`، **طبيعي وغير حامل**، لأنّ كروموسوم `X` عنده من الأمّ. فـ**لا يُصاب أيّ ولد بالمرض**، لكنّه قد يعود في الجيل التالي عن طريق البنات: وهذا هو النمط المتصالب الذي تذكره المحاضرة."),

 H2("Q5", "السؤال 5"),
 C("**Q5-** A sex – linked recessive gene (c) produces red – green color blindness in human. a normal woman whose father was color blind marries a color blind man.",
   "**س5-** جين **متنحٍّ مرتبط بالجنس** (`c`) يُحدث **عمى الألوان الأحمر–الأخضر** في الإنسان. وامرأة **سليمة البصر كان أبوها مصابًا بعمى الألوان** تزوّجت **رجلًا مصابًا بعمى الألوان**."),
 L(["a. what genotypes are possible for the mother of the color blind man?",
    "b. what are the chances that the first child from this marriage will be a color blind boy?",
    "c. of all the girls produced by these parents, what percentage in expected to be color blind?",
    "d. of all the children (sex unspecified) from these parents, what proportion is expected to be normal."],
   ["أ. ما **الطُّرُز الوراثية الممكنة لأمّ الرجل المصاب** بعمى الألوان؟",
    "ب. ما **احتمال أن يكون الطفل الأوّل** من هذا الزواج **ولدًا مصابًا** بعمى الألوان؟",
    "ج. من **مجموع البنات** الناتجات من هذين الأبوين، ما **النسبة المئوية** المتوقّعة للمصابات بعمى الألوان؟",
    "د. من **مجموع الأولاد** (بلا تحديد الجنس)، ما **النسبة** المتوقّعة أن تكون **سليمة**؟"]),
 PS([XC, "X"], [XC, "Y"], "Q5: carrier woman Xᶜ X × colour-blind man Xᶜ Y", "س5: امرأة حاملة `Xᶜ X` × رجل مصاب `Xᶜ Y`"),
 S("**First the parents.** The woman has normal vision, so she is not `Xᶜ Xᶜ`; but her father was colour blind (`Xᶜ Y`) and a father gives his X to every daughter, so she must carry his `Xᶜ`: she is `Xᶜ X`, a carrier. The husband is `Xᶜ Y`. The square above is their cross.",
   "**أوّلًا الأبوان.** المرأة سليمة البصر فهي ليست `Xᶜ Xᶜ`؛ لكنّ أباها كان مصابًا (`Xᶜ Y`)، والأب يُعطي كروموسوم `X` لكلّ بنت، فلا بدّ أنّها تحمل `Xᶜ` منه: فهي `Xᶜ X` حاملة. والزوج `Xᶜ Y`. والمربّع أعلاه هو تهجينهما."),
 L(["**a.** The colour-blind man is `Xᶜ Y`, and his single X came from his mother, so she carries at least one `Xᶜ`: she is either `Xᶜ X` (a carrier with normal vision) or `Xᶜ Xᶜ` (colour blind).",
    "**b.** The four equally likely children are `Xᶜ Xᶜ`, `Xᶜ X`, `Xᶜ Y` and `X Y`. The colour-blind boy is `Xᶜ Y`, one of the four, so the chance is **1/4 = 25%**.",
    "**c.** The girls are `Xᶜ Xᶜ` and `Xᶜ X`; the first is colour blind and the second is a carrier with normal vision, so **50% of the girls** are expected to be colour blind.",
    "**d.** Of the four children, `Xᶜ X` (a carrier girl with normal vision) and `X Y` (a normal boy) have normal vision, so **1/2 of all the children** are expected to be normal."],
   ["**أ.** الرجل المصاب `Xᶜ Y`، وكروموسوم `X` الوحيد عنده جاءه من أمّه، فهي تحمل `Xᶜ` واحدًا على الأقلّ: فهي إمّا `Xᶜ X` (حاملة سليمة البصر) أو `Xᶜ Xᶜ` (مصابة).",
    "**ب.** الأولاد الأربعة المتساوو الاحتمال هم `Xᶜ Xᶜ` و`Xᶜ X` و`Xᶜ Y` و`X Y`. والولد المصاب هو `Xᶜ Y`، واحد من أربعة، فالاحتمال **`1/4` = `25%`**.",
    "**ج.** البنتان `Xᶜ Xᶜ` و`Xᶜ X`؛ الأولى مصابة والثانية حاملة سليمة البصر، فالمتوقّع أن تكون **`50%` من البنات** مصابات بعمى الألوان.",
    "**د.** من الأولاد الأربعة، `Xᶜ X` (بنت حاملة سليمة البصر) و`X Y` (ولد سليم) سليما البصر، فالمتوقّع أن يكون **`1/2` من مجموع الأولاد** سليمًا."],
   "**BIOS solution — the four parts**:", "**حلّ بايوس — الأجزاء الأربعة**:"),
 N("In part (c) the source prints “what percentage **in** expected to be color blind”, where the word meant is **is**.",
   "في الجزء (ج) طُبع في المصدر «`percentage in expected`»، والكلمة المقصودة **`is`** لا **`in`**."),

 H2("Q6", "السؤال 6"),
 C("**Q6 -** In Drosophila, the gene for white eye color is X-linked and recessive to another X-linked, dominant gene for red-eye color. It is discovered by Morgan in 1910. Following crosses between white eyed and red eyed Drosophila will make clear the characteristic criss-cross inheritance of gene for white eyed color in it:",
   "**س6 -** في **ذبابة الفاكهة** يكون جين **لون العين الأبيض** مرتبطًا بـ`X` ومتنحّيًا أمام جين آخر مرتبط بـ`X` **سائد للون العين الأحمر**. وقد اكتشف ذلك **مورغان سنة 1910**. والتهجينان الآتيان بين الذباب الأبيض العين والأحمر العين يوضّحان **الوراثة المتصالبة** المميّزة لجين اللون الأبيض فيها:"),
 C("**(a) Red eyed female × White eyed male** If a wild red eyed female Drosophila is crossed with a mutant white eyed male Drosophila, all the F1 individuals irrespective of their sex have red eyes.",
   "**(أ) أنثى حمراء العين × ذكر أبيض العين**: إذا هُجِّنت **أنثى برّية حمراء العين** مع **ذكر طافر أبيض العين**، كانت كلّ أفراد `F1` **حمراء العيون** بغضّ النظر عن جنسها."),
 PS([XR, XR], [XRr, "Y"], "Q6 (a): XᴿXᴿ × XʳY", "س6 (أ): `XᴿXᴿ` × `XʳY`"),
 S("The wild red-eyed female is `XᴿXᴿ` and the mutant male is `XʳY`. The daughters are `XᴿXʳ` and the sons `XᴿY`, so **all the F1 are red-eyed**, as the lecture says; the daughters carry the white allele without showing it.",
   "الأنثى البرّية الحمراء `XᴿXᴿ` والذكر الطافر `XʳY`. فالبنات `XᴿXʳ` والأبناء `XᴿY`، فيكون **كلّ `F1` أحمر العين** كما تقول المحاضرة؛ والبنات يحملن أليل الأبيض من غير أن يُظهرنه."),
 C("**(b) White eyed female × Red eyed male**. When a white eyed female Drosophila is crossed with a red eyed male Drosophila, all the female individuals in the F1 generation are red eyed.",
   "**(ب) أنثى بيضاء العين × ذكر أحمر العين**: إذا هُجِّنت **أنثى بيضاء العين** مع **ذكر أحمر العين**، كانت كلّ **الإناث** في الجيل `F1` **حمراء العيون**."),
 PS([XRr, XRr], [XR, "Y"], "Q6 (b): XʳXʳ × XᴿY", "س6 (ب): `XʳXʳ` × `XᴿY`"),
 S("The white-eyed female is `XʳXʳ` and the red-eyed male `XᴿY`. The daughters are `XᴿXʳ`, red-eyed as the lecture says; and the sons are `XʳY`, so **all the males of the F1 are white-eyed**. This is the criss-cross itself: the daughters take the father's colour and the sons the mother's.",
   "الأنثى البيضاء `XʳXʳ` والذكر الأحمر `XᴿY`. فالبنات `XᴿXʳ` حمراء العيون كما تقول المحاضرة؛ والأبناء `XʳY`، فتكون **كلّ ذكور `F1` بيضاء العيون**. وهذا هو التصالب نفسه: البنات يأخذن لون الأب والأبناء لون الأمّ."),
 N("The sentence of cross (b) stops at the females — “all the female individuals in the F1 generation are red eyed” — and **says nothing about the males**, although they are the whole point of the example: they are white-eyed, and that is what makes the inheritance “criss-cross”. Cross (a), by contrast, names both sexes (“irrespective of their sex”).",
   "جملة التهجين (ب) تقف عند الإناث — فكلّهنّ «`are red eyed`» — و**لا تقول شيئًا عن الذكور**، مع أنّهم مقصود المثال كلّه: فهم بيض العيون، وهذا هو ما يجعل الوراثة «متصالبة». أمّا التهجين (أ) فقد ذكر الجنسين معًا («`irrespective of their sex`» أي مهما كان جنسهم)."),
]

mcq = [
 {"topic_en": "Sex linked inheritance — the definition", "topic_ar": "الوراثة المرتبطة بالجنس — التعريف"},
 Q("A sex-linked trait has to do with:", "الصفة المرتبطة بالجنس لها علاقة بـ:",
   O(("The X and Y sex chromosomes", "الكروموسومين الجنسيين `X` و`Y`"), ("The autosomes only", "الكروموسومات الجسمية فقط"), ("The mitochondrial DNA", "الحمض النووي للميتوكوندريا"), ("The nucleolus", "النوية")), "a"),
 Q("Genes that are carried by either sex chromosome are said to be:", "الجينات التي يحملها أيّ من الكروموسومين الجنسيين يُقال عنها إنّها:",
   O(("Sex linked", "مرتبطة بالجنس"), ("Sex limited", "محدودة بالجنس"), ("Sex influenced", "متأثّرة بالجنس"), ("Autosomal", "جسمية")), "a"),
 Q("Genes controlling body characters that are located on the X chromosome are called:", "الجينات التي تتحكّم في صفات الجسم وتقع على الكروموسوم `X` تُسمّى:",
   O(("X-linked genes", "جينات مرتبطة بـ`X`"), ("Y-linked genes", "جينات مرتبطة بـ`Y`"), ("Autosomal genes", "جينات جسمية"), ("Hemizygous genes", "جينات أحادية الزيجوت")), "a"),
 Q("The inheritance of phenotypes controlled by X-linked genes is called:", "وراثة الطُّرُز الظاهرية التي تتحكّم فيها الجينات المرتبطة بـ`X` تُسمّى:",
   O(("X-linked inheritance", "الوراثة المرتبطة بـ`X`"), ("Y-linked inheritance", "الوراثة المرتبطة بـ`Y`"), ("Autosomal inheritance", "الوراثة الجسمية"), ("Maternal inheritance", "الوراثة الأمومية")), "a"),
 Q("The examples of X-linked characters given in the lecture are:", "أمثلة الصفات المرتبطة بـ`X` المذكورة في المحاضرة:",
   O(("Hemophilia and colour blindness", "الهيموفيليا وعمى الألوان"), ("Hypertrichosis and hemophilia", "كثرة الشعر والهيموفيليا"), ("Hypertrichosis only", "كثرة الشعر فقط"), ("Pattern baldness and colour blindness", "الصلع النمطي وعمى الألوان")), "a"),
 Q("The example of a Y-linked character given in the lecture is:", "مثال الصفة المرتبطة بـ`Y` المذكور في المحاضرة:",
   O(("Hypertrichosis", "كثرة الشعر `Hypertrichosis`"), ("Hemophilia", "الهيموفيليا"), ("Colour blindness", "عمى الألوان"), ("Albinism", "المهق")), "a"),
 Q("A trait determined by a gene located on a sex chromosome is inherited by:", "الصفة التي يحدّدها جين واقع على كروموسوم جنسي تُورَث بـ:",
   O(("Sex linked inheritance", "الوراثة المرتبطة بالجنس"), ("Sex limited inheritance", "الوراثة المحدودة بالجنس"), ("Cytoplasmic inheritance", "الوراثة السيتوبلازمية"), ("Polygenic inheritance", "الوراثة متعدّدة الجينات")), "a"),

 {"topic_en": "Colour blindness", "topic_ar": "عمى الألوان"},
 Q("A colour blind individual cannot distinguish between:", "المصاب بعمى الألوان لا يستطيع التمييز بين:",
   O(("Red and green colour", "اللونين الأحمر والأخضر"), ("Blue and yellow colour", "اللونين الأزرق والأصفر"), ("Black and white", "الأسود والأبيض"), ("Red and blue colour", "اللونين الأحمر والأزرق")), "a"),
 Q("Red blindness is called:", "عمى الأحمر يُسمّى:",
   O(("Protonopia", "`protonopia`"), ("Deutronopia", "`deutronopia`"), ("Hypertrichosis", "`Hypertrichosis`"), ("Hemizygosis", "`hemizygosis`")), "a"),
 Q("Green blindness is called:", "عمى الأخضر يُسمّى:",
   O(("Deutronopia", "`deutronopia`"), ("Protonopia", "`protonopia`"), ("Hemophilia", "الهيموفيليا"), ("Hypertrichosis", "`Hypertrichosis`")), "a"),
 Q("Colour blindness is:", "عمى الألوان:",
   O(("A recessive character", "صفة متنحّية"), ("A dominant character", "صفة سائدة"), ("A codominant character", "صفة مشتركة السيادة"), ("An autosomal dominant character", "صفة جسمية سائدة")), "a"),
 Q("According to the lecture, the gene of colour blindness is located on:", "بحسب المحاضرة، يقع جين عمى الألوان على:",
   O(("The X chromosome", "الكروموسوم `X`"), ("The Y chromosome", "الكروموسوم `Y`"), ("An autosome", "كروموسوم جسمي"), ("Both X and Y", "`X` و`Y` معًا")), "a"),
 Q("The lecture says a normal person contains the genes:", "تقول المحاضرة إنّ الشخص الطبيعي يحمل الجينات:",
   O(("AA or Aa or A alone", "`AA` أو `Aa` أو `A` وحده"), ("cc only", "`cc` فقط"), ("AA only", "`AA` فقط"), ("Aa only", "`Aa` فقط")), "a"),
 Q("Why does the male possess only one gene for colour blindness?", "لماذا يملك الذكر جينًا واحدًا فقط لعمى الألوان؟",
   O(("Because the trait is X-linked and he has one X chromosome", "لأنّ الصفة مرتبطة بـ`X` وعنده كروموسوم `X` واحد"), ("Because the gene is on the Y chromosome", "لأنّ الجين على الكروموسوم `Y`"), ("Because the gene is dominant in males", "لأنّ الجين سائد في الذكور"), ("Because he inherits it from his father", "لأنّه يرثه من أبيه")), "a"),
 Q("A male carrying one colour-blindness allele is said to be:", "الذكر الذي يحمل أليل عمى ألوان واحدًا يُقال عنه إنّه:",
   O(("A hemizygote", "أحادي الزيجوت `hemizygote`"), ("A homozygote", "متماثل الزيجوت"), ("A heterozygote", "متغاير الزيجوت"), ("A carrier", "حامل")), "a"),
 Q("The colour vision deficiency gene is:", "جين قصور رؤية الألوان:",
   O(("X-linked and recessive", "مرتبط بـ`X` ومتنحٍّ"), ("X-linked and dominant", "مرتبط بـ`X` وسائد"), ("Y-linked and recessive", "مرتبط بـ`Y` ومتنحٍّ"), ("Autosomal and recessive", "جسمي ومتنحٍّ")), "a"),

 {"topic_en": "The genotype table of colour blindness", "topic_ar": "جدول طُرُز عمى الألوان"},
 Q("According to the table, the genotype Xᶜ X is:", "بحسب الجدول، الطراز `Xᶜ X` هو:",
   O(("Carrier female with normal vision", "أنثى حاملة سليمة البصر"), ("Color blind female", "أنثى مصابة بعمى الألوان"), ("Female with normal vision", "أنثى سليمة البصر"), ("Color blind male", "ذكر مصاب بعمى الألوان")), "a"),
 Q("According to the table, the genotype Xᶜ Xᶜ is:", "بحسب الجدول، الطراز `Xᶜ Xᶜ` هو:",
   O(("Color blind female", "أنثى مصابة بعمى الألوان"), ("Carrier female with normal vision", "أنثى حاملة سليمة البصر"), ("Female with normal vision", "أنثى سليمة البصر"), ("Color blind male", "ذكر مصاب بعمى الألوان")), "a"),
 Q("According to the table, the genotype Xᶜ Y is:", "بحسب الجدول، الطراز `Xᶜ Y` هو:",
   O(("Color blind male", "ذكر مصاب بعمى الألوان"), ("Male with normal vision", "ذكر سليم البصر"), ("Carrier male", "ذكر حامل"), ("Color blind female", "أنثى مصابة بعمى الألوان")), "a"),
 Q("According to the table, the genotype X Y is:", "بحسب الجدول، الطراز `X Y` هو:",
   O(("Male with normal vision", "ذكر سليم البصر"), ("Color blind male", "ذكر مصاب بعمى الألوان"), ("Carrier male with normal vision", "ذكر حامل سليم البصر"), ("Female with normal vision", "أنثى سليمة البصر")), "a"),
 Q("How many copies of the allele must a female carry to be colour blind?", "كم نسخة من الأليل يجب أن تحمل الأنثى حتى تكون مصابة بعمى الألوان؟",
   O(("Two", "نسختين"), ("One", "نسخة واحدة"), ("Three", "ثلاث نسخ"), ("None", "لا شيء")), "a"),
 Q("A female carrying one colour-blindness allele is:", "الأنثى الحاملة لأليل عمى ألوان واحد تكون:",
   O(("A carrier with normal vision", "حاملة سليمة البصر"), ("Colour blind", "مصابة بعمى الألوان"), ("Hemizygous", "أحادية الزيجوت"), ("Unable to pass it on", "غير قادرة على نقله")), "a"),

 {"topic_en": "Hemophilia", "topic_ar": "الهيموفيليا"},
 Q("Hemophilia is known as:", "تُعرف الهيموفيليا بـ:",
   O(("Bleeder's disease", "داء النزّافين `Bleeder’s disease`"), ("Bleeder's syndrome", "متلازمة النزّافين"), ("Clotting disease", "داء التخثّر"), ("Morgan's disease", "داء مورغان")), "a"),
 Q("Hemophilia is known as Bleeder's disease due to:", "سُمّيت الهيموفيليا بداء النزّافين بسبب:",
   O(("Delayed blood clotting", "تأخّر تخثّر الدم"), ("Rapid blood clotting", "سرعة تخثّر الدم"), ("Loss of red blood cells", "فقدان كريات الدم الحمراء"), ("Deficiency of iron", "عوز الحديد")), "a"),
 Q("The delayed clotting in hemophilia is because of the absence of:", "تأخّر التخثّر في الهيموفيليا سببه غياب:",
   O(("Antihemophilic globulin", "الغلوبيولين المضادّ للهيموفيليا"), ("Hemoglobin", "الهيموغلوبين"), ("Albumin", "الألبومين"), ("Fibrin only", "الفيبرين فقط")), "a"),
 Q("In a normal healthy individual, blood clots in:", "في الشخص السليم يتخثّر الدم خلال:",
   O(("2 – 8 min", "`2 – 8` دقائق"), ("20 min to 24 h", "من 20 دقيقة إلى 24 ساعة"), ("8 – 20 min", "`8 – 20` دقيقة"), ("Less than one minute", "أقلّ من دقيقة")), "a"),
 Q("In a hemophiliac individual, clotting is delayed for:", "في المصاب بالهيموفيليا يتأخّر التخثّر:",
   O(("20 min to 24 h", "من 20 دقيقة إلى 24 ساعة"), ("2 – 8 min", "`2 – 8` دقائق"), ("One week", "أسبوعًا"), ("8 – 20 h", "`8 – 20` ساعة")), "a"),
 Q("The result of the delayed clotting in hemophilia is:", "نتيجة تأخّر التخثّر في الهيموفيليا:",
   O(("Continuous bleeding from the wound", "نزف مستمرّ من الجرح"), ("Formation of clots inside the vessels", "تكوّن خثرات داخل الأوعية"), ("Loss of colour vision", "فقدان رؤية الألوان"), ("Excess hair growth", "فرط نموّ الشعر")), "a"),
 Q("Hemophilia is described in the lecture as:", "توصف الهيموفيليا في المحاضرة بأنّها:",
   O(("A sex-linked recessive character", "صفة متنحّية مرتبطة بالجنس"), ("A sex-linked dominant character", "صفة سائدة مرتبطة بالجنس"), ("An autosomal recessive character", "صفة جسمية متنحّية"), ("A Y-linked character", "صفة مرتبطة بـ`Y`")), "a"),
 Q("In hemophilia, the normal condition is due to:", "في الهيموفيليا، الحالة الطبيعية سببها:",
   O(("The dominant gene H", "الجين السائد `H`"), ("The recessive gene h", "الجين المتنحّي `h`"), ("The gene cc", "الجين `cc`"), ("The absence of any gene", "غياب أيّ جين")), "a"),
 Q("The lecture says that in hemophilia the male is a hemizygote and the trait follows:", "تقول المحاضرة إنّ الذكر في الهيموفيليا أحادي الزيجوت وإنّ الصفة تتبع:",
   O(("Criss-cross inheritance", "الوراثة المتصالبة"), ("Blending inheritance", "الوراثة المختلطة"), ("Maternal inheritance only", "الوراثة الأمومية فقط"), ("Codominance", "السيادة المشتركة")), "a"),

 {"topic_en": "The crosses of the lecture", "topic_ar": "تهجينات المحاضرة"},
 Q("In Q1, a colour-blind man marries a normal vision woman. The F1 individuals are:", "في السؤال 1، تزوّج رجل مصاب بعمى الألوان امرأة سليمة البصر. أفراد `F1`:",
   O(("Normal vision males and females", "ذكور وإناث سليمو البصر"), ("Colour blind males and females", "ذكور وإناث مصابون"), ("Colour blind males only", "ذكور مصابون فقط"), ("Colour blind females only", "إناث مصابات فقط")), "a"),
 Q("In Q1, the F2 from the F1 normal vision woman and a normal vision male is:", "في السؤال 1، الجيل `F2` من امرأة `F1` سليمة البصر ورجل سليم البصر:",
   O(("Two normal vision females, one normal vision male and one colour-blind male", "أنثيان سليمتا البصر وذكر سليم وذكر مصاب"), ("Two colour-blind females and two normal males", "أنثيان مصابتان وذكران سليمان"), ("All the children colour blind", "كلّ الأولاد مصابون"), ("All the children with normal vision", "كلّ الأولاد سليمو البصر")), "a"),
 Q("In Q1, the daughters of the colour-blind father are:", "في السؤال 1، بنات الأب المصاب بعمى الألوان:",
   O(("Carriers with normal vision", "حاملات سليمات البصر"), ("Colour blind", "مصابات بعمى الألوان"), ("Free of the allele", "خاليات من الأليل"), ("Hemizygous", "أحاديات الزيجوت")), "a"),
 Q("In Q2, the red-eyed male fruit fly has the genotype:", "في السؤال 2، ذكر ذبابة الفاكهة الأحمر العين طرازه:",
   O(("XᴿY", "`XᴿY`"), ("XʳY", "`XʳY`"), ("XᴿXʳ", "`XᴿXʳ`"), ("XʳXʳ", "`XʳXʳ`")), "a"),
 Q("In Q2, the white-eyed female fruit fly has the genotype:", "في السؤال 2، أنثى ذبابة الفاكهة البيضاء العين طرازها:",
   O(("XʳXʳ", "`XʳXʳ`"), ("XᴿXᴿ", "`XᴿXᴿ`"), ("XᴿXʳ", "`XᴿXʳ`"), ("XʳY", "`XʳY`")), "a"),
 Q("In Q2, the genotypes of the offspring are:", "في السؤال 2، الطُّرُز الوراثية للنسل:",
   O(("All females XᴿXʳ and all males XʳY", "كلّ الإناث `XᴿXʳ` وكلّ الذكور `XʳY`"), ("All females XʳXʳ and all males XᴿY", "كلّ الإناث `XʳXʳ` وكلّ الذكور `XᴿY`"), ("All the offspring XᴿXᴿ", "كلّ النسل `XᴿXᴿ`"), ("All the offspring XʳY", "كلّ النسل `XʳY`")), "a"),
 Q("In Q2, the phenotypic ratio of the offspring is:", "في السؤال 2، النسبة الظاهرية للنسل:",
   O(("1 red-eyed female : 1 white-eyed male", "`1` أنثى حمراء العين : `1` ذكر أبيض العين"), ("1 white-eyed female : 1 red-eyed male", "`1` أنثى بيضاء العين : `1` ذكر أحمر العين"), ("All red-eyed", "الكلّ أحمر العين"), ("3 red-eyed : 1 white-eyed", "`3` حمر : `1` أبيض")), "a"),
 Q("In Q3, the genotype of the unknown female fly is:", "في السؤال 3، طراز الأنثى المجهولة:",
   O(("XᴿXʳ", "`XᴿXʳ`"), ("XᴿXᴿ", "`XᴿXᴿ`"), ("XᴿY", "`XᴿY`"), ("XʳY", "`XʳY`")), "a"),
 Q("Why can options a and C of Q3 be ruled out at once?", "لماذا يُستبعد الخياران أ وج في السؤال 3 من أوّل نظرة؟",
   O(("They carry a Y chromosome, so they are male genotypes", "لأنّهما يحملان كروموسوم `Y` فهما طرازان ذكريان"), ("They carry two X chromosomes", "لأنّهما يحملان كروموسومَي `X`"), ("They are homozygous", "لأنّهما متماثلا الزيجوت"), ("They are heterozygous", "لأنّهما متغايرا الزيجوت")), "a"),
 Q("In Q3, what would a XᴿXᴿ female have produced with a XʳY male?", "في السؤال 3، ماذا كانت ستُنتج أنثى `XᴿXᴿ` مع ذكر `XʳY`؟",
   O(("All red-eyed offspring", "نسلًا كلّه أحمر العين"), ("All white-eyed offspring", "نسلًا كلّه أبيض العين"), ("Half red and half white in both sexes", "نصفًا أحمر ونصفًا أبيض في الجنسين"), ("Red-eyed males only", "ذكورًا حمر العيون فقط")), "a"),
 Q("In Q4, the daughters of a normal non-carrier mother and a hemophiliac father are:", "في السؤال 4، بنات أمّ طبيعية غير حاملة وأب مصاب بالهيموفيليا:",
   O(("Normal carriers", "طبيعيات حاملات"), ("Hemophiliacs", "مصابات"), ("Normal and not carriers", "طبيعيات غير حاملات"), ("Half of them hemophiliacs", "نصفهنّ مصابات")), "a"),
 Q("In Q4, the sons of that marriage are:", "في السؤال 4، أبناء ذلك الزواج:",
   O(("Normal and not carriers", "طبيعيون وغير حاملين"), ("All hemophiliacs", "كلّهم مصابون"), ("Half of them hemophiliacs", "نصفهم مصابون"), ("Carriers", "حاملون")), "a"),
 Q("In Q4, how many of the children are hemophiliacs?", "في السؤال 4، كم من الأولاد مصاب بالهيموفيليا؟",
   O(("None of them", "لا أحد منهم"), ("All the sons", "كلّ الأبناء"), ("All the daughters", "كلّ البنات"), ("Half of the children", "نصف الأولاد")), "a"),
 Q("In Q5, the genotype of the normal woman whose father was colour blind is:", "في السؤال 5، طراز المرأة السليمة التي كان أبوها مصابًا:",
   O(("Xᶜ X", "`Xᶜ X`"), ("X X", "`X X`"), ("Xᶜ Xᶜ", "`Xᶜ Xᶜ`"), ("Xᶜ Y", "`Xᶜ Y`")), "a"),
 Q("Why must that woman be a carrier?", "لماذا لا بدّ أن تكون تلك المرأة حاملة؟",
   O(("Because her father gives his X to every daughter", "لأنّ أباها يُعطي كروموسوم `X` لكلّ بنت"), ("Because her mother was colour blind", "لأنّ أمّها كانت مصابة"), ("Because she married a colour-blind man", "لأنّها تزوّجت رجلًا مصابًا"), ("Because the allele is dominant in women", "لأنّ الأليل سائد في النساء")), "a"),
 Q("In Q5 (a), the possible genotypes of the mother of the colour-blind man are:", "في السؤال 5 (أ)، الطُّرُز الممكنة لأمّ الرجل المصاب:",
   O(("Xᶜ X or Xᶜ Xᶜ", "`Xᶜ X` أو `Xᶜ Xᶜ`"), ("X X only", "`X X` فقط"), ("Xᶜ Xᶜ only", "`Xᶜ Xᶜ` فقط"), ("Xᶜ Y", "`Xᶜ Y`")), "a"),
 Q("In Q5 (b), the chance that the first child is a colour-blind boy is:", "في السؤال 5 (ب)، احتمال أن يكون الطفل الأوّل ولدًا مصابًا:",
   O(("1/4", "`1/4`"), ("1/2", "`1/2`"), ("3/4", "`3/4`"), ("1", "`1`")), "a"),
 Q("In Q5 (c), the percentage of the girls expected to be colour blind is:", "في السؤال 5 (ج)، النسبة المئوية المتوقّعة للبنات المصابات:",
   O(("50%", "`50%`"), ("25%", "`25%`"), ("75%", "`75%`"), ("100%", "`100%`")), "a"),
 Q("In Q5 (d), the proportion of all the children expected to be normal is:", "في السؤال 5 (د)، نسبة مجموع الأولاد المتوقّع أن تكون سليمة:",
   O(("1/2", "`1/2`"), ("1/4", "`1/4`"), ("3/4", "`3/4`"), ("None", "لا أحد")), "a"),
 Q("In Q6, the gene for white eye colour in Drosophila is:", "في السؤال 6، جين لون العين الأبيض في ذبابة الفاكهة:",
   O(("X-linked and recessive", "مرتبط بـ`X` ومتنحٍّ"), ("X-linked and dominant", "مرتبط بـ`X` وسائد"), ("Y-linked and recessive", "مرتبط بـ`Y` ومتنحٍّ"), ("Autosomal and dominant", "جسمي وسائد")), "a"),
 Q("In Q6, the gene for red eye colour in Drosophila is described as:", "في السؤال 6، جين لون العين الأحمر في ذبابة الفاكهة موصوف بأنّه:",
   O(("X-linked and dominant", "مرتبط بـ`X` وسائد"), ("X-linked and recessive", "مرتبط بـ`X` ومتنحٍّ"), ("Y-linked and dominant", "مرتبط بـ`Y` وسائد"), ("Autosomal and recessive", "جسمي ومتنحٍّ")), "a"),
 Q("Who discovered the white-eye gene of Drosophila, and when?", "من اكتشف جين العين البيضاء في ذبابة الفاكهة، ومتى؟",
   O(("Morgan in 1910", "مورغان سنة 1910"), ("Morgan in 1900", "مورغان سنة 1900"), ("Mendel in 1910", "مندل سنة 1910"), ("Landsteiner in 1910", "لاندشتاينر سنة 1910")), "a"),
 Q("In cross (a) of Q6, a wild red-eyed female × a mutant white-eyed male gives in F1:", "في التهجين (أ) من السؤال 6، أنثى برّية حمراء × ذكر طافر أبيض يُعطي في `F1`:",
   O(("All individuals red-eyed irrespective of sex", "كلّ الأفراد حمر العيون مهما كان جنسهم"), ("All individuals white-eyed", "كلّ الأفراد بيض العيون"), ("Red-eyed females and white-eyed males", "إناثًا حمرًا وذكورًا بيضًا"), ("White-eyed females and red-eyed males", "إناثًا بيضًا وذكورًا حمرًا")), "a"),
 Q("In cross (b) of Q6, a white-eyed female × a red-eyed male gives F1 females that are:", "في التهجين (ب) من السؤال 6، أنثى بيضاء × ذكر أحمر يُعطي إناث `F1`:",
   O(("Red eyed", "حمراء العيون"), ("White eyed", "بيضاء العيون"), ("Half red and half white", "نصفها أحمر ونصفها أبيض"), ("Without eyes", "بلا عيون")), "a"),
 Q("What does “criss-cross inheritance” mean in these crosses?", "ماذا تعني «الوراثة المتصالبة» في هذه التهجينات؟",
   O(("The daughters take the father's character and the sons the mother's", "البنات يأخذن صفة الأب والأبناء صفة الأمّ"), ("The sons take the father's character and the daughters the mother's", "الأبناء يأخذون صفة الأب والبنات صفة الأمّ"), ("All the children take the mother's character", "كلّ الأولاد يأخذون صفة الأمّ"), ("The character disappears in F1", "تختفي الصفة في `F1`")), "a"),
]

tf = [
 TF("Genes carried by either sex chromosome are said to be sex linked.", "الجينات التي يحملها أيّ من الكروموسومين الجنسيين يُقال عنها إنّها مرتبطة بالجنس.", True),
 TF("Hemophilia and colour blindness are given in the lecture as Y-linked characters.", "الهيموفيليا وعمى الألوان مذكورتان في المحاضرة صفتين مرتبطتين بـ`Y`.", False),
 TF("Hypertrichosis is the lecture's example of a Y-linked character.", "كثرة الشعر هي مثال المحاضرة على الصفة المرتبطة بـ`Y`.", True),
 TF("A colour blind individual cannot distinguish between red and green colour.", "المصاب بعمى الألوان لا يستطيع التمييز بين الأحمر والأخضر.", True),
 TF("According to the lecture, red blindness is called deutronopia.", "بحسب المحاضرة، عمى الأحمر يُسمّى `deutronopia`.", False),
 TF("Colour blindness is a dominant character located on the Y chromosome.", "عمى الألوان صفة سائدة تقع على الكروموسوم `Y`.", False),
 TF("The male is a hemizygote for colour blindness because he has only one X chromosome.", "الذكر أحادي الزيجوت لعمى الألوان لأنّ عنده كروموسوم `X` واحدًا فقط.", True),
 TF("According to the table, Xᶜ X is a colour blind female.", "بحسب الجدول، `Xᶜ X` أنثى مصابة بعمى الألوان.", False),
 TF("According to the table, Xᶜ Y is a colour blind male.", "بحسب الجدول، `Xᶜ Y` ذكر مصاب بعمى الألوان.", True),
 TF("Hemophilia is known as Bleeder's disease due to delayed blood clotting.", "تُعرف الهيموفيليا بداء النزّافين بسبب تأخّر تخثّر الدم.", True),
 TF("In a normal healthy individual, blood clots in 20 min to 24 h.", "في الشخص السليم يتخثّر الدم في مدّة من 20 دقيقة إلى 24 ساعة.", False),
 TF("The delayed clotting in hemophilia is because of the absence of antihemophilic globulin.", "تأخّر التخثّر في الهيموفيليا سببه غياب الغلوبيولين المضادّ للهيموفيليا.", True),
 TF("In Q2, all the female offspring of XᴿY × XʳXʳ are white-eyed.", "في السؤال 2، كلّ إناث نسل `XᴿY` × `XʳXʳ` بيض العيون.", False),
 TF("The gene for white eye colour in Drosophila was discovered by Morgan in 1910.", "اكتُشف جين لون العين الأبيض في ذبابة الفاكهة على يد مورغان سنة 1910.", True),
]

traps = [
 TR("A carrier female and a colour-blind female — is there a difference in what we can see?", "أنثى حاملة وأنثى مصابة — هل بينهما فرق فيما نراه؟",
    "Yes, and it is the whole point. `Xᶜ X` is a **carrier with normal vision**: she carries the allele and passes it on, but shows nothing. Only `Xᶜ Xᶜ`, with the allele on **both** X chromosomes, is colour blind.",
    "نعم، وهذا هو المقصود كلّه. فـ`Xᶜ X` **حاملة سليمة البصر**: تحمل الأليل وتنقله لكنّها لا تُظهر شيئًا. ولا تكون مصابة إلّا `Xᶜ Xᶜ`، أي من تحمل الأليل على **كلتا** الـ`X`."),
 TR("“Sex-linked” and “sex-influenced” — the same thing?", "«مرتبط بالجنس» و«متأثّر بالجنس» — شيء واحد؟",
    "No. A **sex-linked** gene sits on a sex chromosome, X or Y, as this lecture defines it. A sex-influenced gene is **autosomal**, and only its dominance changes with the sex of the bearer.",
    "لا. فالجين **المرتبط بالجنس** يقع على كروموسوم جنسي، `X` أو `Y`، كما تعرّفه هذه المحاضرة. أمّا الجين **المتأثّر بالجنس** فهو **جسمي**، وإنّما تتغيّر سيادته بتغيّر جنس حامله."),
 TR("The lecture writes the colour-blindness gene as “cc” and the normal as “AA or Aa” — are these two different genes?", "المحاضرة تكتب جين عمى الألوان «`cc`» والطبيعي «`AA` أو `Aa`» — فهل هما جينان مختلفان؟",
    "No, one gene with two alleles. The letters are simply not consistent in those two lines: `cc` is the **genotype** of an affected female and `A` stands for the normal allele. The table settles it by marking the chromosome itself: `Xᶜ` carries the colour-blindness allele, a plain X the normal one.",
    "لا، بل جين واحد بأليلين. والحروف في هذين السطرين غير متّسقة ليس إلّا: فـ`cc` هو **طراز** الأنثى المصابة، و`A` يرمز للأليل الطبيعي. والجدول يحسم الأمر بوضع العلامة على الكروموسوم نفسه: `Xᶜ` يحمل أليل عمى الألوان، والـ`X` المجرّدة تحمل الطبيعي."),
 TR("In Q4 the father is a haemophiliac — so are his sons?", "في السؤال 4 الأب مصاب بالهيموفيليا — فهل أبناؤه مصابون؟",
    "No, none of them. A father gives his sons the **Y**, not the X; their single X comes from the normal non-carrier mother, so every son is `Xᴴ Y`. It is the **daughters** who take his `Xʰ` and become carriers.",
    "لا، ولا واحد منهم. فالأب يُعطي أبناءه **الـ`Y`** لا الـ`X`؛ وكروموسوم `X` الوحيد عندهم من الأمّ الطبيعية غير الحاملة، فكلّ ابن `Xᴴ Y`. وإنّما **البنات** هنّ من يأخذن `Xʰ` فيصرن حاملات."),
 TR("In Q5 the answer to (b) is 1/4 and to (c) 50% — why two different numbers for the same cross?", "في السؤال 5 جواب (ب) `1/4` وجواب (ج) `50%` — فلِمَ رقمان مختلفان للتهجين نفسه؟",
    "Because they count over different groups. (b) asks for a colour-blind **boy** out of **all** the children, and he is one of the four, 1/4. (c) asks what share of the **girls** are colour blind, and of the two girls one is, 50%.",
    "لأنّهما يحسبان على مجموعتين مختلفتين. فـ(ب) يسأل عن **ولد** مصاب من **مجموع** الأولاد، وهو واحد من أربعة، أي `1/4`. أمّا (ج) فيسأل كم نصيب **البنات** المصابات، وبنت واحدة من اثنتين، أي `50%`."),
 TR("Cross (b) of Q6 says all the F1 females are red eyed — so is every F1 fly red eyed, as in cross (a)?", "التهجين (ب) من السؤال 6 يقول إنّ كلّ إناث `F1` حمراء العيون — فهل كلّ ذباب `F1` أحمر العين كما في (أ)؟",
    "No. In cross (b) the mother is `XʳXʳ`, so each son takes an `Xʳ` from her and a `Y` from his father: every F1 **male is white-eyed**. The lecture's sentence simply stops at the females.",
    "لا. ففي التهجين (ب) الأمّ `XʳXʳ`، فيأخذ كلّ ابن `Xʳ` منها و`Y` من أبيه: فكلّ **ذكر** في `F1` **أبيض العين**. وجملة المحاضرة تقف عند الإناث ليس إلّا."),
]

important = [
 IM("Define sex linked inheritance.", "عرّف الوراثة المرتبطة بالجنس.",
    "A genetic trait, having to do with the X and Y sex chromosomes. Genes that are carried by either sex chromosome are said to be sex linked. It is the inheritance of a trait that is determined by a gene located on a sex chromosome, i.e., the X and Y chromosome.",
    "صفة وراثية لها علاقة بالكروموسومين الجنسيين `X` و`Y`. والجينات التي يحملها أيّ من الكروموسومين الجنسيين يُقال عنها إنّها مرتبطة بالجنس. وهي وراثة صفة يحدّدها جين يقع على كروموسوم جنسي، أي `X` أو `Y`."),
 IM("Distinguish X-linked from Y-linked genes and characters, with the lecture's examples.", "فرّق بين الجينات والصفات المرتبطة بـ`X` والمرتبطة بـ`Y` مع أمثلة المحاضرة.",
    "Genes that control body characters and are located on the X chromosome are called X-linked genes; the phenotypes they control are X-linked characters and their inheritance is X-linked inheritance, e.g. hemophilia and colour blindness. Genes that control body characters and are located on the Y chromosome are called Y-linked genes; the phenotypes they control are Y-linked characters and their inheritance is Y-linked inheritance, e.g. hypertrichosis.",
    "الجينات التي تتحكّم في صفات الجسم وتقع على الكروموسوم `X` تُسمّى جينات مرتبطة بـ`X`، والطُّرُز التي تتحكّم فيها صفات مرتبطة بـ`X`، ووراثتها وراثة مرتبطة بـ`X`، ومثالها الهيموفيليا وعمى الألوان. والجينات التي تتحكّم في صفات الجسم وتقع على الكروموسوم `Y` تُسمّى جينات مرتبطة بـ`Y`، والطُّرُز التي تتحكّم فيها صفات مرتبطة بـ`Y`، ووراثتها وراثة مرتبطة بـ`Y`، ومثالها كثرة الشعر."),
 IM("Write what the lecture says about colour vision deficiency.", "اكتب ما تقوله المحاضرة عن قصور رؤية الألوان.",
    "A colour blind individual cannot distinguish between red and green colour. Red blindness is called protonopia and green blindness is called deutronopia. Colour blindness is a recessive character caused by a gene located on the X chromosome, while a normal person contains the genes AA or Aa or A alone, male and female. Since it is X-linked, the male possesses only one gene, i.e. the male is a hemizygote for colour blindness.",
    "المصاب بعمى الألوان لا يستطيع التمييز بين الأحمر والأخضر. ويُسمّى عمى الأحمر `protonopia` وعمى الأخضر `deutronopia`. وعمى الألوان صفة متنحّية يسبّبها جين واقع على الكروموسوم `X`، أمّا الشخص الطبيعي فيحمل `AA` أو `Aa` أو `A` وحده، ذكرًا كان أو أنثى. ولأنّها مرتبطة بـ`X` فإنّ الذكر يملك جينًا واحدًا فقط، أي أنّه أحادي الزيجوت لعمى الألوان."),
 IM("Write the genotype and phenotype table of colour blindness.", "اكتب جدول الطُّرُز الوراثية والظاهرية في عمى الألوان.",
    "X X: female with normal vision. Xᶜ X: carrier female with normal vision. Xᶜ Xᶜ: colour blind female. X Y: male with normal vision. Xᶜ Y: colour blind male.",
    "`X X`: أنثى سليمة البصر. `Xᶜ X`: أنثى حاملة سليمة البصر. `Xᶜ Xᶜ`: أنثى مصابة بعمى الألوان. `X Y`: ذكر سليم البصر. `Xᶜ Y`: ذكر مصاب بعمى الألوان."),
 IM("Write what the lecture says about hemophilia.", "اكتب ما تقوله المحاضرة عن الهيموفيليا.",
    "It is known as Bleeder's disease due to delayed blood clotting, and the delay is because of the absence of antihemophilic globulin. In a normal healthy individual blood clots in 2 – 8 min, but in a hemophiliac individual it is delayed for 20 min to 24 h, resulting in continuous bleeding from the wound. It is a sex-linked recessive character caused by a recessive gene, and the normal condition is due to the dominant gene H. It is also X-linked, and therefore the male is a hemizygote and it follows criss-cross inheritance.",
    "تُعرف بداء النزّافين بسبب تأخّر تخثّر الدم، وتأخّر التخثّر سببه غياب الغلوبيولين المضادّ للهيموفيليا. ففي الشخص السليم يتخثّر الدم خلال `2 – 8` دقائق، أمّا في المصاب فيتأخّر من 20 دقيقة إلى 24 ساعة، فينتج نزف مستمرّ من الجرح. وهي صفة متنحّية مرتبطة بالجنس يسبّبها جين متنحٍّ، والحالة الطبيعية سببها الجين السائد `H`. وهي كذلك مرتبطة بـ`X`، ولذلك يكون الذكر أحادي الزيجوت وتتبع الوراثة المتصالبة."),
 IM("A colour-blind man marries a normal vision woman. What are the F1 and the F2?", "رجل مصاب بعمى الألوان تزوّج امرأة سليمة البصر. ما `F1` و`F2`؟",
    "The man is Xᶜ Y and the woman X X, so in F1 the daughters are Xᶜ X, carriers with normal vision, and the sons are X Y, normal: every F1 individual has normal vision. When an F1 normal vision woman marries a normal vision male, the F2 is X X and Xᶜ X — two normal vision females — X Y, one normal vision male, and Xᶜ Y, one colour-blind male.",
    "الرجل `Xᶜ Y` والمرأة `X X`، ففي `F1` تكون البنات `Xᶜ X` حاملات سليمات البصر، والأبناء `X Y` سليمين: فكلّ أفراد `F1` سليمو البصر. وإذا تزوّجت امرأة سليمة البصر من `F1` رجلًا سليم البصر كان `F2`: `X X` و`Xᶜ X` — أنثيان سليمتا البصر — و`X Y` ذكرًا سليمًا، و`Xᶜ Y` ذكرًا مصابًا."),
 IM("A red-eyed male Drosophila (XᴿY) is crossed with a white-eyed female (XʳXʳ). Give the genotypes and the phenotypic ratio.", "هُجِّن ذكر ذبابة فاكهة أحمر العين (`XᴿY`) مع أنثى بيضاء العين (`XʳXʳ`). اذكر الطُّرُز والنسبة الظاهرية.",
    "The father gives Xᴿ to the daughters and Y to the sons, and the mother gives Xʳ to all, so the genotypes are 1 XᴿXʳ : 1 XʳY — all the females XᴿXʳ and all the males XʳY. In the phenotype every female is red-eyed and every male is white-eyed, a ratio of 1 red-eyed female : 1 white-eyed male.",
    "الأب يُعطي `Xᴿ` للبنات و`Y` للأبناء، والأمّ تُعطي `Xʳ` للجميع، فالطُّرُز `1 XᴿXʳ` : `1 XʳY` — كلّ الإناث `XᴿXʳ` وكلّ الذكور `XʳY`. وفي الطراز الظاهري كلّ أنثى حمراء العين وكلّ ذكر أبيض العين، بنسبة `1` أنثى حمراء : `1` ذكر أبيض."),
 IM("A normal woman whose father was colour blind marries a colour-blind man. Answer the four parts of the question.", "امرأة سليمة كان أبوها مصابًا بعمى الألوان تزوّجت رجلًا مصابًا. أجب عن أجزاء السؤال الأربعة.",
    "The woman is Xᶜ X and the man Xᶜ Y, so the children are Xᶜ Xᶜ, Xᶜ X, Xᶜ Y and X Y. (a) The mother of the colour-blind man gave him his Xᶜ, so she is Xᶜ X or Xᶜ Xᶜ. (b) The colour-blind boy Xᶜ Y is one of the four, so the chance is 1/4, 25%. (c) Of the two girls one is colour blind, so 50%. (d) Xᶜ X and X Y have normal vision, so 1/2 of all the children.",
    "المرأة `Xᶜ X` والرجل `Xᶜ Y`، فالأولاد `Xᶜ Xᶜ` و`Xᶜ X` و`Xᶜ Y` و`X Y`. (أ) أمّ الرجل المصاب أعطته `Xᶜ`، فهي `Xᶜ X` أو `Xᶜ Xᶜ`. (ب) الولد المصاب `Xᶜ Y` واحد من أربعة، فالاحتمال `1/4` أي `25%`. (ج) من البنتين واحدة مصابة، فـ`50%`. (د) `Xᶜ X` و`X Y` سليما البصر، فـ`1/2` من مجموع الأولاد."),
]

mcq = balance(mcq, 707)

from flowfit import fit

meta = {"subject_en": "Human Genetics", "subject_ar": "الوراثة البشرية", "short_ar": "وراثة",
        "unit_label": "LAB", "kind": "Laboratories — عملي", "stage": "The third stage — الثالثة",
        "instructor": "م.م. نور م. فاضل",
        "unit_en": "Lab 7", "unit_ar": "العملي 7", "unit_no": "7",
        "title_en": "Sex linked inheritance", "title_ar": "الوراثة المرتبطة بالجنس",
        "file_name": "BIOS - وراثة عملي المحاضرة السابعة"}
d = "/home/user/-/genetics-lab7-sex-linked-inheritance"
json.dump({"meta": meta, "blocks": ltr_all(tighten(blocks)),
           "questions": {"mcq": ltr_all(tighten(mcq)), "tf": ltr_all(tighten(tf)),
                         "traps": ltr_all(tighten(traps)), "important": ltr_all(tighten(important))}},
          open(d + "/lecture.json", "w"), ensure_ascii=False, indent=1)
fit(d, 0.05)
from collections import Counter
print("gen7:", len([q for q in mcq if "answer" in q]), "MCQ", dict(sorted(Counter(q["answer"] for q in mcq if "answer" in q).items())),
      "| TF", len(tf), "| traps", len(traps), "| SA", len(important))
```
