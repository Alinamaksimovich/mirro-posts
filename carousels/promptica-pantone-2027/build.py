"""Карусель «Трендовые цвета 2027 по Pantone» (promptica). Сейчас собран слайд 1. python3 build.py && npm run export -- promptica-pantone-2027"""
import os
here = os.path.dirname(os.path.abspath(__file__)); os.chdir(here)
TOTAL = 7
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
    <div class="abs" data-fit="908" style="left:86px;top:170px;font-family:'HN Black Ext';text-transform:uppercase;line-height:1;white-space:nowrap;transform:scaleY(1.45);transform-origin:0 0;letter-spacing:-0.02em"><div>Трендовые</div><div>цвета <span style="color:#5FBDC4">2027</span></div></div>
    <div class="abs mrow" style="left:86px;top:590px;width:908px"><span>по версии Pantone</span><span>листай →</span></div>''')
# 3 — Rosy Future (первая половина: фото с вытянутыми буквами, вторая: белая с текстом)
page(3, f'''    <div class="abs" style="left:0;top:0;width:1080px;height:675px;overflow:hidden"><img src="img/03-a.jpg" alt="" style="width:100%;height:100%;object-fit:cover;object-position:50% 36%;display:block" onerror="this.remove()"></div>
    <div class="abs" data-fit="908" style="left:86px;top:165px;color:#fff;font-family:'HN Black Ext';text-transform:uppercase;line-height:1;white-space:nowrap;transform:scaleY(1.45);transform-origin:0 0;letter-spacing:-0.02em"><div>Rosy</div><div>Future</div></div>
    <div class="abs mrow" style="left:86px;top:730px;width:908px"><span>15-1910 TCX</span><span>Pantone · SS 2027</span></div>
    <div class="abs" style="left:86px;top:810px;width:908px;font-size:32px;line-height:1.35"><b style="font-weight:500">Rosy Future</b> — «розовое будущее». Светлый, оптимистичный розовый: мягкий, но не детский.</div>
    <div class="abs" style="left:86px;top:990px;width:908px;font-size:25px;line-height:1.4;opacity:.8">Как использовать: в одежде и макияже он хорошо сочетается с белым и серым, в паре с бирюзой выглядит свежо. В упаковке и рекламе даёт тепло без яркости.</div>
    <div class="abs" style="left:86px;top:1160px;width:908px;font-size:25px;line-height:1.4"><span style="font-family:'Playfair';font-style:italic;color:#930400;font-size:26px">Из истории:</span> в 2016 году Pantone впервые выбрал цветом года сразу два оттенка — розовый Rose Quartz и голубой Serenity.</div>''', '', logo='logo_cream.png', col=' style="color:#fff"')
page(4, f'''    <div class="abs" style="left:0;top:0;width:1080px;height:1350px"><img src="img/04-a.jpg" alt="" style="width:100%;height:100%;object-fit:cover;object-position:50% 30%;display:block" onerror="this.remove()"></div>
    <div class="abs" style="left:0;top:870px;width:1080px;height:480px;background:#fff">
      <div class="mrow" style="position:absolute;left:86px;width:908px;top:36px"><span>PANTONE® 12-0435 TCX</span><span>SS 2027</span></div>
      <div data-fit="908" style="position:absolute;left:86px;top:84px;color:#75a86e;font-family:'HN Black Ext';text-transform:uppercase;letter-spacing:-0.02em;line-height:1;white-space:nowrap;transform:scaleY(1.7);transform-origin:0 0">Daiquiri Green</div>
      <div style="position:absolute;left:86px;width:908px;top:252px;font-size:26px;line-height:1.4">Светлый свежий зелёный — цвет лаймового коктейля. Хорошо живёт рядом с белым, кремовым и розовым.</div>
      <div style="position:absolute;left:86px;width:908px;top:372px;font-size:22px;line-height:1.4"><span style="font-family:'Playfair';font-style:italic;color:#930400;font-size:27px">Откуда имя:</span> по легенде, коктейль дайкири около 1900 года придумал инженер Дженнингс Кокс на Кубе, у рудника Дайкири.</div>
    </div>''', '')
page(6, f'''    <div class="abs" style="left:0;top:0;width:1080px;height:675px;overflow:hidden"><img src="img/06-a.jpg" alt="" style="width:100%;height:100%;object-fit:cover;object-position:50% 58%;display:block" onerror="this.remove()"></div>
    <div class="abs" data-fit="908" style="left:86px;top:690px;color:#0b57c4;font-family:'HN Black Ext';text-transform:uppercase;line-height:1;white-space:nowrap;transform:scaleY(1.2);transform-origin:0 0;letter-spacing:-0.02em">Blue</div>
    <div class="abs mrow" style="left:86px;top:1005px;width:908px"><span>PANTONE® 19-4150 TCX</span><span>SS 2027</span></div>
    <div class="abs" style="left:86px;top:1060px;width:908px;font-size:30px;line-height:1.3"><b style="font-weight:500">Princess Blue.</b> Глубокий насыщенный синий. Не «холодный офис», а цвет-акцент: один предмет в образе или одно пятно в кадре.</div>
    <div class="abs" style="left:86px;top:1225px;width:800px;font-size:23px;line-height:1.4;opacity:.85">Рядом с розовым Rosy Future и зелёным Daiquiri Green смотрится чище и дороже, чем в монолуке.</div>''', '', logo='logo_black.png', col=' style="color:#0D0D0D"')
page(7, f'''    <div class="abs" style="left:0;top:0;width:1080px;height:1350px"><img src="img/07-a.jpg" alt="" style="width:100%;height:100%;object-fit:cover;object-position:50% 0;display:block"></div>
    <div class="abs" data-fit="908" style="left:86px;top:895px;font-family:'HN Black Ext';text-transform:uppercase;line-height:1;white-space:nowrap;transform:scaleY(1.12);transform-origin:0 0;letter-spacing:-0.02em"><div>Дальше</div><div>интереснее</div></div>
    <div class="abs" style="left:86px;top:1165px;width:410px;font-size:25px;line-height:1.35">Подписывайтесь: разбираем тренды и AI-контент, который работает на бренд.</div>
    <div class="abs mrow" style="left:86px;top:1296px;width:410px"><span>promptica — digital agency</span></div>''', '')
# 2 — цвет года: карточка Pantone на весь слайд (3:4), внутри фото
page(2, f'''    <div class="abs" style="left:34px;top:0;width:1012px;height:1350px;background:#fff;">
      <div style="position:absolute;left:54px;top:150px;right:54px;height:840px;background:#cfe6e6;overflow:hidden"><img src="img/02-b.jpg" alt="" style="width:100%;height:100%;object-fit:cover;display:block" onerror="this.remove()"></div>
      <div style="position:absolute;left:54px;right:54px;top:1024px;display:flex;justify-content:space-between;align-items:baseline"><span style="font-family:'Vela';font-weight:500;font-size:34px">PANTONE<sup style="font-size:17px;vertical-align:16px">®</sup></span><span style="font-size:21px;opacity:.7">COLOR OF THE YEAR 2027</span></div>
      <div style="position:absolute;left:54px;top:1072px;font-size:25px;letter-spacing:.03em">14-4812 TCX</div>
      <div data-fit="904" style="position:absolute;left:54px;top:1104px;color:#5FBDC4;font-family:'HN Black Ext';text-transform:uppercase;letter-spacing:-0.02em;line-height:1;white-space:nowrap;transform:scaleY(1.35);transform-origin:0 0">Aqua Splash</div>
      <div style="position:absolute;left:54px;right:54px;top:1262px;font-size:22px;line-height:1.35">Самый трендовый цвет: Pantone выбрал его цветом 2027 года. Сине-зелёный, освежающий и бодрящий оттенок.</div>
    </div>''', 'white')
print('слайдов собрано: 2 из', TOTAL)
