"""python3 build.py  ->  ../index.html (one self-contained file). Shares fonts and base style with the practical site."""
import base64, json, pathlib, re
from arabic import NOTE, ANSWER
here = pathlib.Path(__file__).parent
fonts = here / '../../lab1-biosafety/source/fonts'
def uri(p, mime): return f'data:{mime};base64,' + base64.b64encode(p.read_bytes()).decode()
css = ''.join(f"@font-face{{font-family:Mada;font-weight:{w};font-display:swap;src:url({uri(fonts / f'Mada-{n}.ttf', 'font/ttf')})}}"
              for n, w in (('Regular', 400), ('SemiBold', 600), ('Bold', 700), ('ExtraBold', 800)))
css += f"@font-face{{font-family:Playfair;font-style:italic;font-weight:900;src:url({uri(fonts / 'playfair-display-latin-900-italic.woff2', 'font/woff2')})}}"
base = (here / '../../parasitology-quiz-site/source/template.html').read_text()
base = re.search(r'<style>\s*/\*FONTS\*/(.*?)</style>', base, re.S)[1]
qs = [dict(id=f"m{q['num']}", num=q['num'], q=q['q'], options=q['options'], answer=q['answer'],
           note=NOTE.get(q['num'], ''), ar=ANSWER.get(q['num'], ''))
      for q in json.loads((here / 'questions.json').read_text())]
data = json.dumps(qs, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
page = (here / 'template.html').read_text()
for k, v in (('/*FONTS*/', css), ('/*BASECSS*/', base), ('/*LOGO*/', uri(here / 'logo.png', 'image/png')), ('/*DATA*/', data)):
    page = page.replace(k, v)
(here / '../index.html').write_text(page)
print(len(qs), 'questions,', len(page) // 1024, 'KB')
