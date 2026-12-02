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
# 2 — цвет года: текст на белом + два фото вразброс
def tile(x, y, w, h, rot, fn, z=1):
    return f'    <div class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg);z-index:{z};box-shadow:0 18px 40px rgba(13,13,13,.28);background:#cfe6e6;overflow:hidden"><img src="img/{fn}" alt="" style="width:100%;height:100%;object-fit:cover;display:block" onerror="this.remove()"></div>'
page(2, f'''    <div class="abs mrow" style="left:86px;top:170px;width:908px"><span>[цвет года 2027]</span><span>объявлен 1 декабря 2026</span></div>
    <div class="abs it" style="left:86px;top:215px;font-size:46px;line-height:1.1">Самый трендовый цвет:</div>
    <div class="abs thin" data-fit="908" style="left:86px;top:290px;line-height:.95;font-weight:500;color:#5FBDC4">Aqua Splash</div>
    <div class="abs mrow" style="left:86px;top:488px;width:908px"><span>PANTONE 14-4812 TCX</span><span>сине-зелёный · водный</span></div>
    <div class="abs" style="left:86px;top:548px;width:700px;font-size:27px;line-height:1.42">Pantone выбрал его цветом 2027 года: освежающий и бодрящий оттенок.</div>
{tile(-90,780,440,640,-9,'02-a.jpg',1)}
{tile(400,730,560,500,7,'02-b.jpg',2)}''')
print('слайдов собрано: 2 из', TOTAL)
