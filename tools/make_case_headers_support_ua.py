import sys, types
pw=types.ModuleType('playwright'); pwa=types.ModuleType('playwright.async_api'); pwa.async_playwright=None
sys.modules['playwright']=pw; sys.modules['playwright.async_api']=pwa
sys.path.insert(0,'/home/claude/notion-art')
import mobile
from mono_cmp import monoize
H=[("1","Контекст","Бізнес і поточний процес"),("2","Проблема","Що не працювало"),("3","Рішення","Логіка системи"),
   ("4","Процес","Як я будував систему"),("5","Результат","Цифри та ефект"),("6","Стек","Інструменти"),
   ("7","Скріншоти","Схеми й скріншоти"),("8","Підсумок","Було → стало")]
for n,t,s in H:
    open(f'/home/claude/notion-art/out/m/case_support_s{n}_ua.html','w').write(monoize(mobile.header_m(n,t,s),"ibm-plex-mono",True))
