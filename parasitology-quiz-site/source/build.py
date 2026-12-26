"""python3 build.py  ->  ../index.html (one self-contained file)"""
import base64, json, pathlib
here = pathlib.Path(__file__).parent
fonts = here / '../../lab1-biosafety/source/fonts'
def uri(p, mime): return f'data:{mime};base64,' + base64.b64encode(p.read_bytes()).decode()
css = ''.join(f"@font-face{{font-family:Mada;font-weight:{w};font-display:swap;src:url({uri(fonts / f'Mada-{n}.ttf', 'font/ttf')})}}"
              for n, w in (('Regular', 400), ('SemiBold', 600), ('Bold', 700), ('ExtraBold', 800)))
css += f"@font-face{{font-family:Playfair;font-style:italic;font-weight:900;src:url({uri(fonts / 'playfair-display-latin-900-italic.woff2', 'font/woff2')})}}"
# no pictures on the site: questions that depend on a figure are left out
qs = [q for q in json.loads((here / 'questions.json').read_text()) if not q.pop('images')]
data = json.dumps(qs, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
page = (here / 'template.html').read_text().replace('/*FONTS*/', css).replace('/*LOGO*/', uri(here / 'logo.png', 'image/png')).replace('/*DATA*/', data)
(here / '../index.html').write_text(page)
print(len(qs), 'questions,', len(page) // 1024, 'KB')
