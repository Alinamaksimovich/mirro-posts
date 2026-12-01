"""Карусель «Тип кожи в промпте» (promptica). Данные — cases.json. Слайд типа кожи = фото целиком на весь слайд + название + мелкий промпт.
python3 build.py && npm run export -- promptica-skin-prompts"""
import os, json, glob
here = os.path.dirname(os.path.abspath(__file__)); os.chdir(here)
data = json.load(open('cases.json', encoding='utf-8')); cases = data['cases']
TOTAL = len(cases) + 2
for f in glob.glob('[0-9][0-9].html'): os.remove(f)
FIT = '''<script>
Promise.all([document.fonts.load("200 100px 'Vela'"), document.fonts.load("20px 'Helios Ext'"), document.fonts.load("italic 30px 'Playfair'"), document.fonts.ready]).then(() => {
  document.querySelectorAll('[data-fit]').forEach(el => { el.style.fontSize = '100px'; el.style.fontSize = (100 * parseFloat(el.dataset.fit) / el.getBoundingClientRect().width) + 'px'; });
  const ctx = document.createElement('canvas').getContext('2d');
  document.querySelectorAll('[data-fit],.thin,.light').forEach(el => { if (el.dataset.opt === '0') return; const cs = getComputedStyle(el); ctx.font = cs.fontWeight + ' ' + cs.fontSize + ' ' + cs.fontFamily; const m = ctx.measureText((el.textContent.trim()[0] || 'A')); el.style.marginLeft = m.actualBoundingBoxLeft + 'px'; });
});
</script>'''
def grain(n): return f'<svg class="grain"><filter id="g"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="3" seed="{n}" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter><rect width="100%" height="100%" filter="url(#g)"/></svg>'
def page(n, body, cls='', light=True):
    logo = 'logo_cream.png' if light else 'logo_black.png'; col = ' style="color:#fff7e6"' if light else ''
    open(f'{n:02d}.html', 'w', encoding='utf-8').write(f'''<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="UTF-8">
  <title>Тип кожи в промпте — {n:02d}</title>
  <link rel="stylesheet" href="style.css">
  <style>
    .full {{ position:absolute; inset:0; background:#3a3633; }}
    .full img {{ position:absolute; inset:0; width:100%; height:100%; object-fit:cover; object-position:50% 50%; }}
    .full .hn {{ position:absolute; left:0; right:0; top:46%; text-align:center; font-size:18px; color:rgba(255,247,230,.45); }}
    .shade {{ position:absolute; inset:0; background:linear-gradient(180deg, rgba(13,13,13,.62) 0%, rgba(13,13,13,0) 24%, rgba(13,13,13,0) 56%, rgba(13,13,13,.86) 100%); }}
    .pr {{ position:absolute; left:86px; right:86px; bottom:86px; font-size:17px; line-height:1.46; color:rgba(255,247,230,.78); }}
    .pr .sk {{ color:#fff7e6; background:rgba(147,4,0,.75); padding:1px 4px; -webkit-box-decoration-break:clone; box-decoration-break:clone; }}
  </style>
</head>
<body>
  <div class="slide {cls}">
{body}
    <div class="hd"><img src="../../assets/{logo}" alt="promptica"></div>
    <div class="mt"{col}>промпты · тип кожи<br>{n:02d} / {TOTAL:02d}</div>
    {grain(n)}
  </div>
{FIT}
</body>
</html>
''')
def full(fn, hint): return f'    <div class="full"><div class="hn">{hint}</div><img src="img/{fn}" alt="" onerror="this.remove()"></div>\n    <div class="shade"></div>'
# 1 — обложка: фото на весь слайд + заголовок, внизу «промпт-блоки»
page(1, f'''{full(data['cover'], 'фото обложки')}
    <div class="abs light" data-opt="0" style="left:86px;top:690px;width:908px;font-size:104px;line-height:.98;color:#fff7e6;letter-spacing:-0.03em;text-shadow:0 2px 30px rgba(0,0,0,.35)">{data['title']}</div>
    <div class="abs it" style="left:86px;top:930px;font-size:48px;line-height:1.1;color:#fff7e6">{data['subtitle']}</div>
    <div class="abs" style="left:86px;bottom:86px;background:#fff7e6;color:#0D0D0D;border-radius:40px;padding:16px 34px 18px;font-size:30px;letter-spacing:.01em">промпт-блоки</div>
    <div class="abs mrow" style="right:86px;bottom:104px;color:#fff7e6"><span>листай →</span></div>''')
# слайды типов кожи
for i, c in enumerate(cases, start=2):
    page(i, f'''{full(c['photo'], 'фото: ' + c['name'].lower())}
    <div class="abs micro" style="left:86px;top:160px;color:#fff7e6;opacity:.85">[{i-1:02d}] тип кожи</div>
    <div class="abs light" data-opt="0" style="left:86px;top:196px;width:908px;font-size:64px;line-height:1.02;color:#fff7e6;text-shadow:0 2px 24px rgba(0,0,0,.35)">{c['name']}</div>
    <div class="pr">{c['prompt_base']} <span class="sk">{c['prompt_skin']}</span></div>''')
# последний — призыв
page(len(cases) + 2, '''    <div class="abs thin" data-fit="640" style="left:86px;top:240px;line-height:.95">Сохраните,<br>чтобы не потерять</div>
    <div class="abs it" style="left:86px;top:620px;width:880px;font-size:46px;line-height:1.12">Какой тип кожи показать следующим? Напишите в комментариях.</div>''', '', False)
print('слайдов:', TOTAL)
