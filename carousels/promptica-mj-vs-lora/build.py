"""Карусель «Трендовые тест нейросетей по Pantone» (promptica). Сейчас собран слайд 1. python3 build.py && npm run export -- promptica-mj-vs-lora"""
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
  <title>Midjourney или LoRA — {n:02d}</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <div class="slide {cls}">
{body}
    <div class="hd"><img src="../../assets/{logo}" alt="promptica"></div>
    <div class="mt"{col}>тест нейросетей<br>{n:02d} / {TOTAL:02d}</div>
    {grain(n)}
  </div>
{FIT}
</body>
</html>
''')
def ph(x, y, w, h, hint, fn, pos='50% 50%'):
    return f'    <div class="ph" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><div class="hn">{hint}</div><img src="img/{fn}" alt="" style="object-position:{pos}" onerror="this.remove()"></div>'

CR='#fff7e6'
def lab(x,y,t,w=300,col=CR,extra=''):
    return f'<div class="abs lab" style="left:{x}px;top:{y}px;width:{w}px;color:{col};{extra}">{t}</div>'
# 1 — заголовок
page(1, f'''    <div class="abs mrow" style="left:86px;top:190px;width:908px;color:{CR}"><span>сравнение нейросетей</span><span>один человек, пять кадров</span></div>
    <div class="abs thin" data-fit="908" style="left:86px;top:330px;color:{CR};line-height:1.05"><div>Midjourney</div><div>или LoRA?</div></div>
    <div class="abs it" style="left:86px;top:760px;font-size:50px;color:#ff6b5e;line-height:1.15">кто лучше справляется<br>с внешностью</div>
    <div class="hair" style="left:86px;top:1130px;width:908px;background:{CR}"></div>
    <div class="abs mrow" style="left:86px;top:1160px;width:908px;color:{CR}"><span>исходник → Midjourney → LoRA</span><span>листай →</span></div>''', 'black', logo='logo_cream.png', col=' style="color:#fff7e6"')
# 2 — исходник
page(2, f'''    <div class="ph" style="left:86px;top:170px;width:640px;height:853px"><img src="img/src.jpg" alt=""></div>
    <div class="abs it" style="left:770px;top:170px;font-size:110px;color:#ff6b5e;line-height:1">01</div>
    {lab(770,330,'исходное фото',224)}
    <div class="abs thin" style="left:86px;top:1060px;font-size:96px;color:{CR};line-height:1">Исходник</div>
    <div class="abs" style="left:86px;top:1190px;width:760px;font-size:25px;line-height:1.4;color:{CR}">Обычное фото, снятое без студии. Задача для нейросети: сохранить это лицо в новых кадрах.</div>''', 'black', logo='logo_cream.png', col=' style="color:#fff7e6"')
# 3 — Midjourney
page(3, f'''    <div class="abs it" style="left:86px;top:180px;font-size:110px;color:#ff6b5e;line-height:1">02</div>
    <div class="abs thin" data-fit="640" style="left:330px;top:215px;color:{CR};line-height:1">Midjourney</div>
    <div class="ph" style="left:86px;top:380px;width:440px;height:550px"><img src="img/m1.jpg" alt=""></div>
    <div class="ph" style="left:554px;top:380px;width:440px;height:550px"><img src="img/m2.jpg" alt=""></div>
    {lab(86,950,'кадр 1',200)}{lab(554,950,'кадр 2',200)}
    <div class="abs" style="left:86px;top:990px;width:420px;font-size:23px;line-height:1.4;color:{CR}">Нейтральный студийный портрет на светлом фоне.</div>
    <div class="abs" style="left:554px;top:990px;width:420px;font-size:23px;line-height:1.4;color:{CR}">Ветер в волосах, розовые тени, глянцевая кожа.</div>''', 'black', logo='logo_cream.png', col=' style="color:#fff7e6"')
# 4 — LoRA
page(4, f'''    <div class="abs it" style="left:86px;top:180px;font-size:110px;color:#ff6b5e;line-height:1">03</div>
    <div class="abs thin" style="left:300px;top:205px;font-size:128px;color:{CR};line-height:1">LoRA</div>
    <div class="ph" style="left:86px;top:380px;width:357px;height:640px"><img src="img/l1.jpg" alt=""></div>
    <div class="ph" style="left:470px;top:380px;width:480px;height:640px"><img src="img/l2.jpg" alt=""></div>
    {lab(86,1040,'кадр 1',200)}{lab(470,1040,'кадр 2',200)}
    <div class="abs" style="left:86px;top:1080px;width:350px;font-size:23px;line-height:1.4;color:{CR}">Бьюти-кадр, каре с чёлкой, руки у лица.</div>
    <div class="abs" style="left:470px;top:1080px;width:480px;font-size:23px;line-height:1.4;color:{CR}">Домашний кадр: диван, вязаный свитер, тёплый свет.</div>''', 'black', logo='logo_cream.png', col=' style="color:#fff7e6"')
# 5 — вывод и призыв
page(5, f'''    <div class="abs thin" data-fit="908" style="left:86px;top:230px;color:{CR};line-height:1.05"><div>Что лучше?</div></div>
    <div class="abs it" style="left:86px;top:470px;font-size:72px;color:{CR};line-height:1.1">Зависит<br>от вашей задачи</div>
    <div class="abs" style="left:86px;top:760px;width:820px;font-size:30px;line-height:1.4;color:{CR}">Нужен конкретный человек, особый стиль или скорость? Под каждую задачу своя нейросеть и свои настройки.</div>
    <div class="hair" style="left:86px;top:960px;width:908px;background:{CR}"></div>
    <div class="abs" style="left:86px;top:990px;width:820px;font-size:28px;line-height:1.4;color:{CR}">Как выбрать нейросеть и научиться пользоваться ею под свои задачи, разберём на курсе «Нейросети с нуля».</div>
    <div class="abs" style="left:86px;top:1140px;width:820px;font-size:24px;line-height:1.4;color:{CR};opacity:.85">Напишите слово «курс» в комментариях, и мы пришлём подробную программу.</div>
    <div class="abs mrow" style="left:86px;top:1250px;width:908px;color:{CR};opacity:.85"><span>promptica — digital agency</span><span>→ анонс курса в профиле</span></div>''', 'red', logo='logo_cream.png', col=' style="color:#fff7e6"')
print('слайдов собрано: 5')
