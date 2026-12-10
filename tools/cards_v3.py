import asyncio, sys
sys.path.insert(0,'/home/claude/notion-art')
from cards_v2 import UA as U2, EN as E2
from case_art import page
from mobile import render
from mono_cmp import monoize
import pathlib
TU = {"voice":"Голосовий AI-агент для магазину ноутбуків: сам дзвонить новим клієнтам, визначає готовність до покупки і заносить у CRM",
"salon":"AI-обробка заявок для салону краси: жодна заявка з реклами не губиться, а клієнти самі отримують листи-нагадування",
"email":"AI-помічник email-підтримки для інтернет-магазину: сам відповідає на типові листи, а термінові одразу передає менеджеру",
"sla":"AI-розподіл звернень для інтернет-магазину: кожен лист за хвилину отримує відповідального й дедлайн, а прострочене йде керівнику",
"callqa":"AI-контроль якості дзвінків підтримки: оцінює кожну розмову і за хвилину повідомляє керівнику про незадоволеного клієнта",
"calls":"AI-аналітика дзвінків для компанії з продажу тортів: контроль 100% розмов замість 20% і статистика за запитом у чаті"}
TE = {"voice":"Voice AI Agent for a Laptop Store: Calls Every New Client, Checks Purchase Readiness and Logs It in the CRM",
"salon":"AI Lead Handling for a Beauty Salon: No Lead from Ads Gets Lost, and Clients Get Reminder Emails Automatically",
"email":"AI Email Support Assistant for an Online Store: Answers Typical Emails Itself and Passes Urgent Ones Straight to a Manager",
"sla":"AI Request Routing for an Online Store: Every Email Gets an Owner and a Deadline Within a Minute, Overdue Ones Go to the Lead",
"callqa":"AI Call Quality Control for Customer Support: Scores Every Call and Alerts the Manager About an Unhappy Client Within a Minute",
"calls":"AI Call Analytics for a Cake Company: 100% of Calls Checked Instead of 20%, Stats on Request in Chat"}
METS_FIX = {("sla","ua"):[("1 хв","на відповідального і дедлайн")],("sla","en"):[("1 min","to an owner and a deadline")],
            ("callqa","ua"):[("100%","дзвінків під контролем")],("callqa","en"):[("100%","of calls under control")]}
def card(tags, mets, title, c1, c2):
    head, _, tail = title.partition(": ")
    t = "".join(f'<span style="font-size:22px;font-weight:700;padding:7px 18px;border-radius:99px;background:rgba(34,195,230,.13);color:#5fd6ee">{x}</span>' for x in tags)
    m = "".join(f'''<div style="{'padding-left:44px;border-left:2px solid rgba(255,255,255,.15);' if i else ''}">
<div class="grad" style="font-family:U;font-weight:700;font-size:80px;line-height:1.05;white-space:nowrap">{v}</div>
<div style="font-size:40px;color:#e6eaf0;margin-top:8px;line-height:1.2">{l}</div></div>''' for i,(v,l) in enumerate(mets))
    return page(1200, 675, 100, [
        f"width:620px;height:620px;background:{c1};opacity:.55;top:-300px;right:-200px",
        f"width:520px;height:520px;background:{c2};opacity:.35;bottom:-330px;left:-160px"], f"""
<div style="position:absolute;inset:52px 64px;display:flex;flex-direction:column;justify-content:center;gap:12px">
  <div style="display:flex;gap:44px;align-items:flex-start;margin-top:4px">{m}</div>
  <div style="font-family:U;font-weight:700;font-size:50px;line-height:1.12;margin-top:16px;color:#fff">{head}</div>
  <div style="font-size:38px;line-height:1.3;color:#d3d9e2">{tail}</div>
</div>""")
jobs=[]
for suf,data,T in (("ua",U2,TU),("en",E2,TE)):
    for k,tags,mets,_,(c1,c2) in data:
        mets = METS_FIX.get((k,suf), mets)
        mets = [(v,l.split("<br>")[0]) for v,l in mets]
        jobs.append((f"card3_{k}_{suf}", monoize(card(tags,mets,T[k],c1,c2),"ibm-plex-mono",True), 1200, 675))
asyncio.run(render(jobs)); print("ok")
