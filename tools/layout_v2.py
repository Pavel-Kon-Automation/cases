"""Portfolio layout v2 (sales-first). transform(html) -> html.
Used by make_lab.py for the LAB page; run on index.html too once approved.
- compact hero: small round avatar top-right, headline ~50% smaller, smaller buttons, no stats row
- new block "Що ви отримуєте": one headline result per case, each opens its case
- Work goes right after the benefits; then a savings calculator; "How I work" and expertise move down
"""
import re

BENEFITS = [
    # case key, number, UA label, EN label, UA case, EN case, colour
    ('salon', '100%', 'заявок з реклами оброблено — жодна не загубилась', 'of ad leads handled — not one lost', 'Салон краси', 'Beauty salon', 'var(--pink)'),
    ('voice', '+140%', 'продажів із тих самих заявок: конверсія 5% → 12%', 'more sales from the same leads: conversion 5% → 12%', 'Магазин ноутбуків', 'Laptop store', 'var(--green)'),
    ('email', 'до 80%', 'звернень закриваються без менеджера', 'of requests closed without a manager', 'Інтернет-магазин', 'Online store', 'var(--cyan)'),
    ('callqa', '100%', 'дзвінків під контролем замість 2–3%', 'of calls checked instead of 2–3%', 'Служба підтримки', 'Support team', 'var(--green)'),
    ('sla', '11 год → 30 хв', 'відповідь на термінові звернення', 'reply time on urgent requests', 'Інтернет-магазин', 'Online store', 'var(--pink)'),
    ('calls', '$8 400', 'економії на рік на контролі якості ($700 щомісяця)', 'saved a year on quality control ($700 a month)', 'Продаж тортів', 'Cake company', 'var(--cyan)'),
]
EN_NUM = {'до 80%': 'up to 80%', '11 год → 30 хв': '11 h → 30 min'}

CSS = r"""
<style id="v2css">
/* --- layout v2: compact hero --- */
.hero h1{font-size:clamp(14px,1.05vw,17px)!important;line-height:1.45;letter-spacing:.01em;margin:0 0 16px!important;max-width:44em}
.hero .lead{font-size:15px;max-width:34em}
.hero .cta{gap:10px;margin-top:18px}
.hero .cta .btn{padding:10px 18px;font-size:14px}
.hero>div:first-child{justify-content:center}
.hero-right{gap:12px!important}
.hero-avatar-frame{width:var(--av,400px)!important;height:var(--av,400px);align-self:flex-end;border-radius:50%!important}
.hero-avatar-frame::before{display:none}
.hero-tilt{transform:perspective(900px) rotateX(var(--rx,0deg)) rotateY(var(--ry,0deg)) scale(var(--sc,1))!important}
.hero-avatar{transition:box-shadow .35s,transform .35s;transform:translate(var(--px,0px),var(--py,0px))}
.hero-tilt.hot .hero-avatar{box-shadow:0 0 0 2.5px rgba(46,229,157,.95),0 0 46px -2px rgba(46,229,157,.85),0 0 110px -20px rgba(34,195,230,.6),0 18px 40px -14px rgba(0,0,0,.8)!important}
.hero-tilt::after{opacity:.0}.hero-tilt.look::after{opacity:1}
.hero-tilt,.hero-tg,.hero-tilt::after{border-radius:50%!important}
.hero-avatar{aspect-ratio:1!important;border-radius:50%!important;object-position:50% 20%!important;box-shadow:0 0 0 2px rgba(46,229,157,.55),0 0 22px -4px rgba(46,229,157,.6),0 10px 24px -10px rgba(0,0,0,.7)!important}
#top{padding-top:clamp(28px,4vw,56px)!important;padding-bottom:0!important}
#home>.band,#home>section.band{padding-top:clamp(20px,2.6vw,44px);padding-bottom:clamp(20px,2.6vw,44px)}
#benefits{padding-top:clamp(22px,3vw,40px)!important;padding-bottom:12px!important}
#cases{padding-top:12px!important}
#top .hero{grid-template-columns:minmax(0,1fr)!important;position:relative}
#top .hero-right{position:absolute;right:0;top:0}
#top .hero>div:first-child{padding-right:calc(var(--av,400px) + 40px)}
#top{--av:400px}#benefits .sh{margin-bottom:72px}#benefits .sh{flex-direction:column;align-items:flex-start;padding-right:calc(var(--av,400px) + 40px)}
@media(max-width:1280px){#top{--av:320px}#benefits .sh{padding-right:360px;margin-bottom:40px}}
@media(max-width:1060px){#top{--av:250px}#benefits .sh{padding-right:290px;margin-bottom:32px}}
@media(max-width:860px){#benefits .sh{padding-right:0}#top .hero>div:first-child{padding-right:0}.hero-avatar-frame{width:96px!important;height:96px}.hero .who{padding-right:106px;min-height:96px}}
/* --- benefits --- */
.bn{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.bn>a{position:relative;display:flex;flex-direction:column;gap:6px;padding:20px 22px 18px;border-radius:20px;border:1px solid var(--line);background:linear-gradient(180deg,rgba(255,255,255,.045),rgba(255,255,255,.012));text-decoration:none;color:var(--ink);transition:border-color .3s,transform .3s}
.bn>a:hover{border-color:var(--c);transform:translateY(-3px)}
.bn b{font:700 clamp(24px,2.6vw,32px)/1.1 Unbounded,sans-serif;color:var(--c);white-space:nowrap}
.bn span{color:#c9d0da;font-size:15px;line-height:1.35}
.bn small{margin-top:auto;padding-top:10px;color:var(--mut);font-size:12.5px;letter-spacing:.02em}
.bn small::after{content:" →";color:var(--c)}
@media(max-width:820px){.bn{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:520px){.bn{grid-template-columns:1fr}.bn b{font-size:26px}}
/* --- calculator --- */
.cc{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:clamp(18px,3vw,40px);padding:clamp(20px,3vw,34px);border-radius:24px;border:1px solid var(--line);background:linear-gradient(160deg,rgba(255,255,255,.04),rgba(10,13,19,.85))}
.cc label{display:block;margin-bottom:18px;color:#c9d0da;font-size:15px}
.cc label div{display:flex;justify-content:space-between;gap:10px;margin-bottom:8px}
.cc label output{font:700 15px Unbounded,sans-serif;color:var(--ink);white-space:nowrap}
.cc input[type=range]{width:100%;accent-color:#2ee59d;cursor:pointer}
.cr{display:flex;flex-direction:column;justify-content:center;gap:16px;padding-left:clamp(0px,2vw,30px);border-left:1px solid var(--line)}
.cr b{display:block;font:700 clamp(30px,3.6vw,46px)/1.05 Unbounded,sans-serif}
.cr .h b{color:var(--green)}.cr .m b{color:var(--pink)}.cr .y b{color:var(--cyan);font-size:clamp(24px,2.6vw,34px)}
.cr span{color:var(--mut);font-size:14px}
.cr .btn{align-self:flex-start;margin-top:6px}
.cc .fine{grid-column:1/-1;margin:0;color:var(--mut);font-size:12.5px}
@media(max-width:760px){.cc{grid-template-columns:1fr}.cr{padding-left:0;border-left:0;border-top:1px solid var(--line);padding-top:18px}}
</style>
"""

AVATAR_JS = "\n<script>\n(()=>{const t=document.querySelector('.hero-tilt'),top=document.getElementById('top');if(!t||!top||!matchMedia('(hover:hover) and (pointer:fine)').matches||matchMedia('(prefers-reduced-motion:reduce)').matches)return;\nlet r=0;const M=12;\naddEventListener('pointermove',e=>{cancelAnimationFrame(r);r=requestAnimationFrame(()=>{const b=t.getBoundingClientRect(),cx=b.left+b.width/2,cy=b.top+b.height/2;\n const dx=Math.max(-1,Math.min(1,(e.clientX-cx)/(innerWidth*.45))),dy=Math.max(-1,Math.min(1,(e.clientY-cy)/(innerHeight*.5)));\n const on=e.clientX>b.left&&e.clientX<b.right&&e.clientY>b.top&&e.clientY<b.bottom;\n t.classList.add('look','on');t.classList.toggle('hot',on);\n t.style.setProperty('--ry',(dx*M).toFixed(2)+'deg');t.style.setProperty('--rx',(-dy*M).toFixed(2)+'deg');t.style.setProperty('--sc',on?'1.04':'1');\n t.style.setProperty('--px',(-dx*6).toFixed(1)+'px');t.style.setProperty('--py',(-dy*6).toFixed(1)+'px');\n t.style.setProperty('--gx',(50+dx*40).toFixed(1)+'%');t.style.setProperty('--gy',(50+dy*40).toFixed(1)+'%')})},{passive:true});\ndocument.addEventListener('mouseleave',()=>{t.classList.remove('look','hot','on');['--rx','--ry','--sc','--px','--py'].forEach(p=>t.style.removeProperty(p))});})();\n</script>\n"


def _benefits_html():
    tiles = []
    for k, num, ua, en, cua, cen, col in BENEFITS:
        tiles.append(
            f'<a href="#{k}" style="--c:{col}"><b data-en="{EN_NUM.get(num, num)}">{num}</b>'
            f'<span data-en="{en}">{ua}</span><small data-en="Case: {cen}">Кейс: {cua}</small></a>')
    return ('<section class="band" id="benefits">\n  <div class="wrap">\n'
            '    <div class="sh"><h2 data-en="What you get">Що ви отримуєте</h2>'
            '<p data-en="Figures from the cases in this portfolio — click one to open the case.">Цифри з кейсів у портфоліо — натисніть, щоб відкрити кейс.</p></div>\n'
            '    <div class="bn" id="bn">' + ''.join(tiles) + '</div>\n  </div>\n</section>\n')


CALC = r"""<section class="band" id="calc">
  <div class="wrap">
    <div class="sh"><h2 data-en="How much time will automation give back?">Скільки часу поверне автоматизація</h2><p data-en="Move the sliders to match your business — the estimate updates right away.">Підлаштуйте повзунки під свій бізнес — оцінка оновиться одразу.</p></div>
    <div class="cc">
      <div>
        <label><div><span data-en="Requests, leads or calls per day">Заявок, звернень або дзвінків на день</span><output id="o1">60</output></div><input id="r1" type="range" min="5" max="500" step="5" value="60"></label>
        <label><div><span data-en="Minutes of manual work on each">Хвилин ручної роботи на кожну</span><output id="o2">5</output></div><input id="r2" type="range" min="1" max="30" step="1" value="5"></label>
        <label><div><span data-en="Cost of an employee hour, $">Вартість години співробітника, $</span><output id="o3">$9</output></div><input id="r3" type="range" min="3" max="40" step="1" value="9"></label>
      </div>
      <div class="cr">
        <div class="h"><b id="ch">88 год</b><span><span data-en="per month back to your team">на місяць повертається команді</span> · <span id="cd">≈ 11</span> <span data-en="working days">робочих днів</span></span></div>
        <div class="m"><b id="cm">$792</b><span data-en="per month you stop paying for routine">на місяць ви перестаєте платити за рутину</span></div>
        <div class="y"><b id="cy">$9 504</b><span data-en="saved in a year — the automation pays for itself in the first months">економії за рік — автоматизація окупається в перші місяці</span></div>
        <a class="btn p" href="https://t.me/GangAlbani" data-en="Discuss my process →">Обговорити мій процес →</a>
      </div>
      <p class="fine" data-en="Estimate: 22 working days a month; automation takes over about 80% of the routine. I’ll give the exact figure after a short call.">Оцінка: 22 робочі дні на місяць, автоматизація забирає близько 80% рутини. Точну цифру назву після короткої розмови.</p>
    </div>
  </div>
</section>
<script>
(()=>{const $=i=>document.getElementById(i),r1=$('r1'),r2=$('r2'),r3=$('r3');if(!r1)return;
const f=n=>Math.round(n).toLocaleString('uk-UA').replace(/ /g,' ');
function up(){const en=document.documentElement.lang==='en',n=+r1.value,m=+r2.value,c=+r3.value,h=n*m*22/60*.8;
 $('o1').textContent=n;$('o2').textContent=m;$('o3').textContent='$'+c;
 $('ch').textContent=f(h)+(en?' h':' год');$('cd').textContent='≈ '+f(h/8);$('cm').textContent='$'+f(h*c);$('cy').textContent='$'+f(h*c*12)}
[r1,r2,r3].forEach(r=>r.addEventListener('input',up));['lu','le'].forEach(i=>{const b=$(i);b&&b.addEventListener('click',()=>setTimeout(up,0))});up()})();
</script>
"""


H1 = ('<h1><span data-en="I build">Будую</span> <span class="grad" data-en="AI agents">AI-агентів</span>'
      '<span data-en=" on n8n that handle leads, calls and support on their own — your team stops doing it by hand">'
      ' на n8n, які самі обробляють заявки, дзвінки й підтримку — ваша команда більше не робить це вручну</span></h1>')


def transform(s):
    # 1. hero: drop the stats row
    s, n = re.subn(r'\n\s*<div class="stats">(?:\s*<div class="st">.*?</div>)+\s*</div>', '', s, count=1, flags=re.S)
    assert n == 1, 'stats row not found'
    # 1b. hero: drop the n8n flow animation on the right
    s, n = re.subn(r'\n\s*<div class="flow".*?</svg>\s*</div>', '', s, count=1, flags=re.S)
    assert n == 1, 'flow not found'
    a = "if(!matchMedia('(prefers-reduced-motion: reduce)').matches){\n  dots.innerHTML"
    assert s.count(a) == 1, 'dots script not found'
    s = s.replace(a, "if(dots&&!matchMedia('(prefers-reduced-motion: reduce)').matches){\n  dots.innerHTML", 1)
    # 1c. one statement instead of headline + lead
    s, n = re.subn(r'<h1>.*?</h1>\s*<p class="lead".*?</p>', H1, s, count=1, flags=re.S)
    assert n == 1, 'h1/lead not found'
    # 2. move Work right after the hero, with benefits before it and the calculator after it
    m = re.search(r'<section class="band" id="cases">.*?</section>\n', s, flags=re.S)
    assert m, 'cases section not found'
    cases = m.group(0)
    s = s.replace(cases, '', 1)
    assert s.count('</header>\n') == 1
    s = s.replace('</header>\n', '</header>\n' + _benefits_html() + cases + CALC + AVATAR_JS, 1)
    # 3. css
    assert s.count('</head>') == 1
    s = s.replace('</head>', CSS + '</head>', 1)
    return s
