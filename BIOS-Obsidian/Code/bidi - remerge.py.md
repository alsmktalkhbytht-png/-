---
source: BIOS-Obsidian/tools/scripts/bidi/remerge.py
handouts: []
saved: 2026-12-28
tags: [bios, code, bidi]
---
# bidi/remerge.py

يعيد بناء ملف «دمج» لمجلد يسمّي `lecture.json` فيه الملفّين منفصلين.

جزء من سلسلة فحص اتجاه النص المختلط — انظر `BIOS-Obsidian/tools/scripts/bidi/README.md`.

```python
"""Rebuild the merged ("دمج") PDF of a folder whose lecture.json names the split files.
The engine makes the merged file when meta.merge_questions is on, so build a throwaway
copy of the json with that flag and the merged file name."""
import json, os, subprocess, sys, glob

REPO = "/home/user/-"
ENGINE = os.path.join(REPO, "bios-engine")
for folder in sys.argv[1:]:
    d = os.path.join(REPO, folder)
    merged = glob.glob(os.path.join(d, "*دمج*.pdf"))
    if len(merged) != 1:
        print("SKIP (not one merged file):", folder, merged); continue
    name = os.path.basename(merged[0])[:-4]
    j = json.load(open(os.path.join(d, "lecture.json"), encoding="utf8"))
    j["meta"]["merge_questions"] = True
    j["meta"]["file_name"] = name
    tmp = os.path.join(d, ".merge-tmp.json")
    json.dump(j, open(tmp, "w", encoding="utf8"), ensure_ascii=False)
    r = subprocess.run(["python3", "bios.py", os.path.relpath(tmp, ENGINE)],
                       cwd=ENGINE, capture_output=True, text=True)
    os.remove(tmp)
    print("=== " + folder)
    print((r.stdout + r.stderr).strip()[-300:])
```
