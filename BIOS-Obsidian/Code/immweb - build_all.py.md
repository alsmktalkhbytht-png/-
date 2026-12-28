---
source: BIOS-Obsidian/tools/scripts/immweb/build_all.py
handouts: [clinimm-all-web]
saved: 2026-12-28
tags: [bios, code]
---
# build_all.py

يحشر الـ419 في القالب ويكتب الموقع في ملف واحد.

> حدّ العمود يُقرَّر بموضع بداية الحقل لا بمحتواه: الإنكليزي يبدأ بين 0 و11،
> والعربي من 41 فصاعدًا. والقطع عند أول حرف عربي لا يكفي، لأن اللاتيني المقتبَس
> داخل العربية يعود مقلوبًا قبله.

Handouts: [[06 فهرس الملازم#clinimm-all-web|clinimm-all-web]]

```python
# -*- coding: utf-8 -*-
"""Inline the 419-question data into template.html and write the single-file site."""
import io
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUTD = "/home/user/-/clinimm-all-web"

subprocess.check_call([sys.executable, "-I", os.path.join(HERE, "data_all.py")])
data = json.load(io.open(os.path.join(OUTD, "questions.json"), encoding="utf-8"))
blob = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
assert "</script" not in blob.lower(), "a question would close the data tag"

tpl = io.open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
assert tpl.count("__QUESTIONS_JSON__") == 1
path = os.path.join(OUTD, "index.html")
io.open(path, "w", encoding="utf-8").write(tpl.replace("__QUESTIONS_JSON__", blob))
print("wrote", path, "|", len(data["questions"]), "questions |",
      "%.0f KB" % (os.path.getsize(path) / 1024.0))
```
