"""Main-page blocks 'How I work' (5 step cards) + 'Key expertise' (5 cards), UA and EN."""
import asyncio, sys, json
sys.path.insert(0,'/home/claude/notion-art')
from playwright.async_api import async_playwright
from mobile import page, GL, OUT, COLS, PINK, CYAN, nb
from mono_cmp import monoize
from roundify import roundify
L={}
L['ua']=dict(
 how_head=("Як я працюю","Від розбору до результату в цифрах"),
 exp_head=("Ключова експертиза","Що я автоматизую і що це дає бізнесу"),
 step_lbl="КРОК", next_lbl="далі → крок", done_lbl="✓ результат", before="БУЛО", after="СТАЛО",
 steps=[("Розбираю, як усе працює зараз","Безкоштовна розмова на 15 хвилин. Дивлюся на цифри: скільки звернень чи заявок, про що питають найчастіше, на якому етапі клієнти губляться, скільки часу команда витрачає на одне й те саме."),
 ("Шукаю справжню причину, а не наслідок","«Треба більше людей» чи «треба відповідати швидше» — зазвичай лише наслідок. Ставлю питання «чому?», поки не дійду до причини, яку можна прибрати один раз. Часто виявляється, що половина звернень однакові, і людей наймати не потрібно."),
 ("Рахую вигоду і показую план","Скільки проблема коштує зараз (зарплати, втрачені клієнти, погані відгуки), скільки коштуватиме рішення і за скільки воно окупиться. Власник отримує короткий план: проблема → причина → рішення → вигода → етапи. Інструменти підбираю під розмір і бюджет бізнесу, а не найдорожчі."),
 ("Запускаю поетапно і без ризику","Спершу автоматизую 1–2 найпростіші типи звернень. Система працює паралельно з командою, і клієнт завжди може перейти на живу людину. Коли все працює стабільно, розширюю на інші звернення й канали."),
 ("Підтримую і показую результат у цифрах","Сповіщення, якщо щось зламалось, проста інструкція для команди, доналаштування за реальними даними і підсумок «було → стало»: як швидко відповідають клієнтам, скільки звернень закривається без менеджера, скільки годин звільнилось у команди.")],
 exp=[("⚙️","Автоматизація бізнес-процесів","Розбираю процеси й цифри бізнесу, знаходжу справжню причину проблеми, рахую вигоду і автоматизую те, що окупиться найшвидше.","власник бачить завал і наймає ще людей, а причина лишається.","рутина працює сама цілодобово, жодне звернення не губиться, команда звільняє години щодня на складні задачі, а бізнес росте без зайвих зарплат."),
 ("🎙️","Голосові AI-агенти","AI-агент сам телефонує новим клієнтам, з'ясовує, що їм потрібно, який бюджет і коли планують купувати, і записує все в CRM.","менеджер передзвонює через кілька годин, клієнт уже купив у конкурента.","кожен новий клієнт отримує дзвінок через 30 секунд після того, як залишив заявку, навіть якщо це було вночі чи у вихідні. Менеджер одразу бачить, кому дзвонити першим, а покупки роблять 12% заявок замість 5%."),
 ("📥","Обробка заявок і CRM","Заявки з сайту й реклами самі потрапляють у CRM, AI визначає, хто готовий купити зараз, а хто пізніше, менеджер одразу отримує сповіщення, а клієнти — листи-нагадування.","заявки губляться в пошті й месенджерах, частину забувають.","100% заявок у CRM за хвилину, жодна не втрачається, менеджер не вносить нічого вручну."),
 ("💬","Автоматизація підтримки клієнтів","AI сортує звернення за терміновістю, сам відповідає на типові питання, призначає відповідального й термін відповіді, а ті, що зависли, передає старшим фахівцям.","термінові листи чекали до 11 годин, усі звернення розбирали вручну.","до 80% звернень закриваються без менеджера, на термінові — відповідь за 30 хвилин, жодне звернення не лишається без відповідального."),
 ("📞","Аналітика й контроль якості дзвінків","AI розшифровує всі дзвінки, оцінює якість розмови й настрій клієнта, одразу повідомляє керівнику про незадоволених і відповідає на питання про статистику прямо в чаті.","вибірково слухали 20% дзвінків, а про незадоволених клієнтів дізнавались уже з поганих відгуків.","перевіряються 100% дзвінків. Через хвилину після проблемної розмови керівник отримує сповіщення і сформований AI‑агентом лист клієнту з рішенням проблеми, який надсилається одним кліком, і встигає все владнати, поки клієнт не залишив поганий відгук чи не пішов до конкурента. Звіт — за секунди, а на контролі економія $700 на місяць.")],
 hl=["цілодобово","жодне звернення не губиться","30 секунд","12% заявок замість 5%","100% заявок у CRM за хвилину","до 80% звернень","30 хвилин","100% дзвінків","Через хвилину","$700 на місяць"])
L['en']=dict(
 how_head=("How I work","From audit to results in numbers"),
 exp_head=("Key expertise","What I automate and how it helps business"),
 step_lbl="STEP", next_lbl="next → step", done_lbl="✓ result", before="BEFORE", after="AFTER",
 steps=[("I look at how everything works now","A free 15-minute call. I look at the numbers: how many requests or leads come in, what people ask most often, at which stage clients drop off, how much time the team spends on the same tasks."),
 ("I find the real cause, not the symptom","“We need more people” or “we need to reply faster” is usually just a symptom. I keep asking “why?” until I reach a cause that can be removed once. Often half of all requests turn out to be the same, and there is no need to hire."),
 ("I calculate the benefit and show the plan","What the problem costs now (salaries, lost clients, bad reviews), what the solution will cost and how fast it pays off. The owner gets a short plan: problem → cause → solution → benefit → stages. I pick tools to fit the size and budget of the business, not the most expensive ones."),
 ("I launch step by step, without risk","First I automate 1–2 of the simplest request types. The system runs alongside the team, and a client can always switch to a real person. Once everything runs smoothly, I expand to other requests and channels."),
 ("I support it and show results in numbers","Alerts if something breaks, a simple guide for the team, fine-tuning on real data and a before → after summary: how fast clients get answers, how many requests are closed without a manager, how many hours the team got back.")],
 exp=[("⚙️","Business Process Automation","I analyse the processes and numbers of a business, find the real cause of the problem, calculate the benefit and automate what pays off fastest.","the owner sees the overload and hires more people, but the cause stays.","routine runs on its own 24/7, no request gets lost, the team frees up hours every day for complex tasks, and the business grows without extra salaries."),
 ("🎙️","Voice AI Agents","An AI agent calls new clients itself, finds out what they need, their budget and when they plan to buy, and logs everything in the CRM.","a manager calls back hours later, and the client has already bought from a competitor.","every new client gets a call 30 seconds after leaving a request, even at night or on weekends. The manager instantly sees who to call first, and 12% of leads instead of 5% turn into sales."),
 ("📥","Lead Processing & CRM","Leads from the website and ads go into the CRM automatically, AI identifies who is ready to buy now and who later, the manager gets an instant alert, and clients get reminder emails.","leads get lost in email and messengers, some are forgotten.","100% of leads in the CRM within a minute, none get lost, the manager enters nothing by hand."),
 ("💬","Customer Support Automation","AI sorts requests by urgency, answers typical questions itself, assigns an owner and a reply deadline, and passes stuck requests to senior specialists.","urgent emails waited up to 11 hours, every request was sorted by hand.","up to 80% of requests are closed without a manager, urgent ones get a reply within 30 minutes, no request is left without an owner."),
 ("📞","Call Analytics & Quality Control","AI transcribes every call, rates the conversation quality and the client's mood, instantly alerts the manager about unhappy clients and answers statistics questions right in the chat.","only 20% of calls were spot-checked, and unhappy clients were discovered through bad reviews.","100% of calls are checked. A minute after a problem call, the manager gets an alert and an email to the client with a solution to the problem, drafted by the AI agent and sent in one click, and has time to fix things before the client leaves a bad review or goes to a competitor. Reports in seconds, and $700 a month saved on quality control.")],
 hl=["24/7","no request gets lost","30 seconds","12% of leads instead of 5%","100% of leads in the CRM within a minute","up to 80% of requests","within 30 minutes","100% of calls","A minute after","$700 a month"])

def head(title,sub,W=1100,H=210):
    return page(W,H,70,[f"width:420px;height:420px;background:{PINK};opacity:.38;top:-300px;right:40px",
        f"width:380px;height:380px;background:{CYAN};opacity:.32;bottom:-300px;right:-160px"],
    f'''<div style="position:absolute;left:56px;right:40px;top:50%;transform:translateY(-50%)">
<div class="grad" style="font-family:U;font-weight:700;font-size:70px;line-height:1.05">{title}</div>
<div style="font-size:42px;color:#c9d0da;margin-top:14px;line-height:1.1">{sub}</div></div>''')

def step(d,i,title,text,W=1000,H=2400):
    c=COLS[i]; n=5
    dots="".join(f'<span style="width:{40 if k==i else 16}px;height:16px;border-radius:9px;background:{COLS[k] if k<=i else "rgba(255,255,255,.14)"};display:inline-block"></span>' for k in range(n))
    nxt=(f'<span style="padding:12px 26px;border-radius:99px;border:2px solid {COLS[i+1]};color:{COLS[i+1]};font-size:32px;font-weight:700;box-shadow:0 0 24px -8px {COLS[i+1]}">{d["next_lbl"]} {i+2}</span>'
         if i<n-1 else f'<span style="padding:12px 26px;border-radius:99px;border:2px solid #2ee59d;color:#2ee59d;font-size:32px;font-weight:700;background:rgba(46,229,157,.1)">{d["done_lbl"]}</span>')
    return page(W,H,120,GL,f'''<div id=c style="position:absolute;left:56px;right:56px;top:56px;display:flex;flex-direction:column;gap:30px">
<div style="display:flex;align-items:center;gap:28px"><div style="flex:0 0 110px;height:110px;border-radius:50%;border:4px solid {c};display:flex;align-items:center;justify-content:center;font-family:U;font-weight:700;font-size:54px;color:{c};background:#0b0f15;box-shadow:0 0 34px -6px {c}">{i+1}</div>
<div><div style="font-size:30px;font-weight:800;letter-spacing:.16em;color:#9aa3b2">{d["step_lbl"]} {i+1} / {n}</div><div style="display:flex;gap:10px;margin-top:14px">{dots}</div></div></div>
<div style="font-family:U;font-weight:700;font-size:56px;line-height:1.1;color:{c}">{title}</div>
<div id=t style="font-size:44px;line-height:1.26;color:#e6eaf0">{text}</div>
<div style="display:flex;justify-content:flex-end;margin-top:6px">{nxt}</div></div>''')

def card(d,i,icon,title,desc,before,after,W=1000,H=2400):
    c=COLS[i]; a=nb(after)
    for x in d['hl']: a=a.replace(x,f'<b style="color:#6ff0b6;font-weight:700">{x}</b>')
    return page(W,H,120,GL,f'''<div id=c style="position:absolute;left:56px;right:56px;top:56px;display:flex;flex-direction:column;gap:28px">
<div style="display:flex;align-items:center;gap:24px"><div style="flex:0 0 96px;height:96px;border-radius:26px;border:3px solid {c};display:flex;align-items:center;justify-content:center;font-size:52px;background:#0b0f15;box-shadow:0 0 30px -6px {c}">{icon}</div>
<div style="font-family:U;font-weight:700;font-size:56px;line-height:1.08;color:{c}">{title}</div></div>
<div style="font-size:44px;line-height:1.24;color:#e6eaf0">{desc}</div>
<div style="padding:26px 30px;border-radius:26px;border:2px solid rgba(255,122,168,.35);background:rgba(255,46,126,.07)">
<div style="font-size:30px;font-weight:800;letter-spacing:.14em;color:#ff7aa8">{d["before"]}</div>
<div style="font-size:42px;line-height:1.22;color:#d3d9e2;margin-top:6px">{before}</div></div>
<div id=t style="padding:26px 30px;border-radius:26px;border:2px solid rgba(46,229,157,.4);background:rgba(46,229,157,.08)">
<div style="font-size:30px;font-weight:800;letter-spacing:.14em;color:#2ee59d">{d["after"]}</div>
<div style="font-size:42px;line-height:1.22;color:#eef1f5;margin-top:6px">{a}</div></div></div>''')

PAIR={0:[0,1],1:[0,1],2:[2,3],3:[2,3],4:[4]}
async def build(lang):
    d=L[lang]; M=lambda h: monoize(h,"ibm-plex-mono",True)
    groups={"st":[M(step(d,i,*s)) for i,s in enumerate(d['steps'])],"ex":[M(card(d,i,*e)) for i,e in enumerate(d['exp'])]}
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
        for nm,(t,s) in (("how_head",d['how_head']),("exp_head",d['exp_head'])):
            n=f"{lang}_{nm}"; f=OUT/f"{n}.html"; f.write_text(M(head(t,s)),encoding="utf-8")
            pg=await br.new_page(viewport={"width":1100,"height":210}); await pg.goto(f.as_uri()); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(400)
            await pg.screenshot(path=str(OUT/f"{n}.png")); await pg.close(); roundify(str(OUT/f"{n}.png"),str(OUT/f"{n}_r.png"))
        for g,htmls in groups.items():
            pgs=[]
            for i,h in enumerate(htmls):
                n=f"{lang}_{g}_{i}"; f=OUT/f"{n}.html"; f.write_text(h,encoding="utf-8")
                pg=await br.new_page(viewport={"width":1000,"height":800}); await pg.goto(f.as_uri()); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(400)
                pgs.append((n,pg,await pg.evaluate("Math.ceil(document.getElementById('c').getBoundingClientRect().bottom)+56")))
            for i,(n,pg,h) in enumerate(pgs):
                H=max(pgs[k][2] for k in PAIR[i])
                await pg.evaluate(f"document.body.style.height='{H}px';const c=document.getElementById('c');c.style.bottom='56px';document.getElementById('t').style.flex='1'")
                await pg.set_viewport_size({"width":1000,"height":H}); await pg.screenshot(path=str(OUT/f"{n}.png")); await pg.close()
                roundify(str(OUT/f"{n}.png"),str(OUT/f"{n}_r.png")); print(n,H)
        await br.close()
if __name__=="__main__":
    for lg in sys.argv[1:] or ["ua","en"]: asyncio.run(build(lg))
