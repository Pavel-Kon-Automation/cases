"""Build merge-lab-1.html, merge-lab-2.html, merge-lab-3.html (noindex test pages, 18.12.2026).
Each page = index.html where «Як я працюю» (#process) and «Ключова експертиза» (#expertise) are replaced by ONE merged block #mx
(mentor's format: 5 directions, each «title: one sentence of business value»), numbers shown at most once on the main page outside the case cards.
  1 «Методика + напрями»: «Що ви отримуєте» stays on top (the only number block); merged block has no numbers:
    a big card «Автоматизація бізнес-процесів» = how I work (5 steps + cycle animation) and 4 direction cards.
  2 «Цифри в картках»: «Що ви отримуєте» is replaced by the merged block at the top: 4 direction cards with the 6 numbers
    (count-up) + «Як я працюю» as a 5-step track with a travelling light.
  3 «Вкладки + Було → Стало»: «Що ви отримуєте» removed; 5 direction tabs + one combined animation
    (the 5 steps run, at «результат» the direction's number turns Було → Стало), auto-advances through the directions.
Run from repo root: python3 tools/make_merge_lab.py  (rebuild after index.html changes)."""
import pathlib, re

R = pathlib.Path(__file__).resolve().parent.parent
SRC = (R / 'index.html').read_text(encoding='utf-8')


def cut_section(s, sid):
    i = s.find(f'<section class="band" id="{sid}"')
    assert i >= 0, sid
    j = s.find('</section>', i) + len('</section>')
    return s[:i], s[j:]


DATA = r'''
const MXD={ua:{h:"Ключова експертиза",
 p1:"Що я автоматизую, яку користь це дає бізнесу і як я працюю",
 p2:"Що я автоматизую і результати з кейсів — натисніть картку, щоб відкрити кейс",
 p3:"Оберіть напрям: що я роблю, як працюю і що змінюється в цифрах",
 how:"Як я працюю",n5:"5 кроків",bf:"БУЛО",af:"СТАЛО",lab:"Тест · варіант",
 d:[["Автоматизація бізнес-процесів","Розбираю процеси й цифри, знаходжу справжню причину втрат і автоматизую те, що окупиться найшвидше: менше ручної роботи й помилок без нових зарплат."],
  ["Голосові AI-агенти","AI сам дзвонить новому клієнту за секунди після заявки, з'ясовує потребу, бюджет і терміни й заносить усе в CRM, тож менеджер говорить лише з готовими купити."],
  ["Обробка заявок і CRM","Заявки з сайту й реклами самі потрапляють у CRM, AI ділить їх на гарячі й холодні, менеджер одразу отримує сповіщення, а клієнти — листи-нагадування."],
  ["Автоматизація підтримки","AI сортує звернення за терміновістю, сам відповідає на типові питання й призначає відповідального, а команда займається лише складними випадками."],
  ["Контроль якості дзвінків","AI перевіряє кожну розмову, оцінює якість і настрій клієнта й одразу попереджає керівника про проблемний дзвінок."]],
 st:[["Розбираю, як усе працює зараз","цифри, а не здогадки"],["Шукаю справжню причину","а не наслідок"],["Рахую вигоду і показую план","і коли окупиться"],["Запускаю поетапно","без ризику для клієнтів"],["Показую результат у цифрах","і доналаштовую за реальними даними"]],
 pr:[null,["+140%","продажів із тих самих заявок","дзвінок клієнту через 30 с після заявки"],["≈ $500 / міс","додаткової виручки з тих самих заявок","100% заявок у CRM без ручного введення"],["80%","звернень закриваються без менеджера","×22 швидша відповідь на термінові"],["$900 / міс","економії на контролі якості","100% дзвінків перевірено замість 20%"]],
 ba:[["8 год","24/7","стільки годин на день працюють процеси",33,100],["5%","12%","заявок стають продажами",42,100],["частина","100%","заявок потрапляють у CRM за хвилину",50,100],["11 год","30 хв","чекає відповіді термінове звернення",100,6],["20%","100%","дзвінків перевіряється",20,100]]},
en:{h:"Key expertise",
 p1:"What I automate, how it helps the business and how I work",
 p2:"What I automate and results from the cases — click a card to open the case",
 p3:"Pick an area: what I do, how I work and what changes in numbers",
 how:"How I work",n5:"5 steps",bf:"BEFORE",af:"AFTER",lab:"Test · variant",
 d:[["Business Process Automation","I map your processes and numbers, find the real cause of losses and automate what pays off fastest: less manual work and fewer errors, no extra hires."],
  ["Voice AI Agents","An AI agent calls each new lead seconds after the request, finds out the need, budget and timing and logs it in the CRM, so managers only talk to people ready to buy."],
  ["Lead Processing & CRM Automation","Leads from the website and ads land in the CRM on their own, AI sorts them into hot and cold, the manager gets an instant alert and clients get reminder emails."],
  ["Customer Support Automation","AI sorts requests by urgency, answers typical questions itself and assigns an owner, so the team only handles the hard cases."],
  ["Call Analytics & Quality Control","AI checks every call, rates its quality and the client's mood and alerts the manager about a problem call right away."]],
 st:[["I look at how everything works now","numbers, not guesses"],["I find the real cause","not the symptom"],["I calculate the benefit and show the plan","and the payback time"],["I launch step by step","no risk for clients"],["I show the result in numbers","and fine-tune on real data"]],
 pr:[null,["+140%","more sales from the same leads","a call to the client 30 s after the request"],["≈ $500 / mo","extra revenue from the same leads","100% of leads in the CRM, no manual entry"],["80%","of requests closed without a manager","×22 faster reply on urgent ones"],["$900 / mo","saved on quality control","100% of calls checked instead of 20%"]],
 ba:[["8 h","24/7","hours a day the processes run",33,100],["5%","12%","of leads turn into sales",42,100],["some","100%","of leads reach the CRM within a minute",50,100],["11 h","30 min","an urgent request waits for a reply",100,6],["20%","100%","of calls get checked",20,100]]}};
const MXC=['#ff2e7e','#c45aa8','#22c3e6','#2ec7b3','#2ee59d'],MXI=['gear','mic','inbox','chat','phone'],MXK=[null,'voice','salon','support','calls'];
const mxIco=i=>`<svg viewBox="0 0 24 24" aria-hidden="true" style="stroke:${MXC[i]}">${ICO[MXI[i]]}</svg>`;
const mxCase=(i,l)=>EXN[MXK[i]][l==='en'?1:0];
let mxOnce=false;
function wkR(l){l=l==='en'?'en':'ua';mxR(l);const s=document.getElementById('mx');if(mxOnce&&s)s.querySelectorAll('.rv').forEach(e=>e.classList.add('on'));mxOnce=true;
 const lb=document.getElementById('mxlab');if(lb)lb.querySelector('span').textContent=MXD[l].lab}
(()=>{const s=document.getElementById('mx');if(!s)return;const go=a=>{location.hash=a.dataset.k};
 s.addEventListener('click',e=>{if(e.target.closest('a'))return;const a=e.target.closest('[data-k]');if(a&&!a.matches('[role=tab]'))go(a)});
 s.addEventListener('keydown',e=>{const a=e.target.closest('[data-k]');if(a&&!a.matches('[role=tab]')&&(e.key==='Enter'||e.key===' ')){e.preventDefault();go(a)}})})();
'''

COMMON_CSS = r'''
@property --mxa{syntax:'<angle>';initial-value:0deg;inherits:false}
#mx .mxs{position:relative;display:flex;flex-direction:column;gap:12px;padding:24px 24px 22px;border-radius:24px;border:1px solid var(--line);background:linear-gradient(160deg,rgba(255,255,255,.035),rgba(10,13,19,.85));overflow:hidden;transition:border-color .35s,transform .5s cubic-bezier(.22,.61,.36,1),box-shadow .5s}
#mx .mxs::before{content:"";position:absolute;inset:-40% -30% auto auto;width:60%;aspect-ratio:1;border-radius:50%;background:var(--c);opacity:.14;filter:blur(60px);pointer-events:none;transition:opacity .5s}
#mx .rv.on{transition:opacity .7s var(--d,0s),transform .7s var(--d,0s),border-color .35s,box-shadow .5s}
#mx .top{display:flex;align-items:center;gap:14px}
#mx .ico{flex:none;display:grid;place-items:center;width:48px;height:48px;border-radius:14px;border:2px solid var(--c);background:#0b0f15;box-shadow:0 0 22px -6px var(--c);transition:transform .6s cubic-bezier(.22,.61,.36,1),box-shadow .6s}
#mx .ico svg{width:24px;height:24px;fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
#mx h3{font-size:clamp(17px,1.6vw,20px);line-height:1.22;color:var(--c);margin:0}
#mx p{margin:0;color:#c9d0da;font-size:15px;line-height:1.55}
#mx .exc{color:var(--mut);font-size:12.5px;letter-spacing:.02em;margin-top:auto}
#mx .exc::after{content:"→";color:var(--c);display:inline-block;margin-left:5px;transition:transform .5s}
#mx [data-k]:not([role=tab]){cursor:pointer}
#mx .rg{position:absolute;inset:0;border-radius:inherit;padding:1.5px;pointer-events:none;z-index:2;background:conic-gradient(from var(--mxa),transparent 0 52%,var(--c) 72%,#fff 78%,var(--c) 84%,transparent 100%);
 -webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0);opacity:0;transition:opacity .6s;animation:mxspin 3.6s linear infinite}
@keyframes mxspin{to{--mxa:360deg}}
@media(hover:hover) and (pointer:fine){#mx .mxs:hover{border-color:color-mix(in srgb,var(--c) 40%,transparent);box-shadow:0 18px 50px -24px var(--c)}
 #mx .mxs:hover .rg{opacity:1}#mx .mxs:hover::before{opacity:.26}#mx .mxs:hover .ico{transform:translateY(-3px) rotate(-4deg);box-shadow:0 0 30px -4px var(--c)}#mx .mxs:hover .exc::after{transform:translateX(4px)}}
#mx .mxanim{position:relative;border-radius:20px;overflow:hidden;border:1px solid var(--line);aspect-ratio:1/1;background:#08090e}
#mx .mxanim .stage{position:absolute;left:0;top:0;width:720px;height:720px;transform-origin:0 0}
#mxlab{position:fixed;left:16px;bottom:16px;z-index:10000;display:flex;gap:6px;align-items:center;padding:8px 10px;border-radius:16px;border:1px solid rgba(255,255,255,.12);background:rgba(10,13,19,.94);-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);font:600 12px Manrope,sans-serif;color:#b9c0cc}
#mxlab a{display:grid;place-items:center;min-width:30px;height:28px;border:1px solid rgba(255,255,255,.14);background:rgba(255,255,255,.05);color:#eef1f5;border-radius:9px;text-decoration:none;font-weight:700}
#mxlab a.on{border-color:#2ee59d;color:#2ee59d;background:rgba(46,229,157,.1)}
@media(prefers-reduced-motion:reduce){#mx .rg{animation:none}}
'''

# ---------------------------------------------------------------- variant 1
V1_CSS = r'''
#mx .mxg{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
#mx .mxbig{grid-column:1/-1;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,430px);gap:30px;align-items:center;padding:28px}
#mx .mxl{display:flex;flex-direction:column;gap:14px;min-width:0}
#mx .mxbig h3{font-size:clamp(19px,1.9vw,24px)}
#mx .hw{margin-top:6px;font:700 12px/1 'IBM Plex Mono',monospace;letter-spacing:.16em;text-transform:uppercase;color:var(--mut)}
#mx .sl{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:8px}
#mx .sl li{--k:var(--c);display:grid;grid-template-columns:auto minmax(0,1fr);column-gap:14px;align-items:center;padding:10px 14px;border-radius:14px;border:1px solid rgba(255,255,255,.07);background:rgba(255,255,255,.02);transition:border-color .3s,background .3s,transform .4s cubic-bezier(.22,.61,.36,1)}
#mx .sl .n{grid-row:1/span 2;display:grid;place-items:center;width:34px;height:34px;border-radius:50%;border:2px solid var(--k);color:var(--k);font:700 15px Unbounded,sans-serif;box-shadow:0 0 16px -6px var(--k)}
#mx .sl b{font:700 15px/1.25 Unbounded,sans-serif;color:#eef1f5}
#mx .sl small{color:var(--mut);font-size:13.5px;line-height:1.35}
#mx .sl li.cur{border-color:color-mix(in srgb,var(--k) 55%,transparent);background:color-mix(in srgb,var(--k) 9%,transparent)}
#mx .sl li.cur b{color:var(--k)}
@media(hover:hover) and (pointer:fine){#mx .sl li:hover{transform:translateX(4px)}}
#mx .mxbig .rg{display:none}
@media(max-width:900px){#mx .mxbig{grid-template-columns:minmax(0,1fr)}#mx .mxbig .mxanim{max-width:480px;width:100%;justify-self:center}}
@media(max-width:760px){#mx .mxg{grid-template-columns:minmax(0,1fr)}#mx .mxbig{padding:22px 18px}#mx .mxs{padding:22px 20px 20px}}
'''
V1_HTML = '''<section class="band" id="mx">
  <div class="wrap">
    <div class="sh"><h2></h2><p></p></div>
    <div class="mxg"></div>
  </div>
</section>'''
V1_JS = r'''
function mxR(l){const d=MXD[l],s=document.getElementById('mx');if(!s)return;
 s.querySelector('h2').textContent=d.h;s.querySelector('.sh p').textContent=d.p1;
 const big=`<article class="mxs mxbig rv" style="--c:${MXC[0]}"><div class="mxl"><div class="top"><span class="ico">${mxIco(0)}</span><h3>${d.d[0][0]}</h3></div><p>${d.d[0][1]}</p>
 <div class="hw">${d.how} · ${d.n5}</div><ol class="sl">${d.st.map((x,i)=>`<li style="--k:${CC[i]}"><span class="n">${i+1}</span><b>${x[0]}</b><small>${x[1]}</small></li>`).join('')}</ol></div>
 <div class="mxanim" id="mxcyc"><div class="stage"></div></div></article>`;
 const sm=[1,2,3,4].map(i=>`<article class="mxs rv" style="--c:${MXC[i]};--d:${i*.09}s" data-k="${MXK[i]}" role="link" tabindex="0" aria-label="${d.d[i][0]} — ${mxCase(i,l)}"><div class="top"><span class="ico">${mxIco(i)}</span><h3>${d.d[i][0]}</h3></div><p>${d.d[i][1]}</p><small class="exc">${mxCase(i,l)}</small><i class="rg"></i></article>`).join('');
 s.querySelector('.mxg').innerHTML=big+sm;
 const c=document.getElementById('mxcyc'),st=c.querySelector('.stage');cyBuild(st,CYX[l]);fitStage(c);
 if(window.ResizeObserver)new ResizeObserver(()=>fitStage(c)).observe(c);
 if(window.IntersectionObserver){c._vis=false;new IntersectionObserver(e=>{const x=e[e.length-1];c._vis=x.isIntersecting;if(x.intersectionRatio>=.4&&c._t0==null)c._t0=performance.now()},{threshold:[0,.4]}).observe(c)}else{c._vis=true;c._t0=performance.now()}
 AN=[[c,cyDraw,CT,RM?5*CS+.5:null]];cyDraw(st,RM?5*CS+.5:0);
 const L=[...s.querySelectorAll('.sl li')];
 /* the step that the cycle shows is lit in the list too */
 (function hl(){if(!document.body.contains(c))return;requestAnimationFrame(hl);const k=c.querySelector('.stage')._cur;L.forEach((li,i)=>li.classList.toggle('cur',i===k||(k===5&&i===4)))})();
 L.forEach((li,i)=>{li.addEventListener('mouseenter',()=>{c._hold=i});li.addEventListener('mouseleave',()=>{c._t0=performance.now()-(i*CS+.9)*1000;c._hold=null})});
}
'''

# ---------------------------------------------------------------- variant 2
V2_CSS = r'''
#mx .mxg{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
#mx .pf{display:grid;grid-template-columns:auto minmax(0,1fr);column-gap:16px;row-gap:4px;align-items:center;margin-top:auto;padding-top:14px;border-top:1px solid rgba(255,255,255,.08)}
#mx .pf b{grid-row:1/span 2;font:700 clamp(24px,2.3vw,32px)/1 Unbounded,sans-serif;color:var(--c);white-space:nowrap;text-shadow:0 0 24px color-mix(in srgb,var(--c) 45%,transparent)}
#mx .pf span{color:#dfe4ea;font-size:14.5px;line-height:1.35}
#mx .pf small{color:var(--mut);font-size:13px;line-height:1.35}
#mx .exc{margin-top:0}
#mx .mxp{grid-column:1/-1;gap:18px;padding:26px 28px}
#mx .mxp .hd{display:grid;grid-template-columns:auto minmax(0,1fr);column-gap:14px;row-gap:6px;align-items:center}
#mx .mxp .hd p{grid-column:2}
#mx .hw{font:700 12px/1 'IBM Plex Mono',monospace;letter-spacing:.16em;text-transform:uppercase;color:var(--mut)}
#mx .tr{position:relative;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:14px;padding-top:4px}
#mx .tr .ln,#mx .tr .fl{position:absolute;height:2px;border-radius:2px;background:rgba(255,255,255,.1);pointer-events:none}
#mx .tr .fl{background:linear-gradient(90deg,#ff2e7e,#c45aa8,#22c3e6,#2ec7b3,#2ee59d);width:0;box-shadow:0 0 12px rgba(34,195,230,.5)}
#mx .tr .dt{position:absolute;width:10px;height:10px;margin:-5px 0 0 -5px;border-radius:50%;background:#fff;box-shadow:0 0 0 4px rgba(255,255,255,.12),0 0 18px 4px var(--dc,#22c3e6);pointer-events:none;z-index:2}
#mx .ts{position:relative;z-index:1;display:flex;flex-direction:column;align-items:center;text-align:center;gap:8px}
#mx .ts .n{display:grid;place-items:center;width:42px;height:42px;border-radius:50%;border:2px solid rgba(255,255,255,.18);background:#0b0f15;color:rgba(255,255,255,.35);font:700 17px Unbounded,sans-serif;transition:border-color .35s,color .35s,box-shadow .35s}
#mx .ts b{font:700 14px/1.3 Unbounded,sans-serif;color:#8a92a1;transition:color .35s}
#mx .ts small{color:var(--mut);font-size:13px;line-height:1.35}
#mx .ts b,#mx .ts small{display:block}#mx .ts b{margin-bottom:3px}
#mx .ts.on .n{border-color:var(--k);color:var(--k);box-shadow:0 0 18px -4px var(--k)}
#mx .ts.on b{color:#eef1f5}
#mx .ts.cur .n{box-shadow:0 0 0 5px color-mix(in srgb,var(--k) 20%,transparent),0 0 26px -2px var(--k)}
@media(max-width:860px){#mx .mxg{grid-template-columns:minmax(0,1fr)}}
@media(max-width:600px){#mx .pf{grid-template-columns:minmax(0,1fr)}#mx .pf b{grid-row:auto;margin-bottom:6px}}
@media(max-width:760px){#mx .mxs{padding:22px 20px 20px}#mx .mxp{padding:22px 18px}#mx .mxp .hd p{grid-column:1/-1}
 #mx .tr{grid-template-columns:minmax(0,1fr);gap:12px}
 #mx .ts{flex-direction:row;flex-wrap:wrap;text-align:left;align-items:center;column-gap:14px;row-gap:2px;padding-left:0}
 #mx .ts .n{flex:none}#mx .ts>div{flex:1;min-width:0}#mx .ts b,#mx .ts small{display:block}}
#mx .tx{display:contents}
'''
V2_HTML = '''<section class="band" id="benefits">
  <div class="wrap" id="mx">
    <div class="sh"><h2></h2><p></p></div>
    <div class="mxg"></div>
  </div>
</section>'''
V2_JS = r'''
function mxR(l){const d=MXD[l],s=document.getElementById('mx');if(!s)return;
 s.querySelector('h2').textContent=d.h;s.querySelector('.sh p').textContent=d.p2;
 const cards=[1,2,3,4].map(i=>{const p=d.pr[i];return `<article class="mxs rv" style="--c:${MXC[i]};--d:${(i-1)*.09}s" data-k="${MXK[i]}" role="link" tabindex="0" aria-label="${d.d[i][0]} — ${mxCase(i,l)}"><div class="top"><span class="ico">${mxIco(i)}</span><h3>${d.d[i][0]}</h3></div><p>${d.d[i][1]}</p>
 <div class="pf"><b data-n="${p[0]}">${p[0]}</b><span>${p[1]}</span><small>${p[2]}</small></div><small class="exc">${mxCase(i,l)}</small><i class="rg"></i></article>`}).join('');
 const tr=`<article class="mxs mxp rv" style="--c:${MXC[0]};--d:.36s"><div class="hd"><span class="ico">${mxIco(0)}</span><h3>${d.d[0][0]}</h3><p>${d.d[0][1]}</p></div>
 <div class="hw">${d.how} · ${d.n5}</div><div class="tr"><i class="ln"></i><i class="fl"></i><i class="dt"></i>${d.st.map((x,i)=>`<div class="ts" style="--k:${CC[i]}"><span class="n">${i+1}</span><div><b>${x[0]}</b><small>${x[1]}</small></div></div>`).join('')}</div></article>`;
 s.querySelector('.mxg').innerHTML=cards+tr;mxTrack();mxCount();}
/* count-up of the big numbers when a card comes into view */
function mxCount(){const B=[...document.querySelectorAll('#mx .pf b')];
 const run=b=>{const m=b.dataset.n.match(/^(\D*)(\d+)(.*)$/);if(!m||RM){b.textContent=b.dataset.n;return}const to=+m[2],t0=performance.now();
  (function f(now){const k=Math.min(1,(now-t0)/1300),e=1-Math.pow(1-k,3);b.textContent=m[1]+Math.round(to*e)+m[3];if(k<1)requestAnimationFrame(f)})(t0)};
 if(!window.IntersectionObserver){B.forEach(run);return}
 const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){io.unobserve(e.target);setTimeout(()=>run(e.target),250)}}),{threshold:.6});
 B.forEach(b=>{if(b._done){return}b._done=1;const m=b.dataset.n.match(/^(\D*)(\d+)(.*)$/);if(m&&!RM)b.textContent=m[1]+'0'+m[3];io.observe(b)})}
/* «Як я працюю»: a light runs along the 5 steps, each step lights up as it passes, then a short pause and again */
let mxTr=null;
function mxTrack(){const t=document.querySelector('#mx .tr');if(!t)return;const S=[...t.querySelectorAll('.ts')],ln=t.querySelector('.ln'),fl=t.querySelector('.fl'),dt=t.querySelector('.dt');
 let P=[];const geo=()=>{const r=t.getBoundingClientRect();P=S.map(s=>{const n=s.querySelector('.n').getBoundingClientRect();return[n.left+n.width/2-r.left,n.top+n.height/2-r.top]});
  const v=Math.abs(P[4][1]-P[0][1])>Math.abs(P[4][0]-P[0][0]);t._v=v;const [a,b]=[P[0],P[4]];
  Object.assign(ln.style,v?{left:a[0]-1+'px',top:a[1]+'px',width:'2px',height:b[1]-a[1]+'px'}:{left:a[0]+'px',top:a[1]-1+'px',height:'2px',width:b[0]-a[0]+'px'});
  Object.assign(fl.style,v?{left:a[0]-1+'px',top:a[1]+'px',width:'2px'}:{left:a[0]+'px',top:a[1]-1+'px',height:'2px'});
  fl.style.background=v?'linear-gradient(180deg,#ff2e7e,#c45aa8,#22c3e6,#2ec7b3,#2ee59d)':''};
 geo();if(window.ResizeObserver)new ResizeObserver(geo).observe(t);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(geo);
 let vis=true,t0=performance.now();if(window.IntersectionObserver)new IntersectionObserver(e=>{vis=e[e.length-1].isIntersecting;if(vis&&!t._st){t._st=1;t0=performance.now()}},{threshold:.3}).observe(t);
 const SEG=1.5,HOLD=2.2,T=4*SEG+HOLD+.8;
 const draw=x=>{/* x = position 0..4 along the steps */const k=Math.min(3,Math.floor(x)),f=x-k,a=P[k],b=P[k+1]||P[4];const px=a[0]+(b[0]-a[0])*f,py=a[1]+(b[1]-a[1])*f;
  dt.style.left=px+'px';dt.style.top=py+'px';dt.style.setProperty('--dc',CC[Math.min(4,Math.round(x))]);
  if(t._v)fl.style.height=Math.max(0,py-P[0][1])+'px';else fl.style.width=Math.max(0,px-P[0][0])+'px';
  S.forEach((s,i)=>{s.classList.toggle('on',x>=i-.02);s.classList.toggle('cur',Math.abs(x-i)<.35)})};
 if(RM){draw(4);return}
 if(mxTr)cancelAnimationFrame(mxTr);
 (function loop(now){mxTr=requestAnimationFrame(loop);if(!vis||!P.length)return;const tt=Math.max(0,(now-t0)/1000)%T;
  let x=tt<4*SEG?ez(tt/(4*SEG))*4:4;dt.style.opacity=tt>4*SEG+HOLD?Math.max(0,1-(tt-4*SEG-HOLD)/.8):1;
  if(tt>4*SEG+HOLD){const q=(tt-4*SEG-HOLD)/.8;S.forEach(s=>s.classList.remove('cur'));fl.style.opacity=1-q;S.forEach(s=>s.classList.toggle('on',q<.5))}else{fl.style.opacity=1;draw(x)}})(performance.now());
}
'''

# ---------------------------------------------------------------- variant 3
V3_CSS = r'''
#mx .mxt{display:grid;grid-template-columns:minmax(0,.92fr) minmax(0,1.08fr);gap:18px;align-items:stretch}
#mx .tabs{display:flex;flex-direction:column;gap:10px}
#mx .tb{--c:#fff;position:relative;display:grid;grid-template-columns:auto minmax(0,1fr);column-gap:14px;align-items:center;padding:14px 18px;border-radius:18px;border:1px solid var(--line);background:linear-gradient(160deg,rgba(255,255,255,.03),rgba(10,13,19,.8));cursor:pointer;overflow:hidden;
 transition:border-color .4s,background .4s,box-shadow .5s,transform .5s cubic-bezier(.22,.61,.36,1);outline:none}
#mx .tb .ico{width:42px;height:42px;border-radius:12px;opacity:.55;filter:saturate(.6);transition:opacity .4s,filter .4s,transform .5s,box-shadow .5s;box-shadow:none}
#mx .tb .ico svg{width:21px;height:21px}
#mx .tb h3{font-size:clamp(15px,1.35vw,17px);color:#aeb5c1;transition:color .4s}
#mx .tb .ds{grid-column:2;display:grid;grid-template-rows:0fr;opacity:0;transition:grid-template-rows .5s cubic-bezier(.2,.7,.2,1),opacity .4s}
#mx .tb .ds>div{overflow:hidden;min-height:0}
#mx .tb .ds p{padding-top:8px;font-size:14.5px}
#mx .tb .ds a{display:inline-block;margin-top:10px;color:var(--mut);font-size:12.5px;text-decoration:none}
#mx .tb .ds a::after{content:" →";color:var(--c)}
#mx .tb .ds a:hover{color:#eef1f5}
#mx .tb .pg{position:absolute;left:0;bottom:0;height:2px;width:0;background:var(--c);box-shadow:0 0 10px var(--c);opacity:0}
#mx .tb.act{border-color:color-mix(in srgb,var(--c) 50%,transparent);background:linear-gradient(160deg,color-mix(in srgb,var(--c) 9%,transparent),rgba(10,13,19,.85));box-shadow:0 16px 44px -26px var(--c)}
#mx .tb.act .ico{opacity:1;filter:none;box-shadow:0 0 22px -6px var(--c)}
#mx .tb.act h3{color:var(--c)}
#mx .tb.act .ds{grid-template-rows:1fr;opacity:1}
#mx .tb.act .pg{opacity:.9}
@media(hover:hover) and (pointer:fine){#mx .tb:not(.act):hover{transform:translateX(4px);border-color:rgba(255,255,255,.18)}#mx .tb:not(.act):hover .ico{opacity:.85}}
#mx .tb:focus-visible{box-shadow:0 0 0 2px var(--c)}
#mx .pnl{--c:#ff2e7e;position:relative;display:flex;flex-direction:column;gap:22px;padding:28px 30px;border-radius:24px;border:1px solid var(--line);overflow:hidden;
 background:radial-gradient(420px 300px at 100% 0,color-mix(in srgb,var(--c) 24%,transparent),transparent 70%),radial-gradient(380px 300px at 0 100%,rgba(34,195,230,.14),transparent 70%),#08090e;transition:background .8s}
#mx .pnl::after{content:"";position:absolute;inset:0;pointer-events:none;background-image:linear-gradient(rgba(255,255,255,.025) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.025) 1px,transparent 1px);background-size:24px 24px}
#mx .pnl>*{position:relative;z-index:1}
#mx .pk{font:700 12px/1.4 'IBM Plex Mono',monospace;letter-spacing:.16em;text-transform:uppercase;color:#8c94a3}
#mx .pk span{color:var(--c);transition:color .6s}
#mx .sp{position:relative;display:grid;grid-template-columns:repeat(5,minmax(0,1fr))}
#mx .sp .ln,#mx .sp .fl{position:absolute;left:10%;right:10%;top:19px;height:2px;border-radius:2px;background:rgba(255,255,255,.1)}
#mx .sp .fl{right:auto;width:0;background:linear-gradient(90deg,#ff2e7e,#c45aa8,#22c3e6,#2ec7b3,#2ee59d);background-size:var(--bw,100%) 100%;box-shadow:0 0 12px rgba(34,195,230,.45)}
#mx .sn{position:relative;display:flex;flex-direction:column;align-items:center;gap:8px}
#mx .sn i{display:grid;place-items:center;width:40px;height:40px;border-radius:50%;border:2px solid rgba(255,255,255,.18);background:#0b0f15;color:rgba(255,255,255,.3);font:700 16px Unbounded,sans-serif;font-style:normal;transition:border-color .3s,color .3s,box-shadow .3s}
#mx .sn span{font:700 12.5px/1.2 'IBM Plex Mono',monospace;color:#7d8594;transition:color .3s;text-align:center}
#mx .sn.on i{border-color:var(--k);color:var(--k);box-shadow:0 0 16px -4px var(--k)}
#mx .sn.on span{color:#d8dde5}
#mx .sn.cur i{box-shadow:0 0 0 6px color-mix(in srgb,var(--k) 18%,transparent),0 0 26px -2px var(--k)}
#mx .cu{flex:1;display:flex;flex-direction:column;justify-content:center;min-height:90px}
#mx .cu b{display:block;font:700 clamp(20px,2.2vw,28px)/1.2 Unbounded,sans-serif;color:#eef1f5}
#mx .cu small{display:block;margin-top:8px;color:#b3bac6;font-size:16px}
#mx .bx{padding:18px 20px;border-radius:18px;border:1px solid rgba(255,46,126,.28);background:linear-gradient(90deg,rgba(255,46,126,.07),rgba(255,255,255,.015));transition:border-color .6s,background .6s,box-shadow .6s}
#mx .bx.af{border-color:rgba(46,229,157,.4);background:linear-gradient(90deg,rgba(46,229,157,.08),rgba(255,255,255,.015));box-shadow:0 0 34px -12px rgba(46,229,157,.5)}
#mx .bx .row{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
#mx .tg{position:relative;display:flex;width:150px;height:32px;border-radius:18px;border:1px solid rgba(255,255,255,.12);background:rgba(255,255,255,.04);font:700 11.5px/30px 'IBM Plex Mono',monospace;letter-spacing:.12em}
#mx .tg span{position:relative;z-index:1;flex:1;text-align:center;color:#8c94a3;transition:color .5s}
#mx .tg .k{position:absolute;top:2px;left:2px;width:73px;height:26px;border-radius:14px;border:1.5px solid #ff2e7e;background:rgba(255,46,126,.14);transition:left .6s cubic-bezier(.22,.61,.36,1),border-color .6s,background .6s}
#mx .bx .t0{color:#ff5a96}#mx .bx.af .t0{color:#8c94a3}#mx .bx.af .t1{color:#4df0ab}#mx .bx.af .tg .k{left:73px;border-color:#2ee59d;background:rgba(46,229,157,.13)}
#mx .vv{display:flex;align-items:baseline;gap:12px;font:700 clamp(28px,3.2vw,40px)/1.1 Unbounded,sans-serif;white-space:nowrap}
#mx .vv .vb{color:#ff2e7e;transition:color .6s,opacity .6s}
#mx .vv .ar{color:#5d6472;font-size:.6em;opacity:0;transition:opacity .5s}
#mx .vv .va{background:linear-gradient(90deg,#22c3e6,#2ee59d);-webkit-background-clip:text;background-clip:text;color:transparent;opacity:0;transform:translateY(10px);transition:opacity .6s,transform .6s cubic-bezier(.22,.61,.36,1)}
#mx .bx.af .vb{color:#8c94a3;opacity:.7}#mx .bx.af .ar{opacity:1}#mx .bx.af .va{opacity:1;transform:none}
#mx .bx .lb2{margin-top:6px;color:#c9d0da;font-size:14.5px}
#mx .bx .bar{position:relative;margin-top:14px;height:8px;border-radius:5px;background:rgba(255,255,255,.08);overflow:hidden}
#mx .bx .bar i{position:absolute;left:0;top:0;bottom:0;border-radius:5px;background:#ff2e7e;transition:width 1.1s cubic-bezier(.22,.61,.36,1),background .6s}
#mx .bx.af .bar i{background:linear-gradient(90deg,#22c3e6,#2ee59d)}
#mx .fade{transition:opacity .35s}#mx .pnl.sw .fade{opacity:0}
@media(max-width:900px){#mx .mxt{grid-template-columns:minmax(0,1fr)}#mx .pnl{order:-1}}
/* «Що ви отримуєте» is gone: the «Роботи» header takes its place under the avatar */
#cases{padding-top:clamp(22px,3vw,40px)!important}
#cases .sh{flex-direction:column;align-items:flex-start;padding-right:calc(var(--av,400px) + 40px);margin-bottom:72px}
@media(max-width:1280px){#cases .sh{padding-right:360px;margin-bottom:40px}}
@media(max-width:1060px){#cases .sh{padding-right:290px;margin-bottom:32px}}
@media(max-width:860px){#cases .sh{padding-right:0}}
@media(max-width:560px){#mx .pnl{padding:22px 18px;gap:18px}#mx .sn span{font-size:10.5px}#mx .sn i{width:34px;height:34px;font-size:14px}#mx .sp .ln,#mx .sp .fl{top:16px}
 #mx .tb{padding:13px 14px}#mx .vv{font-size:28px}#mx .bx .tg{order:-1}}
'''
V3_HTML = '''<section class="band" id="mx">
  <div class="wrap">
    <div class="sh"><h2></h2><p></p></div>
    <div class="mxt rv"></div>
  </div>
</section>'''
V3_JS = r'''
let mxS={i:0,t0:0,lock:false,vis:false,raf:0};
function mxR(l){const d=MXD[l],s=document.getElementById('mx');if(!s)return;s._l=l;
 s.querySelector('h2').textContent=d.h;s.querySelector('.sh p').textContent=d.p3;
 const tabs=d.d.map((x,i)=>`<div class="tb" role="tab" tabindex="0" aria-selected="false" style="--c:${MXC[i]}" ${MXK[i]?`data-k="${MXK[i]}"`:''}><span class="ico">${mxIco(i)}</span><h3>${x[0]}</h3>
  <div class="ds"><div><p>${x[1]}</p>${MXK[i]?`<a href="#${MXK[i]}">${mxCase(i,l)}</a>`:''}</div></div><i class="pg"></i></div>`).join('');
 const pnl=`<div class="pnl" aria-live="polite"><div class="pk fade">${d.how} · <span></span></div>
  <div class="sp"><i class="ln"></i><i class="fl"></i>${CYX[l].lb.map((x,i)=>`<div class="sn" style="--k:${CC[i]}"><i>${i+1}</i><span>${x}</span></div>`).join('')}</div>
  <div class="cu"><b></b><small></small></div>
  <div class="bx fade"><div class="row"><div class="vv"><span class="vb"></span><span class="ar">→</span><span class="va"></span></div><div class="tg"><i class="k"></i><span class="t0">${d.bf}</span><span class="t1">${d.af}</span></div></div><div class="lb2"></div><div class="bar"><i></i></div></div></div>`;
 s.querySelector('.mxt').innerHTML=`<div class="tabs" role="tablist">${tabs}</div>`+pnl;
 const T=[...s.querySelectorAll('.tb')];
 T.forEach((t,i)=>{t.addEventListener('mouseenter',()=>{if(matchMedia('(hover:hover) and (pointer:fine)').matches){mxS.lock=true;if(mxS.i!==i)mxSel(i)}});
  t.addEventListener('click',e=>{if(e.target.closest('a'))return;mxS.lock=matchMedia('(hover:hover) and (pointer:fine)').matches;if(mxS.i!==i)mxSel(i)});
  t.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();mxSel(i)}});});
 s.querySelector('.tabs').addEventListener('mouseleave',()=>{mxS.lock=false});
 if(!s._io&&window.IntersectionObserver){s._io=new IntersectionObserver(e=>{const x=e[e.length-1];mxS.vis=x.isIntersecting;if(x.isIntersecting&&!mxS.st){mxS.st=1;mxS.t0=performance.now()}},{threshold:.25});s._io.observe(s.querySelector('.mxt'))}
 else if(!window.IntersectionObserver)mxS.vis=true;
 mxSel(mxS.i,true);
 if(!mxS.raf)(function loop(now){mxS.raf=requestAnimationFrame(loop);mxDraw(now)})(performance.now());
}
const MS=.95,MR=4*MS,MEND=MR+3.6;  /* each step ~1 s, at «результат» Було → Стало, then a pause and the next area */
function mxSel(i,first){const s=document.getElementById('mx'),d=MXD[s._l],p=s.querySelector('.pnl');mxS.i=i;mxS.t0=performance.now();mxS._k=-1;mxS._af=null;
 s.querySelectorAll('.tb').forEach((t,k)=>{t.classList.toggle('act',k===i);t.setAttribute('aria-selected',k===i);t.querySelector('.pg').style.width='0'});
 const put=()=>{p.style.setProperty('--c',MXC[i]);p.querySelector('.pk span').textContent=d.d[i][0];const b=d.ba[i];
  p.querySelector('.vb').textContent=b[0];p.querySelector('.va').textContent=b[1];p.querySelector('.lb2').textContent=b[2];
  const bx=p.querySelector('.bx');bx.classList.remove('af');const bi=bx.querySelector('.bar i');bi.style.transition='none';bi.style.width=b[3]+'%';bi.offsetWidth;bi.style.transition='';p.classList.remove('sw')};
 if(first)put();else{p.classList.add('sw');clearTimeout(mxS.to);mxS.to=setTimeout(put,330)}}
function mxDraw(now){const s=document.getElementById('mx');if(!s||!s._l)return;const p=s.querySelector('.pnl');if(!p)return;const d=MXD[s._l],cy=CYX[s._l];
 if(!mxS.vis&&!RM){if(mxS.last)mxS.t0+=now-mxS.last;mxS.last=now;return}mxS.last=now;let t=Math.max(0,(now-mxS.t0)/1000);if(RM)t=MR+1;
 const step=Math.min(4,Math.floor(t/MS)),lt=t-step*MS;
 if(mxS._k!==step){mxS._k=step;const b=p.querySelector('.cu b'),sm=p.querySelector('.cu small');b.textContent=cy.st[step][0];sm.textContent=cy.st[step][1];b.style.color=CC[step]}
 p.querySelectorAll('.sn').forEach((n,k)=>{n.classList.toggle('on',k<=step);n.classList.toggle('cur',k===step)});
 const fl=p.querySelector('.fl'),q=Math.min(1,(step+Math.min(1,lt/.7)*(step<4?1:0))/4);const e=ez(q);fl.style.width=80*e+'%';fl.style.setProperty('--bw',(100/Math.max(e,.01))+'%');
 const af=t>=MR+.15;if(mxS._af!==af){mxS._af=af;const bx=p.querySelector('.bx');bx.classList.toggle('af',af);bx.querySelector('.bar i').style.width=d.ba[mxS.i][af?4:3]+'%'}
 const tb=s.querySelectorAll('.tb')[mxS.i];if(tb)tb.querySelector('.pg').style.width=mxS.lock||RM?'0':Math.min(100,100*t/MEND)+'%';
 if(t>=MEND&&!RM){if(mxS.lock){mxS.t0=now-(MR+.2)*1000;return}mxSel((mxS.i+1)%5)}}
'''

VARIANTS = {
    1: (V1_CSS, V1_HTML, V1_JS, 'process', False),
    2: (V2_CSS, V2_HTML, V2_JS, 'benefits', True),
    3: (V3_CSS, V3_HTML, V3_JS, 'process', True),
}

for n, (css, html, js, where, drop_benefits) in VARIANTS.items():
    s = SRC
    s = s.replace('<head>', '<head>\n<meta name="robots" content="noindex, nofollow">', 1)
    block = f'<style>/* ===== MERGE LAB {n} ===== */{COMMON_CSS}{css}</style>\n{html}'
    # remove «Ключова експертиза»
    a, b = cut_section(s, 'expertise'); s = a + b
    # remove «Як я працюю» (put the merged block there for variants 1 and 3)
    a, b = cut_section(s, 'process'); s = a + (block if where == 'process' else '') + b
    if drop_benefits:
        a, b = cut_section(s, 'benefits'); s = a + (block if where == 'benefits' else '') + b
    # override wkR after the original one
    key = "addEventListener('resize',()=>requestAnimationFrame(wkFix));"
    i = s.find(key); assert i >= 0
    j = s.find('</script>', i) + len('</script>')
    s = s[:j] + f'\n<script>{DATA}{js}</script>' + s[j:]
    # card spotlight from the site FX also on the new cards
    s = s.replace('href="#process"', 'href="#mx"')
    s = s.replace("const S_SEL='#contact .ct,", "const S_SEL='#mx .mxs, #contact .ct,", 1)
    # small switch between the 3 variants
    lab = ('<div id="mxlab"><span>Тест · варіант</span>' + ''.join(
        f'<a href="merge-lab-{k}.html" class="{"on" if k == n else ""}" onclick="this.href+=location.search">{k}</a>' for k in (1, 2, 3, 4)) + '</div><script>try{document.querySelector("#mxlab span").textContent=MXD[document.documentElement.lang==="en"?"en":"ua"].lab}catch(e){}</script>')
    s = s.replace('</body>', lab + '\n</body>', 1)
    (R / f'merge-lab-{n}.html').write_text(s, encoding='utf-8')
    print('merge-lab-%d.html' % n, len(s))
