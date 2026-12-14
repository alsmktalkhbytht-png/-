---
source: BIOS-Obsidian/tools/scripts/pathtop/build.py
handouts: [pathology-masakin-top100]
saved: 2026-12-14
tags: [bios, code]
---
# build.py — بناء ملف «أهم 20 من كل محاضرة» بالمحرّك (مقدّمة + 100 سؤال في ملف واحد)

```python
# -*- coding: utf-8 -*-
"""Build the printed shortlist: the twenty most important questions of each of the
five Pathology lectures (100 MCQ), English verbatim from questions.json with the
Arabic from ar.py, the answer under each question and a BIOS line saying why it is
worth memorising.
"""
import importlib.util, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.dirname(HERE)
sys.path.insert(0, SCRIPTS)
from bidi import ltr_all                                    # noqa: E402

QJSON = "/home/user/-/pathology-masakin-web/questions.json"
OUTD  = "/home/user/-/pathology-masakin-top100"

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

AR = load("ar", os.path.join(HERE, "ar.py")).AR
DATA = load("pdata", os.path.join(SCRIPTS, "pathweb", "data.py"))

AR_L = {"L1": "المحاضرة الأولى", "L2": "المحاضرة الثانية", "L3": "المحاضرة الثالثة",
        "L4": "المحاضرة الرابعة", "L5": "المحاضرة الخامسة"}

def same(e, a):
    """A bare number needs no translation: hand the engine the English back and it prints
    the option once instead of twice (pair() drops the Arabic when a == e)."""
    return e if a.replace("`", "").strip() == e.strip() else a


def main():
    d = json.load(open(QJSON, encoding="utf-8"))
    by = {q["n"]: q for q in d["questions"]}
    lec = {l["id"]: l for l in d["lectures"]}

    mcq = []
    for lid, _t, name_en, name_ar, _a, _b in DATA.LECTURES:
        nums = DATA.TOP20[lid]
        mcq.append(dict(topic_en="%s — %s" % (lec[lid]["title_en"], name_en),
                        topic_ar="%s — %s" % (AR_L[lid], name_ar.split("—")[1].strip())))
        for n in nums:
            q, a = by[n], AR[n]
            assert len(q["options"]) == len(a["o"]) == 4, n
            mcq.append(dict(
                en=q["stem"], ar=a["s"],
                options=[[q["options"][i][1], same(q["options"][i][1], a["o"][i])]
                         for i in range(4)],
                answer=q["answer"].lower(),
                note_ar=("**لماذا هذا السؤال؟** " + a["w"] +
                         "  رقمه في الملف الأصلي: **`Q%d`**." % n),
                src=n))

    N = lambda en, ar, lab: dict(t="note", en=en, ar=ar, label=lab)
    blocks = [
        dict(t="h2", en="What this file is", ar="ما هذا الملف"),
        N("The twenty questions of each of the five Pathology lectures that are most worth "
          "memorising — 100 of the 216 in «صمونة المساكين». They were chosen by reading the whole "
          "file: the definitions a question can be built on, the named numbers, the "
          "classifications, and the few facts each lecture turns on. Nothing is rewritten: every "
          "stem, option and answer is the file's own English, and the question's number in the "
          "original file is printed beside it.",
          "أهمّ عشرين سؤالًا في كل محاضرة من محاضرات علم الأمراض الخمس — 100 سؤال من أصل 216 في "
          "«صمونة المساكين». اختيرت بعد قراءة الملف كلّه: التعاريف التي يُبنى عليها السؤال، والأرقام "
          "المسمّاة، والتصانيف، والحقائق القليلة التي تدور عليها كل محاضرة. ولم نُعِد كتابة شيء: كل "
          "جذع وخيار وجواب هو إنكليزية الملف نفسها، ورقم السؤال في الملف الأصلي مطبوع إلى جانبه.",
          ["BIOS", "بايوس"]),
        dict(t="table", style="summary",
             label_en="Twenty from each lecture", label_ar="عشرون من كل محاضرة",
             head=[["Lecture", "المحاضرة"], ["Topic", "الموضوع"],
                   ["In the file", "في الملف"], ["Here", "هنا"]],
             widths=["20%", "46%", "17%", "17%"], key_cols=[0],
             rows=[[[lec[l[0]]["title_en"], AR_L[l[0]]],
                    [l[2], l[3].split("—")[1].strip()],
                    [str(lec[l[0]]["count"]), ""], ["20", ""]] for l in DATA.LECTURES] +
                  [[["Total", "المجموع"], ["The five lectures", "المحاضرات الخمس"],
                    ["216", ""], ["100", ""]]]),
        N("Under every question is the answer the file itself gives, and a BIOS line that says in "
          "one sentence why that question is worth your memory — the number it carries, the "
          "definition it tests, or the pair of ideas it is built to confuse. The questions keep "
          "the order of the original file, lecture by lecture, so each one is easy to find back "
          "there.",
          "تحت كل سؤال جوابه كما في الملف نفسه، وسطرٌ من بايوس يقول بجملة واحدة لماذا يستحقّ هذا "
          "السؤال أن يُحفظ: الرقم الذي يحمله، أو التعريف الذي يختبره، أو الفكرتان اللتان بُني على "
          "الخلط بينهما. والأسئلة على ترتيب الملف الأصلي، محاضرةً محاضرة، حتى يسهل الرجوع إليها هناك.",
          ["How to use it", "كيف تستعملها"]),
        N("The other 116 questions were not dropped for being wrong — most of them are repetitions, "
          "side details, or numbers the lecture mentions only once. They are all still in the "
          "original file and in the BIOS web bank, where this hundred is marked «مهم» and can be "
          "practised on its own. Start here, then go back for the rest.",
          "الـ116 سؤالًا الباقية لم تُترك لأنها خطأ — أكثرها تكرار، أو تفاصيل جانبية، أو أرقام لم "
          "تذكرها المحاضرة إلا مرّة واحدة. وهي كلها موجودة في الملف الأصلي وفي بنك بايوس على الإنترنت، "
          "حيث تجد هذه المئة مؤشَّرة بعلامة «مهم» وتقدر تمتحن بها وحدها. ابدأ من هنا، وبعدها ارجع للباقي.",
          ["What is not here", "ما ليس هنا"]),
    ]

    meta = dict(
        subject_en="Pathology", subject_ar="علم الأمراض", short_ar="أمراض",
        instructor="د. حامد خليل التميمي",
        unit_en="Top 20", unit_ar="أهم 20 من كل محاضرة",
        unit_label="PICK", unit_no="100",
        title_en="The twenty that matter most — lectures 1 to 5",
        title_ar="أهم عشرين سؤالًا في كل محاضرة — المحاضرات 1–5",
        kind="Question bank — بنك أسئلة", stage="The fourth stage — الرابعة",
        file_name="BIOS - علم الأمراض - أهم 20 سؤال من كل محاضرة",
        merge_questions=True,          # one file: the two note pages, then the hundred questions
    )
    questions = dict(
        title_en="Pathology — the twenty that matter most",
        title_ar="علم الأمراض — أهم عشرين سؤالًا في كل محاضرة",
        answers_inline=True, compact=True, mcq_per_page=4,
        mcq_en="100 MCQ — twenty from each of the five lectures",
        mcq_ar="100 سؤال اختيار — عشرون من كل محاضرة من الخمس",
        mcq=mcq)

    os.makedirs(OUTD, exist_ok=True)
    json.dump(dict(meta=meta, blocks=ltr_all(blocks), questions=ltr_all(questions)),
              open(os.path.join(OUTD, "lecture.json"), "w"), ensure_ascii=False, indent=1)
    print("questions:", sum(1 for q in mcq if "en" in q), "| topics:",
          sum(1 for q in mcq if "topic_en" in q))
    out = subprocess.run([sys.executable, "/home/user/-/bios-engine/bios.py",
                          os.path.join(OUTD, "lecture.json")],
                         capture_output=True, text=True, cwd="/home/user/-/bios-engine")
    print(out.stdout.strip() or out.stderr[-3000:])

if __name__ == "__main__":
    main()
```
