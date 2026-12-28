---
source: BIOS-Obsidian/tools/scripts/immall/verses.py
handouts: [clinimm-all-merged]
saved: 2026-12-28
tags: [bios, code]
---
# immall/verses.py

يرسم أشعار المستخدم الخمسة عشر، صفحةً لكلٍّ، في `verses.pdf`؛ والصمونة آخرها.

> لا تُضف صنف `.poem` إلى `style.css`: الصنف موجود أصلًا وتستعمله ثمانية بنوك طفيليات.
> و`PyMuPDF` يحسب المحور الرأسي من أعلى الصفحة، خلافًا للـ`PDF` نفسه.

Handouts: [[06 فهرس الملازم#clinimm-all-merged|clinimm-all-merged]]

```python
# -*- coding: utf-8 -*-
"""The fifteen poems of the merged clinical-immunology file, a page each.

The user asked for a poem every thirty questions or so, with all fifteen used and the
Samouna one last (2026-12-28). 419 questions over 15 poems is one every 28, so build.py
drops a page in after every 28th question; this script only draws the pages.

A page holds the engine's own `.poem` card — the card `ending()` draws at the foot of
the parasitology banks — with no image, so it fills the page. Do NOT add a `.poem` rule
to style.css: the class already exists and eight other handouts use it.

Every poem is set VERBATIM: not a word, a spelling or a dialect letter is changed.
Eleven were read off the screenshots the user sent, four were typed.

    python3 -I verses.py          # writes verses.json beside the output, builds verses.pdf
"""
import html as H
import json
import os
import subprocess

REPO = "/home/user/-"
OUT = os.path.join(REPO, "clinimm-all-merged")
ENGINE = os.path.join(REPO, "bios-engine")
FILL = 205.0          # a card this tall fills the body under the title band without spilling

POEMS = [
    ["شكد أنت عني بعيد", "بس روحي تهواك", "أدفنها حية الروح", "لو مرة تنساك!"],
    ["اجلب بيك مرة.. يجوز مرتين", "بس الثالثة تكلفك وجودي",
     "وثلاجة الموتى تحسها تموز", "اني ما أنصحك تجرب برودي"],
    ["بيني وبينك فرق كلش جبير", "أنت عمرك ما صرت مرة حريص",
     "اني كلش مو حلو بس غالي حيل", "وانت كلش حلو بس طبعك رخيص"],
    ["بعدين أفتهمت السكتة موضوع", "وسكوتك ع الرسائل هم رسالة.."],
    ["أنتَ بروحي موجود", "شلون تريد أعوفك ؟", "ما أشوفك بالعيون", "أني بكلبي أشوفك"],
    ["أضمهن بالگلب", "بس عيني تحجيهن.."],
    ["يلوموني و احسك تكبر", "بروحي و يلوموني", "و انا بلا شوفتك", "شينفعن عيوني .."],
    ["البارحه بس ردت اشوفك", "والبرد وازاني كلش", "ولا دفو اليلزم ضلوعي", "ولا چفوفك .."],
    ["ما متعود اكضي", "ايامي من دونج", "خل يطفالي كلشي", "ولا ضوه عيونج .."],
    ["لا تكدر تسولف", "حتى ترتاح", "ولا ترتاح اذا", "اذا ضليت ساكت"],
    ["دخان ، ليل ، وشعر", "عايش اضل للفجر..", "تعبني هذا الدرب", "امنيتي يكضي العمر .."],
    ["شد عين النوارس للشواطي تروح", "شد عين الغراب يروح للموتى"],
    ["ولقد رأيتكَ في منامي ليلةً", "فنسيتُ ما قد كان من أحزانِ",
     "وحسبت نومي في حُضوركَ يقظةً", "حتى أفقتُ على فِراقٍ ثانٍ",
     "لو كُنتُ أعلمُ أن الحُلمَ يجمعُنا", "لأغمضتُ طولَ الدهرِ أجفاني"],
    ["اليحبك من صدگ لو سَهم يتلگاك", "شيلمه الگاع تصغَر لمن تودعَه",
     "اليصير مرايتَك يندَل حسرتك وَين", "ويعرف وين بيك مچودرة الوجعة",
     "اليضفر حيرتَك بچفوفة تلگه أعذار", "الحنينك بي يتطَشر يعرف يجَمعه"],
    ["يا صمونة العصر والخبز لو طاب", "يا ريحة الهيل لو وياچ الكباب",
     "لو جعت تالي الليل ومديت الأياد", "أول ما أدور عليچ وأنسى كل العباد",
     "من التنور تطلعين وجهچ محمر", "ويا العنب لو ويا الجبن الأصفَر",
     "لو يبرد الصمون وتروح منه الروح", "تبقى الصمونة الحارة دوا لكل الجروح!"],
]


def card(poem):
    """bios.ending() with no image, at the house maximum, sized to fill the page."""
    lh, fs = 7.6, 13.5
    rows = "".join(f'<div class="pl">{H.escape(l)}</div>' for l in poem)
    return (f'<div class="poem" style="min-height:{FILL:.0f}mm"><div class="ptext">'
            f'<div class="plabel">أشعار</div><div class="pdiv"></div>'
            f'<div class="pverse" style="font-size:{fs}pt;line-height:{lh}mm">{rows}</div>'
            f'</div></div>')


def main():
    src = json.load(open(os.path.join(OUT, "lecture.json"), encoding="utf8"))
    meta = dict(src["meta"])
    meta.update(title_en="Verses", title_ar="أشعار", unit_en="Verses", unit_ar="أشعار",
                unit_no="Z", file_name="verses")
    blocks = []
    for n, poem in enumerate(POEMS):
        if n:
            blocks.append({"t": "pagebreak"})
        blocks.append({"t": "html", "html": card(poem)})
    p = os.path.join(OUT, "verses.json")
    json.dump({"meta": meta, "blocks": blocks}, open(p, "w", encoding="utf8"),
              ensure_ascii=False, indent=1)
    r = subprocess.run(["python3", "bios.py", p], cwd=ENGINE, capture_output=True, text=True)
    print((r.stdout + r.stderr).strip()[-200:])


if __name__ == "__main__":
    main()
```
