import sys, types
pw=types.ModuleType('playwright'); pwa=types.ModuleType('playwright.async_api'); pwa.async_playwright=None
sys.modules['playwright']=pw; sys.modules['playwright.async_api']=pwa
sys.path.insert(0,'/home/claude/notion-art')
import mobile
from mobile import CYAN, PINK, GREEN, GL
from case_art import page
from mono_cmp import monoize
O='/home/claude/notion-art/out/m/'
def w(n,h): open(O+n+'.html','w').write(monoize(h,"ibm-plex-mono",True))
# 1) shared live UA headers with UA titles
LU=[("1","Контекст","Бізнес і поточний процес"),("2","Проблема","Що не працювало"),("3","Рішення","Логіка агента"),
    ("4","Процес","Промпт → API → воркфлоу n8n"),("5","Результат","Цифри та ефект"),("6","Стек","Інструменти"),
    ("7","Скріншоти","Схема, скріншоти, відео"),("8","Підсумок","Було → стало")]
for n,t,s in LU: w(f'live_m_s{n}_ua', mobile.header_m(n,t,s))
# 2) merged EN case headers
CE=[("1","Context","Business and current process"),("2","Problem","What wasn't working"),("3","Solution","System logic"),
    ("4","Process","How I built the system"),("5","Results","Numbers and impact"),("6","Tech Stack","Tools"),
    ("7","Screenshots","Diagrams and screenshots"),("8","Summary","Before → after")]
for n,t,s in CE: w(f'case_support_s{n}_en', mobile.header_m(n,t,s))
# 3) merged EN TD headers
TE={1:("Business","Business and task"),2:("Architecture","7 workflows and P1–P4"),3:("Auto-replies","Email classifier prompt"),
   4:("Routing","Prompt with Chain of Thought"),5:("Guardrails","Safeguards in code"),6:("Logs","Log and tickets in Google Sheets"),
   7:("Escalation","Escalation logic"),8:("AI analyst","Chat analyst prompt"),9:("Testing","Classification tests"),10:("Fixes","Errors and fixes"),11:("Results","Results on tests"),12:("Screenshots","Workflows, Telegram, logs")}
for i,(t,s) in TE.items(): w(f'tde_support_s{i}', mobile.header_m(str(i),t,s))
# 4) EN flow + metrics
w('flow_support_merged_en', mobile.flow_card("How it works",[("Customer email","arrives in Gmail"),("AI reads the email","topic, urgency, VIP"),("AI closes typical ones","complex → draft to manager"),("Owner","and deadline, alert in Telegram"),("Deadline control","overdue goes to the lead"),("Stats in chat","ask — AI counts")]))
w('mets_support_merged_en', mobile.metrics_card("Results",[("up to 80%","requests without a manager"),("11 h → 30 min","reply to urgent ones"),("100%","requests with an owner and a deadline"),("1 hour","saved daily on sorting")]))
# 5) covers EN
w('x_cover_support_merged_en', mobile.cover_m(["📨 AI for email","Gmail","n8n","Google Sheets","Telegram"]))
w('td_support_merged_cover_en', mobile.cover_m(["🛠 Tech docs","AI classifier","P1–P4","Guardrails","SLA","Escalation","AI analyst"]))
# 6) main stats with 5 cases
def stats_half(items, W=1000, H=430):
    cells = "".join(f'''<div style="border-radius:30px;border:2px solid rgba(255,255,255,.12);background:rgba(255,255,255,.045);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:20px">
<div class="grad fit" style="font-family:U;font-weight:700;font-size:110px;line-height:1.05;white-space:nowrap">{v}</div>
<div style="font-size:40px;line-height:1.2;color:#d3d9e2;margin-top:16px">{l}</div></div>''' for v,l in items)
    return page(W, H, 110, GL, f'<div style="position:absolute;inset:36px 40px;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:26px">{cells}</div>')
w('main_stats1_5_ua', stats_half([("5","кейсів"),("GoIT","на базі реальних проєктів")]))
w('main_stats1_5_en', stats_half([("5","case studies"),("GoIT","based on real projects")]))
# 7) gallery cards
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
w('card_support_merged_ua', card([], [("80%","звернень без менеджера"),("×22","швидше на термінові")], "AI-автопілот підтримки для інтернет-магазину: до 80% типових листів закриває сам, решту віддає відповідальному з дедлайном", CYAN, PINK))
w('card_support_merged_en', card([], [("80%","requests without a manager"),("×22","faster on urgent ones")], "AI Support Autopilot for an Online Store: Closes Up to 80% of Typical Emails Itself, Gives the Rest an Owner and a Deadline", CYAN, PINK))
# 8) EN compact summary
rows=[("Sorting","by hand, ≈ 1 h a day","AI within a minute"),("Typical question","waits for hours","AI replies at once"),
 ("Complex email","written from scratch","ready draft in Gmail"),("Urgent and VIP","drown in routine","first, with a reason"),
 ("Response time","11 h on average","30 min / 2 h / 8 h"),("Overdue","known from complaints","escalated to the lead"),("Statistics","no numbers","ask in the chat")]
r=""
for i,(a1,a,b) in enumerate(rows):
    r+=f'''<div style="display:grid;grid-template-columns:262px 338px 1fr;align-items:center;gap:22px;padding:9px 0;{'border-top:1.5px solid rgba(255,255,255,.08);' if i else ''}">
<div style="font-family:U;font-weight:600;font-size:24px;color:#eef1f5;line-height:1.2;white-space:nowrap">{a1}</div>
<div style="font-size:24px;white-space:nowrap;color:#ff7aa8;line-height:1.25">{a}</div>
<div class="grad" style="font-family:U;font-weight:700;font-size:25px;line-height:1.2;white-space:nowrap">{b}</div></div>'''
body=f'''<div style="padding:40px 46px 40px">
<div style="display:grid;grid-template-columns:262px 338px 1fr;gap:22px;font-size:20px;font-weight:800;letter-spacing:.16em;text-transform:uppercase;padding-bottom:10px"><span style="color:#8a93a3">What</span><span style="color:#ff7aa8">Before</span><span style="color:#2ee59d">After</span></div>
{r}
<div style="margin-top:18px;padding:20px 26px;border-radius:24px;background:linear-gradient(120deg,rgba(255,46,126,.18),rgba(34,195,230,.13),rgba(46,229,157,.18));border:2px solid rgba(255,255,255,.14)">
<div class="grad" style="font-family:U;font-weight:700;font-size:26px">Key takeaway</div>
<div style="font-size:24px;line-height:1.35;color:#eef1f5;margin-top:6px">AI closes typical emails itself, every other request gets an owner and a deadline, overdue ones reach the lead on their own, and the owner sees the numbers for any period.</div></div></div>'''
open(O+'x_sum_support_compact_en.html','w').write(monoize(page(1140,3000,120,GL,body),"ibm-plex-mono",True))
print('ok')
