import asyncio, sys
sys.path.insert(0,'.')
import mobile
from mobile import *
from case_art import BASE
UNI={"latin":"U+0000-00FF,U+2000-206F,U+2190-21FF,U+20AC,U+2122","cyrillic":"U+0400-04FF"}
def faces(fam, pkg, weights):
    out=""
    for w in weights:
        for sub,rng in UNI.items():
            out+=f"@font-face{{font-family:{fam};font-weight:{w};src:url(file:///root/.fonts/mono/{pkg}-{sub}-{w}-normal.woff2);unicode-range:{rng}}}\n"
    return out
def monoize(html, pkg, keepU=False):
    f=("" if keepU else faces("U",pkg,[600,700]))+faces("M",pkg,[400,500,600,700])
    if not keepU: html=html.replace("@font-face{font-family:U;src:url(file:///root/.fonts/Unbounded.ttf)}","")
    html=html.replace("@font-face{font-family:M;src:url(file:///root/.fonts/Manrope.ttf)}",f)
    return html
if __name__=="__main__":
  ns={}; exec(open('cases_ua.py').read().split("async def main")[0], ns); d=ns['D']['calls']
  items=[("flow",flow_card("Як працює",d["steps"]),1000,1000),("mets",metrics_card("Результат",d["mets"]),1000,1000),("h1",header_m("1","Context","Бізнес і поточний процес"),1100,210)]
  jobs=[]
  for tag,pkg,k in (("cur",None,0),("jb","jetbrains-mono",0),("plex","ibm-plex-mono",0),("mix","ibm-plex-mono",1)):
      for n,h,w,hh in items:
          jobs.append((f"cmp_{tag}_{n}", h if not pkg else monoize(h,pkg,k), w, hh))
  asyncio.run(render(jobs)); print("ok")
