---
source: BIOS-Obsidian/tools/scripts/gen8/g8.py
handouts: [genetics-lab8-sex-influenced-traits]
saved: 2026-12-07
tags: [bios, code]
---
# g8.py — وراثة عملي 8 (الصفات المتأثّرة بالجنس): ملزمة كاملة + أسئلة مدمجة

```python
import json, os, re, sys
# Human Genetics practical, lab 8 — "Sex – Influenced Traits & Sex Limited Traits"
# (Word file, header "Human genetic lab. 8 / Noor. M. Fadhil. Stage 3"), no figures, one table.
# Third stage → blush, questions merged. Source 2026-12-07.
# Strict-content rules: English verbatim (the source's slips stay and are explained in BIOS notes),
# nothing added from outside the lecture. The lecture ends with seven exercises and gives NO answers:
# each one is followed by a block labelled "BIOS solution", worked only from the lecture's own rules.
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

# Keep a short Latin/number run inside Arabic on one line: "9 : 3 : 4" → "9:3:4" and the
# remaining spaces → NBSP, so a ratio or a genotype pair like "Bb" never breaks across lines.
NB = " "
def tight(s):
    def f(m):
        r = m.group(1)
        if len(r) <= 16 and re.fullmatch(r"[A-Za-z0-9 :×+()\-/.⁄]+", r):
            r = re.sub(r"\s*:\s*", ":", r).replace(" ", NB)
        return "`" + r + "`"
    return re.sub(r"`([^`]*)`", f, s)
def tighten(o):
    if isinstance(o, str): return tight(o)
    if isinstance(o, list): return [tighten(x) for x in o]
    if isinstance(o, dict): return {k: tighten(v) for k, v in o.items()}
    return o

# ---- Punnett square ----------------------------------------------------------
def _g(a, b):
    p = sorted([a, b], key=lambda x: (x.lower(), x.islower()))
    return p[0] + p[1]
def PS(g1, g2, label_en="", label_ar=""):
    """rows = gametes of the first parent, columns = gametes of the second."""
    head = [["Gametes", "الأمشاج"]] + ["`%s`" % g for g in g2]
    rows = [["`%s`" % a] + ["`%s`" % _g(a, b) for b in g2] for a in g1]
    w = round(100.0 / (len(g2) + 1.5))
    return dict(t="table", head=head, rows=rows, key_cols=[0], style="summary",
                widths=["%d%%" % round(w * 1.5)] + ["%d%%" % w] * len(g2),
                label_en=label_en, label_ar=label_ar)

blocks = [
 SEC("Sex – Influenced Traits & Sex Limited Traits", "الصفات المتأثّرة بالجنس والصفات المحدودة بالجنس"),
 C("**Sex – Influenced Traits & Sex Limited Traits**: are autosomal genes those whose dominance is influenced by the sex of the bearer. Thus, male and female individuals may be similar for a particular trait but give different phenotypic expressions of the same trait.",
   "**الصفات المتأثّرة بالجنس والصفات المحدودة بالجنس**: هي **جينات جسمية** (على الكروموسومات غير الجنسية) **تتأثّر سيادتها بجنس حاملها**. وعليه قد يتشابه الذكر والأنثى في صفة معيّنة، لكنّهما يُعطيان **تعبيرين ظاهريين مختلفين** للصفة نفسها."),
 N("Two things about this opening. **First**, the heading and the sentence run together in the original — “Sex – Influenced Traits & Sex Limited Traits : are autosomal genes those whose dominance is…” — so the sentence has no subject of its own and reads “are autosomal genes **those whose** dominance”, where “**whose** dominance” alone is meant. **Second**, what the sentence defines is the **sex-influenced** trait only; the **sex-limited** gene gets its own definition further down, and dominance there is not influenced by sex at all — the gene is simply expressed in one sex.",
   "أمران على هذه البداية. **الأوّل**: العنوان والجملة ملتصقان في الأصل — «`are autosomal genes those whose dominance`» — فالجملة بلا مُسنَد إليه خاصّ بها، وفيها «`those whose`» والمقصود «`whose`» وحدها. **والثاني**: ما تُعرّفه الجملة هو **الصفة المتأثّرة بالجنس** فقط؛ أمّا **الجين المحدود بالجنس** فله تعريفه بعد قليل، والسيادة فيه لا تتأثّر بالجنس أصلًا، وإنّما يُعبَّر عن الجين في أحد الجنسين."),
 C("Let us consider two sex – influenced traits simultaneously, pattern baldness and short index finger, both of which are dominant in men and recessive in woman.",
   "ولنأخذ صفتين متأثّرتين بالجنس معًا: **الصلع النمطي** و**قِصَر سبّابة اليد**، وكلتاهما **سائدة في الرجال متنحّية في النساء**."),
 C("In man the baldness may occur due to disease, radiation or thyroid defects but in some family’s baldness is found to be inherited trait. In such inherited baldness the hairs gradually become thin on head top, leaving ultimately a fringe of hair low on the head and commonly known as pattern baldness.",
   "وقد يحدث الصلع في الرجل بسبب **المرض** أو **الإشعاع** أو **اعتلالات الغدّة الدرقية**، لكنّه في بعض العائلات صفة **موروثة**. وفي هذا الصلع الموروث **يخفّ الشعر تدريجيًّا في أعلى الرأس**، فلا يبقى في النهاية إلّا **هُدْب من الشعر في أسفل الرأس**، وهو ما يُعرف عادةً بـ **الصلع النمطي**."),
 C("The gene B for baldness is found to be dominant in males and recessive in females. In heterozygous condition it expresses itself only in the presence of male hormones (in male sex):",
   "والجين `B` الخاصّ بالصلع **سائد في الذكور ومتنحٍّ في الإناث**. وفي الحالة **المتغايرة الزيجوت** لا يُعبّر عن نفسه إلّا بوجود **الهرمونات الذكرية** (في الجنس الذكري):"),
 dict(t="table", style="summary", label_en="Genotype and phenotype of the baldness gene",
      label_ar="الطراز الوراثي والطراز الظاهري لجين الصلع",
      head=[["Genotype", "الطراز الوراثي"], ["Phenotype — Man", "الطراز الظاهري — الرجل"], ["Phenotype — Woman", "الطراز الظاهري — المرأة"]],
      key_cols=[0], widths=["24%", "38%", "38%"],
      rows=[["`BB`", ["Bald", "أصلع"], ["Bald", "صلعاء"]],
            ["`Bb`", ["Bald", "أصلع"], ["Non Bald", "غير صلعاء"]],
            ["`bb`", ["Non Bald", "غير أصلع"], ["Non Bald", "غير صلعاء"]]]),
 N("In the original the table has **one** heading cell “Phenotype” spread over the two columns “Man” and “Woman”. A spread (merged) heading cannot be drawn here, so the word **Phenotype** is repeated in both headings instead. No entry of the table has been changed.",
   "في الأصل للجدول خانة عنوان **واحدة** هي «`Phenotype`» ممتدّة فوق عمودَي «`Man`» و«`Woman`». والعنوان الممتدّ (المدموج) لا يمكن رسمه هنا، فكُرِّرت كلمة **`Phenotype`** في العنوانين بدلًا من ذلك، ولم يُغيَّر أيّ محتوى في الجدول."),
 N("The table is the whole rule of a sex-influenced trait in one place: the **heterozygote** `Bb` is the only genotype that changes its appearance with sex — bald in a man, non-bald in a woman. The two homozygotes look the same in both sexes. So a **bald woman must be** `BB`, while a bald man may be `BB` **or** `Bb`.",
   "الجدول يجمع قاعدة الصفة المتأثّرة بالجنس كلّها في مكان واحد: **المتغاير** `Bb` هو **الطراز الوحيد** الذي يتغيّر مظهره بتغيّر الجنس — أصلع في الرجل، غير صلعاء في المرأة. أمّا المتماثلان فيتشابهان في الجنسين. ولذلك **المرأة الصلعاء لا تكون إلّا** `BB`، بينما الرجل الأصلع يكون `BB` **أو** `Bb`."),

 SEC("Sex-limited genes", "الجينات المحدودة بالجنس"),
 C("**Sex-limited genes** are ones that are inherited by both men and women but are normally only expressed in the phenotype of one of them. The heavy male beard is an example. While women have facial hair it is most often very fine and comparatively sparse.",
   "**الجينات المحدودة بالجنس** هي جينات **يرثها الرجال والنساء معًا**، لكنّها في العادة **لا تُعبَّر في الطراز الظاهري إلّا في أحدهما**. ومثالها **لحية الرجل الكثيفة**. فمع أنّ للنساء شعرًا في الوجه، إلّا أنّه في الأغلب **ناعم جدًّا وقليل الكثافة** نسبيًّا."),

 SEC("Questions", "الأسئلة"),
 N("The lecture ends with the seven questions below and **gives no answers**. Every “BIOS solution” after a question is **our own working**, not part of the source, and it uses nothing but the lecture's own rules: `B` is dominant in men and recessive in women, and the short index finger behaves in the same way.",
   "تنتهي المحاضرة بالأسئلة السبعة الآتية **ولا تُعطي لها أجوبة**. وكلّ «حلّ بايوس» بعد سؤال هو **من عملنا نحن** لا من المصدر، ولم نستعمل فيه غير قواعد المحاضرة نفسها: الجين `B` سائد في الرجال متنحٍّ في النساء، وقِصَر السبّابة يسلك المسلك نفسه."),

 H2("Q1", "السؤال 1"),
 C("**Q1**: A heterozygous bald man with long index finger marries a heterozygous long – fingered, bald woman. Determine the phenotype expectations for their children.",
   "**س1**: رجل **أصلع متغاير الزيجوت** و**طويل السبّابة** تزوّج امرأة **متغايرة الزيجوت طويلة السبّابة صلعاء**. جِد **التوقّعات الظاهرية** لأولادهما."),
 S("The man: heterozygous bald = `Bb`; long-fingered, and the short finger is dominant in men, so he carries no short allele = `ss`. The woman: bald, and a bald woman must be homozygous = `BB`; heterozygous long-fingered = `Ss`, because in a woman the short finger is recessive. The cross is `Bb ss × BB Ss`, and the two genes are followed one at a time.",
   "الرجل: أصلع متغاير = `Bb`؛ وطويل السبّابة، وقِصَر السبّابة سائد في الرجال، فهو إذن لا يحمل أليل القِصَر = `ss`. والمرأة: صلعاء، والمرأة الصلعاء لا تكون إلّا متماثلة = `BB`؛ ومتغايرة طويلة السبّابة = `Ss`، لأنّ القِصَر في المرأة متنحٍّ. فالتهجين هو `Bb ss × BB Ss`، ونتابع كلّ جين على حدة."),
 PS(["B", "b"], ["B", "B"], "Baldness gene: Bb × BB", "جين الصلع: `Bb` × `BB`"),
 PS(["s", "s"], ["S", "s"], "Index finger: ss × Ss", "السبّابة: `ss` × `Ss`"),
 L(["Baldness: 1/2 `BB` : 1/2 `Bb`. Every son is bald (both genotypes are bald in a man); among the daughters 1/2 are bald (`BB`) and 1/2 are non-bald (`Bb`).",
    "Index finger: 1/2 `Ss` : 1/2 `ss`. Among the sons 1/2 are short-fingered (`Ss`) and 1/2 long-fingered; every daughter is long-fingered, because `Ss` is long in a woman.",
    "Sons: 1/2 bald with a short index finger, 1/2 bald with a long index finger.",
    "Daughters: 1/2 bald with a long index finger, 1/2 non-bald with a long index finger."],
   ["**الصلع**: `1/2` `BB` : `1/2` `Bb`. فكلّ ابن أصلع (الطرازان كلاهما أصلع في الرجل)؛ وفي البنات `1/2` صلعاء (`BB`) و`1/2` غير صلعاء (`Bb`).",
    "**السبّابة**: `1/2` `Ss` : `1/2` `ss`. ففي الأبناء `1/2` قصير السبّابة (`Ss`) و`1/2` طويلها؛ وكلّ بنت طويلة السبّابة، لأنّ `Ss` في المرأة طويلة.",
    "**الأبناء**: `1/2` أصلع قصير السبّابة، و`1/2` أصلع طويل السبّابة.",
    "**البنات**: `1/2` صلعاء طويلة السبّابة، و`1/2` غير صلعاء طويلة السبّابة."],
   "**BIOS solution — the expected phenotypes**:", "**حلّ بايوس — الطُّرُز الظاهرية المتوقّعة**:"),

 H2("Q2", "السؤال 2"),
 C("**Q2**: the fourth (ring) finger of human may be longer or shorter then the second (index) finger. the short index finger is thought to be produced by a gene which is dominant in man and recessive in woman What kinds of children and with what frequency would the following marriages be likely to produce:",
   "**س2**: قد يكون **البنصر** (الإصبع الرابع) في الإنسان **أطول أو أقصر** من **السبّابة** (الإصبع الثاني). ويُعتقد أنّ **قِصَر السبّابة** ينتج عن جين **سائد في الرجل متنحٍّ في المرأة**. فما أنواع الأولاد وبأيّ تكرار يُتوقَّع أن تُنتجها الزيجات الآتية:"),
 L(["heterozygous short- fingered man X short- fingered woman.",
    "heterozygous long – fingered woman X homozygous short- fingered",
    "heterozygous short – fingered man X heterozygous long –fingered woman",
    "long – fingered man X short – fingered woman?"],
   ["رجل **قصير السبّابة متغاير الزيجوت** × امرأة **قصيرة السبّابة**.",
    "امرأة **طويلة السبّابة متغايرة الزيجوت** × **قصير السبّابة متماثل الزيجوت**",
    "رجل **قصير السبّابة متغاير الزيجوت** × امرأة **طويلة السبّابة متغايرة الزيجوت**",
    "رجل **طويل السبّابة** × امرأة **قصيرة السبّابة**؟"]),
 N("In the second marriage the source names only “homozygous short- fingered” without saying **man**; it is the husband, since the other parent is the woman. The third and fourth marriages give no zygosity for the woman, but her phenotype settles it: a **short-fingered woman must be** `SS` (short is recessive in women) and a **long-fingered man must be** `ss` (short is dominant in men).",
   "في الزيجة الثانية يذكر المصدر «`homozygous short- fingered`» فقط من غير كلمة **رجل**؛ وهو الزوج، لأنّ الطرف الآخر هو المرأة. أمّا الزيجتان الثالثة والرابعة فلم تُذكر فيهما حالة الزيجوت للمرأة، لكنّ طرازها الظاهري يحسمها: **المرأة قصيرة السبّابة لا تكون إلّا** `SS` (القِصَر متنحٍّ في النساء)، و**الرجل طويل السبّابة لا يكون إلّا** `ss` (القِصَر سائد في الرجال)."),
 S("**1 — `Ss` man × `SS` woman.** The children are 1/2 `SS` : 1/2 `Ss`. Every son is short-fingered; among the daughters 1/2 are short-fingered (`SS`) and 1/2 long-fingered (`Ss`). Of all the children, 3/4 are short-fingered and 1/4 long-fingered.",
   "**1 — رجل `Ss` × امرأة `SS`.** الأولاد `1/2` `SS` : `1/2` `Ss`. فكلّ ابن قصير السبّابة؛ وفي البنات `1/2` قصيرة (`SS`) و`1/2` طويلة (`Ss`). ومن مجموع الأولاد `3/4` قصار السبّابة و`1/4` طوالها."),
 S("**2 — `Ss` woman × `SS` man.** The genotypes are the same as in the first marriage, 1/2 `SS` : 1/2 `Ss`, so the outcome is the same: every son short-fingered, half the daughters short-fingered and half long-fingered.",
   "**2 — امرأة `Ss` × رجل `SS`.** الطُّرُز هي نفسها كما في الزيجة الأولى، `1/2` `SS` : `1/2` `Ss`، فالنتيجة واحدة: كلّ ابن قصير السبّابة، ونصف البنات قصيرات السبّابة ونصفهنّ طويلاتها."),
 PS(["S", "s"], ["S", "s"], "Third marriage: Ss × Ss", "الزيجة الثالثة: `Ss` × `Ss`"),
 S("**3 — `Ss` man × `Ss` woman.** The children are 1/4 `SS` : 2/4 `Ss` : 1/4 `ss`. Among the sons 3/4 are short-fingered (`SS` and `Ss`) and 1/4 long-fingered; among the daughters 1/4 are short-fingered (`SS`) and 3/4 long-fingered (`Ss` and `ss`).",
   "**3 — رجل `Ss` × امرأة `Ss`.** الأولاد `1/4` `SS` : `2/4` `Ss` : `1/4` `ss`. ففي الأبناء `3/4` قصار السبّابة (`SS` و`Ss`) و`1/4` طوالها؛ وفي البنات `1/4` قصيرة (`SS`) و`3/4` طويلة (`Ss` و`ss`)."),
 S("**4 — `ss` man × `SS` woman.** Every child is `Ss`: every son is short-fingered and every daughter is long-fingered.",
   "**4 — رجل `ss` × امرأة `SS`.** كلّ الأولاد `Ss`: فكلّ ابن قصير السبّابة وكلّ بنت طويلة السبّابة."),

 H2("Q3", "السؤال 3"),
 C("**Q3**: predict the genotypic and phenotypic ratios in the offspring if the mother is bald and the father is not bald?",
   "**س3**: تنبّأ بالنسب **الوراثية والظاهرية** في النسل إذا كانت **الأمّ صلعاء** و**الأب غير أصلع**."),
 S("A bald woman is `BB`; a man who is not bald is `bb`, because `Bb` would make him bald. The cross `BB × bb` gives one genotype only, `Bb` — a genotypic ratio of **100%** `Bb`. In the phenotype the two sexes part company: **every son is bald** and **every daughter is non-bald**, a phenotypic ratio of **1 bald : 1 non-bald** over all the children.",
   "المرأة الصلعاء `BB`؛ والرجل غير الأصلع `bb`، لأنّ `Bb` يجعله أصلع. والتهجين `BB` × `bb` يُعطي طرازًا وراثيًّا واحدًا هو `Bb` — أي نسبة وراثية **`100%`** `Bb`. أمّا في الطراز الظاهري فيفترق الجنسان: **كلّ ابن أصلع** و**كلّ بنت غير صلعاء**، فتكون النسبة الظاهرية **`1` أصلع : `1` غير أصلع** على مجموع الأولاد."),

 H2("Q4", "السؤال 4"),
 C("**Q4**: A dominant sex – limited gene is known to effect premature baldness in man but is without effect in woman.",
   "**س4**: جين **سائد محدود بالجنس** معروف بأنّه يُحدث **الصلع المبكّر في الرجل** ولا أثر له في المرأة."),
 L(["what proportion of the male offspring from parents, both of whom are heterozygous is expected to be bald prematurely?",
    "what proportion of all their children is expected to be prematurely?"],
   ["ما **نسبة النسل الذكري** من أبوين **كلاهما متغاير الزيجوت** المتوقّع أن يُصاب بالصلع المبكّر؟",
    "وما **نسبة مجموع أولادهما** المتوقّع أن يكون مبكّرًا (الصلع)؟"]),
 PS(["B", "b"], ["B", "b"], "Both parents heterozygous: Bb × Bb", "الأبوان متغايران: `Bb` × `Bb`"),
 S("`Bb × Bb` gives 1/4 `BB` : 2/4 `Bb` : 1/4 `bb`, so 3/4 of the children carry the dominant gene. **(1)** The gene is expressed in men only, so **3/4 of the male offspring** are prematurely bald. **(2)** The sons are half of all the children, so the prematurely bald are 1/2 × 3/4 = **3/8 of all their children**.",
   "`Bb` × `Bb` يُعطي `1/4` `BB` : `2/4` `Bb` : `1/4` `bb`، أي أنّ `3/4` الأولاد يحملون الجين السائد. **(1)** والجين لا يُعبَّر إلّا في الرجال، فـ**`3/4` النسل الذكري** مصاب بالصلع المبكّر. **(2)** والأبناء نصف مجموع الأولاد، فالمصابون بالصلع المبكّر `1/2` × `3/4` = **`3/8` من مجموع أولادهما**."),
 N("Two slips in this question. **First**, “**effect**” is a noun here; the verb meant is “**affect**”. **Second**, the second part reads “expected to be **prematurely**?” with the word **bald** left out. There is also a third point worth noticing: the question calls the gene **sex-limited**, while the lecture's own table treats baldness as **sex-influenced** — under the sex-limited reading the woman never shows the trait whatever her genotype, which is the reading used in the solution above.",
   "زلّتان في هذا السؤال. **الأولى**: كلمة «`effect`» اسم، والفعل المقصود هو «`affect`». **والثانية**: الجزء الثاني مكتوب «`expected to be prematurely?`» وقد سقطت منه كلمة «`bald`». وهناك أمر ثالث يستحقّ الانتباه: السؤال يصف الجين بأنّه **محدود بالجنس**، بينما جدول المحاضرة نفسه يعامل الصلع على أنّه **متأثّر بالجنس** — وعلى قراءة «المحدود بالجنس» لا تُظهر المرأة الصفة مهما كان طرازها، وهي القراءة المعتمدة في الحلّ أعلاه."),

 H2("Q5", "السؤال 5"),
 C("**Q5**: when a bald – headed man married to a normal hair woman, whereas both of them are hybrid. what is the ratio of the emergence of baldness in the offspring (males only)? ……….",
   "**س5**: عندما يتزوّج رجل **أصلع** من امرأة **ذات شعر طبيعي**، وكلاهما **هجين** (متغاير الزيجوت)، فما نسبة ظهور الصلع في النسل (**الذكور فقط**)؟ ………."),
 L(["a- 1 ⁄ 4", "b- 2 ⁄ 4", "c- 3 ⁄ 4", "d- 4 ⁄ 4"],
   ["أ- `1 ⁄ 4`", "ب- `2 ⁄ 4`", "ج- `3 ⁄ 4`", "د- `4 ⁄ 4`"]),
 S("Both parents are hybrid, that is `Bb` — a `Bb` man is bald and a `Bb` woman has normal hair, exactly as the table says. `Bb × Bb` gives 3/4 `B-` (`BB` and `Bb`), and in a man both of these are bald. The answer is **c — 3/4**.",
   "كلا الأبوين هجين، أي `Bb` — فالرجل `Bb` أصلع والمرأة `Bb` ذات شعر طبيعي، تمامًا كما يقول الجدول. و`Bb` × `Bb` يُعطي `3/4` `B-` (`BB` و`Bb`)، وكلاهما في الرجل أصلع. فالجواب **ج — `3/4`**."),

 H2("Q6", "السؤال 6"),
 C("**Q6**: when a bald – headed man ( pure) married to a normal hair woman ( hybrid ) , the possibility of the appearance of a daughter who doesn’t suffer from hair falling is …………..",
   "**س6**: عندما يتزوّج رجل **أصلع (نقيّ)** من امرأة **ذات شعر طبيعي (هجينة)**، فاحتمال ظهور **بنت لا تعاني من تساقط الشعر** هو …………."),
 L(["1- 25%", "2- 50 %", "3- 75 %", "4- 100%"],
   ["1- `25%`", "2- `50 %`", "3- `75 %`", "4- `100%`"]),
 PS(["B", "B"], ["B", "b"], "Q6: BB × Bb", "س6: `BB` × `Bb`"),
 S("A pure bald man is `BB` and a hybrid normal-haired woman is `Bb`. `BB × Bb` gives 1/2 `BB` : 1/2 `Bb`. A `BB` daughter is bald and a `Bb` daughter is not, so **half the daughters** have normal hair: the answer is **2 — 50%**.",
   "الرجل الأصلع النقيّ `BB` والمرأة الهجينة ذات الشعر الطبيعي `Bb`. و`BB` × `Bb` يُعطي `1/2` `BB` : `1/2` `Bb`. والبنت `BB` صلعاء والبنت `Bb` ليست صلعاء، فـ**نصف البنات** شعرهنّ طبيعي: والجواب **2 — `50%`**."),
 N("The question can be read in two ways, and the options allow both: among **the daughters** the answer is 50%, but if the chance is counted over **all the children** (half of whom are sons) it becomes 25%. The wording “the appearance of a daughter who doesn't suffer from hair falling” is the usual way of asking about the daughters, which is why 50% is given above.",
   "يحتمل السؤال قراءتين، والخيارات تسمح بهما: فبين **البنات** الجواب `50%`، أمّا إذا حُسب الاحتمال على **مجموع الأولاد** (ونصفهم ذكور) فيصير `25%`. وصيغة «ظهور بنت لا تعاني من تساقط الشعر» هي الطريقة المعتادة للسؤال عن البنات، ولذلك أُعطي `50%` أعلاه."),

 H2("Q7", "السؤال 7"),
 C("**Q7**: If both the mother and father have normal hair and their son suffers from baldness . so the possibility of having a female with normal hair is ……………….",
   "**س7**: إذا كان **الأب والأمّ كلاهما ذا شعر طبيعي** وابنهما **يعاني من الصلع**، فاحتمال أن تكون لهما **أنثى ذات شعر طبيعي** هو ……………."),
 L(["1- 25%", "2- 50 %", "3- 75 %", "4- 100%"],
   ["1- `25%`", "2- `50 %`", "3- `75 %`", "4- `100%`"]),
 S("The father has normal hair, so he is `bb` — a man with one `B` would be bald. The bald son therefore took his `B` from the mother, and she is `Bb`, which in a woman is normal hair. The cross `bb × Bb` gives 1/2 `Bb` : 1/2 `bb`, and in a woman **both** of these are normal-haired. The answer is **4 — 100%**.",
   "الأب ذو شعر طبيعي فهو إذن `bb` — لأنّ الرجل الذي يحمل `B` واحدًا يكون أصلع. وعليه فإنّ الابن الأصلع أخذ الأليل `B` من الأمّ، فهي `Bb`، وهي في المرأة ذات شعر طبيعي. والتهجين `bb` × `Bb` يُعطي `1/2` `Bb` : `1/2` `bb`، وكلاهما في المرأة ذات شعر طبيعي. فالجواب **4 — `100%`**."),
 N("Small differences in the way the source writes its questions: Q5 labels its options **a–d** while Q6 and Q7 label the same four options **1–4**; and the spacing of the options (“50 %”, “75 %”) is kept here exactly as printed.",
   "فروق صغيرة في طريقة كتابة الأسئلة في المصدر: السؤال 5 يرقّم خياراته **أ–د** بينما السؤالان 6 و7 يرقّمان الخيارات الأربعة نفسها **1–4**؛ وتباعد الخيارات («`50 %`» و«`75 %`») أُبقي هنا كما طُبع تمامًا."),
 N("Other spellings kept from the source as they are: “recessive in **woman**” for women, “in some **family’s**” for families', and “longer or shorter **then**” for than.",
   "إملاءات أخرى أُبقيت من المصدر كما هي: «`recessive in woman`» والصواب `women`، و«`in some family’s`» والصواب `families'`، و«`longer or shorter then`» والصواب `than`."),
]

mcq = [
 {"topic_en": "Sex-influenced traits — the definition", "topic_ar": "الصفات المتأثّرة بالجنس — التعريف"},
 Q("Sex-influenced traits are carried on:", "الصفات المتأثّرة بالجنس تُحمل على:",
   O(("Autosomal genes", "جينات جسمية"), ("The X chromosome only", "الكروموسوم `X` فقط"), ("The Y chromosome only", "الكروموسوم `Y` فقط"), ("Mitochondrial genes", "جينات الميتوكوندريا")), "a"),
 Q("In a sex-influenced trait, what is influenced by the sex of the bearer?", "في الصفة المتأثّرة بالجنس، ما الذي يتأثّر بجنس حاملها؟",
   O(("The dominance of the gene", "سيادة الجين"), ("The position of the gene", "موقع الجين"), ("The number of alleles", "عدد الأليلات"), ("The rate of mutation", "معدّل الطفرة")), "a"),
 Q("According to the lecture, male and female individuals may be similar for a particular trait but:", "بحسب المحاضرة، قد يتشابه الذكر والأنثى في صفة معيّنة لكن:",
   O(("Give different phenotypic expressions of the same trait", "يُعطيان تعبيرين ظاهريين مختلفين للصفة نفسها"), ("Give the same phenotypic expression", "يُعطيان التعبير الظاهري نفسه"), ("Lose the trait completely", "يفقدان الصفة تمامًا"), ("Pass it only to their sons", "ينقلانها إلى أبنائهما فقط")), "a"),
 Q("The two sex-influenced traits considered together in the lecture are:", "الصفتان المتأثّرتان بالجنس اللتان أُخذتا معًا في المحاضرة هما:",
   O(("Pattern baldness and short index finger", "الصلع النمطي وقِصَر السبّابة"), ("Pattern baldness and the heavy male beard", "الصلع النمطي ولحية الرجل الكثيفة"), ("Short index finger and the heavy male beard", "قِصَر السبّابة ولحية الرجل الكثيفة"), ("Baldness and colour blindness", "الصلع وعمى الألوان")), "a"),
 Q("Pattern baldness and short index finger are both:", "الصلع النمطي وقِصَر السبّابة كلاهما:",
   O(("Dominant in men and recessive in women", "سائد في الرجال متنحٍّ في النساء"), ("Recessive in men and dominant in women", "متنحٍّ في الرجال سائد في النساء"), ("Dominant in both sexes", "سائد في الجنسين"), ("Recessive in both sexes", "متنحٍّ في الجنسين")), "a"),

 {"topic_en": "Pattern baldness", "topic_ar": "الصلع النمطي"},
 Q("In man, baldness may occur due to:", "في الرجل، قد يحدث الصلع بسبب:",
   O(("Disease, radiation or thyroid defects", "المرض أو الإشعاع أو اعتلالات الغدّة الدرقية"), ("Disease and diet only", "المرض والغذاء فقط"), ("Radiation and sunlight only", "الإشعاع وضوء الشمس فقط"), ("Thyroid defects only", "اعتلالات الغدّة الدرقية فقط")), "a"),
 Q("The lecture says that in some families baldness is found to be:", "تقول المحاضرة إنّ الصلع في بعض العائلات:",
   O(("An inherited trait", "صفة موروثة"), ("An infectious condition", "حالة معدية"), ("A temporary condition", "حالة مؤقّتة"), ("A nutritional deficiency", "عوز غذائي")), "a"),
 Q("In inherited baldness, the hairs gradually become thin on:", "في الصلع الموروث يخفّ الشعر تدريجيًّا في:",
   O(("The head top", "أعلى الرأس"), ("The sides of the head", "جانبَي الرأس"), ("The back of the neck", "مؤخّرة العنق"), ("The whole body", "الجسم كلّه")), "a"),
 Q("What is ultimately left in inherited baldness?", "ما الذي يبقى في النهاية في الصلع الموروث؟",
   O(("A fringe of hair low on the head", "هُدْب من الشعر في أسفل الرأس"), ("A patch of hair on the head top", "رقعة شعر في أعلى الرأس"), ("No hair at all", "لا شعر إطلاقًا"), ("Two patches above the ears only", "رقعتان فوق الأذنين فقط")), "a"),
 Q("The name commonly given to this inherited form of baldness is:", "الاسم الشائع لهذا الشكل الموروث من الصلع:",
   O(("Pattern baldness", "الصلع النمطي"), ("Radiation baldness", "الصلع الإشعاعي"), ("Thyroid baldness", "الصلع الدرقي"), ("Sex-limited baldness", "الصلع المحدود بالجنس")), "a"),

 {"topic_en": "The gene B and its table", "topic_ar": "الجين B وجدوله"},
 Q("The gene B for baldness is:", "الجين `B` الخاصّ بالصلع:",
   O(("Dominant in males and recessive in females", "سائد في الذكور متنحٍّ في الإناث"), ("Dominant in females and recessive in males", "سائد في الإناث متنحٍّ في الذكور"), ("Dominant in both sexes", "سائد في الجنسين"), ("Recessive in both sexes", "متنحٍّ في الجنسين")), "a"),
 Q("In the heterozygous condition, the gene B expresses itself only in the presence of:", "في الحالة المتغايرة الزيجوت لا يُعبّر الجين `B` عن نفسه إلّا بوجود:",
   O(("Male hormones", "الهرمونات الذكرية"), ("Female hormones", "الهرمونات الأنثوية"), ("Thyroid hormones", "هرمونات الغدّة الدرقية"), ("Growth hormone", "هرمون النمو")), "a"),
 Q("According to the table, the genotype BB gives:", "بحسب الجدول، الطراز `BB` يُعطي:",
   O(("Bald man and bald woman", "رجلًا أصلع وامرأة صلعاء"), ("Bald man and non-bald woman", "رجلًا أصلع وامرأة غير صلعاء"), ("Non-bald man and bald woman", "رجلًا غير أصلع وامرأة صلعاء"), ("Non-bald man and non-bald woman", "رجلًا غير أصلع وامرأة غير صلعاء")), "a"),
 Q("According to the table, the genotype Bb gives:", "بحسب الجدول، الطراز `Bb` يُعطي:",
   O(("Bald man and non-bald woman", "رجلًا أصلع وامرأة غير صلعاء"), ("Bald man and bald woman", "رجلًا أصلع وامرأة صلعاء"), ("Non-bald man and non-bald woman", "رجلًا غير أصلع وامرأة غير صلعاء"), ("Non-bald man and bald woman", "رجلًا غير أصلع وامرأة صلعاء")), "a"),
 Q("According to the table, the genotype bb gives:", "بحسب الجدول، الطراز `bb` يُعطي:",
   O(("Non Bald in both man and woman", "غير أصلع في الرجل والمرأة معًا"), ("Bald in both man and woman", "أصلع في الرجل والمرأة معًا"), ("Bald man only", "رجلًا أصلع فقط"), ("Bald woman only", "امرأة صلعاء فقط")), "a"),
 Q("Which genotype is the only one whose appearance changes with the sex of its bearer?", "أيّ طراز هو الوحيد الذي يتغيّر مظهره بتغيّر جنس حامله؟",
   O(("Bb", "`Bb`"), ("BB", "`BB`"), ("bb", "`bb`"), ("None of them", "لا أحد منها")), "a"),
 Q("A bald woman must have the genotype:", "المرأة الصلعاء لا بدّ أن يكون طرازها:",
   O(("BB", "`BB`"), ("Bb", "`Bb`"), ("bb", "`bb`"), ("Bb or BB", "`Bb` أو `BB`")), "a"),
 Q("A bald man may have the genotype:", "الرجل الأصلع قد يكون طرازه:",
   O(("BB or Bb", "`BB` أو `Bb`"), ("BB only", "`BB` فقط"), ("Bb only", "`Bb` فقط"), ("bb only", "`bb` فقط")), "a"),
 Q("A man who is not bald must be:", "الرجل غير الأصلع لا بدّ أن يكون:",
   O(("bb", "`bb`"), ("Bb", "`Bb`"), ("BB", "`BB`"), ("BB or Bb", "`BB` أو `Bb`")), "a"),

 {"topic_en": "Sex-limited genes", "topic_ar": "الجينات المحدودة بالجنس"},
 Q("Sex-limited genes are inherited by:", "الجينات المحدودة بالجنس يرثها:",
   O(("Both men and women", "الرجال والنساء معًا"), ("Men only", "الرجال فقط"), ("Women only", "النساء فقط"), ("Only the sex that expresses them", "الجنس الذي يُعبّر عنها فقط")), "a"),
 Q("Sex-limited genes are normally expressed in the phenotype of:", "الجينات المحدودة بالجنس يُعبَّر عنها عادةً في الطراز الظاهري لـ:",
   O(("One of the two sexes", "أحد الجنسين"), ("Both sexes equally", "الجنسين معًا بالتساوي"), ("Neither sex", "لا أحد من الجنسين"), ("The heterozygotes only", "المتغايرين فقط")), "a"),
 Q("The example of a sex-limited gene given in the lecture is:", "مثال الجين المحدود بالجنس المذكور في المحاضرة:",
   O(("The heavy male beard", "لحية الرجل الكثيفة"), ("Pattern baldness", "الصلع النمطي"), ("The short index finger", "قِصَر السبّابة"), ("The long ring finger", "طول البنصر")), "a"),
 Q("What does the lecture say about facial hair in women?", "ماذا تقول المحاضرة عن شعر الوجه في النساء؟",
   O(("It is most often very fine and comparatively sparse", "في الأغلب ناعم جدًّا وقليل الكثافة نسبيًّا"), ("It is completely absent", "غائب تمامًا"), ("It is as heavy as in men", "كثيف ككثافته في الرجال"), ("It appears only after baldness", "لا يظهر إلّا بعد الصلع")), "a"),
 Q("What separates a sex-limited gene from a sex-influenced gene?", "ما الذي يفرّق الجين المحدود بالجنس عن الجين المتأثّر بالجنس؟",
   O(("The sex-limited gene is normally expressed in one sex only, while in the sex-influenced gene the dominance itself changes with sex", "المحدود بالجنس لا يُعبَّر عنه عادةً إلّا في جنس واحد، أمّا المتأثّر بالجنس فالسيادة نفسها تتغيّر بتغيّر الجنس"), ("The sex-limited gene is on the sex chromosomes and the sex-influenced gene is autosomal", "المحدود بالجنس على الكروموسومات الجنسية والمتأثّر بالجنس جسمي"), ("The sex-limited gene is inherited by one sex only", "المحدود بالجنس يرثه جنس واحد فقط"), ("There is no difference between them", "لا فرق بينهما")), "a"),

 {"topic_en": "The index finger trait", "topic_ar": "صفة السبّابة"},
 Q("Which fingers are compared in Q2 of the lecture?", "أيّ إصبعين قُورنا في السؤال 2 من المحاضرة؟",
   O(("The fourth (ring) finger and the second (index) finger", "الإصبع الرابع (البنصر) والإصبع الثاني (السبّابة)"), ("The thumb and the index finger", "الإبهام والسبّابة"), ("The middle finger and the ring finger", "الوسطى والبنصر"), ("The little finger and the index finger", "الخنصر والسبّابة")), "a"),
 Q("The gene for the short index finger is dominant in:", "جين قِصَر السبّابة سائد في:",
   O(("Man", "الرجل"), ("Woman", "المرأة"), ("Both", "كليهما"), ("Neither", "لا أحد منهما")), "a"),
 Q("A short-fingered woman must be:", "المرأة قصيرة السبّابة لا بدّ أن تكون:",
   O(("Homozygous for the short allele", "متماثلة الزيجوت لأليل القِصَر"), ("Heterozygous", "متغايرة الزيجوت"), ("Homozygous for the long allele", "متماثلة الزيجوت لأليل الطول"), ("Either homozygous or heterozygous", "متماثلة أو متغايرة الزيجوت")), "a"),
 Q("A long-fingered man must be:", "الرجل طويل السبّابة لا بدّ أن يكون:",
   O(("Homozygous for the long allele", "متماثل الزيجوت لأليل الطول"), ("Heterozygous", "متغاير الزيجوت"), ("Homozygous for the short allele", "متماثل الزيجوت لأليل القِصَر"), ("Either homozygous or heterozygous", "متماثلًا أو متغايرًا")), "a"),
 Q("A heterozygous woman for the index-finger gene is:", "المرأة المتغايرة الزيجوت لجين السبّابة تكون:",
   O(("Long-fingered", "طويلة السبّابة"), ("Short-fingered", "قصيرة السبّابة"), ("Sometimes short and sometimes long", "قصيرة أحيانًا وطويلة أحيانًا"), ("Without index fingers", "بلا سبّابة")), "a"),
 Q("A heterozygous man for the index-finger gene is:", "الرجل المتغاير الزيجوت لجين السبّابة يكون:",
   O(("Short-fingered", "قصير السبّابة"), ("Long-fingered", "طويل السبّابة"), ("Bald", "أصلع"), ("Non-bald", "غير أصلع")), "a"),

 {"topic_en": "The lecture's crosses", "topic_ar": "تهجينات المحاضرة"},
 Q("In Q1, the genotype of the heterozygous bald man with a long index finger is:", "في السؤال 1، طراز الرجل الأصلع المتغاير الطويل السبّابة هو:",
   O(("Bb ss", "`Bb ss`"), ("BB Ss", "`BB Ss`"), ("Bb Ss", "`Bb Ss`"), ("bb ss", "`bb ss`")), "a"),
 Q("In Q1, the genotype of the heterozygous long-fingered bald woman is:", "في السؤال 1، طراز المرأة الصلعاء المتغايرة الطويلة السبّابة هو:",
   O(("BB Ss", "`BB Ss`"), ("Bb Ss", "`Bb Ss`"), ("Bb ss", "`Bb ss`"), ("BB SS", "`BB SS`")), "a"),
 Q("In Q1, the sons are expected to be:", "في السؤال 1، يُتوقَّع أن يكون الأبناء:",
   O(("All bald", "كلّهم صُلعًا"), ("All non-bald", "كلّهم غير صُلع"), ("Half bald and half non-bald", "نصفهم أصلع ونصفهم غير أصلع"), ("Three quarters bald", "ثلاثة أرباعهم صُلع")), "a"),
 Q("In Q1, the daughters are expected to be:", "في السؤال 1، يُتوقَّع أن تكون البنات:",
   O(("Half bald and half non-bald", "نصفهنّ صلعاوات ونصفهنّ غير صلعاوات"), ("All bald", "كلّهنّ صلعاوات"), ("All non-bald", "كلّهنّ غير صلعاوات"), ("Three quarters bald", "ثلاثة أرباعهنّ صلعاوات")), "a"),
 Q("In Q1, the index finger of the daughters is expected to be:", "في السؤال 1، يُتوقَّع أن تكون سبّابة البنات:",
   O(("Long in all of them", "طويلة في كلّهنّ"), ("Short in all of them", "قصيرة في كلّهنّ"), ("Short in half of them", "قصيرة في نصفهنّ"), ("Short in three quarters of them", "قصيرة في ثلاثة أرباعهنّ")), "a"),
 Q("In the first marriage of Q2 (heterozygous short-fingered man × short-fingered woman), the sons are:", "في الزيجة الأولى من السؤال 2 (رجل قصير السبّابة متغاير × امرأة قصيرة السبّابة)، الأبناء:",
   O(("All short-fingered", "كلّهم قصار السبّابة"), ("All long-fingered", "كلّهم طوال السبّابة"), ("Half short-fingered", "نصفهم قصار السبّابة"), ("Three quarters long-fingered", "ثلاثة أرباعهم طوال السبّابة")), "a"),
 Q("In the first marriage of Q2, the daughters are:", "في الزيجة الأولى من السؤال 2، البنات:",
   O(("Half short-fingered and half long-fingered", "نصفهنّ قصيرات السبّابة ونصفهنّ طويلاتها"), ("All short-fingered", "كلّهنّ قصيرات السبّابة"), ("All long-fingered", "كلّهنّ طويلات السبّابة"), ("Three quarters short-fingered", "ثلاثة أرباعهنّ قصيرات السبّابة")), "a"),
 Q("In the third marriage of Q2 (heterozygous man × heterozygous woman), the sons are:", "في الزيجة الثالثة من السؤال 2 (رجل متغاير × امرأة متغايرة)، الأبناء:",
   O(("3/4 short-fingered and 1/4 long-fingered", "`3/4` قصار السبّابة و`1/4` طوالها"), ("1/4 short-fingered and 3/4 long-fingered", "`1/4` قصار السبّابة و`3/4` طوالها"), ("All short-fingered", "كلّهم قصار السبّابة"), ("All long-fingered", "كلّهم طوال السبّابة")), "a"),
 Q("In the third marriage of Q2, the daughters are:", "في الزيجة الثالثة من السؤال 2، البنات:",
   O(("1/4 short-fingered and 3/4 long-fingered", "`1/4` قصيرات السبّابة و`3/4` طويلاتها"), ("3/4 short-fingered and 1/4 long-fingered", "`3/4` قصيرات السبّابة و`1/4` طويلاتها"), ("All long-fingered", "كلّهنّ طويلات السبّابة"), ("All short-fingered", "كلّهنّ قصيرات السبّابة")), "a"),
 Q("In the fourth marriage of Q2 (long-fingered man × short-fingered woman), all the children are:", "في الزيجة الرابعة من السؤال 2 (رجل طويل السبّابة × امرأة قصيرة السبّابة)، كلّ الأولاد:",
   O(("Heterozygous", "متغايرو الزيجوت"), ("Homozygous short", "متماثلون للقِصَر"), ("Homozygous long", "متماثلون للطول"), ("Half homozygous and half heterozygous", "نصفهم متماثل ونصفهم متغاير")), "a"),
 Q("In the fourth marriage of Q2, the daughters are:", "في الزيجة الرابعة من السؤال 2، البنات:",
   O(("All long-fingered", "كلّهنّ طويلات السبّابة"), ("All short-fingered", "كلّهنّ قصيرات السبّابة"), ("Half short-fingered", "نصفهنّ قصيرات السبّابة"), ("Three quarters short-fingered", "ثلاثة أرباعهنّ قصيرات السبّابة")), "a"),
 Q("In Q3 (bald mother × non-bald father), the genotype of the children is:", "في السؤال 3 (أمّ صلعاء × أب غير أصلع)، طراز الأولاد الوراثي:",
   O(("All Bb", "كلّهم `Bb`"), ("All BB", "كلّهم `BB`"), ("All bb", "كلّهم `bb`"), ("1 BB : 2 Bb : 1 bb", "`1 BB` : `2 Bb` : `1 bb`")), "a"),
 Q("In Q3, the phenotype of the children is:", "في السؤال 3، الطراز الظاهري للأولاد:",
   O(("Every son bald and every daughter non-bald", "كلّ ابن أصلع وكلّ بنت غير صلعاء"), ("Every son non-bald and every daughter bald", "كلّ ابن غير أصلع وكلّ بنت صلعاء"), ("All the children bald", "كلّ الأولاد صُلع"), ("All the children non-bald", "كلّ الأولاد غير صُلع")), "a"),
 Q("In Q4, the proportion of the male offspring of two heterozygous parents expected to be prematurely bald is:", "في السؤال 4، نسبة النسل الذكري لأبوين متغايرين المتوقّع إصابته بالصلع المبكّر:",
   O(("3/4", "`3/4`"), ("1/4", "`1/4`"), ("1/2", "`1/2`"), ("3/8", "`3/8`")), "a"),
 Q("In Q4, the proportion of all their children expected to be prematurely bald is:", "في السؤال 4، نسبة مجموع أولادهما المتوقّع إصابته بالصلع المبكّر:",
   O(("3/8", "`3/8`"), ("3/4", "`3/4`"), ("1/2", "`1/2`"), ("1/4", "`1/4`")), "a"),
 Q("In Q5, both parents are described as “hybrid”, which means their genotype is:", "في السؤال 5 وُصف الأبوان بأنّهما «هجينان»، أي أنّ طرازهما:",
   O(("Bb", "`Bb`"), ("BB", "`BB`"), ("bb", "`bb`"), ("BB for the man and bb for the woman", "`BB` للرجل و`bb` للمرأة")), "a"),
 Q("The answer to Q5 (baldness among the male offspring of Bb × Bb) is:", "جواب السؤال 5 (الصلع بين النسل الذكري لـ `Bb` × `Bb`) هو:",
   O(("3/4", "`3/4`"), ("1/4", "`1/4`"), ("2/4", "`2/4`"), ("4/4", "`4/4`")), "a"),
 Q("In Q6, the genotypes of the pure bald man and the hybrid normal-haired woman are:", "في السؤال 6، طرازا الرجل الأصلع النقيّ والمرأة الهجينة ذات الشعر الطبيعي:",
   O(("BB and Bb", "`BB` و`Bb`"), ("Bb and Bb", "`Bb` و`Bb`"), ("BB and bb", "`BB` و`bb`"), ("Bb and bb", "`Bb` و`bb`")), "a"),
 Q("The chance that a daughter of the Q6 marriage has normal hair is:", "احتمال أن تكون بنت من زيجة السؤال 6 ذات شعر طبيعي:",
   O(("50%", "`50%`"), ("25%", "`25%`"), ("75%", "`75%`"), ("100%", "`100%`")), "a"),
 Q("In Q7, the genotype of the father with normal hair is:", "في السؤال 7، طراز الأب ذي الشعر الطبيعي:",
   O(("bb", "`bb`"), ("Bb", "`Bb`"), ("BB", "`BB`"), ("Bb or bb", "`Bb` أو `bb`")), "a"),
 Q("In Q7, the mother's genotype is deduced to be:", "في السؤال 7، يُستنتج أنّ طراز الأمّ:",
   O(("Bb", "`Bb`"), ("BB", "`BB`"), ("bb", "`bb`"), ("It cannot be known", "لا يمكن معرفته")), "a"),
 Q("The answer to Q7 (the chance of a female with normal hair) is:", "جواب السؤال 7 (احتمال أنثى ذات شعر طبيعي):",
   O(("100%", "`100%`"), ("25%", "`25%`"), ("50%", "`50%`"), ("75%", "`75%`")), "a"),
 Q("In Q6, the word “pure” describing the bald man means that he is:", "في السؤال 6، كلمة «`pure`» الواصفة للرجل الأصلع تعني أنّه:",
   O(("Homozygous", "متماثل الزيجوت"), ("Heterozygous", "متغاير الزيجوت"), ("Hemizygous", "أحادي الزيجوت"), ("Free of the gene", "خالٍ من الجين")), "a"),
 Q("In the second marriage of Q2, the homozygous short-fingered parent is:", "في الزيجة الثانية من السؤال 2، الأب المتماثل الزيجوت قصير السبّابة هو:",
   O(("The man", "الرجل"), ("The woman", "المرأة"), ("Both of them", "كلاهما"), ("Neither of them", "لا أحد منهما")), "a"),
 Q("In Q3, the genotype of the bald mother is:", "في السؤال 3، طراز الأمّ الصلعاء:",
   O(("BB", "`BB`"), ("Bb", "`Bb`"), ("bb", "`bb`"), ("BB or Bb", "`BB` أو `Bb`")), "a"),
 Q("Why is the bald son of Q7 necessarily Bb?", "لماذا يكون الابن الأصلع في السؤال 7 بالضرورة `Bb`؟",
   O(("Because his non-bald father is bb and can give only b", "لأنّ أباه غير الأصلع `bb` ولا يستطيع أن يُعطي غير `b`"), ("Because his mother is BB", "لأنّ أمّه `BB`"), ("Because baldness is recessive in men", "لأنّ الصلع متنحٍّ في الرجال"), ("Because BB sons are always non-bald", "لأنّ الأبناء `BB` غير صُلع دائمًا")), "a"),
]

tf = [
 TF("Sex-influenced traits are carried on the sex chromosomes.", "الصفات المتأثّرة بالجنس محمولة على الكروموسومات الجنسية.", False),
 TF("In a sex-influenced trait the dominance of the gene is influenced by the sex of the bearer.", "في الصفة المتأثّرة بالجنس تتأثّر سيادة الجين بجنس حاملها.", True),
 TF("Pattern baldness and short index finger are both recessive in men.", "الصلع النمطي وقِصَر السبّابة كلاهما متنحٍّ في الرجال.", False),
 TF("The lecture mentions disease, radiation and thyroid defects as causes of baldness in man.", "تذكر المحاضرة المرض والإشعاع واعتلالات الغدّة الدرقية أسبابًا للصلع في الرجل.", True),
 TF("In inherited baldness a fringe of hair is ultimately left low on the head.", "في الصلع الموروث يبقى في النهاية هُدْب من الشعر في أسفل الرأس.", True),
 TF("In the heterozygous condition the gene B expresses itself in the presence of female hormones.", "في الحالة المتغايرة يُعبّر الجين `B` عن نفسه بوجود الهرمونات الأنثوية.", False),
 TF("According to the table, a Bb woman is bald.", "بحسب الجدول، المرأة `Bb` صلعاء.", False),
 TF("According to the table, a Bb man is bald.", "بحسب الجدول، الرجل `Bb` أصلع.", True),
 TF("According to the table, bb is Non Bald in both sexes.", "بحسب الجدول، `bb` غير أصلع في الجنسين.", True),
 TF("Sex-limited genes are inherited by one sex only.", "الجينات المحدودة بالجنس يرثها جنس واحد فقط.", False),
 TF("The heavy male beard is the lecture's example of a sex-limited gene.", "لحية الرجل الكثيفة هي مثال المحاضرة على الجين المحدود بالجنس.", True),
 TF("The lecture states that women have no facial hair at all.", "تذكر المحاضرة أنّ النساء بلا شعر في الوجه إطلاقًا.", False),
 TF("The short index finger is thought to be produced by a gene dominant in man and recessive in woman.", "يُعتقد أنّ قِصَر السبّابة ينتج عن جين سائد في الرجل متنحٍّ في المرأة.", True),
 TF("The lecture gives a worked answer for each of its seven questions.", "تُعطي المحاضرة حلًّا مشروحًا لكلٍّ من أسئلتها السبعة.", False),
]

traps = [
 TR("A bald man and a bald woman — can we read their genotypes the same way?", "رجل أصلع وامرأة صلعاء — هل نقرأ طرازيهما بالطريقة نفسها؟",
    "No. In a man one `B` is enough, so a bald man is `BB` **or** `Bb`. In a woman the gene is recessive, so a bald woman can only be `BB`. The same phenotype, two different readings.",
    "لا. في الرجل يكفي أليل `B` واحد، فالرجل الأصلع `BB` **أو** `Bb`. أمّا في المرأة فالجين متنحٍّ، فالمرأة الصلعاء لا تكون إلّا `BB`. الطراز الظاهري واحد والقراءتان مختلفتان."),
 TR("“Sex-influenced” and “sex-limited” — two names for one idea?", "«متأثّر بالجنس» و«محدود بالجنس» — اسمان لفكرة واحدة؟",
    "No. In a sex-influenced trait the gene is expressed in both sexes, but its **dominance** changes with sex, so the heterozygote looks different in a man and in a woman. In a sex-limited gene the dominance does not change: the gene is inherited by both sexes but is normally **expressed in one of them only**, like the heavy male beard.",
    "لا. في الصفة المتأثّرة بالجنس يُعبَّر عن الجين في الجنسين، لكنّ **سيادته** تتغيّر بتغيّر الجنس، فيختلف مظهر المتغاير بين الرجل والمرأة. أمّا الجين المحدود بالجنس فالسيادة فيه لا تتغيّر: يرثه الجنسان لكن لا يُعبَّر عنه عادةً **إلّا في أحدهما**، مثل لحية الرجل الكثيفة."),
 TR("Are sex-influenced genes on the X chromosome, since the sex matters?", "هل الجينات المتأثّرة بالجنس على الكروموسوم `X` ما دام الجنس مهمًّا؟",
    "No. The lecture's first words are that they are **autosomal** genes. What the sex supplies is the hormonal setting: the lecture says the heterozygote expresses itself only in the presence of male hormones.",
    "لا. أوّل ما تقوله المحاضرة إنّها جينات **جسمية**. والذي يوفّره الجنس هو **الوسط الهرموني**: فالمحاضرة تقول إنّ المتغاير لا يُعبّر عن نفسه إلّا بوجود الهرمونات الذكرية."),
 TR("In Q4 the parents are both heterozygous, so is 3/4 the answer to both of its parts?", "في السؤال 4 الأبوان كلاهما متغاير، فهل `3/4` جواب جزأيه معًا؟",
    "No. `Bb × Bb` gives 3/4 carrying the dominant gene, and that is the answer for **the male offspring**. But the sons are only half of all the children, so over **all the children** the proportion is 1/2 × 3/4 = 3/8.",
    "لا. `Bb` × `Bb` يُعطي `3/4` يحملون الجين السائد، وهذا جواب **النسل الذكري**. أمّا الأبناء فنصف مجموع الأولاد، فتكون النسبة على **مجموع الأولاد** `1/2` × `3/4` = `3/8`."),
 TR("In Q7 both parents have normal hair — how can a son be bald?", "في السؤال 7 كلا الأبوين ذو شعر طبيعي — فكيف يكون الابن أصلع؟",
    "Because “normal hair” does not mean the same genotype in the two of them. The father must be `bb`, since a man with one `B` would be bald; but the mother can carry `B` hidden, as `Bb` is normal-haired in a woman. The son took the `B` from her.",
    "لأنّ «الشعر الطبيعي» لا يعني الطراز نفسه فيهما. فالأب لا بدّ أن يكون `bb`، إذ إنّ الرجل الذي يحمل `B` واحدًا يكون أصلع؛ أمّا الأمّ فقد تحمل `B` مستترًا، لأنّ `Bb` في المرأة ذات شعر طبيعي. والابن أخذ منها الأليل `B`."),
 TR("Q1 says the man is “long-fingered” — does that make him heterozygous for the finger gene?", "السؤال 1 يقول إنّ الرجل «طويل السبّابة» — فهل هذا يجعله متغايرًا لجين السبّابة؟",
    "No. In a man the short finger is dominant, so a single short allele would make him short-fingered. A long-fingered man is therefore homozygous `ss`. The word “heterozygous” in that question belongs to his baldness, not to his finger.",
    "لا. في الرجل القِصَر سائد، فأليل قِصَر واحد يجعله قصير السبّابة. فالرجل طويل السبّابة إذن متماثل `ss`. وكلمة «متغاير» في ذلك السؤال تخصّ صلعه لا سبّابته."),
]

important = [
 IM("Define sex-influenced traits.", "عرّف الصفات المتأثّرة بالجنس.",
    "Sex-influenced traits are autosomal genes those whose dominance is influenced by the sex of the bearer. Thus, male and female individuals may be similar for a particular trait but give different phenotypic expressions of the same trait.",
    "الصفات المتأثّرة بالجنس جينات جسمية تتأثّر سيادتها بجنس حاملها. وعليه قد يتشابه الذكر والأنثى في صفة معيّنة لكنّهما يُعطيان تعبيرين ظاهريين مختلفين للصفة نفسها."),
 IM("Define sex-limited genes and give the lecture's example.", "عرّف الجينات المحدودة بالجنس واذكر مثال المحاضرة.",
    "Sex-limited genes are ones that are inherited by both men and women but are normally only expressed in the phenotype of one of them. The heavy male beard is an example. While women have facial hair it is most often very fine and comparatively sparse.",
    "الجينات المحدودة بالجنس جينات يرثها الرجال والنساء معًا لكنّها لا تُعبَّر عادةً في الطراز الظاهري إلّا في أحدهما. ومثالها لحية الرجل الكثيفة؛ فمع أنّ للنساء شعرًا في الوجه، إلّا أنّه في الأغلب ناعم جدًّا وقليل الكثافة نسبيًّا."),
 IM("Describe pattern baldness as the lecture describes it.", "صف الصلع النمطي كما تصفه المحاضرة.",
    "In man the baldness may occur due to disease, radiation or thyroid defects but in some families baldness is found to be an inherited trait. In such inherited baldness the hairs gradually become thin on head top, leaving ultimately a fringe of hair low on the head, and this is commonly known as pattern baldness.",
    "قد يحدث الصلع في الرجل بسبب المرض أو الإشعاع أو اعتلالات الغدّة الدرقية، لكنّه في بعض العائلات صفة موروثة. وفي هذا الصلع الموروث يخفّ الشعر تدريجيًّا في أعلى الرأس فلا يبقى في النهاية إلّا هُدْب من الشعر في أسفل الرأس، وهذا هو المعروف عادةً بالصلع النمطي."),
 IM("Write the table of the baldness gene B.", "اكتب جدول جين الصلع `B`.",
    "BB: bald man, bald woman. Bb: bald man, non bald woman. bb: non bald man, non bald woman. The gene B is dominant in males and recessive in females, and in the heterozygous condition it expresses itself only in the presence of male hormones.",
    "`BB`: رجل أصلع، امرأة صلعاء. `Bb`: رجل أصلع، امرأة غير صلعاء. `bb`: رجل غير أصلع، امرأة غير صلعاء. فالجين `B` سائد في الذكور متنحٍّ في الإناث، وفي الحالة المتغايرة لا يُعبّر عن نفسه إلّا بوجود الهرمونات الذكرية."),
 IM("A heterozygous bald man with a long index finger marries a heterozygous long-fingered bald woman. What are the phenotypes of their children?", "رجل أصلع متغاير طويل السبّابة تزوّج امرأة صلعاء متغايرة طويلة السبّابة. ما الطُّرُز الظاهرية لأولادهما؟",
    "The man is Bb ss and the woman BB Ss. For baldness Bb × BB gives 1/2 BB : 1/2 Bb, so every son is bald while half the daughters are bald and half are not. For the finger ss × Ss gives 1/2 Ss : 1/2 ss, so half the sons are short-fingered and every daughter is long-fingered. Sons: half bald short-fingered, half bald long-fingered. Daughters: half bald long-fingered, half non-bald long-fingered.",
    "الرجل `Bb ss` والمرأة `BB Ss`. ففي الصلع `Bb` × `BB` يُعطي `1/2` `BB` : `1/2` `Bb`، فكلّ ابن أصلع، ونصف البنات صلعاوات ونصفهنّ لا. وفي السبّابة `ss` × `Ss` يُعطي `1/2` `Ss` : `1/2` `ss`، فنصف الأبناء قصار السبّابة وكلّ بنت طويلة السبّابة. الأبناء: نصفهم أصلع قصير السبّابة ونصفهم أصلع طويلها. والبنات: نصفهنّ صلعاء طويلة السبّابة ونصفهنّ غير صلعاء طويلة السبّابة."),
 IM("Give the four marriages of the index-finger question with their expected children.", "اذكر زيجات سؤال السبّابة الأربع مع الأولاد المتوقّعين.",
    "1- Ss man × SS woman: every son short-fingered, half the daughters short and half long. 2- Ss woman × SS man: the same, every son short-fingered and the daughters half and half. 3- Ss man × Ss woman: among the sons 3/4 short and 1/4 long, among the daughters 1/4 short and 3/4 long. 4- ss man × SS woman: all the children Ss, so every son is short-fingered and every daughter long-fingered.",
    "1- رجل `Ss` × امرأة `SS`: كلّ ابن قصير السبّابة، ونصف البنات قصيرات ونصفهنّ طويلات. 2- امرأة `Ss` × رجل `SS`: المثل، كلّ ابن قصير السبّابة والبنات نصفًا بنصف. 3- رجل `Ss` × امرأة `Ss`: في الأبناء `3/4` قصار و`1/4` طوال، وفي البنات `1/4` قصيرة و`3/4` طويلة. 4- رجل `ss` × امرأة `SS`: كلّ الأولاد `Ss`، فكلّ ابن قصير السبّابة وكلّ بنت طويلتها."),
 IM("A dominant sex-limited gene causes premature baldness in man only. Both parents are heterozygous — what proportion of the male offspring, and of all the children, is expected to be prematurely bald?", "جين سائد محدود بالجنس يُحدث الصلع المبكّر في الرجل فقط، والأبوان متغايران — فما نسبة النسل الذكري ونسبة مجموع الأولاد المتوقّع إصابتها بالصلع المبكّر؟",
    "Bb × Bb gives 1/4 BB : 2/4 Bb : 1/4 bb, so 3/4 carry the dominant gene. The gene is expressed in men only, so 3/4 of the male offspring are prematurely bald; and because the sons are half of all the children, 3/8 of all their children are prematurely bald.",
    "`Bb` × `Bb` يُعطي `1/4` `BB` : `2/4` `Bb` : `1/4` `bb`، فـ`3/4` يحملون الجين السائد. والجين لا يُعبَّر إلّا في الرجال، فـ`3/4` النسل الذكري مصاب بالصلع المبكّر؛ ولأنّ الأبناء نصف مجموع الأولاد، فإنّ `3/8` من مجموع أولادهما مصابون بالصلع المبكّر."),
 IM("Both parents have normal hair and their son is bald. What is the chance of a daughter with normal hair, and why?", "الأبوان ذوا شعر طبيعي وابنهما أصلع. ما احتمال وجود بنت ذات شعر طبيعي، ولماذا؟",
    "The father has normal hair, so he is bb, since a man carrying one B would be bald. The bald son must therefore have taken his B from the mother, who is Bb and has normal hair because the gene is recessive in women. bb × Bb gives 1/2 Bb : 1/2 bb, and in a woman both of these have normal hair, so the chance is 100%.",
    "الأب ذو شعر طبيعي فهو `bb`، لأنّ الرجل الذي يحمل `B` واحدًا يكون أصلع. فالابن الأصلع إذن أخذ الأليل `B` من الأمّ، وهي `Bb` وشعرها طبيعي لأنّ الجين متنحٍّ في النساء. و`bb` × `Bb` يُعطي `1/2` `Bb` : `1/2` `bb`، وكلاهما في المرأة ذات شعر طبيعي، فالاحتمال `100%`."),
]

mcq = balance(mcq, 808)

from flowfit import fit

meta = {"subject_en": "Human Genetics", "subject_ar": "الوراثة البشرية", "short_ar": "وراثة",
        "unit_label": "LAB", "kind": "Laboratories — عملي", "stage": "The third stage — الثالثة",
        "instructor": "م.م. نور م. فاضل",
        "unit_en": "Lab 8", "unit_ar": "العملي 8", "unit_no": "8",
        "title_en": "Sex – Influenced Traits & Sex Limited Traits",
        "title_ar": "الصفات المتأثّرة بالجنس والمحدودة بالجنس",
        "file_name": "BIOS - وراثة عملي المحاضرة الثامنة"}
d = "/home/user/-/genetics-lab8-sex-influenced-traits"
json.dump({"meta": meta, "blocks": ltr_all(tighten(blocks)),
           "questions": {"mcq": ltr_all(tighten(mcq)), "tf": ltr_all(tighten(tf)),
                         "traps": ltr_all(tighten(traps)), "important": ltr_all(tighten(important))}},
          open(d + "/lecture.json", "w"), ensure_ascii=False, indent=1)
fit(d, 0.05)
from collections import Counter
print("gen8:", len([q for q in mcq if "answer" in q]), "MCQ", dict(sorted(Counter(q["answer"] for q in mcq if "answer" in q).items())),
      "| TF", len(tf), "| traps", len(traps), "| SA", len(important))
```
