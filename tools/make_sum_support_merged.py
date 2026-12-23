import sys, types
pw=types.ModuleType('playwright'); pwa=types.ModuleType('playwright.async_api'); pwa.async_playwright=None
sys.modules['playwright']=pw; sys.modules['playwright.async_api']=pwa
sys.path.insert(0,'/home/claude/notion-art')
import mobile
from mono_cmp import monoize
rows=[
 ("Сортування пошти","вручну, ≈ 1 год на день","AI за хвилину"),
 ("Типове питання","чекає годинами в черзі","AI відповідає одразу"),
 ("Складний лист","менеджер пише з нуля","готова чернетка в Gmail"),
 ("Термінові й VIP","тонуть серед рутини","першими, з поясненням"),
 ("Час відповіді","у середньому 11 год","30 хв / 2 год / 8 год"),
 ("Прострочені звернення","керівник дізнається зі скарги","самі йдуть керівнику"),
 ("Статистика","немає цифр","питаєш у чаті"),
]
main=("Головне","Типові листи AI закриває сам, кожне інше звернення має відповідального й дедлайн, прострочене саме доходить до керівника, а власник бачить цифри за будь-який період.")
html=mobile.summary_m("Було","Стало",rows,main)
html=monoize(html,"ibm-plex-mono",True)
open('/home/claude/notion-art/out/m/x_sum_support_merged_ua.html','w').write(html)
print(len(html))
