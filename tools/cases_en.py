import asyncio, sys
sys.path.insert(0,'.')
from playwright.async_api import async_playwright
from case_art import hero, summary2, OUT
from cover_case import cover
D = {
"salon": dict(
 tags=["Lead Funnel","AI Qualification","Klaviyo"],
 steps=[("Ads","Instagram / Facebook"),("Wix landing","form with a -50% offer"),("n8n","Sheets · Telegram · Zoho CRM"),("AI qualification","Hot / Warm / Cold"),("Klaviyo","automated email nurture")],
 mets=[("50 / day","leads with no manual work"),("4 systems","every lead lands instantly"),("3 segments","Hot · Warm · Cold by AI"),("≈ $500","potential / month")],
 rows=[("New request","admin may miss it","instantly in Telegram"),("Data entry","by hand into sheet and CRM","automatic, 4 systems"),("Response speed","~15% of leads wait","every lead visible at once"),("Segmentation","none","AI: Hot / Warm / Cold"),("Follow-up","lead drops out","auto nurture in Klaviyo")],
 main=("Bottom line","The admin no longer copies data between systems — she calls the client and serves guests in the salon. Potentially ≈ $500 extra revenue a month."),
 cov=["💇 Lead Funnel","Wix","Zoho CRM","AI segmentation","Klaviyo"]),
"email": dict(
 tags=["Support AI","Gmail","AI Analytics"],
 steps=[("Customer email","Gmail inbox"),("AI classifier","priority · category · tone"),("P1–P4","alert · draft · reply"),("Log","Google Sheets + Gmail labels"),("AI analyst","stats in a chat")],
 mets=[("20 / 20","accuracy on tests"),("up to 80%","handled without a manager"),("100%","critical → manager instantly"),("0 min","on reports: just ask the chat")],
 rows=[("Typical question","waits hours in the queue","AI replies right away"),("Critical request","lost among routine","to the manager in seconds"),("Complex email","manager writes from scratch","ready draft in Gmail"),("Sorting","by hand","P1–P4 + category label"),("Statistics","no numbers","just ask in the chat")],
 main=("Bottom line","Typical requests close themselves, the manager handles only complex and critical ones, and the owner sees support numbers for any period."),
 cov=["📨 Email AI","P1–P4","Gmail","n8n","AI analyst"]),
"sla": dict(
 tags=["Support AI","SLA","Telegram"],
 steps=[("Customer email","Gmail inbox"),("AI classifier","Chain of Thought · P1–P4"),("Owner + SLA","reply deadline"),("Telegram","ticket to owner ≤ 1 min"),("SLA Watcher","escalation L0 → L1 → L2")],
 mets=[("11 h → 30 min","response to critical"),("≤ 1 min","email → owner in Telegram"),("100%","tickets with owner and SLA"),("≈ 1 h","a day without sorting")],
 rows=[("Inbox sorting","by hand, ≈ 1 h a day","AI in a minute"),("Critical and VIP","lost among spam","P1 / P2 with reasoning"),("Response time","11 h on average","SLA 30 min / 2 h / 8 h"),("Owner","nobody in particular","owner in Telegram"),("Overdue tickets","lead learns from a complaint","escalation L0 → L1 → L2")],
 main=("Bottom line","Every request has an owner and a deadline, and an overdue one reaches the support lead by itself — nothing gets lost."),
 cov=["🚦 SLA","AI classifier","Telegram","n8n","Escalation"]),
"callqa": dict(
 tags=["Call QA","Speech-to-Text","Telegram"],
 steps=[("Call recording","Google Drive folder"),("Deepgram","transcript by speaker"),("AI QA","8 criteria + risk"),("Telegram alert","if score < 3"),("Client email","send in 1 click")],
 mets=[("2–3% → 100%","calls under QA"),("≤ 1 min","to the manager alert"),("8 criteria","agent scoring"),("1 click","apology email to client")],
 rows=[("Quality control","spot checks, 2–3% of calls","100% of calls"),("Critical call","found out from a complaint","alert in ≤ 1 min"),("Agent scores","subjective","8 criteria with quotes"),("Winning client back","nobody writes","ready email in 1 click"),("Cost of analysis","hours of listening","< $0.01 per transcript")],
 main=("Bottom line","No bad call goes unnoticed: the manager learns within a minute and wins the client back with a ready email."),
 cov=["🚩 Call QA","Deepgram","OpenAI","Telegram","Gmail"]),
"calls": dict(
 tags=["Call Analytics","Speech-to-Text","AI Agent"],
 steps=[("Calls","500 a day"),("AssemblyAI","transcription"),("AI analysis","sentiment · category"),("Google Sheets","database of all calls"),("AI agent","stats on request")],
 mets=[("500 / day","calls analysed"),("20% → 100%","QA coverage"),("$700","saved per month"),("0 min","on reports: ask the chat")],
 rows=[("Coverage","100 of 500 calls (20%)","100% of the flow"),("Analysis","listening by hand","AI: sentiment and category"),("Storage","notes in a notebook","database in Google Sheets"),("Statistics","“7 negative today”","ask in chat — agent counts"),("QA team","2 people","1 person, −$700 / month")],
 main=("Bottom line","Quality control moved from manual spot checks to an automated process: call volume grows — the team doesn't."),
 cov=["🎧 Call Analytics","AssemblyAI","OpenRouter","Google Sheets","AI Agent"]),
}
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        jobs=[]
        for k,d in D.items():
            jobs += [(f"hero_{k}_en", hero(d["tags"], "", d["steps"], d["mets"], 440), 1600, 440),
                     (f"sum2_{k}_en", summary2("Before","After", d["rows"], d["main"]), 1600, 600),
                     (f"cover_{k}_en", cover(d["cov"]), 1800, 360)]
        for name, html, w, h in jobs:
            f = OUT/f"{name}.html"; f.write_text(html, encoding="utf-8")
            pg = await b.new_page(viewport={"width":w,"height":h}); await pg.goto(f.as_uri()); await pg.wait_for_timeout(250)
            await pg.screenshot(path=str(OUT/f"{name}.png")); await pg.close()
        await b.close()
asyncio.run(main())
