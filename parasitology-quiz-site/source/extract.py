"""Extract the MCQ bank from the BIOS PDF into questions.json (+ question images).
usage: python3 -I extract.py bank.pdf out_dir"""
import sys, re, json, io, base64, logging
import pdfplumber
logging.disable(logging.WARNING)

AR = re.compile(r'[\u0600-\u06ff\u0750-\u077f\ufb50-\ufdff\ufe70-\ufeff]')

def latin(chars):
    return [c for c in chars if 'Amiri' not in c['fontname'] and not AR.search(c['text'])]

def text(chars, italic_bold=True):
    """Chars -> string; species names (Mada-Bold inside lighter text) become <i>."""
    lines = []
    for c in sorted(chars, key=lambda c: (c['top'], c['x0'])):
        if lines and abs(c['top'] - lines[-1][0]['top']) < 4: lines[-1].append(c)
        else: lines.append([c])
    out = []                              # (char, is_italic)
    for ln in lines:
        ln.sort(key=lambda c: c['x0'])
        if out: out.append((' ', False))
        prev = None
        for c in ln:
            if prev and c['x0'] - prev['x1'] > 1.6 and c['text'] != ' ' and prev['text'] != ' ':
                out.append((' ', False))
            out.append((c['text'], italic_bold and c['fontname'].endswith('Mada-Bold')))
            prev = c
    s, on = '', False
    for ch, it in out:
        if ch.isspace(): it = on
        if it != on: s += '<i>' if it else '</i>'; on = it
        s += ch.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    if on: s += '</i>'
    s = re.sub(r'\s+', ' ', s).strip()
    s = re.sub(r' </i>', '</i> ', s); s = re.sub(r'<i> ', ' <i>', s)
    return re.sub(r'\s+', ' ', s).strip()

def small(c, size): return abs(c['size'] - size) < .25 and c['fontname'].endswith('ExtraBold')

def badge_(c): return 6.8 < c['size'] < 7.9 and c['fontname'].endswith('ExtraBold')

def main(src, out):
    pdf = pdfplumber.open(src)
    qs, lab, topic, titles, pics = [], None, '', {}, 0
    for pno, pg in enumerate(pdf.pages, 1):
        chars = latin(pg.chars)
        head = text([c for c in chars if c['top'] < 70 and c['x0'] < 140])
        m = re.match(r'Lab (\d+) · MCQ', head)
        if not m:
            continue
        if lab != int(m[1]): lab, topic = int(m[1]), ''
        body = [c for c in chars if 75 < c['top'] < 800 and c['x0'] < 550]
        # card starts = "EN" badges; section headings = ExtraBold 10.5 at left margin
        ens = sorted({round(c['top']) for c in body if small(c, 6.4) and c['text'] == 'E' and c['x0'] < 75})
        heads = sorted({round(c['top']) for c in body if small(c, 10.5) and c['x0'] < 55})
        marks = sorted([(t, 'q') for t in ens] + [(t, 'h') for t in heads])
        for i, (top, kind) in enumerate(marks):
            if kind == 'h':
                topic = text([c for c in body if abs(c['top'] - top) < 4 and c['x0'] < 300 and small(c, 10.5)], False)
                continue
            end = marks[i + 1][0] - 12 if i + 1 < len(marks) else 800
            seg = [c for c in body if top - 12 < c['top'] < end]
            ar_top = min(c['top'] for c in seg if small(c, 6.4) and c['text'] == 'A' and c['x0'] > 500)
            qtext = text([c for c in seg if c['top'] < ar_top - 4 and 80 < c['x0'] < 515 and not small(c, 6.4)])
            num = text([c for c in seg if small(c, 6.4) and c['x0'] > 505 and c['top'] < ar_top - 4], False)
            boxes = {}
            for r in pg.rects + pg.curves:
                if r.get('stroke') and top < r['top'] < end and r['width'] > 200 and r['height'] >= 15 and r['x0'] > 55 and r['x1'] < 540:
                    letter = ''.join(c['text'] for c in seg if badge_(c) and r['x0'] <= c['x0'] < r['x0'] + 25
                                     and r['top'] - 1 < c['top'] < r['bottom'])
                    if letter in ('A', 'B', 'C', 'D', 'E'):
                        boxes[letter] = r
            opts = []
            for L in sorted(boxes):
                r = boxes[L]
                inbox = [c for c in seg if r['x0'] + 24 < c['x0'] < r['x1'] and r['top'] - 1 < c['top'] < r['bottom'] - 3
                         and not badge_(c)]
                base = min(inbox, key=lambda c: (c['x0'], c['top']))['size'] if inbox else 0
                opts.append(text([c for c in inbox if abs(c['size'] - base) < .2]))
            ans_top = min(c['top'] for c in seg if c['text'] == 'A' and c['x0'] < 62 and 9.5 < c['size'] < 10.7 and 'Regular' in c['fontname'])
            ans = next(c for c in sorted(seg, key=lambda c: c['x0'])
                       if 'ExtraBold' in c['fontname'] and abs(c['top'] - ans_top) < 4 and c['x0'] < 115 and c['text'] in 'ABCDE')
            anstext = text([c for c in seg if ans['x1'] < c['x0'] and abs(c['top'] - ans_top) < 4
                            and 'SemiBold' not in c['fontname'] and not ('ExtraBold' in c['fontname'] and c['x0'] > 250 and c['text'] in 'ABCDE:—– ')])
            anstext = anstext.split(' µ')[0] if anstext.endswith(' µ') else anstext
            badge = [c for c in seg if small(c, 7.5) and c['top'] > ans_top]
            why = ''
            if badge:
                ar_y = min((c['top'] for c in pg.chars if 'Amiri' in c['fontname'] and badge[0]['top'] + 7 < c['top'] < end), default=end)
                why = text([c for c in seg if badge[0]['top'] + 7 < c['top'] < ar_y - 1 and abs(c['size'] - 10) < .3
                            and c['fontname'].endswith(('Mada-Regular', 'Mada-Bold', 'Mada-SemiBold'))])
            imgs = []
            for im in pg.images:
                if top < im['top'] < ans_top and im['width'] > 40:
                    pil = pg.crop((im['x0'], im['top'], im['x1'], im['bottom']), strict=False).to_image(resolution=200).original.convert('RGB')
                    b = io.BytesIO(); pil.save(b, 'JPEG', quality=82); pics += 1
                    open(f'{out}/img/l{lab}-{num}-{len(imgs)}.jpg', 'wb').write(b.getvalue())
                    imgs.append('data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode())
            qs.append(dict(id=f'l{lab}{num.lower()}', lab=lab, num=int(num[1:]), topic=topic, page=pno, q=qtext,
                           options=opts, answer='ABCDE'.index(ans['text']), anstext=anstext, why=why, images=imgs))
    json.dump(qs, open(f'{out}/questions.json', 'w'), ensure_ascii=False, indent=0)
    print('questions', len(qs), 'images', pics)

main(sys.argv[1], sys.argv[2])
