"""Карусель «Трендовые примеры работ по Pantone» (promptica). Сейчас собран слайд 1. python3 build.py && npm run export -- promptica-brand-work"""
import os
here = os.path.dirname(os.path.abspath(__file__)); os.chdir(here)
TOTAL = 8
FIT = '''<script>
Promise.all([document.fonts.load("500 100px 'Vela'"), document.fonts.load("italic 30px 'Playfair'"), document.fonts.load("20px 'Helios Ext'"), document.fonts.load("900 100px 'HN Black Ext'"), document.fonts.ready]).then(() => {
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
  <title>Работы декабря — {n:02d}</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <div class="slide {cls}">
{body}
    <div class="hd"><img src="../../assets/{logo}" alt="promptica"></div>
    <div class="mt"{col}>примеры работ<br>{n:02d} / {TOTAL:02d}</div>
    {grain(n)}
  </div>
{FIT}
</body>
</html>
''')
def ph(x, y, w, h, hint, fn, pos='50% 50%'):
    return f'    <div class="ph" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><div class="hn">{hint}</div><img src="img/{fn}" alt="" style="object-position:{pos}" onerror="this.remove()"></div>'

SC = 'background:linear-gradient(rgba(13,13,13,0) 45%, rgba(13,13,13,.72))'
# 1 — заголовок
page(1, f'''    <div class="abs thin" data-fit="908" style="left:86px;top:190px;line-height:1.02;font-weight:200"><div>Что мы</div><div>нагенерили</div><div>для брендов</div></div>
    <div class="abs it" style="left:86px;top:700px;font-size:64px;color:#930400;line-height:1">в этом месяце</div>
    <div class="abs" style="left:86px;top:810px;width:908px;display:flex;gap:19px">
      <div class="ph" style="position:relative;width:290px;height:387px"><img src="img/c.jpg" alt=""></div>
      <div class="ph" style="position:relative;width:290px;height:387px"><img src="img/a.jpg" alt=""></div>
      <div class="ph" style="position:relative;width:290px;height:387px"><img src="img/b.jpg" alt=""></div>
    </div>
    <div class="abs mrow" style="left:86px;top:1250px;width:908px"><span>примеры работ · декабрь</span><span>листай →</span></div>''', 'cream')
# 2 — бренд обуви, кадр 1
page(2, f'''    <div class="abs" style="left:0;top:0;width:1080px;height:1350px"><img src="img/c.jpg" alt="" style="width:100%;height:100%;object-fit:cover;display:block"></div>
    <div class="abs" style="left:0;top:0;width:1080px;height:1350px;{SC}"></div>
    <div class="abs mrow" style="left:86px;top:1010px;width:908px;color:#fff7e6"><span>[бренд обуви]</span><span>кадр 01 / 03</span></div>
    <div class="abs thin" data-fit="908" style="left:86px;top:1060px;color:#fff7e6;font-weight:300">Новогодняя коллекция</div>
    <div class="abs" style="left:86px;top:1160px;width:700px;font-size:25px;line-height:1.35;color:#fff7e6">Тематическая фотосессия для новогодней коллекции обуви: диван, ёлка, праздничный стол.</div>''', '', logo='logo_cream.png', col=' style="color:#fff7e6"')
# 3 — бренд обуви, ещё два кадра
page(3, f'''    <div class="ph" style="left:86px;top:170px;width:440px;height:587px"><img src="img/a.jpg" alt=""></div>
    <div class="ph" style="left:554px;top:410px;width:440px;height:587px"><img src="img/b.jpg" alt=""></div>
    <div class="abs mrow" style="left:86px;top:775px;width:440px"><span>кадр 02</span><span>диван</span></div>
    <div class="abs mrow" style="left:554px;top:1015px;width:440px"><span>кадр 03</span><span>ёлка</span></div>
    <div class="abs" style="left:86px;top:1130px;width:430px;font-size:26px;line-height:1.35">Одна пара, три сцены. Все кадры сгенерированы.</div>''', 'cream')
# 4 — бренд женской одежды, кадр 1 (фото позже)
page(4, f'''    {ph(0,0,1080,1350,'фото бренда одежды — вертикальное','d.jpg')}
    <div class="abs" style="left:0;top:0;width:1080px;height:1350px;{SC}"></div>
    <div class="abs mrow" style="left:86px;top:940px;width:908px;color:#fff7e6"><span>[бренд женской одежды]</span><span>кадр 01 / 02</span></div>
    <div class="abs thin" data-fit="908" style="left:86px;top:990px;color:#fff7e6;font-weight:300">Northern Tartan</div>
    <div class="abs" style="left:86px;top:1195px;width:700px;font-size:25px;line-height:1.35;color:#fff7e6">Тематическая фотосессия новой коллекции женской одежды: клетка, свитшоты и северные олени.</div>''', '', logo='logo_cream.png', col=' style="color:#fff7e6"')
# 5 — бренд женской одежды, кадр 2 (горизонтальное)
page(5, f'''    {ph(0,300,1080,720,'горизонтальное фото бренда одежды','e.jpg')}
    <div class="abs mrow" style="left:86px;top:190px;width:908px"><span>[бренд женской одежды]</span><span>кадр 02 / 02</span></div>
    <div class="abs" style="left:86px;top:1060px;width:760px;font-size:30px;line-height:1.35">Collection <span class="it" style="color:#930400;font-size:36px">Northern Tartan</span>: та же героиня, другая сцена.</div>''', 'cream')
# 8 — финал: курс
page(8, f'''    <div class="abs thin" data-fit="908" style="left:86px;top:210px;line-height:1.02;font-weight:200;color:#fff7e6"><div>Как делать</div><div>такое — учим</div><div>на курсе</div></div>
    <div class="abs it" style="left:86px;top:750px;font-size:64px;color:#fff7e6;line-height:1">«Нейросети с нуля»</div>
    <div class="abs" style="left:86px;top:880px;width:800px;font-size:28px;line-height:1.4;color:#fff7e6">За 2 месяца вы пройдёте 5 модулей: от инструментов и основ до готовой фотосессии для бренда. Научитесь исправлять недочёты, чтобы кадр выглядел как настоящая фотография.</div>
    <div class="abs" style="left:86px;top:1120px;width:800px;font-size:26px;line-height:1.35;color:#fff7e6">Напишите слово «курс» в комментариях, и мы пришлём подробную программу.</div>
    <div class="abs mrow" style="left:86px;top:1250px;width:908px;color:#fff7e6;opacity:.85"><span>promptica — digital agency</span><span>→ анонс курса в профиле</span></div>''', 'red', logo='logo_cream.png', col=' style="color:#fff7e6"')
print('слайдов собрано: 5 из 8')
