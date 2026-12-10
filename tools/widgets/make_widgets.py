"""Render the site's animated widgets (cycle / bulo-stalo) to GIFs from index.html code."""
import asyncio, re, io, sys, os
from playwright.async_api import async_playwright
from PIL import Image
SRC='/home/claude/cases/index.html'
s=open(SRC,encoding='utf8').read()
css=[l for l in s.split('\n') if l.startswith(('.stage','.cy-','.bs-'))]
js=[x for x in re.findall(r'<script>(.*?)</script>',s,flags=re.S) if 'function cyBuild' in x][0]
js=js.split('/* ---------- runner')[0]
F="""@font-face{font-family:Unbounded;font-weight:700;src:url(file:///root/.fonts/Unbounded.ttf)}
@font-face{font-family:'IBM Plex Mono';font-weight:400;src:url(file:///root/.fonts/mono/ibm-plex-mono-cyrillic-400-normal.woff2);unicode-range:U+0400-04FF}
@font-face{font-family:'IBM Plex Mono';font-weight:400;src:url(file:///root/.fonts/mono/ibm-plex-mono-latin-400-normal.woff2)}
@font-face{font-family:'IBM Plex Mono';font-weight:700;src:url(file:///root/.fonts/mono/ibm-plex-mono-cyrillic-700-normal.woff2);unicode-range:U+0400-04FF}
@font-face{font-family:'IBM Plex Mono';font-weight:700;src:url(file:///root/.fonts/mono/ibm-plex-mono-latin-700-normal.woff2)}"""
def page(H): return f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{F}
*{{box-sizing:border-box;margin:0}}html,body{{width:720px;height:{H}px;background:transparent;overflow:hidden}}
#w{{position:absolute;inset:0;border-radius:30px;overflow:hidden;border:1px solid rgba(255,255,255,.10)}}
#st{{position:absolute;left:0;top:0;width:720px;height:{H}px}}
{chr(10).join(css)}</style></head><body><div id=w><div class=stage id=st></div></div><script>{js}</script></body></html>"""
KIND={'cycle':dict(H=720,build='cyBuild',draw='cyDraw',data='CYX',T='CT'),
      'bulo':dict(H=720,build='bsBuild',draw='bsDraw',data='BSX',T='B.T')}
FPS=15
async def render(kind,lang,out,checks=()):
    k=KIND[kind]; f=f'/home/claude/wg/{kind}.html'; open(f,'w',encoding='utf8').write(page(k['H']))
    async with async_playwright() as pw:
        br=await pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
        pg=await br.new_page(viewport={"width":720,"height":k['H']})
        await pg.goto('file://'+f); await pg.evaluate("document.fonts.load('700 20px Unbounded')"); await pg.evaluate("Promise.all([document.fonts.load(\"700 20px 'IBM Plex Mono'\"),document.fonts.load(\"400 20px 'IBM Plex Mono'\"),document.fonts.load(\"700 20px 'IBM Plex Mono'\",'Розбір'),document.fonts.load(\"400 20px 'IBM Plex Mono'\",'Розбір')])")
        await pg.wait_for_timeout(300)
        await pg.evaluate(f"{k['build']}(document.getElementById('st'),{k['data']}['{lang}'])"); await pg.wait_for_timeout(200)
        T=await pg.evaluate(k['T']); n=int(round(T*FPS)); fr=[];du=[];last=None
        for i in range(n):
            await pg.evaluate(f"{k['draw']}(document.getElementById('st'),{i/FPS})")
            b=await pg.screenshot(type="png",omit_background=True)
            if b==last: du[-1]+=round(1000/FPS); continue
            last=b; fr.append(Image.open(io.BytesIO(b)).convert("RGBA")); du.append(round(1000/FPS))
        shots=[]
        for t in checks:
            await pg.evaluate(f"{k['draw']}(document.getElementById('st'),{t})"); shots.append(Image.open(io.BytesIO(await pg.screenshot(type="png",omit_background=True))).convert("RGBA"))
        await br.close()
    # Rounded corners: pixels outside the card become fully transparent (GIF index 255);
    # half-covered edge pixels are blended onto Notion's dark page colour so the edge stays smooth.
    BG=(25,25,25)
    alpha=fr[0].getchannel('A'); hole=alpha.point(lambda a:255 if a<40 else 0)
    def flat(x):
        base=Image.new('RGB',x.size,BG); base.paste(x,(0,0),x); return base
    fr=[flat(x) for x in fr]
    keys=[fr[0],fr[len(fr)//2],fr[-len(fr)//6]]
    comp=Image.new("RGB",(720*3,k['H'])); [comp.paste(x,(i*720,0)) for i,x in enumerate(keys)]
    pal=comp.quantize(colors=255,method=Image.Quantize.MEDIANCUT)
    # index 255 is reserved for transparency: during quantizing it duplicates colour 0 and is remapped to 0,
    # so no real pixel ever lands on the transparent index
    pl=pal.getpalette()[:765]; pl+=[0]*(765-len(pl)); pal.putpalette(pl+pl[:3])
    lut=list(range(255))+[0]; outpal=pl+[25,25,25]
    q=[]
    for x in fr:
        y=x.quantize(palette=pal,dither=Image.Dither.NONE).point(lut); y.putpalette(outpal)
        y.paste(255,(0,0),hole); y.info['transparency']=255; q.append(y)
    q[0].save(out,save_all=True,append_images=q[1:],duration=du,loop=0,disposal=1,transparency=255)
    shots=[flat(x) for x in shots]
    for i,x in enumerate(shots): x.save(out.replace('.gif',f'_c{i}.png'))
    print(out,len(fr),'frames',round(sum(du)/1000,2),'s',os.path.getsize(out)//1024,'KB')
if __name__=='__main__':
    kind=sys.argv[1]
    ck={'cycle':(1.0,3.5,5.8,8.2,10.6,13.5),'bulo':(1.0,6.0,18.5)}[kind]
    for lg in sys.argv[2:]: asyncio.run(render(kind,lg,f'/home/claude/wg/{kind}_{lg}.gif',ck))
