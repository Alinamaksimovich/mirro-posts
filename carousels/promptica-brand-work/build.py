"""Карусель «Трендовые примеры работ по Pantone» (promptica). Сейчас собран слайд 1. python3 build.py && npm run export -- promptica-brand-work"""
import os
here = os.path.dirname(os.path.abspath(__file__)); os.chdir(here)
TOTAL = 4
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

SC = 'background:linear-gradient(rgba(13,13,13,.55),rgba(13,13,13,0) 38%, rgba(13,13,13,0) 62%, rgba(13,13,13,.6))'
# 1 — обложка: фото c на весь слайд, заголовок сверху
page(1, f'''    <div class="abs" style="left:0;top:0;width:1080px;height:1350px"><img src="img/c.jpg" alt="" style="width:100%;height:100%;object-fit:cover;display:block"></div>
    <div class="abs" style="left:0;top:0;width:1080px;height:1350px;{SC}"></div>
    <div class="abs" data-fit="908" style="left:86px;top:170px;color:#fff7e6;font-family:'HN Black Ext';text-transform:uppercase;line-height:1;white-space:nowrap;letter-spacing:-0.02em;transform-origin:0 0;transform:scaleY(1.25)"><div>Новогодняя</div><div>съёмка</div></div>
    <div class="abs mrow" style="left:86px;top:1235px;width:908px;color:#fff7e6"><span>пример работы · бренд обуви</span><span>листай →</span></div>''', '', logo='logo_cream.png', col=' style="color:#fff7e6"')
# 2 — задача: кремовый, фото a справа с выходом за край
page(2, f'''    <div class="abs" data-fit="600" style="left:86px;top:170px;color:#930400;font-family:'HN Black Ext';text-transform:uppercase;line-height:1;white-space:nowrap;letter-spacing:-0.02em;transform-origin:0 0;transform:scaleY(1.4)">Задача</div>
    <div class="abs" style="left:86px;top:420px;width:330px;font-size:27px;line-height:1.4">Создать тематическую фотосессию для новогодней коллекции бренда обуви.</div>
    <div class="ph" style="left:460px;top:330px;width:620px;height:827px"><img src="img/a.jpg" alt=""></div>
    <div class="abs mrow" style="left:460px;top:1190px;width:534px"><span>кадр 01 / 03</span><span>AI-генерация</span></div>''', 'cream')
# 3 — результат: чёрный, фото b
page(3, f'''    <div class="ph" style="left:86px;top:170px;width:645px;height:860px"><img src="img/b.jpg" alt=""></div>
    <div class="abs" style="left:770px;top:170px;width:224px;font-size:20px;line-height:1.4;opacity:.85">Кадр 02 / 03<br><br>Тот же товар в другой сцене: ёлка, огни, красные шнурки.</div>
    <div class="abs" data-fit="908" style="left:86px;top:1075px;color:#fff7e6;font-family:'HN Black Ext';text-transform:uppercase;line-height:1;white-space:nowrap;letter-spacing:-0.02em;transform-origin:0 0;transform:scaleY(1.2)">Три сцены</div>
    <div class="abs mrow" style="left:86px;top:1235px;width:908px;color:#fff7e6;opacity:.85"><span>диван · ёлка · праздничный стол</span><span>03 кадра</span></div>''', 'black', logo='logo_cream.png', col=' style="color:#fff7e6"')
# 4 — CTA на красном
page(4, f'''    <div class="abs" data-fit="908" style="left:86px;top:260px;color:#fff7e6;font-family:'HN Black Ext';text-transform:uppercase;line-height:1;white-space:nowrap;letter-spacing:-0.02em;transform-origin:0 0;transform:scaleY(1.3)"><div>Нужна такая</div><div>съёмка?</div></div>
    <div class="abs" style="left:86px;top:760px;width:760px;font-size:34px;line-height:1.35;color:#fff7e6">Напишите нам слово «съёмка»: разберём задачу и покажем, как коллекция будет выглядеть в такой же истории.</div>
    <div class="abs mrow" style="left:86px;top:1235px;width:908px;color:#fff7e6;opacity:.85"><span>promptica — digital agency</span><span>→ в директ</span></div>''', 'red', logo='logo_cream.png', col=' style="color:#fff7e6"')
print('слайдов собрано: 4')
