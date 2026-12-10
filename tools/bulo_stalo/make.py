import asyncio, json, sys, io
from playwright.async_api import async_playwright
from PIL import Image
LANG={
'ua':dict(kick="КЛЮЧОВА ЕКСПЕРТИЗА",b="Було",s="Стало",tb="БУЛО",ts="СТАЛО",ft="цифри з реальних проєктів · GoIT",rows=[
 dict(ic="gear",t="Бізнес-процеси",sb=["працюють вручну","працюють автоматично"],v=["8 год","24/7"],bw=[33,100]),
 dict(ic="mic",t="Голосові AI-агенти",sb=["менеджер дзвонить і заповнює CRM","AI дзвонить, консультує, записує в CRM"],v=["20 хв","~1,5 хв"],bw=[18,100]),
 dict(ic="inbox",t="Заявки і CRM",sb=["потрапляють у CRM","потрапляють у CRM автоматично"],v=["частина","100%"],bw=[50,100],num=[50,100]),
 dict(ic="chat",t="Підтримка",sb="закрито без менеджера",v=["0%","до 80%"],bw=[2,80],num=[0,80],pre="до "),
 dict(ic="phone",t="Контроль дзвінків",sb="перевірено якість дзвінків",v=["20%","100%"],bw=[20,100],num=[20,100])]),
'en':dict(kick="KEY EXPERTISE",b="Before",s="After",tb="BEFORE",ts="AFTER",ft="numbers from real projects · GoIT",rows=[
 dict(ic="gear",t="Business processes",sb=["run manually","run automatically"],v=["8 h","24/7"],bw=[33,100]),
 dict(ic="mic",t="Voice AI agents",sb=["manager calls and fills in the CRM","AI calls, advises, logs to CRM"],v=["20 min","~1.5 min"],bw=[18,100]),
 dict(ic="inbox",t="Leads & CRM",sb=["reach the CRM","reach the CRM automatically"],v=["some","100%"],bw=[50,100],num=[50,100]),
 dict(ic="chat",t="Support",sb="closed without a manager",v=["0%","up to 80%"],bw=[2,80],num=[0,80],pre="up to "),
 dict(ic="phone",t="Call control",sb="call quality checked",v=["20%","100%"],bw=[20,100],num=[20,100])])}
FPS=20; DT=1/FPS
HOLD0=3.0; TOG=0.4; GAP=0.25; ROW=0.9; ROWHOLD=2.1; HOLD1=3.1; BACK=0.9
def state(t):
    """returns p(list), tog, pulse(list)"""
    p=[0]*5; pulse=[0]*5; tog=0
    t1=HOLD0; 
    if t<t1: return p,0,pulse
    if t<t1+TOG: return p,(t-t1)/TOG,pulse
    tog=1; t2=t1+TOG+GAP
    for i in range(5):
        s=t2+i*(ROW+ROWHOLD)
        if t>=s+ROW: p[i]=1
        elif t>=s: p[i]=(t-s)/ROW
        # glow while changing and shortly after
        if s<=t<s+ROW+0.6: pulse[i]=min(1,(t-s)/0.2) if t<s+ROW else max(0,1-(t-s-ROW)/0.6)
    return p,tog,pulse
END_ROWS=HOLD0+TOG+GAP+5*(ROW+ROWHOLD)-ROWHOLD
TOTAL=END_ROWS+HOLD1+BACK
def plan():
    """list of (t, duration_ms) ; static spans become single frames"""
    fr=[]
    def span(a,b,static=False):
        if static: fr.append((a,int(round((b-a)*1000)))); return
        n=max(1,int(round((b-a)*FPS)))
        for k in range(n): fr.append((a+k*(b-a)/n,int(round((b-a)/n*1000))))
    span(0,HOLD0,True); span(HOLD0,HOLD0+TOG+GAP)
    t2=HOLD0+TOG+GAP
    for i in range(5):
        s=t2+i*(ROW+ROWHOLD)
        span(s,s+ROW+0.6)                      # change + glow fade
        e=s+ROW+ROWHOLD if i<4 else END_ROWS+HOLD1
        span(s+ROW+0.6,e,True)
    return fr
async def main(lang,out):
    async with async_playwright() as pw:
        br=await pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
        pg=await br.new_page(viewport={"width":720,"height":720})
        await pg.goto("file:///home/claude/gif/anim.html"); await pg.evaluate("document.fonts.ready")
        await pg.evaluate(f"build({json.dumps(LANG[lang],ensure_ascii=False)})"); await pg.wait_for_timeout(300)
        frames=[];durs=[]
        async def shot(p,tog,pulse,d):
            await pg.evaluate(f"draw({json.dumps(p)},{tog},{json.dumps(pulse)})")
            frames.append(Image.open(io.BytesIO(await pg.screenshot(type="png"))).convert("RGB")); durs.append(d)
        for t,d in plan():
            p,tog,pulse=state(t); await shot(p,tog,pulse,d)
        # back to було: all rows + toggle together
        n=int(BACK*FPS)
        for k in range(n):
            q=1-(k+1)/n; await shot([q]*5,q,[0]*5,int(1000/FPS))
        await br.close()
    # shared palette from key frames
    keys=[frames[0],frames[len(frames)//2],frames[-n-1]]
    W=720; comp=Image.new("RGB",(W*len(keys),720))
    for i,f in enumerate(keys): comp.paste(f,(i*W,0))
    pal=comp.quantize(colors=255,method=Image.Quantize.MEDIANCUT)
    q=[f.quantize(palette=pal,dither=Image.Dither.NONE) for f in frames]
    q[0].save(out,save_all=True,append_images=q[1:],duration=durs,loop=0,optimize=False,disposal=1)
    print(out,len(frames),sum(durs)/1000,'s')
    for i,f in enumerate([frames[0],frames[len(frames)//2],frames[-n-1]]): f.save(out.replace('.gif',f'_k{i}.png'))
if __name__=="__main__":
    for lg in sys.argv[1:]: asyncio.run(main(lg,f"/home/claude/gif/expertise_bulo_stalo_{lg}.gif"))
