"""Portfolio layout v2 (sales-first). transform(html) -> html.
Used by make_lab.py for the LAB page; run on index.html too once approved.
- compact hero: small round avatar top-right, headline ~50% smaller, smaller buttons, no stats row
- new block "Що ви отримуєте": one headline result per case, each opens its case
- Work goes right after the benefits; "How I work" and expertise move down (the savings calculator CALC was dropped)
"""
import re, json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import case_support

BENEFITS = [
    # case key, number, UA label, EN label, UA case, EN case, colour
    ('salon', '≈ $500 / міс', 'додаткової виручки з тих самих заявок', 'extra revenue from the same leads', 'Салон краси', 'Beauty salon', 'var(--pink)'),
    ('voice', '+140%', 'продажів із тих самих заявок: конверсія 5% → 12%', 'more sales from the same leads: conversion 5% → 12%', 'Магазин ноутбуків', 'Laptop store', 'var(--green)'),
    ('support', '80%', 'звернень закриваються без менеджера', 'of requests closed without a manager', 'Інтернет-магазин', 'Online store', 'var(--cyan)'),
    ('callqa', '×40', 'більше перевірених дзвінків: 100% замість 2–3%', 'more calls checked: 100% instead of 2–3%', 'Служба підтримки', 'Support team', 'var(--green)'),
    ('support', '×22', 'швидша відповідь на термінові: 11 год → 30 хв', 'faster reply on urgent requests: 11 h → 30 min', 'Інтернет-магазин', 'Online store', 'var(--pink)'),
    ('calls', '$900', 'економії щомісяця на контролі якості', 'saved every month on quality control', 'Продаж тортів', 'Cake company', 'var(--cyan)'),
]
EN_NUM = {'≈ $500 / міс': '≈ $500 / mo'}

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
.hero-avatar-frame::before{display:block;left:18%;right:18%;bottom:-38px;height:34px;animation:hovs 7s ease-in-out infinite}
.hero-tilt{transform:perspective(900px) rotateX(var(--rx,0deg)) rotateY(var(--ry,0deg)) scale(var(--sc,1))!important}
.hero-avatar-frame,.hero-tilt,.hero-avatar{will-change:transform}
.hero-avatar{transition:box-shadow .35s,transform .35s;transform:translate(var(--px,0px),var(--py,0px))}
.hero-tilt.hot .hero-avatar{box-shadow:0 44px 70px -24px rgba(0,0,0,.9),0 16px 30px -14px rgba(0,0,0,.65)!important}
.hero-tilt::after{opacity:.0}.hero-tilt.look::after{opacity:1}
.hero-tilt,.hero-tg,.hero-tilt::after{border-radius:50%!important}
.hero-avatar{aspect-ratio:1!important;border-radius:50%!important;object-position:50% 20%!important;box-shadow:0 30px 60px -22px rgba(0,0,0,.85),0 12px 24px -12px rgba(0,0,0,.6)!important}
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
.cc{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(18px,3vw,44px);padding:clamp(20px,3vw,34px);border-radius:24px;border:1px solid var(--line);background:linear-gradient(160deg,rgba(255,255,255,.045),rgba(10,13,19,.88))}
.cst{display:flex;align-items:center;gap:10px;margin:0 0 14px;font:700 13px/1 'IBM Plex Mono',monospace;letter-spacing:.14em;text-transform:uppercase;color:var(--mut)}
.cst i{display:grid;place-items:center;width:26px;height:26px;border-radius:50%;border:1.5px solid var(--green);color:var(--green);font-style:normal;font-size:12px}
.cps{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:26px}
.cp{padding:9px 14px;border-radius:99px;border:1px solid var(--line);background:rgba(255,255,255,.03);color:#c9d0da;font:600 14px Manrope,system-ui,sans-serif;cursor:pointer;transition:border-color .25s,background .25s,color .25s}
.cp:hover{border-color:rgba(46,229,157,.5);color:var(--ink)}
.cp.on{border-color:var(--green);background:rgba(46,229,157,.12);color:var(--ink);box-shadow:0 0 18px -6px rgba(46,229,157,.7)}
.cs{margin-bottom:20px}
.cs .t{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:10px;color:#c9d0da;font-size:15px}
.pm{display:flex;align-items:center;gap:6px;flex:none}
.pm button{width:30px;height:30px;border-radius:50%;border:1px solid var(--line);background:rgba(255,255,255,.04);color:var(--ink);font:700 16px/1 system-ui;cursor:pointer;transition:border-color .2s,background .2s}
.pm button:hover{border-color:var(--green);background:rgba(46,229,157,.12)}
.pm output{min-width:58px;text-align:center;font:700 16px Unbounded,sans-serif;color:var(--ink)}
.cc input[type=range]{-webkit-appearance:none;appearance:none;width:100%;height:8px;border-radius:5px;outline:none;cursor:pointer;background:linear-gradient(90deg,#2ee59d var(--p,30%),rgba(255,255,255,.12) var(--p,30%))}
.cc input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;width:24px;height:24px;border-radius:50%;background:#fff;border:4px solid #2ee59d;box-shadow:0 0 0 6px rgba(46,229,157,.16),0 0 18px rgba(46,229,157,.6);cursor:grab}
.cc input[type=range]::-moz-range-thumb{width:18px;height:18px;border-radius:50%;background:#fff;border:4px solid #2ee59d;box-shadow:0 0 0 6px rgba(46,229,157,.16),0 0 18px rgba(46,229,157,.6);cursor:grab}
.cc.hint .cs:first-of-type input::-webkit-slider-thumb{animation:ccp 1.4s ease-in-out infinite}
@keyframes ccp{0%,100%{box-shadow:0 0 0 6px rgba(46,229,157,.16),0 0 18px rgba(46,229,157,.6)}50%{box-shadow:0 0 0 14px rgba(46,229,157,.05),0 0 30px rgba(46,229,157,.9)}}
.cc .hn{display:none;margin:-4px 0 10px;color:var(--green);font-size:12.5px}.cc.hint .hn{display:block}
.cr{display:flex;flex-direction:column;gap:16px;padding-left:clamp(0px,2vw,34px);border-left:1px solid var(--line)}
.cr .sn{margin:0;color:#d9dee6;font-size:16px;line-height:1.5}.cr .sn b{color:var(--ink)}
.cb{display:flex;flex-direction:column;gap:10px}
.cb>div{display:grid;grid-template-columns:118px minmax(0,1fr);align-items:center;gap:12px;font-size:13px;color:var(--mut)}
.cb .tr{position:relative;height:30px;border-radius:9px;background:rgba(255,255,255,.05);overflow:hidden}
.cb .tr i{position:absolute;left:0;top:0;bottom:0;border-radius:9px;transition:width .6s cubic-bezier(.2,.7,.2,1)}
.cb .now i{width:33%;background:linear-gradient(90deg,rgba(255,46,126,.55),rgba(255,46,126,.85))}
.cb .aft i{width:7%;background:linear-gradient(90deg,rgba(46,229,157,.55),rgba(46,229,157,.9))}
.cb .tr em{position:absolute;left:10px;top:50%;transform:translateY(-50%);line-height:1;font:700 12.5px Unbounded,sans-serif;font-style:normal;color:#fff;white-space:nowrap;text-shadow:0 1px 3px rgba(0,0,0,.6)}
.ck{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.ck>div{padding:12px 12px 10px;border-radius:14px;border:1px solid var(--line);background:rgba(255,255,255,.03)}
.ck b{display:block;font:700 clamp(19px,2vw,28px)/1.1 Unbounded,sans-serif;white-space:nowrap}
.ck span{display:block;margin-top:4px;color:var(--mut);font-size:12.5px;line-height:1.3}
.ck .h b{color:var(--green)}.ck .m b{color:var(--pink)}.ck .y b{color:var(--cyan)}
.cr .btn{align-self:flex-start}
.cc .fine{grid-column:1/-1;margin:0;color:var(--mut);font-size:12.5px}
@media(max-width:900px){.cc{grid-template-columns:1fr}.cr{padding-left:0;border-left:0;border-top:1px solid var(--line);padding-top:20px}}
@media(max-width:480px){.ck{grid-template-columns:1fr 1fr}.ck .y{grid-column:1/-1}.cb>div{grid-template-columns:1fr;gap:5px}}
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
    <div class="sh"><h2 data-en="How much does your routine cost?">Скільки коштує ваша рутина</h2><p data-en="Pick your business, adjust the numbers — and see how many hours and dollars automation gives back.">Оберіть свій бізнес, підкрутіть цифри — і побачите, скільки годин і грошей поверне автоматизація.</p></div>
    <div class="cc hint" id="cc">
      <div>
        <div class="cst"><i>1</i><span data-en="Your business">Ваш бізнес</span></div>
        <div class="cps" id="cps">
          <button type="button" class="cp on" data-v="60,5,9" data-en="Online store">Інтернет-магазин</button>
          <button type="button" class="cp" data-v="40,6,6" data-en="Beauty salon">Салон краси</button>
          <button type="button" class="cp" data-v="150,4,8" data-en="Support team">Служба підтримки</button>
          <button type="button" class="cp" data-v="50,10,10" data-en="Sales team">Відділ продажів</button>
        </div>
        <div class="cst"><i>2</i><span data-en="Your numbers">Ваші цифри</span></div>
        <p class="hn" data-en="↔ Drag the sliders or tap − / +">↔ Потягніть повзунок або натисніть − / +</p>
        <div class="cs"><div class="t"><span data-en="Requests, leads or calls a day">Заявок, звернень або дзвінків на день</span><span class="pm"><button type="button" data-d="-1" aria-label="−">−</button><output id="o1">60</output><button type="button" data-d="1" aria-label="+">+</button></span></div><input id="r1" type="range" min="5" max="500" step="5" value="60" aria-label="per day"></div>
        <div class="cs"><div class="t"><span data-en="Minutes of manual work on each">Хвилин ручної роботи на кожну</span><span class="pm"><button type="button" data-d="-1" aria-label="−">−</button><output id="o2">5</output><button type="button" data-d="1" aria-label="+">+</button></span></div><input id="r2" type="range" min="1" max="30" step="1" value="5" aria-label="minutes"></div>
        <div class="cs"><div class="t"><span data-en="Cost of an employee hour">Вартість години співробітника</span><span class="pm"><button type="button" data-d="-1" aria-label="−">−</button><output id="o3">$9</output><button type="button" data-d="1" aria-label="+">+</button></span></div><input id="r3" type="range" min="3" max="40" step="1" value="9" aria-label="hour cost"></div>
      </div>
      <div class="cr">
        <div class="cst"><i>3</i><span data-en="Your result">Ваш результат</span></div>
        <p class="sn" id="csn"></p>
        <div class="cb">
          <div class="now"><span data-en="Now, by hand">Зараз, вручну</span><div class="tr"><i id="bn1"></i><em id="cb1"></em></div></div>
          <div class="aft"><span data-en="With automation">З автоматизацією</span><div class="tr"><i id="bn2"></i><em id="cb2"></em></div></div>
        </div>
        <div class="ck">
          <div class="h"><b id="ch">88 год</b><span data-en="back to the team a month">повертається команді щомісяця</span></div>
          <div class="m"><b id="cm">$792</b><span data-en="saved a month">економії на місяць</span></div>
          <div class="y"><b id="cy">$9 504</b><span data-en="saved a year">економії на рік</span></div>
        </div>
        <a class="btn p" href="https://t.me/hi_write_to_me" data-en="I want this for my business →">Хочу так у своєму бізнесі →</a>
      </div>
      <p class="fine" data-en="Estimate: 22 working days a month, automation takes over about 80% of the routine. I’ll give the exact figure for your process after a short call.">Оцінка: 22 робочі дні на місяць, автоматизація забирає близько 80% рутини. Точну цифру для вашого процесу назву після короткої розмови.</p>
    </div>
  </div>
</section>
<script>
(()=>{const $=i=>document.getElementById(i),R=[$('r1'),$('r2'),$('r3')],O=[$('o1'),$('o2'),$('o3')],cc=$('cc');if(!R[0])return;
const f=n=>Math.round(n).toLocaleString('uk-UA').replace(/ /g,' '),en=()=>document.documentElement.lang==='en';
const tw=(el,v,fmt)=>{const a=el._v??v,t0=performance.now();el._v=v;cancelAnimationFrame(el._r);const st=t=>{const k=Math.min(1,(t-t0)/450),e=1-Math.pow(1-k,3);el.textContent=fmt(a+(v-a)*e);if(k<1)el._r=requestAnimationFrame(st)};el._r=requestAnimationFrame(st)};
function up(){const E=en(),[n,m,c]=R.map(r=>+r.value),T=n*m*22/60,S=T*.8,L=T-S;
 R.forEach((r,i)=>r.style.setProperty('--p',((r.value-r.min)/(r.max-r.min)*100)+'%'));
 O[0].textContent=n;O[1].textContent=m;O[2].textContent='$'+c;
 const h=E?' h':' год';
 $('csn').innerHTML=E?`Right now your team spends <b>${f(T)} h a month</b> on this by hand — that’s <b>$${f(T*c)}</b>. Automation takes over <b>${f(S)} h</b> of it.`
  :`Зараз ваша команда витрачає <b>${f(T)} год на місяць</b> на цю роботу вручну — це <b>$${f(T*c)}</b>. Автоматизація забере <b>${f(S)} год</b> із них.`;
 $('cb1').textContent=f(T)+h+' · $'+f(T*c);$('cb2').textContent=f(L)+h+' · $'+f(L*c);const W=Math.max(12,Math.min(100,T/Math.max(T,330)*100));$('bn1').style.width=W+'%';$('bn2').style.width=(W*.2)+'%';
 tw($('ch'),S,v=>'+'+f(v)+h);tw($('cm'),S*c,v=>'$'+f(v));tw($('cy'),S*c*12,v=>'$'+f(v))}
const touch=()=>cc.classList.remove('hint');
R.forEach(r=>r.addEventListener('input',()=>{touch();[...document.querySelectorAll('#cps .cp')].forEach(b=>b.classList.remove('on'));up()}));
document.querySelectorAll('#cc .pm').forEach((p,i)=>p.addEventListener('click',e=>{const d=+(e.target.dataset.d||0);if(!d)return;const r=R[i];r.value=Math.min(+r.max,Math.max(+r.min,+r.value+d*+r.step));r.dispatchEvent(new Event('input'))}));
document.querySelectorAll('#cps .cp').forEach(b=>b.addEventListener('click',()=>{touch();const v=b.dataset.v.split(',');R.forEach((r,i)=>r.value=v[i]);document.querySelectorAll('#cps .cp').forEach(x=>x.classList.toggle('on',x===b));up()}));
['lu','le'].forEach(i=>{const b=$(i);b&&b.addEventListener('click',()=>setTimeout(up,0))});up()})();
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
    # 1d. drop the 'AI Automator · n8n & AI agents' pill next to the name
    s, n = re.subn(r'\s*<span class="kick"><i></i><span[^>]*>[^<]*</span></span>', '', s, count=1)
    assert n == 1, 'kick pill not found'
    # 1c. one statement instead of headline + lead
    s, n = re.subn(r'<h1>.*?</h1>\s*<p class="lead".*?</p>', H1, s, count=1, flags=re.S)
    assert n == 1, 'h1/lead not found'
    # 2. move Work right after the hero, with benefits before it and the calculator after it
    m = re.search(r'<section class="band" id="cases">.*?</section>\n', s, flags=re.S)
    assert m, 'cases section not found'
    cases = m.group(0)
    s = s.replace(cases, '', 1)
    assert s.count('</header>\n') == 1
    s = s.replace('</header>\n', '</header>\n' + _benefits_html() + cases + AVATAR_JS, 1)
    # 2b. merge the two support cases into one (LAB)
    i = s.index('const C=') + 8
    if s.startswith('/*CASES*/', i):  # page template: case data is filled in later
        i = None
    if i is not None:
      C, end = json.JSONDecoder().raw_decode(s[i:])
      s = s[:i] + json.dumps(case_support.merge(C), ensure_ascii=False, separators=(',', ':')) + s[i + end:]
    # 3. css
    assert s.count('</head>') == 1
    s = s.replace('</head>', CSS + '</head>', 1)
    return s
