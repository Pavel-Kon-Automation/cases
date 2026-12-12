"""Mobile-friendly art for all 6 cases: plain-language steps, business-value metrics, mixed fonts (Unbounded + IBM Plex Mono)."""
import asyncio, sys
sys.path.insert(0, '/home/claude/notion-art')
from mobile import *
from mono_cmp import monoize

COV = {
 "voice":  ["🎙 Voice AI", "HAPP", "Zoho CRM", "n8n", "Telegram"],
 "salon":  ["💇 Lead Funnel", "Wix", "Zoho CRM", "Telegram", "Klaviyo"],
 "email":  ["📨 Email AI", "Gmail", "n8n", "Google Sheets"],
 "sla":    ["🚦 Support AI", "Gmail", "Telegram", "n8n", "Google Sheets"],
 "callqa": ["🚩 Call QA", "Deepgram", "OpenAI", "Telegram", "Gmail"],
}

UA = {
"voice": dict(
 steps=[("Нова заявка","з сайту одразу в Zoho CRM"),("AI-дзвінок","агентка Діана телефонує сама"),("Готовність до покупки","потреба, бюджет, терміни"),("Оцінка в CRM","гарячий / теплий / холодний"),("Звіт керівнику","аналіз розмов щодня, звіт щоп'ятниці")],
 mets=[("30 с","від заявки до дзвінка"),("20 хв → 0","час менеджера на ліда"),("5% → 12%","заявок стають продажами"),("100%","розмов з AI-аналізом")],
 rows=[("Перший дзвінок","через години, в порядку черги","за 30 секунд"),("Час менеджера на ліда","20 хв","0 хв — робить AI"),("Заявки → продажі","5%","12%"),("Аналіз розмов","ніхто не слухає","100% розмов щодня"),("Звіт керівнику","вручну, нерегулярно","сам щоп'ятниці в Telegram")],
 main=("Головне","AI бере на себе перший дзвінок, відбір і аналітику — менеджер говорить лише з тими, хто готовий купувати.")),
"salon": dict(
 steps=[("Реклама","Instagram / Facebook"),("Заявка на сайті","форма з офером −50% (Wix)"),("Миттєво всюди","таблиця, Telegram адміну, CRM"),("AI-оцінка клієнта","гарячий / теплий / холодний"),("Листи-нагадування","надсилаються самі (Klaviyo)")],
 mets=[("50 / день","заявок без ручної роботи"),("100%","оброблених заявок"),("миттєво","заявка в Telegram адміну"),("≈ $500","потенційно на місяць")],
 rows=[("Нова заявка","адмін може не помітити","миттєво в Telegram"),("Перенесення даних","вручну в таблицю і CRM","автоматично всюди"),("Швидкість відповіді","~15% заявок чекають","кожна заявка одразу видна"),("Оцінка клієнтів","немає","AI: гарячий / теплий / холодний"),("Повторний контакт","клієнт випадає","листи-нагадування самі")],
 main=("Головне","Адміністратор не переносить дані між системами — він дзвонить клієнту й обслуговує його в салоні. Потенційно ≈ $500 доходу на місяць.")),
"email": dict(
 steps=[("Лист клієнта","приходить у Gmail"),("AI читає лист","терміновість, тема, настрій"),("Дія за терміновістю","відповідь, чернетка або сигнал менеджеру"),("Облік","таблиця + мітки в Gmail"),("Статистика в чаті","питаєш — AI рахує")],
 mets=[("секунди","відповідь на типові листи"),("до 80%","звернень без менеджера"),("100%","термінових — одразу менеджеру"),("миттєво","звіти: просто питаєте в чаті")],
 rows=[("Типове питання","чекає годинами в черзі","AI відповідає одразу"),("Термінове звернення","тоне серед рутини","менеджеру за секунди"),("Складний лист","менеджер пише з нуля","готова чернетка в Gmail"),("Сортування","вручну","за терміновістю + мітка теми"),("Статистика","немає цифр","питаєш у чаті")],
 main=("Головне","Типові звернення закриваються самі, менеджер працює лише зі складними й терміновими, а власник бачить цифри за будь-який період.")),
"sla": dict(
 steps=[("Лист клієнта","приходить у Gmail"),("AI визначає терміновість","від критичного до звичайного"),("Відповідальний + дедлайн","у кожного звернення"),("Сповіщення","відповідальному в Telegram ≤ 1 хв"),("Контроль строків","прострочене йде керівнику")],
 mets=[("11 год → 30 хв","відповідь на термінові"),("≤ 1 хв","лист → відповідальному"),("100%","звернень із відповідальним і дедлайном"),("≈ 1 год","щодня без сортування")],
 rows=[("Сортування пошти","вручну, ≈ 1 год на день","AI за хвилину"),("Термінові й VIP","губляться серед спаму","першими, з поясненням"),("Час відповіді","у середньому 11 год","30 хв / 2 год / 8 год"),("Відповідальний","ніхто конкретно","людина в Telegram"),("Прострочені звернення","керівник дізнається зі скарги","самі йдуть керівнику")],
 main=("Головне","Кожне звернення має відповідального й дедлайн, а прострочене саме доходить до керівника — нічого не губиться.")),
"callqa": dict(
 steps=[("Запис дзвінка","з папки Google Drive"),("Розшифровка розмови","голос → текст (Deepgram)"),("AI-оцінка","якість розмови й ризик втратити клієнта"),("Сигнал керівнику","у Telegram, якщо розмова погана"),("Лист клієнту","вибачення в 1 клік")],
 mets=[("2–3% → 100%","дзвінків під контролем"),("секунди","замість годин прослуховування записів"),("1 хв","і керівник уже знає про незадоволеного клієнта"),("1 клік","лист-вибачення клієнту")],
 rows=[("Контроль якості","вибірково 2–3% дзвінків","100% дзвінків"),("Погана розмова","дізнаються зі скарги","керівнику за ≤ 1 хв"),("Оцінки операторів","суб'єктивні","за критеріями з цитатами"),("Повернення клієнта","ніхто не пише","готовий лист в 1 клік"),("Вартість аналізу","години прослуховування","< $0,01 за дзвінок")],
 main=("Головне","Жодна погана розмова не лишається непоміченою: керівник дізнається за хвилину й одразу повертає клієнта готовим листом.")),
"calls": dict(
 steps=[("Дзвінки","500 на день"),("Розшифровка розмови","голос → текст (AssemblyAI)"),("AI-оцінка","настрій клієнта й тема звернення"),("База дзвінків","усе в Google Sheets"),("Статистика в чаті","питаєш — AI-агент рахує")],
 mets=None, rows=None, main=None),
}

EN = {
"voice": dict(
 steps=[("New lead","from the website straight to Zoho CRM"),("AI call","agent Diana calls the lead herself"),("Purchase readiness","need, budget, timeline"),("Score in CRM","hot / warm / cold"),("Report to the owner","daily call analysis, report on Fridays")],
 mets=[("30 s","from lead to call"),("20 min → 0","manager time per lead"),("5% → 12%","leads turn into sales"),("100%","calls analysed by AI")],
 rows=[("First call","hours later, in queue order","within 30 seconds"),("Manager time per lead","20 min","0 min — done by AI"),("Leads → sales","5%","12%"),("Call analysis","nobody listens","100% of calls daily"),("Owner report","manual, irregular","auto every Friday in Telegram")],
 main=("Bottom line","AI handles the first call, the screening and the analytics — managers only talk to people ready to buy.")),
"salon": dict(
 steps=[("Ads","Instagram / Facebook"),("Website request","form with a −50% offer (Wix)"),("Instantly everywhere","sheet, admin's Telegram, CRM"),("AI client score","hot / warm / cold"),("Reminder emails","sent automatically (Klaviyo)")],
 mets=[("50 / day","leads with no manual work"),("100%","leads handled"),("instantly","lead in the admin's Telegram"),("≈ $500","potential per month")],
 rows=[("New request","admin may miss it","instantly in Telegram"),("Data entry","by hand into sheet and CRM","automatic, everywhere"),("Response speed","~15% of leads wait","every lead visible at once"),("Client scoring","none","AI: hot / warm / cold"),("Follow-up","client drops out","reminder emails go out by themselves")],
 main=("Bottom line","The admin no longer copies data between systems — she calls the client and serves guests in the salon. Potentially ≈ $500 extra revenue a month.")),
"email": dict(
 steps=[("Customer email","arrives in Gmail"),("AI reads it","urgency, topic, mood"),("Action by urgency","reply, draft or alert to a manager"),("Log","sheet + Gmail labels"),("Stats in chat","ask — AI counts")],
 mets=[("seconds","to answer typical emails"),("up to 80%","handled without a manager"),("100%","urgent → manager instantly"),("instantly","reports: just ask the chat")],
 rows=[("Typical question","waits hours in the queue","AI replies right away"),("Urgent request","lost among routine","to the manager in seconds"),("Complex email","manager writes from scratch","ready draft in Gmail"),("Sorting","by hand","by urgency + topic label"),("Statistics","no numbers","just ask in the chat")],
 main=("Bottom line","Typical requests close themselves, the manager handles only complex and urgent ones, and the owner sees support numbers for any period.")),
"sla": dict(
 steps=[("Customer email","arrives in Gmail"),("AI sets urgency","from critical to routine"),("Owner + deadline","for every request"),("Notification","to the owner in Telegram ≤ 1 min"),("Deadline control","overdue goes to the lead")],
 mets=[("11 h → 30 min","response to urgent"),("≤ 1 min","email → owner"),("100%","requests with an owner and a deadline"),("≈ 1 h","a day without sorting")],
 rows=[("Inbox sorting","by hand, ≈ 1 h a day","AI in a minute"),("Urgent and VIP","lost among spam","first in line, with reasoning"),("Response time","11 h on average","30 min / 2 h / 8 h"),("Owner","nobody in particular","a person in Telegram"),("Overdue requests","lead learns from a complaint","go to the lead by themselves")],
 main=("Bottom line","Every request has an owner and a deadline, and an overdue one reaches the support lead by itself — nothing gets lost.")),
"callqa": dict(
 steps=[("Call recording","from a Google Drive folder"),("Call transcript","voice → text (Deepgram)"),("AI review","call quality and risk of losing the client"),("Alert to manager","in Telegram if the call went badly"),("Client email","apology in 1 click")],
 mets=[("2–3% → 100%","calls under control"),("seconds","instead of hours listening to recordings"),("1 min","and the manager already knows about an unhappy client"),("1 click","apology email to the client")],
 rows=[("Quality control","spot checks, 2–3% of calls","100% of calls"),("Bad call","found out from a complaint","to the manager in ≤ 1 min"),("Agent scores","subjective","by criteria with quotes"),("Winning client back","nobody writes","ready email in 1 click"),("Cost of analysis","hours of listening","< $0.01 per call")],
 main=("Bottom line","No bad call goes unnoticed: the manager learns within a minute and wins the client back with a ready email.")),
"calls": dict(
 steps=[("Calls","500 a day"),("Call transcript","voice → text (AssemblyAI)"),("AI review","client's mood and topic"),("Call database","everything in Google Sheets"),("Stats in chat","ask — the AI agent counts")],
 mets=None, rows=None, main=None),
}

def jobs():
    j = []
    for k, tags in COV.items():
        j.append((f"x_cover_{k}", cover_m(tags), 1800, 360))
    for lang, D, ft, mt, (b, a) in (("ua", UA, "Як працює", "Результат", ("Було", "Стало")), ("en", EN, "How it works", "Results", ("Before", "After"))):
        for k, d in D.items():
            j.append((f"x_flow_{k}_{lang}", flow_card(ft, d["steps"]), 1000, 1000))
            if d["mets"]:
                j.append((f"x_mets_{k}_{lang}", metrics_card(mt, d["mets"]), 1000, 1000))
                j.append((f"x_sum_{k}_{lang}", summary_m(b, a, d["rows"], d["main"]), 1000, 0))
    return [(n, monoize(h, "ibm-plex-mono", True), w, hh) for n, h, w, hh in j]

if __name__ == "__main__":
    asyncio.run(render(jobs())); print("done")
