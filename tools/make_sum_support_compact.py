import sys, types
pw=types.ModuleType('playwright'); pwa=types.ModuleType('playwright.async_api'); pwa.async_playwright=None
sys.modules['playwright']=pw; sys.modules['playwright.async_api']=pwa
sys.path.insert(0,'/home/claude/notion-art')
import mobile
from case_art import page
from mono_cmp import monoize
rows=[
 ("Сортування","вручну, ≈ 1 год на день","AI за хвилину"),
 ("Типове питання","чекає годинами в черзі","AI відповідає одразу"),
 ("Складний лист","менеджер пише з нуля","готова чернетка в Gmail"),
 ("Термінові й VIP","тонуть серед рутини","першими, з поясненням"),
 ("Час відповіді","у середньому 11 год","30 хв / 2 год / 8 год"),
 ("Прострочені","дізнаються зі скарги","самі йдуть керівнику"),
 ("Статистика","немає цифр","питаєш у чаті"),
]
W=1140
r=""
for i,(w,a,b) in enumerate(rows):
    r+=f'''<div style="display:grid;grid-template-columns:262px 338px 1fr;align-items:center;gap:22px;padding:9px 0;{'border-top:1.5px solid rgba(255,255,255,.08);' if i else ''}">
<div style="font-family:U;font-weight:600;font-size:24px;color:#eef1f5;line-height:1.2;white-space:nowrap">{w}</div>
<div style="font-size:24px;white-space:nowrap;color:#ff7aa8;text-decoration:line-through;text-decoration-color:rgba(255,122,168,.5);line-height:1.25">{a}</div>
<div class="grad" style="font-family:U;font-weight:700;font-size:25px;line-height:1.2;white-space:nowrap">{b}</div></div>'''
body=f'''<div style="padding:40px 46px 40px">
<div style="display:grid;grid-template-columns:262px 338px 1fr;gap:22px;font-size:20px;font-weight:800;letter-spacing:.16em;text-transform:uppercase;padding-bottom:10px"><span style="color:#8a93a3">Що</span><span style="color:#ff7aa8">Було</span><span style="color:#2ee59d">Стало</span></div>
{r}
<div style="margin-top:18px;padding:20px 26px;border-radius:24px;background:linear-gradient(120deg,rgba(255,46,126,.18),rgba(34,195,230,.13),rgba(46,229,157,.18));border:2px solid rgba(255,255,255,.14)">
<div class="grad" style="font-family:U;font-weight:700;font-size:26px">Головне</div>
<div style="font-size:24px;line-height:1.35;color:#eef1f5;margin-top:6px">Типові листи AI закриває сам, кожне інше звернення має відповідального й дедлайн, прострочене саме доходить до керівника, а власник бачить цифри за будь-який період.</div></div></div>'''
html=page(W,3000,120,mobile.GL,body)
html=monoize(html,"ibm-plex-mono",True)
open('/home/claude/notion-art/out/m/x_sum_support_compact_ua.html','w').write(html)
