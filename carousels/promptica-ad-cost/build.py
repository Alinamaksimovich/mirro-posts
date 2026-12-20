"""Карусель «Трендовые стоимость видео по Pantone» (promptica). Сейчас собран слайд 1. python3 build.py && npm run export -- promptica-ad-cost"""
import os
here = os.path.dirname(os.path.abspath(__file__)); os.chdir(here)
TOTAL = 5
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
  <title>Сколько стоит видео — {n:02d}</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <div class="slide {cls}">
{body}
    <div class="hd"><img src="../../assets/{logo}" alt="promptica"></div>
    <div class="mt"{col}>стоимость видео<br>{n:02d} / {TOTAL:02d}</div>
    {grain(n)}
  </div>
{FIT}
</body>
</html>
''')
def ph(x, y, w, h, hint, fn, pos='50% 50%'):
    return f'    <div class="ph" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><div class="hn">{hint}</div><img src="img/{fn}" alt="" style="object-position:{pos}" onerror="this.remove()"></div>'

def rows(top, items, col='#0D0D0D', h=100, labw=200):
    out=''; y=top
    for lab,txt in items:
        out+=f'<div class="hair" style="left:86px;top:{y}px;width:908px;background:{col}"></div>'
        out+=f'<div class="abs lab" style="left:86px;top:{y+18}px;width:{labw}px;color:{col}">{lab}</div>'
        out+=f'<div class="abs" style="left:300px;top:{y+14}px;width:694px;font-size:23px;line-height:1.38;color:{col}">{txt}</div>'
        y+=h
    return out
# 1 — видео-слайд (видео накладывается в ffmpeg, см. make_video.sh)
page(1, f'''    <div class="abs" data-fit="908" style="left:86px;top:170px;line-height:1.08;white-space:nowrap"><div>Сколько может</div><div>стоить рекламное</div><div>видео</div></div>
    <div class="abs" style="left:0;top:470px;width:1080px;height:608px;background:#0D0D0D"></div>
    <div class="abs mrow" style="left:86px;top:1120px;width:908px"><span>пример: ролик для RAWRLY</span><span>17 секунд</span></div>
    <div class="abs mrow" style="left:86px;top:1250px;width:908px"><span>со звуком</span><span>листай →</span></div>''', '')
# 2 — задача и идея
page(2, f'''    <div class="abs mrow" style="left:86px;top:190px;width:908px"><span>кейс RAWRLY · сеть магазинов для детей</span><span></span></div>
    <div class="abs" style="left:86px;top:235px;font-size:64px;line-height:1.1;white-space:nowrap">Задача и идея</div>
    <div class="ph" style="left:86px;top:350px;width:908px;height:508px"><img src="img/dino.jpg" alt=""></div>
    {rows(885,[('Задача','Интересный рекламный ролик с продуктом. Клиент пришёл без идеи, с тремя продуктами на выбор.'),('Идея','Выбрали детский байк-динозавр. Динозавр дома, а девочка фанат динозавров: он её питомец.'),('Стиль','Блокбастер и ужастик: необычно для детской рекламы, не пугает и цепляет взгляд.')],h=112)}''', '')
# 3 — как сделали
page(3, f'''    <div class="abs mrow" style="left:86px;top:190px;width:908px"><span>как сделали</span><span></span></div>
    <div class="abs" style="left:86px;top:235px;font-size:64px;line-height:1.1;white-space:nowrap">Нейросети и сроки</div>
    <div class="ph" style="left:86px;top:350px;width:908px;height:477px"><img src="img/kid.jpg" alt=""></div>
    {rows(860,[('Изображения','Midjourney, Nano Banana'),('Видео','Wan, Seedance'),('Озвучка','ElevenLabs'),('Монтаж','Тоже на нас')],h=80)}
    <div class="abs" style="left:86px;top:1190px;width:908px;font-size:30px;line-height:1.3">0 правок: чёткое ТЗ, результат сразу совпал.<br>14 дней на согласование и реализацию.</div>''', '')
# 4 — цена
page(4, f'''    <div class="abs mrow" style="left:86px;top:190px;width:908px;color:#fff7e6"><span>сколько стоит</span><span></span></div>
    <div class="abs" data-fit="908" style="left:86px;top:250px;color:#fff7e6;line-height:1.1;white-space:nowrap">от $800</div>
    <div class="abs" style="left:86px;top:470px;width:800px;font-size:26px;line-height:1.4;color:#fff7e6">Без учёта правок. Токены на генерацию оплачиваются отдельно, после полного согласования.</div>
    <div class="abs lab" style="left:86px;top:690px;color:#fff7e6">а если бы без нейросетей</div>
    {rows(720,[('Съёмка','Команда, камера, свет и площадка, разрешения на съёмку с ребёнком.'),('Сцена','Улица большого города, массовка, спецэффекты разрушений.'),('Динозавр','CGI-персонаж: моделирование, анимация, композитинг.'),('Итог','Недели работы и заметно больший бюджет.')],col='#fff7e6',h=112)}''', 'red', logo='logo_cream.png', col=' style="color:#fff7e6"')
# 5 — призыв: курс
page(5, f'''    <div class="ph" style="left:86px;top:170px;width:908px;height:511px"><img src="img/smile.jpg" alt=""></div>
    <div class="abs" style="left:86px;top:725px;font-size:68px;line-height:1.1;white-space:nowrap"><div>Освойте ИИ</div><div>на нашем курсе</div></div>
    <div class="abs" style="left:86px;top:925px;width:830px;font-size:28px;line-height:1.4">Освоите или прокачаете навыки профессии ИИ-креатора: от инструментов до готовых роликов для брендов.</div>
    <div class="abs" style="left:86px;top:1090px;width:830px;font-size:25px;line-height:1.4;color:#930400">Курс «Нейросети с нуля». Напишите слово «курс» в комментариях, и мы пришлём подробную программу.</div>
    <div class="abs mrow" style="left:86px;top:1250px;width:908px"><span>promptica — digital agency</span><span>→ анонс курса в профиле</span></div>''', '')
print('слайдов собрано: 5')
