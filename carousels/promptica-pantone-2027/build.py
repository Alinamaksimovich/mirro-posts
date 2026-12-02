"""Карусель «Трендовые цвета 2027 по Pantone» (promptica). Сейчас собран слайд 1. python3 build.py && npm run export -- promptica-pantone-2027"""
import os
here = os.path.dirname(os.path.abspath(__file__)); os.chdir(here)
TOTAL = 8
FIT = '''<script>
Promise.all([document.fonts.load("500 100px 'Vela'"), document.fonts.load("italic 30px 'Playfair'"), document.fonts.load("20px 'Helios Ext'"), document.fonts.ready]).then(() => {
  document.querySelectorAll('[data-fit]').forEach(el => { el.style.fontSize = '100px'; el.style.fontSize = (100 * parseFloat(el.dataset.fit) / el.getBoundingClientRect().width) + 'px'; });
  const ctx = document.createElement('canvas').getContext('2d');
  document.querySelectorAll('[data-fit]').forEach(el => { const cs = getComputedStyle(el); ctx.font = cs.fontWeight + ' ' + cs.fontSize + ' ' + cs.fontFamily; const m = ctx.measureText((el.textContent.trim()[0] || 'A')); el.style.marginLeft = m.actualBoundingBoxLeft + 'px'; });
});
</script>'''
def grain(n): return f'<svg class="grain"><filter id="g"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="3" seed="{n}" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter><rect width="100%" height="100%" filter="url(#g)"/></svg>'
def page(n, body, cls='', logo='logo_black.png', col=''):
    open(f'{n:02d}.html', 'w', encoding='utf-8').write(f'''<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="UTF-8">
  <title>Цвета 2027 — {n:02d}</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <div class="slide {cls}">
{body}
    <div class="hd"><img src="../../assets/{logo}" alt="promptica"></div>
    <div class="mt"{col}>цвета 2027<br>{n:02d} / {TOTAL:02d}</div>
    {grain(n)}
  </div>
{FIT}
</body>
</html>
''')
def ph(x, y, w, h, hint, fn, pos='50% 50%'):
    return f'    <div class="ph" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><div class="hn">{hint}</div><img src="img/{fn}" alt="" style="object-position:{pos}" onerror="this.remove()"></div>'
# 1 — белая подложка с названием сверху, картинка на нижнюю половину
page(1, f'''{ph(0,675,1080,675,'картинка','01-a.jpg')}
    <div class="abs thin" data-fit="908" style="left:86px;top:190px;line-height:.98;font-weight:500">Трендовые<br>цвета <span style="color:#5FBDC4">2027</span></div>
    <div class="abs mrow" style="left:86px;top:590px;width:908px"><span>по версии Pantone</span><span>листай →</span></div>''')
# 2 — цвет года: карточка Pantone на весь слайд (3:4), внутри фото
page(2, f'''    <div class="abs" style="left:34px;top:0;width:1012px;height:1350px;background:#fff;box-shadow:0 0 60px rgba(13,13,13,.18)">
      <div style="position:absolute;left:54px;top:150px;right:54px;height:840px;background:#cfe6e6;overflow:hidden"><img src="img/02-b.jpg" alt="" style="width:100%;height:100%;object-fit:cover;display:block" onerror="this.remove()"></div>
      <div style="position:absolute;left:54px;right:54px;top:1024px;display:flex;justify-content:space-between;align-items:baseline"><span style="font-family:'Vela';font-weight:500;font-size:34px">PANTONE<sup style="font-size:17px;vertical-align:16px">®</sup></span><span style="font-size:21px;opacity:.7">COLOR OF THE YEAR 2027</span></div>
      <div style="position:absolute;left:54px;top:1072px;font-size:25px;letter-spacing:.03em">14-4812 TCX</div>
      <div style="position:absolute;left:54px;top:1108px;font-family:'Vela';font-weight:500;font-size:92px;letter-spacing:-0.02em;line-height:1.1">Aqua Splash</div>
      <div style="position:absolute;left:54px;right:54px;top:1232px;font-size:23px;line-height:1.35">Самый трендовый цвет: Pantone выбрал его цветом 2027 года. Сине-зелёный, освежающий и бодрящий оттенок.</div>
    </div>''', 'cream')
print('слайдов собрано: 2 из', TOTAL)
