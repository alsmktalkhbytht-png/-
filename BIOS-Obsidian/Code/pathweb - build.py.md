---
source: BIOS-Obsidian/tools/scripts/pathweb/build.py
handouts: [pathology-masakin-web]
saved: 2026-12-13
tags: [bios, code, web]
---
# build.py — دمج questions.json داخل القالب وإخراج موقع بملف واحد

```python
# -*- coding: utf-8 -*-
"""Inline questions.json into template.html and write the single-file site."""
import io, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUTD = "/home/user/-/pathology-masakin-web"

subprocess.check_call([sys.executable, "-I", os.path.join(HERE, "data.py")])
data = json.load(open(os.path.join(OUTD, "questions.json"), encoding="utf-8"))
blob = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
assert "</script" not in blob.lower()

tpl = io.open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
assert tpl.count("__QUESTIONS_JSON__") == 1
path = os.path.join(OUTD, "index.html")
io.open(path, "w", encoding="utf-8").write(tpl.replace("__QUESTIONS_JSON__", blob))
print("wrote", path, "|", len(data["questions"]), "questions")
```
