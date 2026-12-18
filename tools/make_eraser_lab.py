"""Build eraser-lab.html (noindex): index.html + the contact Telegram button works as an eraser.
Hold the button ~0.4 s → the button itself lifts off and follows the cursor; drag with the mouse button held and the button rubs the page out
(under it: dark grid and «НАПИШІТЬ МЕНІ / LET'S TALK» + @hi_write_to_me); let go → the button flashes and opens Telegram (t.me/hi_write_to_me).
Run from repo root: python3 tools/make_eraser_lab.py"""
import pathlib
R = pathlib.Path(__file__).resolve().parent.parent
s = (R / 'index.html').read_text(encoding='utf-8')
ADD = r'''<style>
/* ===== ERASER LAB: the Telegram button itself is the eraser ===== */
#erc{position:fixed;inset:0;width:100vw;height:100vh;pointer-events:none;z-index:9996;transition:opacity .9s ease}
#erc.back{opacity:0}
#ergh{position:fixed;left:0;top:0;margin:0;pointer-events:none;z-index:10003;display:block;will-change:transform}
#ergh .tgn{transform:none!important;box-shadow:0 0 0 3px rgba(163,91,214,.18),0 18px 50px -10px rgba(163,91,214,.7),0 0 40px rgba(34,195,230,.35)}
#ergh .tgn::after{opacity:.65}
#ergh.go{transition:transform .32s cubic-bezier(.3,.7,.2,1),opacity .32s ease;opacity:0}
.cl .tgn.erz{opacity:0!important;transition:opacity .15s ease}
body.erasing,body.erasing *{cursor:none!important;user-select:none!important;-webkit-user-select:none!important}
body.erasing :is(#fxk2,#fxcv,#fxmx,#fxpill,#fxrab,#fxrdot,#fxlz,#fxcd,#fxwd,#fxsp,.fxk,.fxg){opacity:0!important}
</style>
<script>
(()=>{const btn=document.querySelector('.cl .tgn');if(!btn||!matchMedia('(hover:hover) and (pointer:fine)').matches)return;btn.setAttribute('data-noholdfx','');
const B=document.body,HREF=btn.href,cv=document.createElement('canvas');cv.id='erc';B.appendChild(cv);const X=cv.getContext('2d');
const M=document.createElement('canvas'),MX=M.getContext('2d'),RV=document.createElement('canvas'),RX=RV.getContext('2d');
let W=0,H=0,act=false,down=false,tm=0,x=0,y=0,lx=0,ly=0,ox=0,oy=0,ang=0,eat=0,raf=0,ink=false,sp=[],lastL='',gh=null,bw=0,bh=0;
const rnd=(a,b)=>a+Math.random()*(b-a),PAL=['#ff2e7e','#a35bd6','#22c3e6','#2ee59d','#ffffff'];
function fit(){const d=Math.min(devicePixelRatio||1,2);W=innerWidth;H=innerHeight;for(const c of [cv,M,RV]){c.width=W*d;c.height=H*d}for(const g of [X,MX,RX])g.setTransform(d,0,0,d,0,0);lastL='';ink=false}
function reveal(){const en=document.documentElement.lang==='en',L=en?'en':'ua';if(L===lastL)return;lastL=L;
 RX.fillStyle='#07090d';RX.fillRect(0,0,W,H);RX.strokeStyle='rgba(255,255,255,.04)';RX.lineWidth=1;RX.beginPath();for(let i=0;i<W;i+=48){RX.moveTo(i+.5,0);RX.lineTo(i+.5,H)}for(let j=0;j<H;j+=48){RX.moveTo(0,j+.5);RX.lineTo(W,j+.5)}RX.stroke();
 RX.textAlign='center';RX.textBaseline='middle';RX.font='600 13px "IBM Plex Mono",ui-monospace,monospace';RX.fillStyle='rgba(255,255,255,.16)';for(let k=0;k<40;k++)RX.fillText(en?'escape the routine':'втеча від рутини',rnd(0,W),rnd(0,H));
 const t=en?"LET'S TALK":'НАПИШІТЬ МЕНІ',fs=Math.min(W*.085,118);RX.font=`700 ${fs}px Unbounded,Manrope,sans-serif`;
 const g=RX.createLinearGradient(W*.15,0,W*.85,0);['#ff2e7e','#a35bd6','#22c3e6','#2ee59d'].forEach((c,k)=>g.addColorStop(k/3,c));
 RX.shadowColor='rgba(163,91,214,.7)';RX.shadowBlur=40;RX.fillStyle=g;RX.fillText(t,W/2,H/2-fs*.25);RX.shadowBlur=0;
 RX.font=`600 ${Math.max(16,fs*.26)}px "IBM Plex Mono",ui-monospace,monospace`;RX.fillStyle='#7dffc0';RX.shadowColor='#2ee59d';RX.shadowBlur=14;RX.fillText('Telegram · @hi_write_to_me',W/2,H/2+fs*.65);RX.shadowBlur=0}
/* the button's own footprint rubs the page: rounded stamps along the path, a bit smaller than the button, turned with its tilt */
function rub(ax,ay,bx,by){const w=bw*.9,h=bh*.82,n=Math.max(1,Math.ceil(Math.hypot(bx-ax,by-ay)/6));MX.fillStyle='#000';
 for(let k=1;k<=n;k++){const u=k/n;MX.save();MX.translate(ax+(bx-ax)*u,ay+(by-ay)*u);MX.rotate(ang*Math.PI/180);MX.beginPath();MX.roundRect(-w/2,-h/2,w,h,h/2);MX.fill();MX.restore()}ink=true}
function start(){act=true;if(W!==innerWidth||H!==innerHeight||!ink)fit();cv.classList.remove('back');reveal();
 const r=btn.getBoundingClientRect();bw=r.width;bh=r.height;ox=r.left+r.width/2-x;oy=r.top+r.height/2-y;ang=0;
 gh=document.createElement('div');gh.id='ergh';gh.className='cl';const c=btn.cloneNode(true);c.classList.remove('hbt','erz');c.removeAttribute('style');c.removeAttribute('href');c.querySelectorAll('.hsp').forEach(e=>e.remove());gh.appendChild(c);B.appendChild(gh);
 B.classList.add('erasing');btn.classList.add('erz');lx=x;ly=y;place();loop()}
function place(){gh.style.transform=`translate3d(${(x+ox-bw/2).toFixed(1)}px,${(y+oy-bh/2).toFixed(1)}px,0) rotate(${ang.toFixed(2)}deg) scale(1.04)`}
function end(){act=false;eat=performance.now();const g=gh;gh=null;if(g){g.classList.add('go');g.style.transform+=' scale(1.25)';setTimeout(()=>g.remove(),400)}
 for(let k=0;k<26;k++){const a=rnd(0,6.283),v=rnd(2,6);sp.push({x,y,vx:Math.cos(a)*v,vy:Math.sin(a)*v,a:1,s:rnd(1.5,3.5),c:PAL[Math.random()*PAL.length|0]})}loop();
 setTimeout(()=>{location.href=HREF},280);
 setTimeout(reset,1500)}
function reset(){B.classList.remove('erasing');btn.classList.remove('erz');cv.classList.add('back');setTimeout(()=>{if(!act){MX.clearRect(0,0,W,H);ink=false;X.clearRect(0,0,W,H)}},950)}
function loop(){cancelAnimationFrame(raf);raf=requestAnimationFrame(function f(){
 if(act&&gh){ox*=.82;oy*=.82;const vx=x-lx,d=Math.hypot(x-lx,y-ly);ang+=((Math.max(-14,Math.min(14,vx*.9)))-ang)*.18;
  if(d>1.5){rub(lx,ly,x,y);if(Math.random()<.8)sp.push({x:x+rnd(-bw*.4,bw*.4),y:y+rnd(-bh*.3,bh*.5),vx:rnd(-1.2,1.2)-vx*.05,vy:rnd(-1.4,.3),a:1,s:rnd(1.2,3),c:PAL[Math.random()*PAL.length|0]})}
  lx=x;ly=y;place()}
 X.clearRect(0,0,W,H);if(ink){X.globalCompositeOperation='source-over';X.drawImage(RV,0,0,W,H);X.globalCompositeOperation='destination-in';X.drawImage(M,0,0,W,H);X.globalCompositeOperation='source-over'}
 for(let i=sp.length-1;i>=0;i--){const c=sp[i];c.vy+=.12;c.x+=c.vx;c.y+=c.vy;c.vx*=.97;c.a-=.02;if(c.a<=0){sp.splice(i,1);continue}X.globalAlpha=c.a;X.fillStyle=c.c;X.shadowColor=c.c;X.shadowBlur=8;X.beginPath();X.arc(c.x,c.y,c.s,0,7);X.fill()}
 X.globalAlpha=1;X.shadowBlur=0;if(act||sp.length)raf=requestAnimationFrame(f)})}
addEventListener('pointermove',e=>{if(e.pointerType!=='mouse')return;x=e.clientX;y=e.clientY},{passive:true});
btn.addEventListener('pointerdown',e=>{if(e.pointerType!=='mouse'||e.button!==0)return;down=true;x=e.clientX;y=e.clientY;clearTimeout(tm);tm=setTimeout(()=>{if(down)start()},400)});
btn.addEventListener('dragstart',e=>e.preventDefault());
const up=()=>{down=false;clearTimeout(tm);if(act)end()};addEventListener('pointerup',up);
const cancel=()=>{down=false;clearTimeout(tm);if(act){act=false;if(gh){gh.remove();gh=null}reset()}};addEventListener('pointercancel',cancel);addEventListener('blur',cancel);
document.addEventListener('click',e=>{if(eat&&performance.now()-eat<600){e.preventDefault();e.stopPropagation()}eat=0},true);
/* coming back from Telegram with the Back button: the page is shown as it was left, so clean it up */
addEventListener('pageshow',e=>{if(e.persisted){act=false;down=false;if(gh){gh.remove();gh=null}sp.length=0;B.classList.remove('erasing');btn.classList.remove('erz');cv.classList.remove('back');MX.clearRect(0,0,W,H);ink=false;X.clearRect(0,0,W,H)}});
addEventListener('resize',()=>{if(!act)fit()})})();
</script>
'''
assert s.count('<title>AI Automator Portfolio</title>') == 1 and s.count('</body>') == 1
s = s.replace('<title>AI Automator Portfolio</title>', '<title>ERASER LAB · AI Automator</title>\n<meta name="robots" content="noindex, nofollow">')
s = s.replace('</body>', ADD + '</body>')
(R / 'eraser-lab.html').write_text(s, encoding='utf-8')
print('eraser-lab.html', len(s))
