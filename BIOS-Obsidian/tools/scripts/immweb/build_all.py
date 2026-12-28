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
