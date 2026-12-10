import asyncio, sys
sys.path.insert(0,'.')
from mobile import *
def load(f):
    ns={}; exec(open(f).read().split("async def main")[0], ns); return ns['D']['calls']
UA, EN = load('cases_ua.py'), load('cases_en.py')
SEC = {"ua":[("1","Context","Бізнес і поточний процес"),("2","Problem","Що не працювало"),("3","Solution","Логіка агента"),
        ("4","Process","Prompt → API → n8n workflow"),("5","Results","Цифри та ефект"),("6","Tech Stack","Інструменти"),
        ("7","Screenshots","Схема, скріншоти, відео"),("8","Summary","Підсумок")],
       "en":[("1","Context","Business and current process"),("2","Problem","What wasn't working"),("3","Solution","Agent logic"),
        ("4","Process","Prompt → API → n8n workflow"),("5","Results","Numbers and impact"),("6","Tech Stack","Tools"),
        ("7","Screenshots","Diagram, screenshots, video"),("8","Summary","Takeaways")]}
jobs=[("m_cover_calls", cover_m(UA["cov"]), 1800, 360)]
for l,d,ft,mt,(b,a) in (("ua",UA,"Як працює","Результат",("Було","Стало")),("en",EN,"How it works","Results",("Before","After"))):
    jobs += [(f"m_flow_calls_{l}", flow_card(ft,d["steps"]),1000,1000),(f"m_mets_calls_{l}", metrics_card(mt,d["mets"]),1000,1000),
             (f"m_sum_calls_{l}", summary_m(b,a,d["rows"],d["main"]),1000,0)]
    jobs += [(f"m_s{n}_{l}", header_m(n,t,s),1100,210) for n,t,s in SEC[l]]
from mono_cmp import monoize
jobs=[(n, monoize(h,"ibm-plex-mono",True), w, hh) for n,h,w,hh in jobs]
asyncio.run(render(jobs)); print(len(jobs))
