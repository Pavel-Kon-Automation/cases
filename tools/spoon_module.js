/* Chrome spoon cursor: shared by cursors.html and lab (tools/lab_fx.html).
   The handle is drawn on a canvas along a curved spine, so the neck bends
   smoothly like metal (spring with a little overshoot), not on a hinge.
   The bowl is an opaque chrome DOM element with a tiny reflection of a figure in
   sunglasses (as Neo in the film). The module injects its own CSS (.spnx).
   mkSpoon(host, className) -> {el, step(target0to1, glowBool)}; call step every frame.
   Origin of the element (45px, 40px) is the bowl tip = the cursor hotspot; when the
   neck bends, the tip stays under the cursor and the handle swings instead. */
const SPOON_CSS='.spnx .sw,.spnx canvas{position:absolute;left:0;top:0;width:90px;height:120px}.spnx .bowl{position:absolute;left:0;top:0;width:20px;height:28px;transform-origin:10px 28px;border-radius:50% 50% 50% 50%/56% 56% 44% 44%;overflow:hidden;background:url("data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 20 28\'%3E%3Cdefs%3E%3CradialGradient id=\'e\' cx=\'50%25\' cy=\'38%25\' r=\'72%25\'%3E%3Cstop offset=\'0\' stop-color=\'%23f2f5f8\'/%3E%3Cstop offset=\'.5\' stop-color=\'%23a7b1bc\'/%3E%3Cstop offset=\'1\' stop-color=\'%233a434d\'/%3E%3C/radialGradient%3E%3ClinearGradient id=\'c\' x1=\'0\' y1=\'0\' x2=\'0\' y2=\'1\'%3E%3Cstop offset=\'0\' stop-color=\'%231e2c25\'/%3E%3Cstop offset=\'1\' stop-color=\'%23040607\'/%3E%3C/linearGradient%3E%3C/defs%3E%3Crect width=\'20\' height=\'28\' fill=\'url(%23e)\'/%3E%3Cpath d=\'M-1 8.5 Q10 3.5 21 8.5\' stroke=\'%23fff\' stroke-opacity=\'.65\' stroke-width=\'1.1\' fill=\'none\'/%3E%3Cpath d=\'M-2 29 L0.5 21 Q3.5 15.8 10 15.6 Q16.5 15.8 19.5 21 L22 29Z\' fill=\'url(%23c)\'/%3E%3Cpath d=\'M8.3 15.7 L10 20.5 L11.7 15.7Z\' fill=\'%239aa6b0\' fill-opacity=\'.5\'/%3E%3Cellipse cx=\'10\' cy=\'11.6\' rx=\'2.6\' ry=\'3.3\' fill=\'%23b9a796\'/%3E%3Cpath d=\'M7.3 10.8 Q7.3 7.6 10 7.6 Q12.7 7.6 12.7 10.8 Q12 9 10 9 Q8 9 7.3 10.8Z\' fill=\'%230c0e11\'/%3E%3Crect x=\'7.2\' y=\'10.7\' width=\'5.6\' height=\'1.6\' rx=\'.75\' fill=\'%23030405\'/%3E%3Ccircle cx=\'8.4\' cy=\'11.1\' r=\'.38\' fill=\'%23fff\'/%3E%3Ccircle cx=\'11.3\' cy=\'11.1\' r=\'.3\' fill=\'%232ee59d\'/%3E%3C/svg%3E") center/100% 100% no-repeat,#9aa5b1;box-shadow:inset 0 0 0 .8px rgba(255,255,255,.95),inset 0 -4px 5px rgba(0,0,0,.5),inset 0 3px 4px rgba(255,255,255,.6),0 2px 5px rgba(0,0,0,.55),0 0 calc(var(--g,0)*14px) rgba(46,229,157,calc(var(--g,0)*.85))}.spnx .bowl::before{content:"";position:absolute;inset:0;border-radius:inherit;background:radial-gradient(ellipse 60% 56% at 50% 46%,rgba(255,255,255,0) 52%,rgba(40,48,58,.55) 82%,rgba(12,15,19,.85)),linear-gradient(168deg,rgba(255,255,255,.6),rgba(255,255,255,0) 32%)}.spnx .bowl::after{content:"";position:absolute;left:3.5px;top:3px;width:4px;height:9px;border-radius:50%;background:rgba(255,255,255,.95);filter:blur(.8px);transform:rotate(14deg);box-shadow:10px 14px 0 -1px rgba(255,255,255,.4)}';
function mkSpoon(host,cls){
 if(!document.getElementById('spnx-css')){const st=document.createElement('style');st.id='spnx-css';st.textContent=SPOON_CSS;document.head.appendChild(st)}
 const el=document.createElement('div');el.className=(cls+' spnx').trim();el.setAttribute('aria-hidden','true');
 const cv=document.createElement('canvas'),bw=document.createElement('div'),wr=document.createElement('div');bw.className='bowl';wr.className='sw';wr.append(cv,bw);el.append(wr);host.appendChild(el);
 const D=2,W=90,H=120,OX=45,OY=40;cv.width=W*D;cv.height=H*D;const c=cv.getContext('2d');
 let b=0,v=0,drawn=-1,glow=0,gd=-1;
 function geo(th){const P=[];let x=0,y=74,a=0;P.push({x,y,a,s:0});for(let s=1;s<=46;s++){if(s>28)a+=th/18;x+=Math.sin(a);y-=Math.cos(a);P.push({x,y,a,s})}return P}
 function wd(s){return s<26?3.5-s*.012:s<34?3.2-(s-26)*.19:1.65+(s-34)*.07}
 function draw(){const P=geo(-b*1.22);c.setTransform(D,0,0,D,OX*D,OY*D);c.clearRect(-OX,-OY,W,H);
  const band=(o1,o2,col)=>{c.beginPath();P.forEach((p,i)=>{const w=wd(p.s)*o1,X=p.x+Math.cos(p.a)*w,Y=p.y+Math.sin(p.a)*w;i?c.lineTo(X,Y):c.moveTo(X,Y)});
   for(let i=P.length-1;i>=0;i--){const p=P[i],w=wd(p.s)*o2;c.lineTo(p.x+Math.cos(p.a)*w,p.y+Math.sin(p.a)*w)}c.closePath();c.fillStyle=col;c.fill()};
  c.save();const gl=glow>.03;c.shadowColor=gl?`rgba(46,229,157,${(.85*glow).toFixed(2)})`:'rgba(0,0,0,.6)';c.shadowBlur=gl?12:4;c.shadowOffsetY=gl?0:2;
  band(-1,1,'#8b95a1');c.beginPath();c.arc(P[0].x,P[0].y,3.5,0,7);c.fill();c.restore();
  c.fillStyle='#a9b3be';c.beginPath();c.arc(P[0].x,P[0].y,3.4,0,7);c.fill();
  band(-1,-.6,'#dfe5eb');band(-.6,-.12,'#ffffff');band(-.12,.32,'#b4bdc7');band(.32,.74,'#56616d');band(.74,1,'#a3adb8');
  c.fillStyle='rgba(255,255,255,.85)';c.beginPath();c.arc(P[0].x-1.3,P[0].y+.6,1.1,0,7);c.fill();
  const E=P[P.length-1],tx=E.x+Math.sin(E.a)*28,ty=E.y-Math.cos(E.a)*28;wr.style.transform=`translate(${(-tx).toFixed(2)}px,${(-ty).toFixed(2)}px)`;bw.style.transform=`translate(${(OX+E.x-10).toFixed(2)}px,${(OY+E.y-28).toFixed(2)}px) rotate(${E.a.toFixed(4)}rad)`}
 draw();
 return {el,step(T,g){v+=(T-b)*.07;v*=.8;b+=v;glow+=((g?1:0)-glow)*.12;
  if(Math.abs(b-drawn)>.002||Math.abs(glow-gd)>.01){drawn=b;gd=glow;draw();el.style.setProperty('--g',glow.toFixed(2))}}};
}
