"""Small authoring helpers shared by the lecture make.py scripts (blocks, questions, save)."""
import json, os
from collections import Counter

def C(*pairs): return dict(t="card", en=[p[0] for p in pairs], ar=[p[1] for p in pairs])
def L(*pairs): return dict(t="card", en=[], ar=[], list_en=[p[0] for p in pairs], list_ar=[p[1] for p in pairs])
def SEC(en, ar): return dict(t="section", en=en, ar=ar)
def H2(en, ar): return dict(t="h2", en=en, ar=ar)
def F(src, en, ar, h="50mm"): return dict(t="figure", src=f"assets/{src}.jpg", en=en, ar=ar, h=h)
def T(head, rows, widths=()): return dict(t="table", head=head, rows=rows, key_cols=[0], widths=list(widths))
def TOP(en, ar): return dict(topic_en=en, topic_ar=ar)
def Q(en, ar, *opts, img=None, h="36mm"):
    """The first option is the correct one; save() moves it to a balanced position."""
    assert len(opts) == 4, en
    q = dict(en=en, ar=ar, options=[list(o) for o in opts], answer="a")
    if img: q.update(img=f"assets/{img}.jpg", img_h=h)
    return q
def TF(en, ar, a): return dict(en=en, ar=ar, answer=a)
def TR(en, ar, ae, aa): return dict(en=en, ar=ar, answer_en=ae, answer_ar=aa)

ORDER = [2, 0, 3, 1, 1, 3, 0, 2, 3, 2, 1, 0, 0, 1, 2, 3]  # repeating, balanced answer positions

def save(make_file, meta, blocks, mcq, tf, traps, important):
    n = 0
    for q in mcq:
        if "answer" not in q: continue
        k = ORDER[n % len(ORDER)]; n += 1
        q["options"].insert(k, q["options"].pop(0)); q["answer"] = "abcd"[k]
    d = os.path.join(os.path.dirname(os.path.abspath(make_file)), "..")
    json.dump({"meta": meta, "blocks": [dict(t="title")] + blocks,
               "questions": {"mcq": mcq, "tf": tf, "traps": traps, "important": important}},
              open(os.path.join(d, "lecture.json"), "w"), ensure_ascii=False, indent=1)
    print(n, dict(Counter(q["answer"] for q in mcq if "answer" in q)), len(tf), dict(Counter(q["answer"] for q in tf)), len(traps), len(important))

def implant_meta(no, title_en, title_ar):
    return dict(subject_en="Dental Implant", subject_ar="زراعة الأسنان", short_ar="زراعة الأسنان",
                unit_en=f"Lecture {no}", unit_ar=f"المحاضرة {no}", unit_label="LEC", unit_no=str(no),
                title_en=title_en, title_ar=title_ar, kind="Theory — نظري", stage="The fourth stage — الرابعة",
                instructor="م.م. عمر إبراهيم", org_ar="قسم تقنيات صناعة الأسنان · كلية بلاد الرافدين الجامعة",
                merge_questions=True)
