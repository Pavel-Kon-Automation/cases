"""Build eraser-lab.html (noindex): index.html + the contact Telegram button and the hero avatar work as erasers.
Hold the button ~0.4 s → the button itself lifts off and follows the cursor; drag with the mouse button held and the button rubs the page out
(under it: dark grid and «НАПИШІТЬ МЕНІ / LET'S TALK» + @hi_write_to_me); let go → the button flashes and opens Telegram (t.me/hi_write_to_me).
Run from repo root: python3 tools/make_eraser_lab.py"""
import pathlib
R = pathlib.Path(__file__).resolve().parent.parent
s = (R / 'index.html').read_text(encoding='utf-8')
ADD = r'''<style>
/* ===== ERASER LAB: the Telegram button and the avatar themselves are the eraser ===== */
#erc{position:fixed;inset:0;width:100vw;height:100vh;pointer-events:none;z-index:9996;transition:opacity .9s ease}
#erc.back{opacity:0}
.ergh{position:fixed;left:0;top:0;margin:0;pointer-events:none;z-index:10003;display:block;will-change:transform}
.ergh.cl{display:block!important;width:auto}.ergh.cl .tgn{display:inline-flex;white-space:nowrap}
.ergh .tgn{transform:none!important;box-shadow:0 0 0 3px rgba(163,91,214,.18),0 18px 50px -10px rgba(163,91,214,.7),0 0 40px rgba(34,195,230,.35)}
.ergh .tgn::after{opacity:.65}
.ergh.go{transition:transform .32s cubic-bezier(.3,.7,.2,1),opacity .32s ease;opacity:0}
/* avatar ghost: the photo in a circle, neon light pours out from under it the further it is dragged */
.ergh.av{border-radius:50%}
.ergh.av img{position:relative;z-index:2;display:block;width:100%;height:100%;border-radius:50%;object-fit:cover;object-position:50% 20%;box-shadow:0 18px 40px -14px rgba(0,0,0,.9)}
.ergh.av .ng,.ergh.av .nr{position:absolute;border-radius:50%;pointer-events:none;background:conic-gradient(from var(--ca),#ff2e7e,#a35bd6,#22c3e6,#2ee59d,#22c3e6,#a35bd6,#ff2e7e);animation:ctspin 3s linear infinite}
.ergh.av .ng{inset:-4.5%;z-index:0;filter:blur(9px);opacity:calc(.25 + var(--gl,0)*.6)}
.ergh.av .nr{inset:-2.5%;z-index:1;filter:blur(1.5px);opacity:calc(.45 + var(--gl,0)*.55)}
.cl .tgn.erz,.hero-avatar-frame.erz{opacity:0!important;transition:opacity .15s ease}
body.erasing,body.erasing *{cursor:none!important;user-select:none!important;-webkit-user-select:none!important}
body.erasing :is(#fxk2,#fxcv,#fxmx,#fxpill,#fxrab,#fxrdot,#fxlz,#fxcd,#fxwd,#fxsp,.fxk,.fxg){opacity:0!important}
</style>
<script>
(()=>{if(!matchMedia('(hover:hover) and (pointer:fine)').matches)return;
const btn=document.querySelector('.cl .tgn'),avl=document.querySelector('.hero-tg'),avf=document.querySelector('.hero-avatar-frame');
const B=document.body,cv=document.createElement('canvas');cv.id='erc';B.appendChild(cv);const X=cv.getContext('2d');
const M=document.createElement('canvas'),MX=M.getContext('2d'),RV=document.createElement('canvas'),RX=RV.getContext('2d');
let px=0,py=0,W=0,H=0,act=null,down=null,tm=0,x=0,y=0,lx=0,ly=0,ox=0,oy=0,ang=0,eat=0,raf=0,ink=false,sp=[],lastL='',gh=null,gw=0,gh2=0,moved=0,sz=1;
const rnd=(a,b)=>a+Math.random()*(b-a),PAL=['#ff2e7e','#a35bd6','#22c3e6','#2ee59d','#ffffff'];
function fit(){const d=Math.min(devicePixelRatio||1,2);W=innerWidth;H=innerHeight;for(const c of [cv,M,RV]){c.width=W*d;c.height=H*d}for(const g of [X,MX,RX])g.setTransform(d,0,0,d,0,0);lastL='';ink=false}
function reveal(){const en=document.documentElement.lang==='en',L=en?'en':'ua';if(L===lastL)return;lastL=L;
 RX.fillStyle='#07090d';RX.fillRect(0,0,W,H);RX.strokeStyle='rgba(255,255,255,.04)';RX.lineWidth=1;RX.beginPath();for(let i=0;i<W;i+=48){RX.moveTo(i+.5,0);RX.lineTo(i+.5,H)}for(let j=0;j<H;j+=48){RX.moveTo(0,j+.5);RX.lineTo(W,j+.5)}RX.stroke();
 RX.textAlign='center';RX.textBaseline='middle';RX.font='600 13px "IBM Plex Mono",ui-monospace,monospace';RX.fillStyle='rgba(255,255,255,.16)';for(let k=0;k<40;k++)RX.fillText(en?'escape the routine':'втеча від рутини',rnd(0,W),rnd(0,H));
 const t=en?"LET'S TALK":'НАПИШІТЬ МЕНІ',fs=Math.min(W*.085,118);RX.font=`700 ${fs}px Unbounded,Manrope,sans-serif`;
 const g=RX.createLinearGradient(W*.15,0,W*.85,0);['#ff2e7e','#a35bd6','#22c3e6','#2ee59d'].forEach((c,k)=>g.addColorStop(k/3,c));
 RX.shadowColor='rgba(163,91,214,.7)';RX.shadowBlur=40;RX.fillStyle=g;RX.fillText(t,W/2,H/2-fs*.25);RX.shadowBlur=0;
 RX.font=`600 ${Math.max(16,fs*.26)}px "IBM Plex Mono",ui-monospace,monospace`;RX.fillStyle='#7dffc0';RX.shadowColor='#2ee59d';RX.shadowBlur=14;RX.fillText('Telegram · @hi_write_to_me',W/2,H/2+fs*.65);RX.shadowBlur=0}
/* the eraser's own footprint rubs the page: rounded stamps along the path (pill for the button, circle for the avatar) */
function rub(ax,ay,bx,by){const w=gw*sz*.9,h=gh2*sz*.82,n=Math.max(1,Math.ceil(Math.hypot(bx-ax,by-ay)/6));MX.fillStyle='#000';
 for(let k=1;k<=n;k++){const u=k/n;MX.save();MX.translate(ax+(bx-ax)*u,ay+(by-ay)*u);MX.rotate(ang*Math.PI/180);MX.beginPath();MX.roundRect(-w/2,-h/2,w,h,Math.min(w,h)/2);MX.fill();MX.restore()}ink=true}
const SRC={
 btn:{el:btn,hide:btn,size:r=>[r.width,r.height],ghost(){const c=btn.cloneNode(true);c.classList.remove('hbt','erz');c.removeAttribute('style');c.removeAttribute('href');c.querySelectorAll('.hsp').forEach(e=>e.remove());const g=document.createElement('div');g.className='ergh cl';g.appendChild(c);return g},tilt:14,shrink:1,ease:1},
 av:{el:avl,hide:avf,size:r=>[r.width,r.height],ghost(){const g=document.createElement('div');g.className='ergh av';g.innerHTML='<i class="ng"></i><i class="nr"></i>';const im=document.createElement('img');im.src=avl.querySelector('img').src;im.alt='';g.appendChild(im);return g},tilt:7,shrink:.97,ease:.14}};
function start(k){const S=SRC[k];act=k;if(W!==innerWidth||H!==innerHeight||!ink)fit();cv.classList.remove('back');reveal();
 const r=S.el.getBoundingClientRect();[gw,gh2]=S.size(r);sz=1;S.tsz=S.shrink;ox=r.left+r.width/2-x;oy=r.top+r.height/2-y;px=r.left+r.width/2;py=r.top+r.height/2;ang=0;moved=0;
 gh=S.ghost();if(k==='av'){gh.style.width=gw+'px';gh.style.height=gh2+'px'}else{gh.style.width=gw+'px';gh.firstChild.style.whiteSpace='nowrap';gh.style.display='block'}B.appendChild(gh);B.classList.add('erasing');S.hide.classList.add('erz');lx=px;ly=py;place();loop()}
function place(){gh.style.transform=`translate3d(${(px-gw/2).toFixed(1)}px,${(py-gh2/2).toFixed(1)}px,0) rotate(${ang.toFixed(2)}deg) scale(${(sz*(act==='btn'?1.04:1)).toFixed(3)})`;
 if(act==='av')gh.style.setProperty('--gl',Math.min(1,moved/500).toFixed(3))}
function end(){const k=act;act=null;eat=performance.now();const g=gh;gh=null;if(g){g.classList.add('go');g.style.transform+=' scale(1.25)';setTimeout(()=>g.remove(),400)}
 for(let j=0;j<(k==='av'?40:26);j++){const a=rnd(0,6.283),v=rnd(2,k==='av'?8:6);sp.push({x:px,y:py,vx:Math.cos(a)*v,vy:Math.sin(a)*v,a:1,s:rnd(1.5,3.5),c:PAL[Math.random()*PAL.length|0]})}loop();
 const href=SRC[k].el.href;setTimeout(()=>{location.href=href},280);setTimeout(()=>reset(k),1500)}
function reset(k){B.classList.remove('erasing');for(const S of Object.values(SRC))S.hide&&S.hide.classList.remove('erz');cv.classList.add('back');setTimeout(()=>{if(!act){MX.clearRect(0,0,W,H);ink=false;X.clearRect(0,0,W,H)}},950)}
function loop(){cancelAnimationFrame(raf);raf=requestAnimationFrame(function f(){
 if(act&&gh){const S=SRC[act];ox*=.82;oy*=.82;sz+=(S.tsz-sz)*.15;px+=(x+ox-px)*S.ease;py+=(y+oy-py)*S.ease;const vx=px-lx,d=Math.hypot(px-lx,py-ly);moved+=d;ang+=((Math.max(-S.tilt,Math.min(S.tilt,vx*.9)))-ang)*(S.ease<1?.1:.18);
  if(d>.5){rub(lx,ly,px,py);const n=act==='av'?2:1;for(let j=0;j<n;j++)if(Math.random()<.8)sp.push({x:px+rnd(-gw*sz*.4,gw*sz*.4),y:py+rnd(-gh2*sz*.3,gh2*sz*.5),vx:rnd(-1.2,1.2)-vx*.05,vy:rnd(-1.4,.3),a:1,s:rnd(1.2,3),c:PAL[Math.random()*PAL.length|0]})}
  lx=px;ly=py;place()}
 X.clearRect(0,0,W,H);if(ink){X.globalCompositeOperation='source-over';X.drawImage(RV,0,0,W,H);X.globalCompositeOperation='destination-in';X.drawImage(M,0,0,W,H);X.globalCompositeOperation='source-over'}
 for(let i=sp.length-1;i>=0;i--){const c=sp[i];c.vy+=.12;c.x+=c.vx;c.y+=c.vy;c.vx*=.97;c.a-=.02;if(c.a<=0){sp.splice(i,1);continue}X.globalAlpha=c.a;X.fillStyle=c.c;X.shadowColor=c.c;X.shadowBlur=8;X.beginPath();X.arc(c.x,c.y,c.s,0,7);X.fill()}
 X.globalAlpha=1;X.shadowBlur=0;if(act||sp.length)raf=requestAnimationFrame(f)})}
addEventListener('pointermove',e=>{if(e.pointerType!=='mouse')return;x=e.clientX;y=e.clientY},{passive:true});
for(const [k,S] of Object.entries(SRC)){if(!S.el)continue;S.el.setAttribute('data-noholdfx','');
 S.el.addEventListener('pointerdown',e=>{if(e.pointerType!=='mouse'||e.button!==0||act)return;down=k;x=e.clientX;y=e.clientY;clearTimeout(tm);tm=setTimeout(()=>{if(down===k)start(k)},400)});
 S.el.addEventListener('dragstart',e=>e.preventDefault());S.el.querySelectorAll('img').forEach(i=>i.draggable=false)}
const up=()=>{down=null;clearTimeout(tm);if(act)end()};addEventListener('pointerup',up);
const cancel=()=>{down=null;clearTimeout(tm);if(act){const k=act;act=null;if(gh){gh.remove();gh=null}reset(k)}};addEventListener('pointercancel',cancel);addEventListener('blur',cancel);
document.addEventListener('click',e=>{if(eat&&performance.now()-eat<600){e.preventDefault();e.stopPropagation()}eat=0},true);
/* coming back from Telegram with the Back button: the page is shown as it was left, so clean it up */
addEventListener('pageshow',e=>{if(e.persisted){act=null;down=null;if(gh){gh.remove();gh=null}sp.length=0;B.classList.remove('erasing');for(const S of Object.values(SRC))S.hide&&S.hide.classList.remove('erz');cv.classList.remove('back');MX.clearRect(0,0,W,H);ink=false;X.clearRect(0,0,W,H)}});
addEventListener('resize',()=>{if(!act)fit()})})();
</script>
'''
assert s.count('<title>AI Automator Portfolio</title>') == 1 and s.count('</body>') == 1
s = s.replace('<title>AI Automator Portfolio</title>', '<title>ERASER LAB · AI Automator</title>\n<meta name="robots" content="noindex, nofollow">')
s = s.replace('</body>', ADD + '</body>')
(R / 'eraser-lab.html').write_text(s, encoding='utf-8')
print('eraser-lab.html', len(s))
