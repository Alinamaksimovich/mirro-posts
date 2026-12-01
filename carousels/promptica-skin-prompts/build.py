"""Карусель «Тип кожи в промпте» (promptica). Данные — cases.json: каждый тип кожи = 2 слайда (результат + промпт).
python3 build.py && npm run export -- promptica-skin-prompts"""
import os, json, glob
here = os.path.dirname(os.path.abspath(__file__)); os.chdir(here)
data = json.load(open('cases.json', encoding='utf-8')); cases = data['cases']
TOTAL = 1 + 2 * len(cases) + 1
for f in glob.glob('[0-9][0-9].html'): os.remove(f)
FIT = '''<script>
Promise.all([document.fonts.load("200 100px 'Vela'"), document.fonts.load("20px 'Helios Ext'"), document.fonts.load("italic 30px 'Playfair'"), document.fonts.ready]).then(() => {
  document.querySelectorAll('[data-fit]').forEach(el => { el.style.fontSize = '100px'; el.style.fontSize = (100 * parseFloat(el.dataset.fit) / el.getBoundingClientRect().width) + 'px'; });
  const ctx = document.createElement('canvas').getContext('2d');
  document.querySelectorAll('[data-fit],.thin,.light').forEach(el => { if (el.dataset.opt === '0') return; const cs = getComputedStyle(el); ctx.font = cs.fontWeight + ' ' + cs.fontSize + ' ' + cs.fontFamily; const m = ctx.measureText((el.textContent.trim()[0] || 'A')); el.style.marginLeft = m.actualBoundingBoxLeft + 'px'; });
});
</script>'''
def grain(n): return f'<svg class="grain"><filter id="g"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="3" seed="{n}" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter><rect width="100%" height="100%" filter="url(#g)"/></svg>'
def page(n, body, cls='', logo='logo_black.png', col=''):
    open(f'{n:02d}.html', 'w', encoding='utf-8').write(f'''<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="UTF-8">
  <title>Тип кожи в промпте — {n:02d}</title>
  <link rel="stylesheet" href="style.css">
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
def ph(x, y, w, h, hint, fn, pos='50% 40%', style=''):
    return f'    <div class="ph" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px{style}"><div class="hn">{hint}</div><img src="img/{fn}" alt="" style="object-position:{pos}" onerror="this.remove()"></div>'
# 1 — обложка: цветной блок сверху + фото вылетом снизу
c0 = cases[0]
page(1, f'''    <div class="abs" style="left:0;top:0;width:1080px;height:640px;background:#fff7e6"></div>
{ph(0,640,1080,710,'фото на обложку',c0['photo'],c0.get('pos','50% 45%'))}
    <div class="abs thin" data-fit="908" style="left:86px;top:170px;line-height:.95">{data['title']}</div>
    <div class="abs it" style="left:86px;top:330px;font-size:50px;line-height:1.1">{data['subtitle']}</div>
    <div class="abs mrow" style="left:86px;top:580px;width:908px"><span>промпт → результат</span><span>листай →</span></div>''')
# по два слайда на тип кожи
n = 2
for i, c in enumerate(cases, start=1):
    chips = ''.join(f'<span style="display:inline-block;border:1px solid rgba(13,13,13,.28);border-radius:30px;padding:8px 18px;margin:0 8px 10px 0;font-size:19px">{t}</span>' for t in c['chips'])
    page(n, f'''{ph(0,0,540,1350,'фото',c['photo'],c.get('pos','50% 45%'))}
    <div class="abs micro rd" style="left:600px;top:260px">[{i:02d}] тип кожи</div>
    <div class="abs light" data-opt="0" style="left:600px;top:300px;width:420px;font-size:60px;line-height:1.02">{c['name']}</div>
    <div class="abs it" style="left:600px;top:520px;width:400px;font-size:30px;line-height:1.25">что получится</div>
    <div class="abs" style="left:600px;top:575px;width:394px;font-size:23px;line-height:1.42">{c['result']}</div>
    <div class="abs" style="left:600px;top:850px;width:400px">{chips}</div>''', '', 'logo_cream.png')
    n += 1
    page(n, f'''    <div class="abs micro rd" style="left:86px;top:170px">[{i:02d}] промпт · {c['name'].lower()}</div>
    <div class="abs" style="left:86px;top:230px;width:908px;font-size:31px;line-height:1.48">{c['prompt_base']} <span class="rd">{c['prompt_skin']}</span></div>
    <div class="abs mrow" style="left:86px;top:1230px;width:908px"><span class="rd">красным — часть про кожу</span><span>остальное — общая основа кадра</span></div>''', 'cream')
    n += 1
# последний — призыв
page(n, '''    <div class="abs thin" data-fit="640" style="left:86px;top:240px;line-height:.95">Сохраните,<br>чтобы не потерять</div>
    <div class="abs it" style="left:86px;top:620px;width:880px;font-size:46px;line-height:1.12">Какой тип кожи показать следующим? Напишите в комментариях.</div>''')
print('слайдов:', TOTAL)
