"""Render the 5-step cycle animation from the site's index.html into UA/EN GIFs (720x720)."""
import asyncio, re, io, sys
from playwright.async_api import async_playwright
from PIL import Image
SRC='/home/claude/cases/index.html'
s=open(SRC,encoding='utf8').read()
css=[l for l in s.split('\n') if l.startswith(('.stage','.cy-','.wk .anim .stage'))]
scripts=re.findall(r'<script>(.*?)</script>',s,flags=re.S)
js=[x for x in scripts if 'function cyBuild' in x][0]
F="""@font-face{font-family:Unbounded;font-weight:700;src:url(file:///root/.fonts/Unbounded.ttf)}
@font-face{font-family:'IBM Plex Mono';font-weight:400;src:url(file:///root/.fonts/mono/ibm-plex-mono-cyrillic-400-normal.woff2)}
@font-face{font-family:'IBM Plex Mono';font-weight:400;src:url(file:///root/.fonts/mono/ibm-plex-mono-latin-400-normal.woff2);unicode-range:U+0000-00FF,U+2000-206F,U+2190-21FF}
@font-face{font-family:'IBM Plex Mono';font-weight:700;src:url(file:///root/.fonts/mono/ibm-plex-mono-cyrillic-700-normal.woff2)}
@font-face{font-family:'IBM Plex Mono';font-weight:700;src:url(file:///root/.fonts/mono/ibm-plex-mono-latin-700-normal.woff2);unicode-range:U+0000-00FF,U+2000-206F,U+2190-21FF}"""
html=f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{F}
*{{box-sizing:border-box;margin:0}}html,body{{width:720px;height:720px;background:#07090d;overflow:hidden}}
#w{{position:absolute;inset:0;border-radius:30px;overflow:hidden;border:1px solid rgba(255,255,255,.10)}}
#st{{position:absolute;left:0;top:0;width:720px;height:720px}}
{chr(10).join(css)}</style></head><body><div id=w><div class=stage id=st></div></div><script>{js}</script></body></html>"""
open('/home/claude/cyc/cycle.html','w',encoding='utf8').write(html)
FPS=15
async def main(lang,out):
    async with async_playwright() as pw:
        br=await pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
        pg=await br.new_page(viewport={"width":720,"height":720})
        await pg.goto("file:///home/claude/cyc/cycle.html"); await pg.evaluate("document.fonts.ready")
        await pg.evaluate(f"cyBuild(document.getElementById('st'),CYX['{lang}'])"); await pg.wait_for_timeout(300)
        T=await pg.evaluate("CT"); n=int(T*FPS); fr=[]
        for k in range(n):
            await pg.evaluate(f"cyDraw(document.getElementById('st'),{k/FPS})")
            fr.append(Image.open(io.BytesIO(await pg.screenshot(type="png"))).convert("RGB"))
        await br.close()
    keys=[fr[0],fr[n//2],fr[int(5*2.4*FPS)+5]]
    comp=Image.new("RGB",(720*3,720)); [comp.paste(f,(i*720,0)) for i,f in enumerate(keys)]
    pal=comp.quantize(colors=255,method=Image.Quantize.MEDIANCUT)
    q=[f.quantize(palette=pal,dither=Image.Dither.NONE) for f in fr]
    q[0].save(out,save_all=True,append_images=q[1:],duration=int(1000/FPS),loop=0,disposal=1)
    for i,t in enumerate((1.0,5.5,8.5,11.0,13.5)): fr[int(t*FPS)].save(out.replace('.gif',f'_k{i}.png'))
    import os; print(out,n,round(T,2),'s',os.path.getsize(out)//1024,'KB')
for lg in sys.argv[1:]: asyncio.run(main(lg,f'/home/claude/cyc/how_i_work_cycle_{lg}.gif'))
