---
source: BIOS-Obsidian/tools/scripts/enzcombine/combine.py
handouts: [enzymology-practical-combined]
saved: 2026-12-18
tags: [bios, code]
---
# combine.py — دمج البرنسبلات مع بنكي ALP و LFT بـ pypdf

```python
import os, json
from pypdf import PdfWriter, PdfReader

# Clinical Enzymology practical (stage 4, د. بارق و د. هشام) — merge the principles sheet and the two
# comprehensive MCQ banks into one PDF, a bookmark per part (each keeps its own cover and numbering;
# no rebuild). User 2026-12-18: "ادمجهن بملف".
REPO = "/home/user/-"
parts = [
    ("enzymology-principles-ast-alt-alp", "البرنسبلات الثلاثة — AST و ALT و ALP"),
    ("enzymology-alp-mcq",                "العملي 3 — الفوسفاتيز القاعدي (ALP)"),
    ("enzymology-lft-mcq",                "العملي 4 — فحوصات وظائف الكبد (ALT و AST)"),
]
writer = PdfWriter(); cur = 0; total_q = 0; total_sa = 0
for folder, title in parts:
    d = os.path.join(REPO, folder)
    j = json.load(open(os.path.join(d, "lecture.json")))
    qs = [q for q in j["questions"]["mcq"] if "answer" in q]
    sa = j["questions"].get("important", [])
    total_q += len(qs); total_sa += len(sa)
    r = PdfReader(os.path.join(d, j["meta"]["file_name"] + ".pdf"))
    writer.append(r); writer.add_outline_item(f"{title} ({len(qs)} سؤالًا)", cur)
    print(f"{title}: {len(qs)} MCQ + {len(sa)} SA, {len(r.pages)} pages @ {cur + 1}"); cur += len(r.pages)
out_dir = os.path.join(REPO, "enzymology-practical-combined"); os.makedirs(out_dir, exist_ok=True)
out = os.path.join(out_dir, "BIOS - انزيمات سريرية عملي - البرنسبلات وبنوك الأسئلة (العملي 3 و4).pdf")
with open(out, "wb") as f: writer.write(f)
print("TOTAL MCQ:", total_q, "| short answers:", total_sa, "| pages:", cur); print(out)
```
