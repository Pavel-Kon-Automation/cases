import asyncio, pathlib, sys
from playwright.async_api import async_playwright

OUT = pathlib.Path("/home/claude/notion-art/out/case"); OUT.mkdir(parents=True, exist_ok=True)
BASE = """
@font-face{font-family:U;src:url(file:///root/.fonts/Unbounded.ttf)}
@font-face{font-family:M;src:url(file:///root/.fonts/Manrope.ttf)}
*{box-sizing:border-box;margin:0}
body{width:%dpx;height:%dpx;overflow:hidden;background:#07090d;color:#eef1f5;font-family:M,sans-serif;position:relative}
.g{position:absolute;border-radius:50%%;filter:blur(%dpx)}
.grid{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px);background-size:48px 48px}
.grad{background:linear-gradient(90deg,#ff2e7e,#22c3e6 55%%,#2ee59d);-webkit-background-clip:text;background-clip:text;color:transparent}
"""

def page(w, h, blur, glows, body):
    g = "".join(f'<div class="g" style="{s}"></div>' for s in glows)
    return f"<html><head><style>{BASE % (w, h, blur)}</style></head><body>{g}<div class='grid'></div>{body}</body></html>"

PINK, CYAN, GREEN = "#e0115f", "#0e8fb0", "#12b872"

def hero(tags, title, steps, metrics, h=560):
    t = "".join(f'<span style="font-size:20px;font-weight:700;padding:7px 16px;border-radius:99px;background:rgba(34,195,230,.13);color:#5fd6ee">{x}</span>' for x in tags)
    cols = ["#ff2e7e", "#c45aa8", "#22c3e6", "#2ec7b3", "#2ee59d"]
    nodes = ""
    for i, (a, b) in enumerate(steps):
        b = b.replace(' → ', '\u00a0→\u00a0').replace('–', '\u2060–\u2060').replace(' ≤ ', ' ≤\u00a0')
        c = cols[i % len(cols)]
        arrow = '' if i == len(steps) - 1 else '<div style="flex:0 0 34px;display:flex;align-items:center;justify-content:center;color:#5b6474;font-size:30px">→</div>'
        nodes += f'''<div style="flex:1;min-width:0;padding:18px 16px;border-radius:20px;border:1.5px solid {c}66;background:rgba(15,20,28,.85);box-shadow:0 0 28px -12px {c}">
<div style="font-family:U;font-weight:600;font-size:25px;color:{c};line-height:1.15">{a}</div>
<div style="font-size:22px;color:#c3cad5;margin-top:8px;line-height:1.3">{b}</div></div>{arrow}'''
    mets = "".join(f'''<div style="flex:1;padding:18px 10px;border-radius:20px;border:1.5px solid rgba(255,255,255,.1);background:rgba(255,255,255,.04);text-align:center">
<div class="grad" style="font-family:U;font-weight:700;font-size:{40 if len(v)<=9 else (32 if len(v)<=12 else 27)}px;line-height:1.1;white-space:nowrap">{v}</div>
<div style="font-size:22px;color:#c3cad5;margin-top:6px">{l}</div></div>''' for v, l in metrics)
    return page(1600, h, 120, [
        f"width:800px;height:800px;background:{PINK};opacity:.5;top:-430px;right:-200px",
        f"width:700px;height:700px;background:{CYAN};opacity:.4;bottom:-460px;left:200px",
        f"width:500px;height:500px;background:{GREEN};opacity:.28;top:120px;left:-330px",
    ], f'''<div style="position:absolute;inset:56px 72px;display:flex;flex-direction:column;gap:34px">
<div style="display:flex;gap:10px">{t}</div>
{('<div style="font-family:U;font-weight:700;font-size:50px;line-height:1.12;margin-top:-14px">'+title+'</div>') if title else ''}
<div style="display:flex;align-items:stretch">{nodes}</div>
<div style="display:flex;gap:16px">{mets}</div></div>''')

def header(n, en, sub):
    return page(1600, 150, 70, [
        f"width:420px;height:420px;background:{PINK};opacity:.35;top:-300px;right:80px",
        f"width:380px;height:380px;background:{CYAN};opacity:.3;bottom:-300px;right:-120px",
    ], f'''<div style="position:absolute;left:56px;top:50%;transform:translateY(-50%);display:flex;align-items:center;gap:30px">
<div class="grad" style="font-family:U;font-weight:700;font-size:72px;line-height:1">{n}</div>
<div style="width:2px;height:70px;background:rgba(255,255,255,.15)"></div>
<div><div style="font-family:U;font-weight:600;font-size:40px;line-height:1.05">{en}</div>
<div style="font-size:29px;color:#c3cad5;margin-top:8px">{sub}</div></div></div>''')

HEADERS = {
 "ua": [("1","Title","Назва агента"),("2","Context","Бізнес і поточний процес"),("3","Problem","Що не працювало"),("4","Solution","Логіка агента"),
        ("5","Process","Prompt design → API integration → n8n workflow"),("6","Results","Цифри та ефект"),("7","Tech Stack","Інструменти"),("8","Screenshots / Workflow","Схема, скріншоти, відео")],
 "en": [("1","Title","Agent name"),("2","Context","Business and current process"),("3","Problem","What wasn't working"),("4","Solution","Agent logic"),
        ("5","Process","Prompt design → API integration → n8n workflow"),("6","Results","Numbers and impact"),("7","Tech Stack","Tools"),("8","Screenshots / Workflow","Diagram, screenshots, video")],
}

SECTIONS = {
 "ua": [("1","Context","Бізнес і поточний процес"),("2","Problem","Що не працювало"),("3","Solution","Логіка агента"),
        ("4","Process","Prompt design → API integration → n8n workflow"),("5","Results","Цифри та ефект"),("6","Tech Stack","Інструменти"),
        ("7","Screenshots / Workflow","Схема, скріншоти, відео"),("8","Summary","Підсумок")],
 "en": [("1","Context","Business and current process"),("2","Problem","What wasn't working"),("3","Solution","Agent logic"),
        ("4","Process","Prompt design → API integration → n8n workflow"),("5","Results","Numbers and impact"),("6","Tech Stack","Tools"),
        ("7","Screenshots / Workflow","Diagram, screenshots, video"),("8","Summary","Takeaways")],
}

def summary(cards, line):
    cols = ["#ff2e7e", "#22c3e6", "#2ee59d"]
    cs = "".join(f'''<div style="flex:1;padding:26px 26px;border-radius:22px;border:1.5px solid {cols[i]}55;background:rgba(15,20,28,.85);box-shadow:0 0 30px -14px {cols[i]}">
<div style="font-family:U;font-weight:600;font-size:25px;color:{cols[i]}">{a}</div>
<div class="grad" style="font-family:U;font-weight:700;font-size:44px;line-height:1.1;margin:14px 0 10px;white-space:nowrap">{v}</div>
<div style="font-size:19px;color:#b3bac6;line-height:1.35">{b}</div></div>''' for i, (a, v, b) in enumerate(cards))
    return page(1600, 410, 110, [
        f"width:700px;height:700px;background:{PINK};opacity:.4;top:-420px;left:-120px",
        f"width:700px;height:700px;background:{GREEN};opacity:.3;bottom:-470px;right:-100px",
    ], f'''<div style="position:absolute;inset:52px 64px;display:flex;flex-direction:column;gap:30px">
<div style="display:flex;gap:20px">{cs}</div>
<div style="padding:20px 28px;border-radius:18px;background:rgba(255,255,255,.05);border:1.5px solid rgba(255,255,255,.1);font-size:23px;line-height:1.4;color:#e6e9ee">{line}</div></div>''')

SUMMARIES = {
 "voice_ua": ([("Швидкість","30 с","дзвінок новому ліду замість години в черзі — лід не холоне"),
               ("Продажі","5% → 12%","конверсія лід → угода: менеджер спершу бере Hot і Warm"),
               ("Контроль","0 хв","на щотижневий звіт CEO — вузькі місця воронки видно щоп'ятниці")],
              "<b>Результат:</b> перший дзвінок, кваліфікацію й аналітику бере на себе AI — менеджер працює лише з тими, хто готовий купувати."),
 "voice_en": ([("Speed","30 s","to call a new lead instead of hours in the queue — leads stay warm"),
               ("Sales","5% → 12%","lead-to-deal conversion: managers call Hot and Warm first"),
               ("Control","0 min","spent on the weekly CEO report — funnel bottlenecks visible every Friday")],
              "<b>Outcome:</b> AI handles the first call, qualification and analytics — managers only talk to people ready to buy."),
}


def summary2(lbl_before, lbl_after, rows, main):
    r = ""
    for i,(what, a, b) in enumerate(rows):
        r += f'''<div style="display:grid;grid-template-columns:340px 430px 70px 1fr;align-items:center;padding:16px 0;{'border-top:1px solid rgba(255,255,255,.08);' if i else ''}">
<div style="font-family:U;font-weight:600;font-size:22px;color:#e6e9ee">{what}</div>
<div style="font-size:22px;color:#ff7aa8;text-decoration:line-through;text-decoration-color:rgba(255,122,168,.45)">{a}</div>
<div style="font-size:28px;color:#5b6474;text-align:center">→</div>
<div class="grad" style="font-family:U;font-weight:700;font-size:27px">{b}</div></div>'''
    return page(1600, 600, 110, [
        f"width:700px;height:700px;background:{PINK};opacity:.38;top:-420px;left:-160px",
        f"width:760px;height:760px;background:{GREEN};opacity:.3;bottom:-500px;right:-140px",
        f"width:500px;height:500px;background:{CYAN};opacity:.25;top:-300px;right:200px",
    ], f'''<div style="position:absolute;inset:44px 64px;display:flex;flex-direction:column;gap:22px">
<div style="padding:22px 30px 10px;border-radius:24px;background:rgba(12,16,22,.82);border:1.5px solid rgba(255,255,255,.1)">
<div style="display:grid;grid-template-columns:340px 430px 70px 1fr;font-size:18px;letter-spacing:.12em;text-transform:uppercase;color:#7d8594;padding-bottom:6px">
<div></div><div style="color:#ff7aa8">{lbl_before}</div><div></div><div style="color:#2ee59d">{lbl_after}</div></div>{r}</div>
<div style="display:flex;align-items:center;gap:22px;padding:22px 30px;border-radius:22px;background:linear-gradient(90deg,rgba(255,46,126,.16),rgba(34,195,230,.12),rgba(46,229,157,.16));border:1.5px solid rgba(255,255,255,.14)">
<div class="grad" style="font-family:U;font-weight:700;font-size:26px;white-space:nowrap">{main[0]}</div>
<div style="width:2px;height:40px;background:rgba(255,255,255,.18)"></div>
<div style="font-size:23px;line-height:1.4;color:#eef1f5">{main[1]}</div></div></div>''')

SUMMARIES2 = {
 "voice_ua": ("Було", "Стало", [
   ("Перший дзвінок", "через години, в порядку черги", "за 30 секунд"),
   ("Кваліфікація ліда", "20 хв роботи менеджера", "0 хв — робить AI"),
   ("Конверсія в угоду", "5%", "12%"),
   ("Аналіз розмов", "ніхто не слухає", "100% розмов щодня"),
   ("Звіт для CEO", "вручну, нерегулярно", "сам щоп'ятниці в Telegram")],
   ("Головне", "AI бере на себе перший дзвінок, відбір і аналітику — менеджер говорить лише з тими, хто готовий купувати.")),
 "voice_en": ("Before", "After", [
   ("First call", "hours later, in queue order", "within 30 seconds"),
   ("Lead qualification", "20 min of manager time", "0 min — done by AI"),
   ("Lead-to-deal conversion", "5%", "12%"),
   ("Call analysis", "nobody listens", "100% of calls daily"),
   ("CEO report", "manual, irregular", "auto every Friday in Telegram")],
   ("Bottom line", "AI handles the first call, qualification and analytics — managers only talk to people ready to buy.")),
}

HEROES = {
 "voice_ua": (["Voice AI", "Lead Gen", "Zoho CRM"], "",
   [("Заявка","лендинг → Zoho CRM"),("AI-дзвінок","агентка Діана телефонує сама"),("BANT","потреба · бюджет · рішення · терміни"),("CRM","AI-score · Hot / Warm / Cold"),("Аналітика","аналіз розмов щодня, звіт CEO щоп'ятниці")],
   [("30 с","від заявки до дзвінка"),("20 хв → 0","кваліфікація ліда"),("5% → 12%","конверсія лід → угода"),("100%","розмов з AI-аналізом")], 440),
 "voice_en": (["Voice AI", "Lead Gen", "Zoho CRM"], "",
   [("New lead","landing → Zoho CRM"),("AI call","agent Diana calls the lead herself"),("BANT","need · budget · authority · timeline"),("CRM","AI score · Hot / Warm / Cold"),("Analytics","daily call analysis, CEO report on Fridays")],
   [("30 s","from lead to call"),("20 min → 0","lead qualification"),("5% → 12%","lead-to-deal conversion"),("100%","calls analysed by AI")], 440),
}

async def main(which):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        jobs = []
        if which in ("headers", "all"):
            for lang, items in HEADERS.items():
                for n, en, sub in items:
                    jobs.append((f"h{n}_{lang}", header(n, en, sub), 1600, 150))
        if which in ("sections", "all"):
            for lang, items in SECTIONS.items():
                for n, en, sub in items:
                    jobs.append((f"s{n}_{lang}", header(n, en, sub), 1600, 150))
        for key, args in SUMMARIES.items():
            if which in ("all", "sum_" + key):
                jobs.append((f"sum_{key}", summary(*args), 1600, 410))
        for key, args in SUMMARIES2.items():
            if which in ("all", "sum2_" + key):
                jobs.append((f"sum2_{key}", summary2(*args), 1600, 600))
        for key, args in HEROES.items():
            if which in ("all", key):
                jobs.append((f"hero_{key}", hero(*args), 1600, args[4] if len(args) > 4 else 560))
        for name, html, w, h in jobs:
            f = OUT / f"{name}.html"; f.write_text(html, encoding="utf-8")
            pg = await b.new_page(viewport={"width": w, "height": h})
            await pg.goto(f.as_uri()); await pg.wait_for_timeout(300)
            await pg.screenshot(path=str(OUT / f"{name}.png")); await pg.close()
        await b.close()

if __name__ == "__main__":
    asyncio.run(main(sys.argv[1] if len(sys.argv) > 1 else "all")); print("done")
