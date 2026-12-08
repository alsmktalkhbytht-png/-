# Source and scope — clinimm-golden-web

Input: `صمونة_المناعة_الذهبية_لضمان_المية_2_1.pdf` (72 pages, BIOS "Golden Loaf"), supplied by the user.
It carries three sections:

| Section | MCQ | Kept? |
|---|---|---|
| From Dr. Abeer's file — her own exam papers | 67 | **yes** |
| Lecture MCQs file (lectures 2–6) | 38 | no — dropped on request |
| Candidate questions 2024 (lectures 1–6) | 149 | no — dropped on request |

Dr. Abeer's 67 split into three papers:

* **Exam 1** — clinical immunology, 21/11/2023 — Q1–30 (theory)
* **Exam 2** — first exam, clinical immunology, 11/2023 (year 2023–2024) — Q31–60 (theory)
* **Exam 3** — practical immunology, 6/5/2024, the questions not crossed out — Q61–67 (practical, five options each)

Merged in at the end, as the user asked: the ten questions of the photographed practical
paper **form Q B**, taken from `clinimm-exam-practical/lecture.json` with their BIOS notes.

Total 77 MCQ — 60 theory, then 17 practical.

Extraction: `pdftotext -layout` on pages 3–21, parsed column-wise by
`BIOS-Obsidian/tools/scripts/goldenweb/data.py`. Four items whose option text the PDF
placed above its letter (Q18, Q27, Q31, Q37, Q58) were repaired by hand against the
rendered page. Every stem, option and answer is verbatim, spelling slips included.

Build: `python3 -I BIOS-Obsidian/tools/scripts/goldenweb/build.py`
(runs `data.py`, then inlines `questions.json` into `template.html` → `index.html`).
