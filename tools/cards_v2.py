import asyncio, sys
sys.path.insert(0,'.')
from playwright.async_api import async_playwright
from case_art import page, PINK, CYAN, GREEN, OUT
SUB = "<br><span style='font-size:30px;color:#9aa2b1'>{}</span>"
UA = [
 ("voice", ["Voice AI","Lead Gen"], [("5% → 12%","зросла конверсія від ліда до угоди")], "Голосовий AI-агент: BANT-кваліфікація лідів", (PINK,CYAN)),
 ("salon", ["Lead Gen","CRM"], [("50 / день","лідів у CRM без ручної роботи")], "AI-воронка лідів для салону краси", (PINK,GREEN)),
 ("email", ["Support","AI-аналітик"], [("до 80%","звернень закрито без менеджера"+SUB.format("на реальному потоці звернень"))], "AI-автопілот email-підтримки", (CYAN,PINK)),
 ("sla", ["Support","SLA"], [("1 хв","на пріоритет, власника і дедлайн")], "AI-маршрутизація звернень із SLA-контролем", (CYAN,GREEN)),
 ("callqa", ["Call QA","Telegram"], [("100%","дзвінків оцінено за 8 критеріями")], "AI-контроль якості дзвінків підтримки", (GREEN,PINK)),
 ("calls", ["Analytics","Voice"], [("$700","економії на місяць"),("500","дзвінків обробляється щодня")], "AI-аналітика дзвінків і статистика за запитом", (GREEN,CYAN)),
]
EN = [
 ("voice", ["Voice AI","Lead Gen"], [("5% → 12%","lead-to-deal conversion grew")], "Voice AI Agent for BANT Lead Qualification", (PINK,CYAN)),
 ("salon", ["Lead Gen","CRM"], [("50 / day","leads into the CRM, zero manual work")], "AI Lead Funnel for a Beauty Salon", (PINK,GREEN)),
 ("email", ["Support","AI Analyst"], [("up to 80%","requests closed without a manager"+SUB.format("on real support traffic"))], "AI Email Support Autopilot", (CYAN,PINK)),
 ("sla", ["Support","SLA"], [("1 min","to priority, owner and deadline")], "AI Ticket Routing with SLA Control", (CYAN,GREEN)),
 ("callqa", ["Call QA","Telegram"], [("100%","of calls scored on 8 criteria")], "AI Quality Control of Support Calls", (GREEN,PINK)),
 ("calls", ["Analytics","Voice"], [("$700","saved per month"),("500","calls processed every day")], "AI Call Analytics with On-Demand Statistics", (GREEN,CYAN)),
]
def card(tags, mets, title, c1, c2):
    t = "".join(f'<span style="font-size:22px;font-weight:700;padding:7px 18px;border-radius:99px;background:rgba(34,195,230,.13);color:#5fd6ee">{x}</span>' for x in tags)
    m = "".join(f'''<div style="{'padding-left:48px;border-left:2px solid rgba(255,255,255,.15);' if i else ''}">
<div class="grad" style="font-family:U;font-weight:700;font-size:100px;line-height:1.05;white-space:nowrap">{v}</div>
<div style="font-size:38px;color:#d5dae2;font-weight:600;margin-top:10px;line-height:1.2">{l}</div></div>''' for i,(v,l) in enumerate(mets))
    return page(1200, 675, 100, [
        f"width:620px;height:620px;background:{c1};opacity:.55;top:-300px;right:-200px",
        f"width:520px;height:520px;background:{c2};opacity:.35;bottom:-330px;left:-160px",
    ], f"""
<div style="position:absolute;inset:64px 76px;display:flex;flex-direction:column;justify-content:center;gap:14px">
  <div style="display:flex;gap:10px">{t}</div>
  <div style="display:flex;gap:48px;align-items:flex-start;margin-top:8px">{m}</div>
  <div style="font-family:U;font-weight:700;font-size:54px;line-height:1.15;margin-top:22px;max-width:1040px;color:#fff">{title}</div>
</div>""")
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        for suf, data in [("ua",UA),("en",EN)]:
            for k,tags,mets,title,(c1,c2) in data:
                f = OUT/f"card2_{k}_{suf}.html"; f.write_text(card(tags,mets,title,c1,c2), encoding="utf-8")
                pg = await b.new_page(viewport={"width":1200,"height":675}); await pg.goto(f.as_uri()); await pg.wait_for_timeout(300)
                await pg.screenshot(path=str(OUT/f"card2_{k}_{suf}.png")); await pg.close()
        await b.close()
if __name__=='__main__': asyncio.run(main())
