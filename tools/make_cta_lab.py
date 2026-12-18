"""Build cta-lab.html (noindex): index.html with 4 variants of the Telegram button in the contact card «Автоматизуймо ваш процес».
Switch: panel bottom-left or ?v=1..4 (choice kept in localStorage 'ctav'). Run from repo root: python3 tools/make_cta_lab.py"""
import pathlib, re
R = pathlib.Path(__file__).resolve().parent.parent
s = (R / 'index.html').read_text(encoding='utf-8')
PLANE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M21.5 3.6 2.9 10.8c-1.3.5-1.3 1.2-.2 1.5l4.8 1.5 1.8 5.6c.2.6.4.8.9.8.4 0 .6-.2.9-.4l2.3-2.2 4.7 3.5c.9.5 1.5.2 1.7-.8l3.1-14.6c.3-1.3-.5-1.8-1.4-1.5zM9.4 14.6l-.4 3.5-1.2-3.9L18.5 7.6 9.4 14.6z"/></svg>'
LB = '<span class="lb" data-en="Message on Telegram">Написати в Telegram</span>'
HREF = 'https://t.me/hi_write_to_me'
BTNS = (f'<a class="btn ctb c1" href="{HREF}">{PLANE}{LB}</a>'
        f'<a class="btn ctb c2" href="{HREF}">{PLANE}{LB}<i class="ar" aria-hidden="true">→</i></a>'
        f'<a class="btn ctb c3" href="{HREF}"><b class="ring" aria-hidden="true"></b>{PLANE}<span class="lb tx" data-en="Message on Telegram">Написати в Telegram</span></a>'
        f'<a class="btn ctb c4" href="{HREF}"><span class="pr" aria-hidden="true">&gt;</span><span class="lb" data-en="message_on_telegram">написати_в_telegram</span><span class="cr" aria-hidden="true"></span></a>')
CSS = r'''<style>
/* ===== CTA LAB: 4 variants of the final Telegram button ===== */
.cl .ctb{display:none}
body.cv1 .cl .c1,body.cv2 .cl .c2,body.cv3 .cl .c3,body.cv4 .cl .c4{display:inline-flex}
.cl .ctb{min-height:60px;padding:0 34px;gap:11px;font-family:Unbounded,Manrope,sans-serif;font-weight:600;font-size:14px;letter-spacing:.07em;text-transform:uppercase}
.cl .ctb svg{width:20px;height:20px;flex:none;margin-left:-4px}
/* 1 — as in the hero: glass, turns blue, contour and light follow the pointer, the plane lifts */
.cl .c1{background:rgba(255,255,255,.03);--hl:#8fe9ff;--sp:rgba(34,195,230,.24)}
.cl .c1 svg{color:#5fd3f3;transition:transform .8s cubic-bezier(.22,.61,.36,1)}
.cl .c1:hover,.cl .c1:focus-visible{border-color:rgba(34,195,230,.55);background:rgba(34,195,230,.09);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);
 box-shadow:0 0 0 3px rgba(34,195,230,.14),0 14px 40px -12px rgba(34,195,230,.7),0 0 26px rgba(34,195,230,.22)}
.cl .c1:hover svg,.cl .c1:focus-visible svg{transform:translate(2px,-2px) rotate(-10deg)}
/* 2 — «Переливання»: the site colours flow through the whole button, dark text, a soft breathing halo */
.cl .c2{border:0;color:#07090d;background:linear-gradient(90deg,#ff2e7e 0%,#a35bd6 17%,#22c3e6 34%,#2ee59d 52%,#22c3e6 70%,#a35bd6 85%,#ff2e7e 100%);background-size:250% 100%;
 animation:bflow 9s linear infinite,ctbr 4s ease-in-out infinite;transition:transform .7s cubic-bezier(.22,.61,.36,1),filter .7s ease}
.cl .c2 .ar{font-style:normal;transition:transform .7s cubic-bezier(.22,.61,.36,1)}
.cl .c2:hover,.cl .c2:focus-visible{transform:translateY(-3px) scale(1.04);filter:brightness(1.08) saturate(1.15)}
.cl .c2:hover .ar{transform:translateX(5px)}
@keyframes ctbr{0%,100%{box-shadow:0 10px 36px -12px rgba(255,46,126,.55),0 0 0 0 rgba(34,195,230,0)}50%{box-shadow:0 14px 48px -10px rgba(34,195,230,.75),0 0 0 7px rgba(46,229,157,.08)}}
/* 3 — «Неоновий контур»: dark glass, a light runs around the outline in the site colours, the letters shimmer; hover fills with colour light */
@property --ca{syntax:'<angle>';initial-value:0deg;inherits:false}
.cl .c3{position:relative;isolation:isolate;border:0;background:rgba(10,13,19,.9);transition:transform .7s cubic-bezier(.22,.61,.36,1),box-shadow .7s ease}
.cl .c3 .ring{position:absolute;inset:0;border-radius:inherit;padding:1.6px;pointer-events:none;z-index:-1;
 background:conic-gradient(from var(--ca),#ff2e7e,#a35bd6,#22c3e6,#2ee59d,#22c3e6,#a35bd6,#ff2e7e);animation:ctspin 5s linear infinite;
 -webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0)}
.cl .c3::after{content:"";position:absolute;inset:-6px;border-radius:inherit;z-index:-2;background:conic-gradient(from var(--ca),#ff2e7e,#a35bd6,#22c3e6,#2ee59d,#22c3e6,#a35bd6,#ff2e7e);
 filter:blur(16px);opacity:.28;animation:ctspin 5s linear infinite;transition:opacity .7s ease}
.cl .c3 svg{color:#8fe9ff}
.cl .c3 .tx{background:linear-gradient(90deg,#ff7aa8,#c9a2ff,#8fe9ff,#7dffc0,#8fe9ff,#c9a2ff,#ff7aa8);background-size:250% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-fill-color:transparent;animation:bflow 9s linear infinite}
.cl .c3:hover,.cl .c3:focus-visible{transform:translateY(-3px) scale(1.03)}
.cl .c3:hover::after,.cl .c3:focus-visible::after{opacity:.6}
@keyframes ctspin{to{--ca:360deg}}
/* 4 — «Термінал»: black screen, mint mono text with a blinking block, like the footer monitor; hover — brighter glow and a scan line */
.cl .c4{position:relative;overflow:hidden;border:1px solid rgba(46,229,157,.45);border-radius:14px;background:radial-gradient(130% 150% at 50% 40%,#03120b,#010503 70%);
 color:#bfffee;font-family:"IBM Plex Mono",ui-monospace,Menlo,Consolas,monospace;font-weight:600;font-size:16px;letter-spacing:.02em;text-transform:none;text-shadow:0 0 8px rgba(46,229,157,.7);
 box-shadow:0 0 0 4px #0b0e12,0 0 26px rgba(46,229,157,.14);transition:transform .7s cubic-bezier(.22,.61,.36,1),box-shadow .7s ease,border-color .7s ease}
.cl .c4 .pr{color:#2ee59d;margin-right:-2px}
.cl .c4 .cr{display:inline-block;width:10px;height:19px;margin-left:-4px;border-radius:2px;background:#bfffee;box-shadow:0 0 8px #2ee59d;animation:ctblink 1.05s steps(1,end) infinite}
.cl .c4::after{content:"";position:absolute;left:0;right:0;top:-40%;height:40%;pointer-events:none;background:linear-gradient(180deg,transparent,rgba(46,229,157,.16),transparent);opacity:0}
.cl .c4:hover,.cl .c4:focus-visible{transform:translateY(-3px) scale(1.03);border-color:rgba(46,229,157,.8);box-shadow:0 0 0 4px #0b0e12,0 0 0 5px rgba(46,229,157,.25),0 0 40px rgba(46,229,157,.35)}
.cl .c4:hover::after{opacity:1;animation:ctscan 1.8s linear infinite}
.cl .c4:hover .cr{animation:none}
@keyframes ctblink{50%{opacity:0}}
@keyframes ctscan{to{top:110%}}
@media(prefers-reduced-motion:reduce){.cl .ctb,.cl .ctb *,.cl .c3::after{animation:none!important}}
/* switch panel */
#ctl{position:fixed;left:16px;bottom:16px;z-index:10000;display:flex;gap:6px;align-items:center;padding:8px 10px;border-radius:16px;border:1px solid rgba(255,255,255,.12);background:rgba(10,13,19,.94);backdrop-filter:blur(12px);font:600 12px Manrope,sans-serif;color:#b9c0cc}
#ctl button{border:1px solid rgba(255,255,255,.14);background:rgba(255,255,255,.05);color:#eef1f5;border-radius:10px;padding:7px 10px;font:600 12px Manrope,sans-serif;cursor:pointer}
#ctl button[aria-pressed=true]{border-color:#2ee59d;color:#2ee59d;background:rgba(46,229,157,.1)}
</style>
'''
JS = r'''<div id="ctl"><span>Кнопка:</span><button data-v="1">1 · як у шапці</button><button data-v="2">2 · переливання</button><button data-v="3">3 · неоновий контур</button><button data-v="4">4 · термінал</button></div>
<script>
(()=>{const B=document.body,q=new URLSearchParams(location.search).get('v');let v=+(q||localStorage.getItem('ctav')||1);if(!(v>=1&&v<=4))v=1;
const set=n=>{v=n;[1,2,3,4].forEach(k=>B.classList.toggle('cv'+k,k===n));document.querySelectorAll('#ctl button').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.v===n));try{localStorage.setItem('ctav',n)}catch(e){}};
document.getElementById('ctl').addEventListener('click',e=>{const b=e.target.closest('button');if(b){set(+b.dataset.v);document.getElementById('contact').scrollIntoView({behavior:'smooth',block:'center'})}});set(v);
/* variant 1 gets the hero buttons' pointer light, contour and calm tilt */
const fine=matchMedia('(hover:hover) and (pointer:fine)').matches,calm=matchMedia('(prefers-reduced-motion:reduce)').matches,b=document.querySelector('.cl .c1');
b.classList.add('hb');const sp=document.createElement('span');sp.className='hsp';sp.setAttribute('aria-hidden','true');b.prepend(sp);if(!fine)return;
b.addEventListener('pointermove',e=>{const r=b.getBoundingClientRect(),x=(e.clientX-r.left)/r.width,y=(e.clientY-r.top)/r.height;
 b.style.setProperty('--mx',(x*100).toFixed(1)+'%');b.style.setProperty('--my',(y*100).toFixed(1)+'%');if(calm)return;
 b.style.setProperty('--dx',((x-.5)*2).toFixed(3));b.style.setProperty('--dy',((y-.5)*2).toFixed(3));b.classList.add('hbt');
 b.style.transform=`perspective(520px) translateY(-3px) scale(1.04) rotateX(${((.5-y)*14).toFixed(2)}deg) rotateY(${((x-.5)*10).toFixed(2)}deg)`});
b.addEventListener('pointerleave',()=>{b.classList.remove('hbt');b.style.transform='';b.style.removeProperty('--dx');b.style.removeProperty('--dy')})})();
</script>
'''
s, n = re.subn(r'<div class="cl"><a class="btn (?:tgb|tgn)".*?</a></div>', '<div class="cl">' + BTNS + '</div>', s, flags=re.S)
assert n == 1
assert s.count('<title>AI Automator Portfolio</title>') == 1 and s.count('</body>') == 1
s = s.replace('<title>AI Automator Portfolio</title>', '<title>CTA LAB · AI Automator</title>\n<meta name="robots" content="noindex, nofollow">')
s = s.replace('</body>', CSS + JS + '</body>')
(R / 'cta-lab.html').write_text(s, encoding='utf-8')
print('cta-lab.html', len(s))
