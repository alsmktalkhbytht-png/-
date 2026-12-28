---
source: BIOS-Obsidian/tools/scripts/immweb/build.py
handouts: [clinimm-lec6-16-web]
saved: 2026-12-28
tags: [bios, code]
---
# immweb/build.py

يحشر `questions.json` في `template.html` ويكتب الموقع في ملف واحد.

Handouts: [[06 فهرس الملازم#clinimm-lec6-16-web|clinimm-lec6-16-web]]

```python
# -*- coding: utf-8 -*-
"""Inline questions.json into template.html and write the single-file site.

One file, no build step for the reader: index.html carries the questions, the
explanations, the styles and the script. It opens from a phone with no network.
"""
import io
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUTD = "/home/user/-/clinimm-lec6-16-web"

subprocess.check_call([sys.executable, "-I", os.path.join(HERE, "data.py")])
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
