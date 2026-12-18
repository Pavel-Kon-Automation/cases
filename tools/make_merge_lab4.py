"""Build merge-lab-4.html (noindex test page, 18.12.2026), on his feedback after variants 1–3.
- Voice AI agent work card: «5% → 12%» → «+140% продажів з тих самих заявок» (test page only).
- «Що ви отримуєте» and the old «Ключова експертиза» cards are removed (numbers repeated the cases).
- One section #process: «Ключова експертиза» = 5 short lines in the mentor's format (title: what I build),
  then «Як я працюю» = the live 5 steps (hover / tap opens the step as before) and, on the right, one panel that
  shows the hovered step on the real voice-agent case (how it was → real cause → benefit & plan → launch → result).
  Without hover the panel plays the steps by itself. On a phone the panel moves under the opened step.
Run from repo root: python3 tools/make_merge_lab4.py  (rebuild after index.html changes)."""
import pathlib

R = pathlib.Path(__file__).resolve().parent.parent
SRC = (R / 'index.html').read_text(encoding='utf-8')


def cut_section(s, sid):
    i = s.find(f'<section class="band" id="{sid}"')
    assert i >= 0, sid
    j = s.find('</section>', i) + len('</section>')
    return s[:i], s[j:]


DATA = r'''
const MXE={ua:{h:"Ключова експертиза",p:"Що я впроваджую для бізнесу",how:"Як я працюю",
 hd:"Наведіть або натисніть на крок: праворуч він показаний на реальному кейсі",hm:"Натисніть на крок: під ним він показаний на реальному кейсі",lab:"Тест · варіант",
 d:[["Автоматизація бізнес-процесів","аудит процесів, пошук справжньої причини втрат, розрахунок вигоди й автоматизація рутини, щоб команда менше робила вручну й не помилялась."],
  ["Голосові AI-агенти","AI-агент сам дзвонить новим клієнтам за секунди після заявки, з'ясовує потребу, бюджет і терміни та записує результат у CRM."],
  ["Обробка заявок і CRM","автоматична воронка: заявки з сайту й реклами самі потрапляють у CRM, AI ділить клієнтів на гарячих і холодних, менеджер одразу отримує сповіщення."],
  ["Автоматизація підтримки","AI сортує звернення за терміновістю, сам відповідає на типові питання, призначає відповідального й стежить за строками."],
  ["Аналітика й контроль якості дзвінків","AI розшифровує й оцінює кожну розмову, попереджає керівника про незадоволеного клієнта й відповідає на питання про статистику в чаті."]]},
en:{h:"Key expertise",p:"What I build for businesses",how:"How I work",
 hd:"Hover over or click a step to see it on a real case on the right",hm:"Tap a step to see it on a real case below it",lab:"Test · variant",
 d:[["Business Process Automation","process audit, finding the real cause of losses, calculating the benefit and automating routine work, so the team does less by hand and makes fewer mistakes."],
  ["Voice AI Agents","an AI agent calls new leads seconds after the request, finds out their need, budget and timing and logs the result in the CRM."],
  ["Lead Processing & CRM Automation","an automated funnel: website and ad leads land in the CRM on their own, AI splits clients into hot and cold, and the manager gets an instant alert."],
  ["Customer Support Automation","AI sorts requests by urgency, answers typical questions itself, assigns an owner and keeps track of deadlines."],
  ["Call Analytics & Quality Control","AI transcribes and scores every call, alerts the manager about an unhappy client and answers statistics questions in chat."]]}};
const MXI=['gear','mic','inbox','chat','phone'];
const MV={ua:{tag:"На прикладі кейсу",cs:"Голосовий AI-агент · магазин ноутбуків",cl:"Кейс",st:"Крок",
 lb:["як було","справжня причина","вигода й план","запуск","результат"],
 s1:{h:"Як було: шлях однієї заявки",r:[["Заявка з сайту","потрапляє в Zoho CRM",0],["Перший дзвінок","менеджер передзвонює по черзі, через години",1],["Кваліфікація","20 хв ручної роботи на кожного ліда",1],["Розмови","ніхто не слухає й не аналізує",1],["Звіт CEO","збирається вручну й нерегулярно",1]],k:["5%","заявок ставали продажами"]},
 s2:{sy:["Що видно","Продажів мало: лише 5% заявок стають покупками."],w:[["Чому?","Клієнт іде купувати до конкурента."],["Чому йде?","Лід холоне: між заявкою і першим дзвінком минають години."],["Чому так довго?","Менеджер дзвонить по черзі й витрачає однаково часу на гарячих і холодних."]],c:["Справжня причина","Повільний перший дзвінок і немає відбору, хто готовий купити."]},
 s3:{h:"Рахую вигоду",b:[["Від заявки до першого дзвінка","години","30 с",100,4],["Час менеджера на одного ліда","20 хв","0 хв",100,2]],ph:"План для власника",pl:["проблема","причина","рішення","вигода","етапи"],
  so:"AI-агентка сама дзвонить за 30 с, з'ясовує потребу, бюджет, хто вирішує і коли купувати, і ставить у CRM оцінку: гарячий, теплий чи холодний.",tl:"Інструменти: Happ.tools · n8n · Zoho CRM · OpenAI"},
 s4:{h:"Запускаю по черзі: 4 воркфлоу",w:[["WF1","Новий лід → дзвінок агентки за 30 с"],["WF2","Після дзвінка: оцінка і статус у CRM"],["WF3","Щодня 09:00: AI-аналіз розмов → Google Sheets"],["WF4","Щоп'ятниці 17:00: звіт CEO в Telegram"]],on:"працює",n:"Перевірено на 14 реальних тестових дзвінках"},
 s5:{h:"Результат: було → стало",vs:"продажів з тих самих заявок",vm:"конверсія 5% → 12%",r:[["Перший дзвінок","години","30 с"],["Час менеджера на ліда","20 хв","0"],["Розмови з AI-аналізом","ніхто","100%"],["Підтверджені контакти після доналаштування","62,5%","100%"]]}},
en:{tag:"Real case example",cs:"Voice AI agent · laptop store",cl:"Case",st:"Step",
 lb:["how it was","real cause","benefit & plan","launch","result"],
 s1:{h:"How it was: the path of one lead",r:[["Website lead","lands in Zoho CRM",0],["First call","a manager calls back in queue order, hours later",1],["Qualification","20 min of manual work per lead",1],["Calls","nobody listens to or analyses them",1],["CEO report","put together by hand, irregularly",1]],k:["5%","of leads turned into sales"]},
 s2:{sy:["What you see","Few sales: only 5% of leads turn into purchases."],w:[["Why?","The client goes to buy from a competitor."],["Why do they leave?","The lead goes cold: hours pass between the request and the first call."],["Why so slow?","The manager calls in queue order and spends the same time on hot and cold leads."]],c:["The real cause","A slow first call and no screening of who is ready to buy."]},
 s3:{h:"I calculate the benefit",b:[["From request to first call","hours","30 s",100,4],["Manager time per lead","20 min","0 min",100,2]],ph:"Plan for the owner",pl:["problem","cause","solution","benefit","stages"],
  so:"An AI agent calls within 30 s, finds out the need, budget, who decides and when they plan to buy, and puts a hot, warm or cold score into the CRM.",tl:"Tools: Happ.tools · n8n · Zoho CRM · OpenAI"},
 s4:{h:"Launching one by one: 4 workflows",w:[["WF1","New lead → agent call within 30 s"],["WF2","After the call: score and status in the CRM"],["WF3","Daily 09:00: AI call analysis → Google Sheets"],["WF4","Fridays 17:00: CEO report in Telegram"]],on:"running",n:"Validated on 14 real test calls"},
 s5:{h:"Result: before → after",vs:"more sales from the same leads",vm:"conversion 5% → 12%",r:[["First call","hours","30 s"],["Manager time per lead","20 min","0"],["Calls with AI analysis","none","100%"],["Confirmed contacts after fine-tuning","62.5%","100%"]]}}};
'''

CSS = r'''
<style>/* ===== MERGE LAB 4 ===== */
#cases{padding-top:clamp(22px,3vw,40px)!important}
#cases .sh{flex-direction:column;align-items:flex-start;padding-right:calc(var(--av,400px) + 40px);margin-bottom:72px}
@media(max-width:1280px){#cases .sh{padding-right:360px;margin-bottom:40px}}
@media(max-width:1060px){#cases .sh{padding-right:290px;margin-bottom:32px}}
@media(max-width:860px){#cases .sh{padding-right:0}}
#process .sh2{margin-top:clamp(44px,6vw,76px)}
#mxe{display:flex;flex-wrap:wrap;gap:14px}
#mxe .xi{flex:1 1 330px;position:relative;display:flex;gap:14px;align-items:flex-start;padding:18px 20px;border-radius:20px;border:1px solid var(--line);background:linear-gradient(160deg,rgba(255,255,255,.035),rgba(10,13,19,.85));overflow:hidden;transition:border-color .35s,box-shadow .5s}
#mxe .xi::before{content:"";position:absolute;inset:-50% -30% auto auto;width:50%;aspect-ratio:1;border-radius:50%;background:var(--c);opacity:.12;filter:blur(55px);pointer-events:none;transition:opacity .5s}
#mxe svg{flex:none;width:42px;height:42px;padding:9px;border-radius:13px;border:1.5px solid var(--c);stroke:var(--c);fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;background:#0b0f15;box-shadow:0 0 20px -8px var(--c);transition:transform .5s}
#mxe p{position:relative;margin:0;color:#c9d0da;font-size:15px;line-height:1.55}
#mxe p b{color:var(--c);font-weight:700}
@media(hover:hover) and (pointer:fine){#mxe .xi:hover{border-color:color-mix(in srgb,var(--c) 45%,transparent);box-shadow:0 16px 44px -26px var(--c)}#mxe .xi:hover::before{opacity:.24}#mxe .xi:hover svg{transform:translateY(-2px) rotate(-5deg)}}
#wk article.mxon{border-color:color-mix(in srgb,var(--c) 55%,transparent);box-shadow:0 0 0 1px color-mix(in srgb,var(--c) 25%,transparent),0 14px 40px -26px var(--c)}
#wk article.mxon .num{box-shadow:0 0 26px -2px var(--c);background:color-mix(in srgb,var(--c) 14%,transparent)}
#wk .mxv{aspect-ratio:auto;display:flex;flex-direction:column;gap:14px;padding:20px 22px 22px;background:radial-gradient(110% 70% at 100% 0%,color-mix(in srgb,var(--c) 13%,transparent),transparent 62%),#08090e;transition:border-color .5s;border-color:color-mix(in srgb,var(--c) 30%,var(--line));cursor:default}
#wk .mxv .mvh{display:flex;align-items:flex-start;justify-content:space-between;gap:12px}
#wk .mxv .mtg{display:block;font:700 11px/1 'IBM Plex Mono',monospace;letter-spacing:.16em;text-transform:uppercase;color:var(--mut);margin-bottom:7px}
#wk .mxv .mvh b{display:block;font-size:15.5px;line-height:1.3;color:#eef1f5}
#wk .mxv .mvc{flex:none;padding:6px 13px;border-radius:99px;border:1.5px solid var(--c);color:var(--c);font-size:13px;font-weight:700;text-decoration:none;white-space:nowrap;transition:background .25s,color .5s,border-color .5s}
#wk .mxv .mvc::after{content:" →"}
#wk .mxv .mvc:hover{background:color-mix(in srgb,var(--c) 14%,transparent)}
#wk .mxv .mvn{font:700 12px/1 'IBM Plex Mono',monospace;letter-spacing:.14em;text-transform:uppercase;color:var(--c);transition:color .5s}
#wk .mxv .mvn span{color:var(--mut)}
#wk .mxv .msg{display:grid;grid-template-columns:repeat(5,1fr);gap:6px;margin-top:9px}
#wk .mxv .msg button{padding:7px 0;border:0;background:none;cursor:pointer}
#wk .mxv .msg button i{display:block;height:4px;border-radius:3px;background:rgba(255,255,255,.12);overflow:hidden}
#wk .mxv .msg button i i{height:100%;width:0;background:var(--c);border-radius:3px}
#wk .mxv .msc{display:grid;flex:1}
#wk .mxv .msn{grid-area:1/1;opacity:0;visibility:hidden;transition:opacity .35s,visibility .35s;display:flex;flex-direction:column;gap:12px}
#wk .mxv .msn.mact{opacity:1;visibility:visible}
#wk .mxv .mq{opacity:0;transform:translateY(10px);transition:opacity .5s ease,transform .5s ease}
#wk .mxv .mgo .mq{opacity:1;transform:none;transition-delay:calc(var(--d)*.42s)}
#wk .mxv h4{margin:0;font:700 12px/1.3 'IBM Plex Mono',monospace;letter-spacing:.13em;text-transform:uppercase;color:var(--c)}
#wk .mxv .mbx{padding:11px 14px;border-radius:14px;border:1px solid rgba(255,255,255,.08);background:rgba(255,255,255,.03)}
#wk .mxv .mbx em{display:block;font:700 11px/1 'IBM Plex Mono',monospace;letter-spacing:.14em;text-transform:uppercase;font-style:normal;color:var(--mut);margin-bottom:6px}
#wk .mxv p{margin:0;color:#c9d0da;font-size:14.5px;line-height:1.5}
/* 1: how it was */
#wk .mxv .mfl{position:relative;list-style:none;margin:0;padding:0 0 0 22px;display:grid;gap:7px}
#wk .mxv .mfl::before{content:"";position:absolute;left:6px;top:10px;bottom:10px;width:2px;border-radius:2px;background:rgba(255,255,255,.1)}
#wk .mxv .mfl::after{content:"";position:absolute;left:2px;top:6px;width:10px;height:10px;border-radius:50%;background:var(--c);box-shadow:0 0 14px var(--c);opacity:0}
#wk .mxv .mgo .mfl::after{animation:mvdrop 5.2s .5s ease-in-out forwards}
@keyframes mvdrop{0%{top:6px;opacity:1}15%{top:22%;opacity:1}55%{top:22%;opacity:1}100%{top:calc(100% - 16px);opacity:1}}
#wk .mxv .mfl li{display:grid;grid-template-columns:118px minmax(0,1fr);gap:10px;align-items:baseline;padding:8px 12px;border-radius:12px;border:1px solid rgba(255,255,255,.07);background:rgba(255,255,255,.03)}
#wk .mxv .mfl li b{font-size:13.5px;color:#eef1f5}
#wk .mxv .mfl li span{font-size:13.5px;line-height:1.4;color:#aab2bf}
#wk .mxv .mfl li.mw{border-color:rgba(255,46,126,.28);background:rgba(255,46,126,.06)}
#wk .mxv .mfl li.mw span{color:#ffa3c4}
#wk .mxv .mkp{display:flex;align-items:baseline;gap:12px;margin-top:2px}
#wk .mxv .mkp b{font:700 clamp(30px,3vw,40px)/1 Unbounded,sans-serif;color:#ff7aa8;text-shadow:0 0 24px rgba(255,46,126,.45)}
#wk .mxv .mkp span{color:#aab2bf;font-size:14.5px}
/* 2: real cause */
#wk .mxv .msy{border-color:rgba(255,46,126,.28);background:rgba(255,46,126,.06)}
#wk .mxv .msy em{color:#ff7aa8}
#wk .mxv .mwy{display:grid;gap:7px;padding-left:14px;border-left:2px dashed rgba(255,255,255,.14);margin-left:8px}
#wk .mxv .mwy div{display:flex;gap:10px;align-items:baseline}
#wk .mxv .mwy em{flex:none;font:700 11px/1 'IBM Plex Mono',monospace;letter-spacing:.1em;text-transform:uppercase;font-style:normal;color:#22c3e6;min-width:150px}
#wk .mxv .mca{border-color:rgba(46,229,157,.4);background:rgba(46,229,157,.08)}
#wk .mxv .mca em{color:var(--green)}
#wk .mxv .mca p{color:#eef1f5;font-weight:600;font-size:15px}
#wk .mxv .mgo .mca{animation:mvglow 1.6s calc(4.4*.42s + .4s) 2}
@keyframes mvglow{50%{box-shadow:0 0 34px -6px rgba(46,229,157,.7)}}
/* 3: benefit & plan */
#wk .mxv .mbr{display:grid;gap:6px}
#wk .mxv .mbr small{color:#aab2bf;font-size:13.5px}
#wk .mxv .mbr .mtr{display:flex;align-items:center;gap:10px}
#wk .mxv .mtk{flex:1;height:10px;border-radius:6px;background:rgba(255,255,255,.07)}
#wk .mxv .mtk i{display:block;height:100%;width:calc(var(--w0)*1%);border-radius:6px;background:#ff2e7e;box-shadow:0 0 14px -2px rgba(255,46,126,.6)}
#wk .mxv .mgo .mtk i{width:calc(var(--w1)*1%);background:#2ee59d;box-shadow:0 0 14px -2px rgba(46,229,157,.7);transition:width 1.3s cubic-bezier(.2,.7,.2,1) calc(var(--d)*.42s + .8s),background-color .6s calc(var(--d)*.42s + .8s),box-shadow .6s calc(var(--d)*.42s + .8s)}
#wk .mxv .mvv{display:flex;gap:8px;align-items:baseline;min-width:118px;justify-content:flex-end;font:700 15px/1 Unbounded,sans-serif}
#wk .mxv .mvv s{color:#ff7aa8;text-decoration-color:rgba(255,122,168,.7);font-weight:600;font-size:13px}
#wk .mxv .mvv b{color:var(--green);opacity:0;transition:opacity .5s}
#wk .mxv .mgo .mvv b{opacity:1;transition-delay:calc(var(--d)*.42s + 1.6s)}
#wk .mxv .mpl{display:flex;flex-wrap:wrap;align-items:center;gap:6px}
#wk .mxv .mpl em{flex-basis:100%;font:700 11px/1 'IBM Plex Mono',monospace;letter-spacing:.12em;text-transform:uppercase;font-style:normal;color:var(--mut);margin-bottom:2px}
#wk .mxv .mpl span{padding:4px 10px;font-size:12.5px!important;border-radius:99px;border:1px solid color-mix(in srgb,var(--c) 55%,transparent);color:#eef1f5;font-size:13px;background:color-mix(in srgb,var(--c) 9%,transparent)}
#wk .mxv .mpl i{font-style:normal;color:var(--mut)}
#wk .mxv .mso{border-color:color-mix(in srgb,var(--c) 40%,transparent);background:color-mix(in srgb,var(--c) 7%,transparent)}
#wk .mxv .mso em{color:var(--c)}
#wk .mxv .mtl4{color:var(--mut);font-size:13px}
/* 4: launch */
#wk .mxv .mwf{display:grid;gap:7px}
#wk .mxv .mwf div{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:12px;align-items:center;padding:10px 12px;border-radius:12px;border:1px solid rgba(255,255,255,.07);background:rgba(255,255,255,.03)}
#wk .mxv .mwf code{font:700 12px/1 'IBM Plex Mono',monospace;color:var(--c);padding:5px 7px;border-radius:7px;border:1px solid color-mix(in srgb,var(--c) 45%,transparent)}
#wk .mxv .mwf span{font-size:13.5px;line-height:1.4;color:#c9d0da}
#wk .mxv .mwf u{display:flex;align-items:center;gap:8px;text-decoration:none;font-size:12px;color:var(--mut);white-space:nowrap}
#wk .mxv .msw{position:relative;width:34px;height:20px;border-radius:12px;background:rgba(255,255,255,.13);transition:background .4s}
#wk .mxv .msw::after{content:"";position:absolute;left:3px;top:3px;width:14px;height:14px;border-radius:50%;background:#cfd5de;transition:left .4s,background .4s}
#wk .mxv .mgo .mwf div:nth-child(1) .msw,#wk .mxv .mgo .mwf div:nth-child(1) .msw::after{transition-delay:1.3s}
#wk .mxv .mgo .mwf div:nth-child(2) .msw,#wk .mxv .mgo .mwf div:nth-child(2) .msw::after{transition-delay:2.3s}
#wk .mxv .mgo .mwf div:nth-child(3) .msw,#wk .mxv .mgo .mwf div:nth-child(3) .msw::after{transition-delay:3.3s}
#wk .mxv .mgo .mwf div:nth-child(4) .msw,#wk .mxv .mgo .mwf div:nth-child(4) .msw::after{transition-delay:4.3s}
#wk .mxv .mgo .msw{background:rgba(46,229,157,.55)}
#wk .mxv .mgo .msw::after{left:17px;background:#fff}
#wk .mxv .mwf u b{font-weight:700;color:var(--green);opacity:0;transition:opacity .4s}
#wk .mxv .mgo .mwf div:nth-child(1) u b{opacity:1;transition-delay:1.5s}
#wk .mxv .mgo .mwf div:nth-child(2) u b{opacity:1;transition-delay:2.5s}
#wk .mxv .mgo .mwf div:nth-child(3) u b{opacity:1;transition-delay:3.5s}
#wk .mxv .mgo .mwf div:nth-child(4) u b{opacity:1;transition-delay:4.5s}
#wk .mxv .mnt{color:#c9d0da;font-size:14px}
#wk .mxv .mnt::before{content:"✓ ";color:var(--green);font-weight:700}
/* 5: result */
#wk .mxv .mhr{display:flex;align-items:center;gap:16px;padding:14px 16px;border-radius:16px;border:1px solid rgba(46,229,157,.38);background:rgba(46,229,157,.07)}
#wk .mxv .mhr b{font:700 clamp(36px,3.8vw,52px)/1 Unbounded,sans-serif;color:var(--green);text-shadow:0 0 28px rgba(46,229,157,.5);min-width:4.2ch}
#wk .mxv .mhr span{display:block;color:#eef1f5;font-weight:600;font-size:15.5px;line-height:1.35}
#wk .mxv .mhr small{display:block;color:var(--mut);font-size:13px;margin-top:4px}
#wk .mxv .mrs{display:grid;gap:0}
#wk .mxv .mrs div{display:grid;grid-template-columns:minmax(0,1fr) auto auto;gap:12px;align-items:baseline;padding:9px 2px;border-bottom:1px solid rgba(255,255,255,.07)}
#wk .mxv .mrs div:last-child{border-bottom:0}
#wk .mxv .mrs span{color:#c9d0da;font-size:13.5px;line-height:1.35}
#wk .mxv .mrs s{color:#ff7aa8;font-size:13px;text-decoration-color:rgba(255,122,168,.7)}
#wk .mxv .mrs b{color:var(--green);font:700 14px/1 Unbounded,sans-serif;min-width:52px;text-align:right}
@media(prefers-reduced-motion:reduce){#wk .mxv .mq,#wk .mxv *{transition:none!important;animation:none!important}}
@media(max-width:760px){#wk .mxv{margin-top:14px;padding:16px 15px 18px;border-radius:18px}
 #wk .dt .mxv{cursor:default}
 #wk .mxv .mfl li{grid-template-columns:minmax(0,1fr);gap:2px}
 #wk .mxv .mwy div{flex-direction:column;gap:3px}#wk .mxv .mwy em{min-width:0}
 #wk .mxv .mvv{min-width:0}
 #wk .mxv .mhr{gap:12px}}
#mxlab{position:fixed;left:16px;bottom:16px;z-index:10000;display:flex;gap:6px;align-items:center;padding:8px 10px;border-radius:16px;border:1px solid rgba(255,255,255,.12);background:rgba(10,13,19,.94);-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);font:600 12px/1 Manrope,sans-serif;color:#9aa3b2;box-shadow:0 10px 30px rgba(0,0,0,.45)}
#mxlab a{display:grid;place-items:center;min-width:30px;height:28px;border:1px solid rgba(255,255,255,.14);background:rgba(255,255,255,.05);color:#eef1f5;border-radius:9px;text-decoration:none;font-weight:700}
#mxlab a.on{border-color:#2ee59d;color:#2ee59d;background:rgba(46,229,157,.1)}
</style>'''

HTML = '''<section class="band" id="process">
  <div class="wrap">
    <div class="sh"><h2 id="mxeh"></h2><p id="mxes"></p></div>
    <div id="mxe"></div>
    <div class="sh sh2"><h2 id="wkh"></h2><p id="wks"></p></div>
    <div class="wk" id="wk"></div>
  </div>
</section>
<script>
(()=>{const w=document.getElementById('wk');if(!w)return;
w.addEventListener('click',e=>{const a=e.target.closest('article.fold');if(!a||e.target.closest('a')||e.target.closest('.mxv'))return;
 const o=!a.classList.contains('open');a.classList.toggle('open',o);a.classList.toggle('shut',!o);
 const b=a.querySelector('.nx');b&&b.setAttribute('aria-expanded',o)});
w.addEventListener('mouseout',e=>{const a=e.target.closest('article.fold');if(a&&!a.contains(e.relatedTarget))a.classList.remove('shut')});
})();
</script>'''

JS = r'''
const MVD=[8.5,10.5,10,8.5,9.5];
const MVS={k:0,t0:0,hov:-1,vis:false,last:0,raf:0,tok:0,l:'ua'};
const mvFine=()=>matchMedia('(hover:hover) and (pointer:fine)').matches,mvNarrow=()=>matchMedia('(max-width:760px)').matches;
let mvOnce=false;
function mvPanel(l){const m=MV[l],q=(d,h,c='')=>`<div class="mq ${c}" style="--d:${d}">${h}</div>`;
 const s1=`<h4 class="mq" style="--d:0">${m.s1.h}</h4><ol class="mfl">${m.s1.r.map((r,i)=>`<li class="mq${r[2]?' mw':''}" style="--d:${i+1}"><b>${r[0]}</b><span>${r[1]}</span></li>`).join('')}</ol><div class="mkp mq" style="--d:6.2"><b>${m.s1.k[0]}</b><span>${m.s1.k[1]}</span></div>`;
 const s2=`<div class="mbx msy mq" style="--d:0"><em>${m.s2.sy[0]}</em><p>${m.s2.sy[1]}</p></div><div class="mwy">${m.s2.w.map((w,i)=>`<div class="mq" style="--d:${1.2+i*1.1}"><em>${w[0]}</em><p>${w[1]}</p></div>`).join('')}</div><div class="mbx mca mq" style="--d:4.6"><em>${m.s2.c[0]}</em><p>${m.s2.c[1]}</p></div>`;
 const s3=`<h4 class="mq" style="--d:0">${m.s3.h}</h4>${m.s3.b.map((b,i)=>`<div class="mbr mq" style="--d:${.6+i*1.4};--w0:${b[3]};--w1:${b[4]}"><small>${b[0]}</small><div class="mtr"><span class="mtk"><i></i></span><span class="mvv"><s>${b[1]}</s><b>${b[2]}</b></span></div></div>`).join('')}<div class="mpl mq" style="--d:4.4"><em>${m.s3.ph}</em>${m.s3.pl.map(p=>`<span>${p}</span>`).join('<i>→</i>')}</div><div class="mbx mso mq" style="--d:5.4"><p>${m.s3.so}</p></div><div class="mtl4 mq" style="--d:6.4">${m.s3.tl}</div>`;
 const s4=`<h4 class="mq" style="--d:0">${m.s4.h}</h4><div class="mwf">${m.s4.w.map((w,i)=>`<div class="mq" style="--d:${.4+i*.5}"><code>${w[0]}</code><span>${w[1]}</span><u><b>${m.s4.on}</b><i class="msw"></i></u></div>`).join('')}</div><div class="mnt mq" style="--d:11.6">${m.s4.n}</div>`;
 const s5=`<h4 class="mq" style="--d:0">${m.s5.h}</h4><div class="mhr mq" style="--d:.6"><b class="mcnt" data-to="140" data-p="+" data-s="%">+0%</b><div><span>${m.s5.vs}</span><small>${m.s5.vm}</small></div></div><div class="mrs">${m.s5.r.map((r,i)=>`<div class="mq" style="--d:${3+i*.8}"><span>${r[0]}</span><s>${r[1]}</s><b>${r[2]}</b></div>`).join('')}</div>`;
 return `<div class="anim mxv" id="mxv"><div class="mvh"><div><span class="mtg">${m.tag}</span><b>${m.cs}</b></div><a class="mvc" href="#voice">${m.cl}</a></div>
 <div><div class="mvn"></div><div class="msg">${[0,1,2,3,4].map(k=>`<button type="button" aria-label="${m.st} ${k+1}: ${m.lb[k]}"><i><i></i></i></button>`).join('')}</div></div>
 <div class="msc">${[s1,s2,s3,s4,s5].map((h,k)=>`<div class="msn">${h}</div>`).join('')}</div></div>`}
function wkR(l){l=l==='en'?'en':'ua';const d=WX[l],e=MXE[l];MVS.l=l;
 document.getElementById('mxeh').textContent=e.h;document.getElementById('mxes').textContent=e.p;
 document.getElementById('mxe').innerHTML=e.d.map((x,i)=>`<div class="xi" style="--c:${WC[i]}"><svg viewBox="0 0 24 24" aria-hidden="true">${ICO[MXI[i]]}</svg><p><b>${x[0]}:</b> ${x[1]}</p></div>`).join('');
 document.getElementById('wkh').textContent=e.how;document.getElementById('wks').textContent=!mvNarrow()?e.hd:e.hm;
 const wk=document.getElementById('wk');
 wk.innerHTML=d.steps.map((s,i)=>`<article class="rv fold" style="--c:${WC[i]}"><span class="num">${i+1}</span><div class="meta"><div class="lb">${d.sl} ${i+1} / 5</div><div class="dots">${[0,1,2,3,4].map(k=>`<i class="${k<=i?'f':''}${k===i?' cur':''}" style="${k<=i?'background:'+WC[k]:''}"></i>`).join('')}</div></div><h3>${s[0]}</h3><button type="button" class="nx" aria-expanded="false"><b class="nxl"><span>${d.mr}</span><span>${d.ls}</span></b><i aria-hidden="true">↓</i></button><div class="dt"><div><p>${s[1]}</p></div></div></article>`).join('')+mvPanel(l);
 if(mvOnce)wk.querySelectorAll('.rv').forEach(x=>x.classList.add('on'));mvOnce=true;
 const lb=document.getElementById('mxlab');if(lb)lb.querySelector('span').textContent=e.lab;
 AN=[];mvInit();requestAnimationFrame(wkFix)}
function mvArts(){return [...document.querySelectorAll('#wk article.fold')]}
function mvCount(el,delay,tok){const to=+el.dataset.to,p=el.dataset.p||'',s=el.dataset.s||'';if(RM){el.textContent=p+to+s;return}el.textContent=p+'0'+s;
 setTimeout(()=>{if(tok!==MVS.tok)return;const t0=performance.now();(function f(n){if(tok!==MVS.tok)return;const q=Math.min(1,(n-t0)/1100);el.textContent=p+Math.round(to*ez(q))+s;if(q<1)requestAnimationFrame(f)})(t0)},delay)}
function mvShow(k){const p=document.getElementById('mxv');if(!p)return;const m=MV[MVS.l];MVS.k=k;MVS.t0=performance.now();MVS.tok++;
 p.style.setProperty('--c',WC[k]);p.querySelector('.mvn').innerHTML=`${m.st} ${k+1} / 5 <span>· ${m.lb[k]}</span>`;
 mvArts().forEach((a,i)=>a.classList.toggle('mxon',i===k));
 p.querySelectorAll('.msn').forEach((s,i)=>{s.classList.toggle('mact',i===k);s.classList.remove('mgo')});
 const s=p.querySelectorAll('.msn')[k];void s.offsetWidth;s.classList.add('mgo');
 s.querySelectorAll('.mcnt').forEach(c=>mvCount(c,(parseFloat(c.closest('.mq').style.getPropertyValue('--d'))||0)*420+500,MVS.tok));mvBar(0)}
function mvBar(f){const p=document.getElementById('mxv');if(!p)return;p.querySelectorAll('.msg button>i>i').forEach((b,i)=>b.style.width=(i<MVS.k?100:i===MVS.k?Math.min(100,f*100):0)+'%')}
function mvPlace(){const wk=document.getElementById('wk'),p=document.getElementById('mxv');if(!wk||!p)return;
 const o=mvNarrow()?mvArts().find(a=>a.classList.contains('open')):null,t=o?o.querySelector('.dt>div'):wk;if(p.parentNode!==t)t.appendChild(p)}
function mvPaused(){return MVS.hov>=0||!MVS.vis||RM||mvArts().some(a=>a.classList.contains('open'))}
function mvInit(){const wk=document.getElementById('wk'),p=document.getElementById('mxv');if(!wk||!p)return;
 p.addEventListener('click',e=>{e.stopPropagation();const b=e.target.closest('.msg button');if(b){const k=[...p.querySelectorAll('.msg button')].indexOf(b);
  mvShow(k)}});
 if(!wk._mv){wk._mv=1;
  wk.addEventListener('mouseover',e=>{if(!mvFine()||mvNarrow())return;const a=e.target.closest('article.fold');if(!a)return;const k=mvArts().indexOf(a);if(k<0||k===MVS.hov)return;MVS.hov=k;if(k!==MVS.k)mvShow(k);else mvBar(1)});
  wk.addEventListener('mouseleave',()=>{if(MVS.hov<0)return;MVS.hov=-1;MVS.t0=performance.now()});
  wk.addEventListener('click',e=>{if(e.target.closest('a')||e.target.closest('.mxv'))return;const a=e.target.closest('article.fold');if(!a)return;
   if(mvNarrow()&&a.classList.contains('open'))mvArts().forEach(x=>{if(x!==a&&x.classList.contains('open')){x.classList.remove('open');x.querySelector('.nx').setAttribute('aria-expanded',false)}});
   if(a.classList.contains('open')){const k=mvArts().indexOf(a);if(k!==MVS.k)mvShow(k);else mvBar(1)}else MVS.t0=performance.now();
   mvPlace()});
  if(window.IntersectionObserver)new IntersectionObserver(es=>{MVS.vis=es[es.length-1].isIntersecting},{threshold:.2}).observe(wk);else MVS.vis=true;
  addEventListener('resize',()=>{mvPlace()});
  (function loop(now){MVS.raf=requestAnimationFrame(loop);if(mvPaused()){if(MVS.last&&!RM)MVS.t0+=now-MVS.last;MVS.last=now;if(MVS.vis)mvBar(1);return}MVS.last=now;
   const t=(now-MVS.t0)/1000,D=MVD[MVS.k];mvBar(t/D);if(t>=D)mvShow((MVS.k+1)%5)})(performance.now())}
 mvShow(MVS.k);mvPlace()}
'''

s = SRC
s = s.replace('<head>', '<head>\n<meta name="robots" content="noindex, nofollow">', 1)
# voice AI agent work card: +140% instead of 5% → 12% (test page only)
for a, b in (('"card":[["5% → 12%","заявок стають продажами"]', '"card":[["+140%","продажів з тих самих заявок"]'),
             ('"card":[["5% → 12%","leads turn into sales"]', '"card":[["+140%","more sales from the same leads"]')):
    assert s.count(a) == 1, a
    s = s.replace(a, b)
a, b = cut_section(s, 'expertise'); s = a + b
a, b = cut_section(s, 'benefits'); s = a + b
a, b = cut_section(s, 'process')
# drop the original click script that followed #process (re-added in HTML with the panel excluded)
k = b.find('</script>'); assert b.lstrip().startswith('<script>') and k >= 0
b = b[k + len('</script>'):]
s = a + CSS + '\n' + HTML + b
key = "addEventListener('resize',()=>requestAnimationFrame(wkFix));"
i = s.find(key); assert i >= 0
j = s.find('</script>', i) + len('</script>')
s = s[:j] + f'\n<script>{DATA}{JS}</script>' + s[j:]
s = s.replace("const S_SEL='#contact .ct,", "const S_SEL='#mxe .xi, #contact .ct,", 1)
lab = ('<div id="mxlab"><span>Тест · варіант</span>' + ''.join(
    f'<a href="merge-lab-{k}.html" class="{"on" if k == 4 else ""}" onclick="this.href+=location.search">{k}</a>' for k in (1, 2, 3, 4))
    + '</div><script>try{document.querySelector("#mxlab span").textContent=MXE[document.documentElement.lang==="en"?"en":"ua"].lab}catch(e){}</script>')
s = s.replace('</body>', lab + '\n</body>', 1)
(R / 'merge-lab-4.html').write_text(s, encoding='utf-8')
print('merge-lab-4.html', len(s))
