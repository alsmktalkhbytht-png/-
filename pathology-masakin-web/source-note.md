# Source and scope — pathology-masakin-web

Input: `صمونة_المساكين_لضمان_الستين_1.pdf` (74 pages, BIOS "صمونة المساكين"),
supplied by the user — Pathology, fourth stage, د. حامد خليل التميمي.

Everything in the file was kept: **216 MCQ**, four options each, one correct answer,
numbered continuously Q1–Q216 and split by lecture exactly as the source numbers them.

| Lecture | Topic | Questions | Count |
|---|---|---|---|
| 1 | Lung Structure & Atelectasis (Collapse) | Q1–Q30 | 30 |
| 2 | Acute Lung Injury, ARDS & Emphysema | Q31–Q62 | 32 |
| 3 | Chronic Bronchitis & Asthma | Q63–Q112 | 50 |
| 4 | Lung Cancer | Q113–Q162 | 50 |
| 5 | Glomerular Diseases | Q163–Q216 | 54 |

Extraction: `pdftotext -layout`, parsed column-wise (English left, Arabic right) by
`BIOS-Obsidian/tools/scripts/pathweb/data.py`. Unlike the Golden Loaf, this file puts each
option's English text on the line **above** its letter, with the Arabic beside the letter,
so the parser reads the letter line and takes its text from the line above when the letter
line is empty. Bare `AR` / `EN` column markers and the side footer are stripped first.

Checks that passed: 216 questions, numbers 1–216 complete, every question with exactly four
options and no empty option, every answer among its own options, answer distribution
A 54 · B 54 · C 54 · D 54, and no stem left ending in its first option.

The Arabic of the source PDF does not extract cleanly (ligatures break), and the user asked
for the questions in English anyway, so only the English column is used. Every stem, option
and answer is verbatim.

The interface is Arabic (RTL); only the question card is LTR English.

Build: `python3 -I BIOS-Obsidian/tools/scripts/pathweb/build.py`
(runs `data.py`, then inlines `questions.json` into `template.html` → `index.html`).
