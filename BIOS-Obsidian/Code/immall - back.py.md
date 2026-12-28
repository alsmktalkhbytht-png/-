---
source: BIOS-Obsidian/tools/scripts/immall/back.py
handouts: [clinimm-all-merged]
saved: 2026-12-28
tags: [bios, code]
---
# immall/back.py

يبني صفحات الأشعار الختامية: الستّة الباقية من أشعار المستخدم، والصمونة آخرًا.

> لا تُضف صنف `.poem` إلى `style.css`: الصنف موجود أصلًا وتستعمله ثمانية بنوك طفيليات.
> و`PyMuPDF` يحسب المحور الرأسي من أعلى الصفحة، خلافًا للـ`PDF` نفسه.

Handouts: [[06 فهرس الملازم#clinimm-all-merged|clinimm-all-merged]]

```python
# -*- coding: utf-8 -*-
"""The closing verse pages of the merged clinical-immunology file.

Nine of the fifteen poems the user sent close a lecture each (immsplit/split.py).
The remaining six go here, at the very end of the file, in the order they were sent,
with the Samouna one last, as the user asked. Every poem is set VERBATIM: not a word,
a spelling or a dialect letter is changed.

Each page is written as an `html` block holding the engine's own `.poem` card — the
same card `ending()` draws at the foot of the parasitology banks — with no image, so
it fills the width. Do NOT add a `.poem` rule to style.css: the class already exists
and eight other handouts use it.

    python3 -I back.py          # writes back.json beside the output and builds back.pdf
"""
import html as H
import json
import os
import subprocess

REPO = "/home/user/-"
OUT = os.path.join(REPO, "clinimm-all-merged")
ENGINE = os.path.join(REPO, "bios-engine")

# [[poem, ...] per page] — three cards, then two, then the Samouna poem alone
PAGES = [
    [["لا تكدر تسولف", "حتى ترتاح", "ولا ترتاح اذا", "اذا ضليت ساكت"],
     ["دخان ، ليل ، وشعر", "عايش اضل للفجر..", "تعبني هذا الدرب", "امنيتي يكضي العمر .."],
     ["شد عين النوارس للشواطي تروح", "شد عين الغراب يروح للموتى"]],
    [["ولقد رأيتكَ في منامي ليلةً", "فنسيتُ ما قد كان من أحزانِ",
      "وحسبت نومي في حُضوركَ يقظةً", "حتى أفقتُ على فِراقٍ ثانٍ",
      "لو كُنتُ أعلمُ أن الحُلمَ يجمعُنا", "لأغمضتُ طولَ الدهرِ أجفاني"],
     ["اليحبك من صدگ لو سَهم يتلگاك", "شيلمه الگاع تصغَر لمن تودعَه",
      "اليصير مرايتَك يندَل حسرتك وَين", "ويعرف وين بيك مچودرة الوجعة",
      "اليضفر حيرتَك بچفوفة تلگه أعذار", "الحنينك بي يتطَشر يعرف يجَمعه"]],
    [["يا صمونة العصر والخبز لو طاب", "يا ريحة الهيل لو وياچ الكباب",
      "لو جعت تالي الليل ومديت الأياد", "أول ما أدور عليچ وأنسى كل العباد",
      "من التنور تطلعين وجهچ محمر", "ويا العنب لو ويا الجبن الأصفَر",
      "لو يبرد الصمون وتروح منه الروح", "تبقى الصمونة الحارة دوا لكل الجروح!"]],
]
BODY = 240.0          # bios.BODY_MM, the usable height of a page
BAND = 20.0           # the title band, on the first page only


def card(poem, fill):
    """bios.ending() with no image, sized to `fill` mm. Same clamps as the engine."""
    lh = min(6.0, max(3.7, (fill - 20.0) / max(len(poem), 1)))
    fs = min(13.5, max(8.6, lh / 1.5 / 0.3528))
    rows = "".join(f'<div class="pl">{H.escape(l)}</div>' for l in poem)
    return (f'<div class="poem" style="min-height:{fill:.0f}mm"><div class="ptext">'
            f'<div class="plabel">أشعار</div><div class="pdiv"></div>'
            f'<div class="pverse" style="font-size:{fs:.1f}pt;line-height:{lh:.2f}mm">'
            f'{rows}</div></div></div>')


def main():
    src = json.load(open(os.path.join(OUT, "lecture.json"), encoding="utf8"))
    meta = dict(src["meta"])
    meta.update(title_en="Closing verses", title_ar="أشعار الختام",
                unit_en="Verses", unit_ar="أشعار", unit_no="Z", file_name="back")
    blocks = []
    for n, page in enumerate(PAGES):
        if n:
            blocks.append({"t": "pagebreak"})
        room = BODY - (BAND if n == 0 else 0) - 3.0 * len(page)
        for poem in page:
            blocks.append({"t": "html", "html": card(poem, room / len(page))})
    doc = {"meta": meta, "blocks": blocks}
    p = os.path.join(OUT, "back.json")
    json.dump(doc, open(p, "w", encoding="utf8"), ensure_ascii=False, indent=1)
    r = subprocess.run(["python3", "bios.py", p], cwd=ENGINE, capture_output=True, text=True)
    print((r.stdout + r.stderr).strip()[-300:])


if __name__ == "__main__":
    main()
```
