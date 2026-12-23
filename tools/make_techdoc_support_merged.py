import sys, types
pw=types.ModuleType('playwright'); pwa=types.ModuleType('playwright.async_api'); pwa.async_playwright=None
sys.modules['playwright']=pw; sys.modules['playwright.async_api']=pwa
sys.path.insert(0,'/home/claude/notion-art')
import mobile
from mono_cmp import monoize
H={1:("Бізнес","Бізнес і задача"),2:("Архітектура","7 воркфлоу і P1–P4"),3:("Автовідповіді","Промпт класифікатора листів"),
   4:("Розподіл","Промпт із Chain of Thought"),5:("Запобіжники","Захист у коді"),6:("Журнали","Лог і тікети в Google Sheets"),
   7:("Ескалація","Логіка ескалації"),8:("AI-аналітик","Промпт аналітика в чаті"),9:("Тестування","Тести класифікації"),10:("Виправлення","Помилки та виправлення"),11:("Результат","Результати на тестах"),12:("Скріншоти","Воркфлоу, Telegram, журнали")}
for i,(t,s) in H.items():
    open(f'/home/claude/notion-art/out/m/tdu_support_s{i}.html','w').write(monoize(mobile.header_m(str(i),t,s),"ibm-plex-mono",True))
