---
source: BIOS-Obsidian/tools/scripts/goldenweb/build.py
handouts: [clinimm-golden-web]
saved: 2026-12-08
tags: [bios, code, web]
---
# build.py — دمج questions.json داخل القالب وإخراج موقع بملف واحد

```python
# -*- coding: utf-8 -*-
"""Inline questions.json into template.html and write the single-file site."""
import io, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUTD = "/home/user/-/clinimm-golden-web"

subprocess.check_call([sys.executable, "-I", os.path.join(HERE, "data.py")])

data = json.load(open(os.path.join(OUTD, "questions.json"), encoding="utf-8"))
blob = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
assert "</script" not in blob.lower(), "data would break out of the script tag"

tpl = io.open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
assert tpl.count("__QUESTIONS_JSON__") == 1
html = tpl.replace("__QUESTIONS_JSON__", blob)

path = os.path.join(OUTD, "index.html")
io.open(path, "w", encoding="utf-8").write(html)
print("wrote", path, "|", len(html), "bytes |", len(data["questions"]), "questions")
```
