# clinimm-lec6-16-highlighted-mcq — source note

**Subject**: Clinical Immunology — المناعة السريرية (د. عبير), fourth stage, theory.
**Scope**: Lectures 6–16, **the highlighted material only**.

## Source

Five PDFs the student sent on 2026-12-28, photographed/scanned pages of the ministerial
booklet (الحقيبة الوزارية) with the student's own highlighter, boxes, circles and margin
notes on them:

| file | pages used |
|---|---|
| محاضرة٦.pdf | 27–29 |
| الحقيبة_الوزارية__2_Qj4_.pdf | 32–37 |
| مناعة_8_9.pdf | 37–41 |
| مناعة_10_11_12_13_14.pdf | 41–46 |
| مناعة_15_16.pdf | 47–50 |

The highlights are **flattened graphics**, not PDF annotations (`annots 0` on every file),
so each of the 24 pages was read visually and the scope decided from what is marked.

## What the student asked for

> فقط الشغلات المتاشره سويها اسئله الباقي غير مهم وخليها شامله بس الماشر ففقط

Questions on the highlighted material only; comprehensive over it; the rest is out.

## What is in (highlighted)

- Celiac disease — tTG serology and the HLA-DQ2/DQ8 genetics (p. 27).
- Pernicious anemia in full — pathogenesis, parietal-cell and intrinsic-factor antibodies,
  the B12 absorption path, the causes, the three symptom systems, and the highlighted
  diagnostics (blood smear, low serum B12, APCA + IFA) (p. 27–29).
- Lecture 7, inflammatory bowel disease — Crohn's disease and ulcerative colitis,
  including Table 14.6, which the student marked «مهم» (p. 32–35).
- H. pylori gastritis and MALT lymphoma (p. 36–37).
- Lecture 8, autoimmune hepatitis — including the type 1/2/3 table and the
  AIH-versus-viral comparison (p. 37–39).
- Lecture 9, primary biliary cirrhosis with its four histological stages (p. 39–41).
- Lectures 10–11, renal diseases — the nephrotic-versus-nephritic table, which the
  student marked all-important (p. 41–43).
- Lectures 12–13, membranous glomerulonephritis (p. 44–45).
- Lecture 14, postinfectious glomerulonephritis (p. 45–46).
- Lecture 15, lupus nephritis, classes I–VI (p. 47–48).
- Lecture 16, anti-glomerular basement membrane disease (p. 49–50).

## What is out, and why

Struck through by the student's own hand:

- **Diabetes mellitus** — crossed out with a large X and annotated «مالنا شغل» (p. 29, p. 32).
- **Primary sclerosing cholangitis** — crossed out with a large red X (p. 41).
- **Henoch-Schönlein nephritis** — crossed out with a large X (p. 48).

Not highlighted:

- The anti-reticulin antibody bullet, the Schilling test and the APCA detail paragraph
  (p. 27, p. 29).
- ANCA-associated glomerulonephritis (p. 44).
- IgA nephropathy (p. 46).
- Lecture 17, respiratory and drug-induced pulmonary disease (p. 50).

From the autoimmune-hepatitis comparison table, the six rows the student crossed with a red ✗
(Women %, Concurrent immune disease %, Gamma globulin elevation, Low IgA, HLA association,
Steroid response) were left out; only the circled "Progression to cirrhosis (%)" row
(45 / 82 / 75) became a question.

## Added by BIOS

Everything in this file is BIOS work on top of the sheet: the questions themselves, the
Arabic of every stem, option and answer, the inline BIOS note under each question and the
thirteen short answers at the end. The English of the facts follows the sheet's own wording
and figures; no figure was changed.

## Build

```
python3 -I BIOS-Obsidian/tools/scripts/immhl/q.py
python3 bios.py ../clinimm-lec6-16-highlighted-mcq/lecture.json   # from bios-engine/
```

`blocks: []`, so the engine emits the questions file only — no handout.
`compact: True`, `mcq_per_page: 4`. كان البناء الأول 165 سؤالًا اختياريًا و13 مقاليًا في
55 صفحة وغلافًا؛ انظر إعادة الترتيب أدناه.
Theme: wineoat (fourth stage).

## إعادة الترتيب (2026-12-28)

المستخدم أرسل ملزمة الأنسجة (المحاضرات 5-10) وقال «مثل ترتيب هالملف»، فأُعيد
ترتيب هذا البنك على نظامها:

- **غلاف لكل محاضرة** بدل غلاف واحد للملف كله، وعليه عنوان موضوع المحاضرة.
- **ترقيم الأسئلة يبدأ من 1 في كل محاضرة** (كان 1 ← 165 متصلًا).
- شريط الترويسة صار «`Lecture N · MCQ`» بدل «`Lectures 6-16 · Exam`».
- **ترقيم الصفحات يتصل عبر الملف كله** (1 ← 59) ولا يُعدّ الأغلفة — كما في الملزمة
  المرجعية؛ أُضيف لذلك `meta.page_start` إلى المحرّك (قيمته الافتراضية 1، فلا يتغيّر
  شيء في بقية الملازم).
- **الأسئلة المقالية وُزّعت تحت محاضراتها** بدل أن تتجمّع في آخر الملف.
- عناوين الأقسام الداخلية بقيت فقط حيث تضمّ المحاضرة أكثر من مرض (6 و7)، ومُسح منها
  رقم المحاضرة لأنه صار على الغلاف وفي الترويسة.
- `mcq_per_page` = 4 إلا المحاضرتين 12-13 (8 أسئلة) فـ3، وإلا بقي سؤال وحيد في صفحة.
- علامات مرجعية: واحدة لكل محاضرة تؤشّر على غلافها.

**لم يتغيّر أي سؤال**: 165 اختياريًا و13 مقاليًا، بالترتيب نفسه والنصّ نفسه (ثبت
بمقارنة الـ JSON قبل وبعد). عدد الصفحات 56 ← 53: الأغلفة الثمانية الإضافية وبداية كل محاضرة في صفحة
جديدة تزيد، وإخراجُ الملاحظات والمقالية من الصفحة يُنقص. 165 سؤالًا اختياريًا بلا مقالية.

- **شكل البطاقة** صار مثل المرجع كذلك (`questions.plain_cards`): رقم السؤال في قرص
  داكن برأس المتن بدل شريطَي `EN`/`AR` ووسم `Q`، وكل خيار في سطر كامل لوحده —
  الإنكليزي يسارًا والعربي يمينًا — وسطر الحلّ `Answer: X — …` بشَرطة.

- **ملاحظات `BIOS` أُخرجت من الصفحة** (`questions.hide_notes`) لأن المرجع لا يحملها،
  وهي التي كانت تأكل نصف الصفحة فتنزل إلى ثلاثة أسئلة وفراغ. الآن **أربعة أسئلة في كل
  صفحة والصفحة ممتلئة**، كما في المرجع تمامًا. **الملاحظات باقية كلّها في `lecture.json`**
  ولم تُحذف؛ لو أُزيل العلَم عادت كما كانت.
- **الأسئلة المقالية الثلاث عشرة أُخرجت من البناء** (`DROP_ESSAYS` في المولّد) بطلب
  المستخدم (2026-12-28). **باقية كلّها في `lecture.json`**؛ تعطيل العلَم يعيدها.
- **البطاقات لا تتمدّد** لتملأ الصفحة (كان `qj` يباعد بينها)، بل تتوالى بفاصل ثابت كالمرجع.
- `mcq_per_page` = 4 في كل المحاضرات بلا استثناء.

ما لم يُنقل عن الملزمة المرجعية: الثيم (هذه المرحلة الرابعة = `wineoat`، وتلك الثالثة
= `blush`)، وخمسة خيارات `A-E` (أسئلة هذا البنك أربعة خيارات، وزيادة خامس تعني تأليف
مشتّت جديد لا نقل).

المولّد: `BIOS-Obsidian/tools/scripts/immsplit/split.py` — يقرأ `lecture.json` نفسه،
يقسّمه، يبني كل جزء بالمحرّك، ثم يدمج بـ`pypdf`.
