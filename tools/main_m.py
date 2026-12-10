import asyncio, sys
sys.path.insert(0,'/home/claude/notion-art')
from mobile import *
from mono_cmp import monoize
def banner(pill):
    return page(1800, 360, 110, [
        f"width:760px;height:760px;background:{PINK};opacity:.55;top:-470px;right:-120px",
        f"width:620px;height:620px;background:{CYAN};opacity:.45;bottom:-500px;right:520px",
        f"width:520px;height:520px;background:{GREEN};opacity:.30;top:-120px;left:-360px"],
    f'''<div style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:640px;text-align:center">
<div style="font-family:U;font-weight:700;font-size:62px;line-height:1">AI <span class="grad">Automator</span></div>
<div style="font-family:M;font-weight:600;font-size:30px;color:#eef1f5;margin:18px 0 18px;letter-spacing:.02em">Pavlo Konotopets</div>
<span style="display:inline-flex;align-items:center;gap:10px;padding:8px 18px;border:1.5px solid rgba(255,46,126,.5);border-radius:99px;color:#ff6fa3;font-weight:600;font-size:20px;background:rgba(255,46,126,.08);white-space:nowrap"><i style="width:8px;height:8px;border-radius:50%;background:#ff2e7e;box-shadow:0 0 12px #ff2e7e"></i>{pill}</span></div>''')
def stats_half(items, W=1000, H=430):
    cells = "".join(f'''<div style="border-radius:30px;border:2px solid rgba(255,255,255,.12);background:rgba(255,255,255,.045);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:20px">
<div class="grad fit" style="font-family:U;font-weight:700;font-size:110px;line-height:1.05;white-space:nowrap">{v}</div>
<div style="font-size:40px;line-height:1.2;color:#d3d9e2;margin-top:16px">{l}</div></div>''' for v,l in items)
    return page(W, H, 110, GL, f'<div style="position:absolute;inset:36px 40px;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:26px">{cells}</div>')
T = {"ua": ("n8n &amp; AI-агенти · Voice AI · CRM", [("6","кейсів"),("GoIT","на базі реальних проєктів")], [("n8n","self-hosted, Docker"),("24/7","працює без менеджера")]),
     "en": ("n8n &amp; AI Agents · Voice AI · CRM", [("6","case studies"),("GoIT","based on real projects")], [("n8n","self-hosted, Docker"),("24/7","works without a manager")])}
jobs=[]
for l,(pill,a,b) in T.items():
    jobs += [(f"main_banner_{l}", banner(pill), 1800, 360), (f"main_stats1_{l}", stats_half(a), 1000, 430), (f"main_stats2_{l}", stats_half(b), 1000, 430)]
asyncio.run(render([(n, monoize(h,"ibm-plex-mono",True), w, hh) for n,h,w,hh in jobs])); print("ok")
