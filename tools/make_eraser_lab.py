"""Build eraser-lab.html (noindex): index.html + «eraser» on the contact Telegram button.
Hold the button ~0.4 s → it shrinks away and the cursor becomes an eraser; drag with the button held to rub the site out
(under it: dark grid and «НАПИШІТЬ МЕНІ / LET'S TALK» + @hi_write_to_me); let go → the eraser turns back into the button and the site fades back.
Run from repo root: python3 tools/make_eraser_lab.py"""
import pathlib
R = pathlib.Path(__file__).resolve().parent.parent
s = (R / 'index.html').read_text(encoding='utf-8')
ADD = r'''<style>
/* ===== ERASER LAB ===== */
#erc{position:fixed;inset:0;width:100vw;height:100vh;pointer-events:none;z-index:9996;transition:opacity .9s ease}
#erc.back{opacity:0}
#erz{position:fixed;left:0;top:0;width:80px;height:34px;margin:-17px 0 0 -7px;transform-origin:7px 17px;pointer-events:none;z-index:10003;opacity:0;display:flex;
 filter:drop-shadow(0 10px 14px rgba(0,0,0,.55));transition:opacity .25s ease}
#erz.v{opacity:1}
#erz i{flex:0 0 52%;border-radius:9px 0 0 9px;background:linear-gradient(180deg,#ffb0c9 0%,#ff6f9d 55%,#e2507f 100%);box-shadow:inset 0 -5px 0 rgba(120,20,60,.28),inset 0 2px 0 rgba(255,255,255,.45)}
#erz b{flex:1;border-radius:0 8px 8px 0;background:linear-gradient(180deg,#8fe9ff 0%,#22a6f2 50%,#1d4ed8 100%);box-shadow:inset 0 -5px 0 rgba(10,20,80,.3),inset 0 2px 0 rgba(255,255,255,.4);position:relative}
#erz b::after{content:"";position:absolute;left:8px;right:8px;top:50%;height:2px;margin-top:-1px;border-radius:2px;background:rgba(255,255,255,.55)}
.cl .tgn{transition:transform .45s cubic-bezier(.22,.61,.36,1),opacity .35s ease,box-shadow .7s ease}
.cl .tgn.erz{transform:scale(.55) rotate(-8deg)!important;opacity:0}
body.erasing,body.erasing *{cursor:none!important;user-select:none!important;-webkit-user-select:none!important}
body.erasing :is(#fxk2,#fxcv,#fxmx,#fxpill,#fxrab,#fxrdot,#fxlz,#fxcd,#fxwd,#fxsp,.fxk,.fxg){opacity:0!important}
</style>
<script>
(()=>{const btn=document.querySelector('.cl .tgn');if(!btn||!matchMedia('(hover:hover) and (pointer:fine)').matches)return;btn.setAttribute('data-noholdfx','');
const B=document.body,cv=document.createElement('canvas');cv.id='erc';B.appendChild(cv);const X=cv.getContext('2d');
const M=document.createElement('canvas'),MX=M.getContext('2d'),RV=document.createElement('canvas'),RX=RV.getContext('2d');
const er=document.createElement('div');er.id='erz';er.innerHTML='<i></i><b></b>';B.appendChild(er);
let W=0,H=0,act=false,down=false,tm=0,x=0,y=0,lx=0,ly=0,ang=-30,sc=.3,eat=0,raf=0,ink=false,crumbs=[],lastL='';
const rnd=(a,b)=>a+Math.random()*(b-a);
function fit(){const d=Math.min(devicePixelRatio||1,2);W=innerWidth;H=innerHeight;for(const c of [cv,M,RV]){c.width=W*d;c.height=H*d}for(const g of [X,MX,RX])g.setTransform(d,0,0,d,0,0);lastL='';ink=false}
function reveal(){const en=document.documentElement.lang==='en',L=en?'en':'ua';if(L===lastL)return;lastL=L;
 RX.fillStyle='#07090d';RX.fillRect(0,0,W,H);RX.strokeStyle='rgba(255,255,255,.04)';RX.lineWidth=1;RX.beginPath();for(let i=0;i<W;i+=48){RX.moveTo(i+.5,0);RX.lineTo(i+.5,H)}for(let j=0;j<H;j+=48){RX.moveTo(0,j+.5);RX.lineTo(W,j+.5)}RX.stroke();
 const t=en?"LET'S TALK":'НАПИШІТЬ МЕНІ',fs=Math.min(W*.085,118);RX.font=`700 ${fs}px Unbounded,Manrope,sans-serif`;RX.textAlign='center';RX.textBaseline='middle';
 const g=RX.createLinearGradient(W*.15,0,W*.85,0);['#ff2e7e','#a35bd6','#22c3e6','#2ee59d'].forEach((c,k)=>g.addColorStop(k/3,c));
 RX.shadowColor='rgba(163,91,214,.7)';RX.shadowBlur=40;RX.fillStyle=g;RX.fillText(t,W/2,H/2-fs*.25);RX.shadowBlur=0;
 RX.font=`600 ${Math.max(16,fs*.26)}px "IBM Plex Mono",ui-monospace,monospace`;RX.fillStyle='#7dffc0';RX.shadowColor='#2ee59d';RX.shadowBlur=14;RX.fillText('Telegram · @hi_write_to_me',W/2,H/2+fs*.65);RX.shadowBlur=0;
 RX.font='600 13px "IBM Plex Mono",ui-monospace,monospace';RX.fillStyle='rgba(255,255,255,.18)';for(let k=0;k<40;k++)RX.fillText(en?'escape the routine':'втеча від рутини',rnd(0,W),rnd(0,H))}
function rub(ax,ay,bx,by){MX.lineCap='round';MX.lineJoin='round';MX.strokeStyle='#000';MX.lineWidth=44;MX.beginPath();MX.moveTo(ax,ay);MX.lineTo(bx,by);MX.stroke();
 MX.fillStyle='#000';const n=Math.max(1,Math.hypot(bx-ax,by-ay)/10|0);for(let k=0;k<n;k++){const u=k/n,a=rnd(0,6.283),r=rnd(18,26);MX.beginPath();MX.arc(ax+(bx-ax)*u+Math.cos(a)*r,ay+(by-ay)*u+Math.sin(a)*r,rnd(2,6),0,7);MX.fill()}ink=true}
function start(){act=true;if(W!==innerWidth||H!==innerHeight||!ink)fit();cv.classList.remove('back');reveal();sc=.3;B.classList.add('erasing');btn.classList.add('erz');er.classList.add('v');lx=x;ly=y;loop()}
function end(){act=false;eat=performance.now();B.classList.remove('erasing');btn.classList.remove('erz');er.classList.remove('v');cv.classList.add('back');
 setTimeout(()=>{if(!act){MX.clearRect(0,0,W,H);ink=false;X.clearRect(0,0,W,H)}},950)}
function loop(){cancelAnimationFrame(raf);raf=requestAnimationFrame(function f(){
 if(act){sc+=(1-sc)*.2;const vx=x-lx;if(Math.hypot(x-lx,y-ly)>1.5){rub(lx,ly,x,y);if(Math.random()<.7)for(let k=0;k<2;k++)crumbs.push({x:x+rnd(-14,14),y:y+rnd(-6,10),vx:rnd(-1.4,1.4)+vx*.08,vy:rnd(-1.6,.2),a:1,s:rnd(1.5,3.6),c:Math.random()<.75?'#ff8fb3':'#9aa3b2',r:rnd(0,3)})}
  ang+=((-30+Math.max(-16,Math.min(16,vx*1.4)))-ang)*.18;lx=x;ly=y;er.style.transform=`translate3d(${x}px,${y}px,0) rotate(${ang.toFixed(2)}deg) scale(${sc.toFixed(3)})`}
 X.clearRect(0,0,W,H);if(ink){X.globalCompositeOperation='source-over';X.drawImage(RV,0,0,W,H);X.globalCompositeOperation='destination-in';X.drawImage(M,0,0,W,H);X.globalCompositeOperation='source-over'}
 for(let i=crumbs.length-1;i>=0;i--){const c=crumbs[i];c.vy+=.18;c.x+=c.vx;c.y+=c.vy;c.vx*=.98;c.a-=.018;c.r+=.1;if(c.a<=0||c.y>H+10){crumbs.splice(i,1);continue}
  X.save();X.globalAlpha=c.a;X.translate(c.x,c.y);X.rotate(c.r);X.fillStyle=c.c;X.fillRect(-c.s/2,-c.s/3,c.s,c.s*.66);X.restore()}
 if(act||crumbs.length)raf=requestAnimationFrame(f)})}
addEventListener('pointermove',e=>{if(e.pointerType!=='mouse')return;x=e.clientX;y=e.clientY},{passive:true});
btn.addEventListener('pointerdown',e=>{if(e.pointerType!=='mouse'||e.button!==0)return;down=true;x=e.clientX;y=e.clientY;clearTimeout(tm);tm=setTimeout(()=>{if(down)start()},400)});
btn.addEventListener('dragstart',e=>e.preventDefault());
const up=()=>{down=false;clearTimeout(tm);if(act)end()};addEventListener('pointerup',up);addEventListener('pointercancel',up);addEventListener('blur',up);
document.addEventListener('click',e=>{if(eat&&performance.now()-eat<500){e.preventDefault();e.stopPropagation()}eat=0},true);
addEventListener('resize',()=>{if(!act)fit()})})();
</script>
'''
assert s.count('<title>AI Automator Portfolio</title>') == 1 and s.count('</body>') == 1
s = s.replace('<title>AI Automator Portfolio</title>', '<title>ERASER LAB · AI Automator</title>\n<meta name="robots" content="noindex, nofollow">')
s = s.replace('</body>', ADD + '</body>')
(R / 'eraser-lab.html').write_text(s, encoding='utf-8')
print('eraser-lab.html', len(s))
