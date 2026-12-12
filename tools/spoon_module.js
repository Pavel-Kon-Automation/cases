/* Chrome spoon cursor: shared by cursors.html and lab (tools/lab_fx.html).
   The handle is drawn on a canvas along a curved spine, so the neck bends
   smoothly like metal (spring with a little overshoot), not on a hinge.
   The bowl is a DOM element: silver chrome bands over a backdrop-filter, so
   the colours under the bowl show through the metal as a reflection.
   mkSpoon(host, className) -> {el, step(target0to1, glowBool)}; call step every frame.
   Origin of the element (45px, 40px) is the bowl tip = the cursor hotspot; when the
   neck bends, the tip stays under the cursor and the handle swings instead. */
function mkSpoon(host,cls){
 const el=document.createElement('div');el.className=cls;el.setAttribute('aria-hidden','true');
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
