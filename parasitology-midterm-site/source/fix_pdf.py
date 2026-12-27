"""Rewrite the answer row of the corrected questions inside the original booklet PDF.
usage: python3 fix_pdf.py original.pdf corrected.pdf      (needs pdfplumber, pymupdf, playwright for node)"""
import sys, os, re, json, base64, subprocess, tempfile, pathlib, html, logging
import pdfplumber, pymupdf
logging.disable(logging.WARNING)
here = pathlib.Path(__file__).parent
fonts = here / '../../lab1-biosafety/source/fonts'
src, out = sys.argv[1], sys.argv[2]
# corrected letter and its Arabic wording (copied from the options in the booklet)
FIX = {2:('E','المرق المغذّي'), 3:('B','Trypanosoma cruzi'), 4:('D','10%'), 6:('B','Sporozoa'), 7:('E','البروتين'),
       8:('D','الأتاريف المتحرّكة'), 14:('D','جميع ما ذُكر'), 19:('C','8 أنوية'), 23:('E','A و B و C'),
       26:('A','البراز المتشكّل تمامًا'), 27:('A','البراز السائل'), 28:('C','Leishmania donovani'),
       30:('C','عمر أطول من عمر العائل'), 33:('C','E. gingivalis'), 42:('C','Trichomonas vaginalis'),
       43:('C','التشخيص بالحشرة'), 44:('D','Leishmania tropica'), 47:('C','Trichomonas vaginalis'),
       50:('D','لدغات أنثى ذبابة الرمل المصابة')}
opts = {q['num']: q['options'] for q in json.loads((here / 'questions.json').read_text())}
rows = {}                                   # page index -> [(num, baseline, right edge)]
with pdfplumber.open(src) as pdf:
    for i, pg in enumerate(pdf.pages):
        ens = sorted(c['top'] for c in pg.chars if c['text'] == 'E' and c['x0'] < 75 and 6 < c['size'] < 6.6)
        for a in [c for c in pg.chars if c['text'] == 'A' and c['x0'] < 60 and 8.5 < c['size'] < 9.2]:
            top = max(t for t in ens if t < a['top'])
            num = int(''.join(c['text'] for c in pg.chars if c['x0'] > 505 and abs(c['top'] - top) < 4 and c['text'].isdigit()))
            if num in FIX:
                right = max(c['x1'] for c in pg.chars if abs(c['top'] - a['top']) < 8 and c['x1'] < 548)
                rows.setdefault(i, []).append((num, pg.height - a['matrix'][5], right))
assert sorted(n for r in rows.values() for n, _, _ in r) == sorted(FIX), rows

face = ''.join(f"@font-face{{font-family:Mada;font-weight:{w};src:url(data:font/ttf;base64,{base64.b64encode((fonts / f'Mada-{n}.ttf').read_bytes()).decode()})}}"
               for n, w in (('Regular', 400), ('SemiBold', 600), ('ExtraBold', 800)))
W, H = 594.96, 841.92
tmp = pathlib.Path(tempfile.mkdtemp())
js = tmp / 'r.js'
js.write_text("""const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+process.argv[2]);await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:process.argv[3],width:'%sin',height:'%sin',printBackground:false});await b.close();})();""" % (W / 72, H / 72))
env = dict(os.environ, NODE_PATH=subprocess.check_output(['npm', 'root', '-g']).decode().strip())
iso = lambda s: '\u2066' + s + '\u2069' if re.match(r'[A-Za-z0-9]', s) and not re.search(r'[\u0600-\u06ff]', s) else s

doc = pymupdf.open(src)
for i, items in rows.items():
    svg = ''
    for num, base, right in items:
        L, ar = FIX[num]
        svg += (f'<text x="57.4" y="{base}">Answer: <tspan font-weight="800">{L}</tspan> {html.escape(opts[num]["ABCDE".index(L)])}</text>'
                f'<text x="{right}" y="{base}" direction="rtl" font-weight="600">الحل: <tspan font-weight="800">\u2066{L}\u2069</tspan> — {html.escape(iso(ar))}</text>')
    page = tmp / f'{i}.html'
    page.write_text(f'<meta charset="utf-8"><style>{face}@page{{margin:0}}html,body{{margin:0;background:transparent}}svg{{display:block;font-family:Mada;font-size:8.8px;fill:#4a2c34}}text{{white-space:pre}}</style>'
                    f'<svg width="{W}pt" height="{H - 1}pt" viewBox="0 0 {W} {H - 1}">{svg}</svg>', encoding='utf-8')
    subprocess.run(['node', str(js), str(page), str(tmp / f'{i}.pdf')], check=True, env=env)
    pg = doc[i]
    for num, base, right in items:          # remove the old row text, keep its background and borders
        pg.add_redact_annot(pymupdf.Rect(52, base - 8, 545, base + 3), fill=False)
    pg.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_NONE)
    pg.show_pdf_page(pg.rect, pymupdf.open(tmp / f'{i}.pdf'), 0, overlay=True)
doc.save(out, garbage=3, deflate=True)
print('fixed', sum(map(len, rows.values())), 'rows on', len(rows), 'pages ->', out)
