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
const MXE={ua:{h:"Ключова експертиза",hd:"Як я працюю: наведіть або натисніть на крок, праворуч він показаний на реальному кейсі",hm:"Як я працюю: натисніть на крок, під ним він показаний на реальному кейсі",lab:"Тест · варіант"},
en:{h:"Key expertise",hd:"How I work: hover over or click a step to see it on a real case on the right",hm:"How I work: tap a step to see it on a real case below it",lab:"Test · variant"}};
const MV={ua:{tag:"На прикладі кейсу",cs:"Голосовий AI-агент · магазин ноутбуків",cl:"Кейс",st:"Крок",
 lb:["як було","справжня причина","вигода і план","запуск","як стало"],
 s1:{h:"Як було: шлях однієї заявки",r:[["Заявка з сайту","потрапляє в Zoho CRM",0],["Перший дзвінок","менеджер передзвонює через години",1],["Кваліфікація","20 хв ручної роботи на кожного ліда",1],["Розмови","ніхто не слухає й не аналізує",1],["Звіт CEO","вручну й нерегулярно",1]],k:["5%","заявок ставали продажами"]},
 s2:{sy:["Що видно","Продажів мало: лише 5% заявок стають покупками."],w:[["Чому?","Клієнт іде купувати до конкурента."],["Чому йде?","Лід холоне: між заявкою і першим дзвінком минають години."],["Чому так довго?","Менеджер дзвонить по черзі й витрачає однаково часу на гарячих і холодних."]],c:["Справжня причина","Повільний перший дзвінок і немає відбору, хто готовий купити."]},
 s3:{h:"Вигода і план",ph:"План: що робимо",hl:"Головна вигода",vs:"продажів з тих самих заявок",b:[["було","5%",5],["стало","12%",12]],cv:"заявок стають продажами",
  m:[["Підключаю AI-агентку до дзвінків","вона дзвонить новому ліду за 30 с"],["Автоматизую кваліфікацію","потреба, бюджет, хто вирішує, коли купує, без менеджера"],["Передаю оцінку в Zoho CRM","менеджер бере гарячих лідів першими"],["Налаштовую AI-аналіз і звіт CEO","100% розмов, звіт щоп'ятниці в Telegram"]]},
 s4:{h:"Запускаю по черзі: 4 воркфлоу",w:[["WF1","Новий лід → дзвінок агентки за 30 с"],["WF2","Після дзвінка: оцінка і статус у CRM"],["WF3","Щодня 09:00: AI-аналіз розмов → Google Sheets"],["WF4","Щоп'ятниці 17:00: звіт CEO в Telegram"]],on:"працює",n:"Перевірено на 14 реальних тестових дзвінках"},
 s5:{h:"Як стало: шлях однієї заявки",r:[["Заявка з сайту","одразу в Zoho CRM"],["AI-дзвінок","агентка Діана сама дзвонить за 30 с"],["Кваліфікація","потреба, бюджет, хто вирішує, коли купує"],["Оцінка в CRM","менеджер бере гарячих лідів першими"],["Звіт CEO","AI-аналіз щодня, звіт щоп'ятниці в Telegram"]],k:["12%","заявок стають продажами","5%"],up:"+140% продажів",go:"Хочу так само"}},
en:{tag:"Real case example",cs:"Voice AI agent · laptop store",cl:"Case",st:"Step",
 lb:["how it was","real cause","benefit and plan","launch","how it is now"],
 s1:{h:"How it was: the path of one lead",r:[["Website lead","lands in Zoho CRM",0],["First call","a manager calls back hours later",1],["Qualification","20 min of manual work per lead",1],["Calls","nobody listens to or analyses them",1],["CEO report","by hand, irregularly",1]],k:["5%","of leads turned into sales"]},
 s2:{sy:["What you see","Few sales: only 5% of leads turn into purchases."],w:[["Why?","The client goes to buy from a competitor."],["Why do they leave?","The lead goes cold: hours pass between the request and the first call."],["Why so slow?","The manager calls in queue order and spends the same time on hot and cold leads."]],c:["The real cause","A slow first call and no screening of who is ready to buy."]},
 s3:{h:"Benefit and plan",ph:"The plan: what we do",hl:"Main benefit",vs:"more sales from the same leads",b:[["before","5%",5],["after","12%",12]],cv:"of leads turn into sales",
  m:[["Connect the AI agent to calls","she calls a new lead within 30 s"],["Automate qualification","need, budget, decision maker, timing, with no manager"],["Send the score to Zoho CRM","the manager calls hot leads first"],["Set up AI analysis and the CEO report","100% of calls, a report in Telegram every Friday"]]},
 s4:{h:"Launching one by one: 4 workflows",w:[["WF1","New lead → agent call within 30 s"],["WF2","After the call: score and status in the CRM"],["WF3","Daily 09:00: AI call analysis → Google Sheets"],["WF4","Fridays 17:00: CEO report in Telegram"]],on:"running",n:"Validated on 14 real test calls"},
 s5:{h:"How it is now: the path of one lead",r:[["Website lead","goes straight into Zoho CRM"],["AI call","agent Diana calls the lead within 30 s"],["Qualification","need, budget, who decides, when to buy"],["Score in CRM","the manager calls hot leads first"],["CEO report","daily AI analysis, Friday report in Telegram"]],k:["12%","of leads turn into sales","5%"],up:"+140% sales",go:"I want the same"}}};
'''

CSS = r'''
<style>/* ===== MERGE LAB 4 ===== */
/* expertise right after the hero: its header keeps clear of the round avatar */
#process{padding-top:clamp(22px,3vw,40px)!important}
#process>.wrap>.sh{flex-direction:column;align-items:flex-start;gap:10px;padding-right:calc(var(--av,400px) + 40px);margin-bottom:30px}
@media(max-width:1280px){#process>.wrap>.sh{padding-right:360px;margin-bottom:28px}}
@media(max-width:1060px){#process>.wrap>.sh{padding-right:290px;margin-bottom:24px}}
@media(max-width:860px){#process>.wrap>.sh{padding-right:0}}
/* compact stack: info only, so small chips in groups */
.tl{display:grid!important;grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:10px 14px!important}
.tl .tg2{padding:12px 14px!important;border:1px solid var(--line);border-radius:16px;background:var(--card)}
.tl .tg2 em{display:block;font:700 11px/1 'IBM Plex Mono',monospace;letter-spacing:.14em;text-transform:uppercase;font-style:normal;color:var(--mut);margin-bottom:9px}
.tl .tg2 i{display:inline-block;margin:0 5px 6px 0;padding:5px 10px;border-radius:99px;border:1px solid rgba(255,255,255,.1);background:rgba(255,255,255,.04);font-style:normal;font-size:13.5px;font-weight:600;color:#e6eaf0;white-space:nowrap}
@media(max-width:1060px){.tl{grid-template-columns:repeat(2,minmax(0,1fr))!important}}
@media(max-width:620px){.tl{grid-template-columns:minmax(0,1fr)!important}}
#wk article.mxon{border-color:rgba(255,255,255,.2);box-shadow:0 14px 40px -26px rgba(0,0,0,.9)}
#wk article.mxon .num{box-shadow:0 0 26px -2px var(--c);background:color-mix(in srgb,var(--c) 14%,transparent)}
#wk .mxv{aspect-ratio:auto;align-self:start;display:flex;flex-direction:column;gap:12px;padding:18px 20px 20px;background:radial-gradient(110% 70% at 100% 0%,color-mix(in srgb,var(--c) 13%,transparent),transparent 62%),#08090e;border-color:var(--line);cursor:default}
#wk .mxv .mvh{display:flex;align-items:flex-start;justify-content:space-between;gap:12px}
#wk .mxv .mtg{display:block;font:700 11px/1 'IBM Plex Mono',monospace;letter-spacing:.16em;text-transform:uppercase;color:var(--mut);margin-bottom:7px}
#wk .mxv .mvh b{display:block;font-size:15.5px;line-height:1.3;color:#eef1f5}
#wk .mxv .mvc{flex:none;padding:6px 13px;border-radius:99px;border:1.5px solid var(--c);color:var(--c);font-size:13px;font-weight:700;text-decoration:none;white-space:nowrap;transition:background .25s,color .5s,border-color .5s}
#wk .mxv .mvc::after{content:" →"}
#wk .mxv .mvc:hover{background:color-mix(in srgb,var(--c) 14%,transparent)}
#wk>article.fold{cursor:pointer}
#process>.wrap>.sh p,#cases>.wrap>.sh p,.wrap>.sh:has(+#tl) p{color:#f2f4f7}
#wk .mxv .msc{display:grid;transition:height .3s cubic-bezier(.4,0,.2,1)}
#wk .mxv .msn{align-self:start}
#wk .mxv .msn{grid-area:1/1;opacity:0;visibility:hidden;transition:opacity .2s,visibility .2s;display:flex;flex-direction:column;gap:10px}
#wk .mxv .msn.mact{opacity:1;visibility:visible}
#wk .mxv .mq{opacity:0;transform:translateY(8px);transition:opacity .3s ease,transform .3s cubic-bezier(.2,.7,.2,1),border-color .5s,background-color .5s,box-shadow .5s}
#wk .mxv .mq.on{opacity:1;transform:none}
#wk .mxv h4{margin:0;font:700 13px/1.3 'IBM Plex Mono',monospace;letter-spacing:.13em;text-transform:uppercase;color:var(--c)}
#wk .mxv .mbx{padding:11px 14px;border-radius:14px;border:1px solid rgba(255,255,255,.08);background:rgba(255,255,255,.03)}
#wk .mxv .mbx em{display:block;font:700 11px/1 'IBM Plex Mono',monospace;letter-spacing:.14em;text-transform:uppercase;font-style:normal;color:var(--mut);margin-bottom:6px}
#wk .mxv p{margin:0;color:#c9d0da;font-size:15px;line-height:1.5}
/* path of one lead (steps 1 and 5): rows come one by one, the dot walks down with them */
#wk .mxv .mfl{position:relative;list-style:none;margin:0;padding:0 0 0 24px;display:grid;gap:6px}
#wk .mxv .mfl::before{content:"";position:absolute;left:7px;top:6px;bottom:6px;width:2px;border-radius:2px;background:rgba(255,255,255,.08)}
#wk .mxv .mfl .ln{position:absolute;left:7px;top:6px;width:2px;height:0;border-radius:2px;background:var(--c);box-shadow:0 0 10px var(--c);transition:height .3s cubic-bezier(.4,0,.2,1)}
#wk .mxv .mfl .dt5{position:absolute;left:3px;top:6px;width:10px;height:10px;border-radius:50%;background:var(--c);box-shadow:0 0 0 4px color-mix(in srgb,var(--c) 22%,transparent),0 0 16px var(--c);opacity:0;transition:top .3s cubic-bezier(.4,0,.2,1),opacity .2s}
#wk .mxv .mfl li{display:grid;grid-template-columns:122px minmax(0,1fr);gap:12px;align-items:baseline;padding:9px 13px;border-radius:12px;border:1px solid rgba(255,255,255,.07);background:rgba(255,255,255,.03)}
#wk .mxv .mfl li b{font-size:14.5px;color:#eef1f5}
#wk .mxv .mfl li span{font-size:14.5px;line-height:1.4;color:#aab2bf}
#wk .mxv .mfl li.mw span{color:#ffa3c4}
#wk .mxv .mfl li.cur{border-color:color-mix(in srgb,var(--c) 60%,transparent);background:color-mix(in srgb,var(--c) 10%,transparent);box-shadow:0 0 22px -10px var(--c)}
#wk .mxv .mfl.good li span{color:#bdf5dc}
#wk .mxv .mkp{display:flex;align-items:baseline;flex-wrap:wrap;gap:6px 12px;margin-top:2px}
#wk .mxv .mkp b{font:700 clamp(32px,3vw,42px)/1 Unbounded,sans-serif;color:#ff7aa8;text-shadow:0 0 24px rgba(255,46,126,.45)}
#wk .mxv .mkp span{color:#aab2bf;font-size:15.5px}
#wk .mxv .mkp.good b{color:var(--green);text-shadow:0 0 24px rgba(46,229,157,.45)}
#wk .mxv .mkp s{font:700 18px/1 Unbounded,sans-serif;color:#ff7aa8;text-decoration-color:rgba(255,122,168,.8)}
#wk .mxv .mkp i{font-style:normal;color:var(--mut)}
#wk .mxv .mkp .mgo2{margin-left:auto;padding:8px 14px;border-radius:99px;background:var(--green);color:#04130c;font-weight:800;font-size:14px;text-decoration:none;white-space:nowrap;box-shadow:0 8px 26px -10px rgba(46,229,157,.9)}
#wk .mxv .mkp .mgo2::after{content:" →"}
#wk .mxv .mkp .mgo2:hover{filter:brightness(1.08)}
#wk .mxv .mkp u{text-decoration:none;padding:5px 11px;border-radius:99px;background:rgba(46,229,157,.14);border:1px solid rgba(46,229,157,.45);color:var(--green);font-weight:700;font-size:13.5px}
/* 2: real cause */
#wk .mxv .msy{border-color:rgba(255,46,126,.28);background:rgba(255,46,126,.06)}
#wk .mxv .msy em{color:#ff7aa8}
#wk .mxv .mwy{display:grid;gap:10px;padding-left:14px;border-left:2px dashed rgba(255,255,255,.14);margin-left:8px}
#wk .mxv .mwy div{display:flex;gap:10px;align-items:baseline}
#wk .mxv .mwy em{flex:none;font:700 12px/1.3 'IBM Plex Mono',monospace;letter-spacing:.08em;text-transform:uppercase;font-style:normal;color:#22c3e6;width:128px}
#wk .mxv .mca{border-color:rgba(46,229,157,.4);background:rgba(46,229,157,.08)}
#wk .mxv .mca em{color:var(--green)}
#wk .mxv .mca p{color:#eef1f5;font-weight:600;font-size:15px}
#wk .mxv .mca.on{animation:mvglow 1.6s .5s 2}
@keyframes mvglow{50%{box-shadow:0 0 34px -6px rgba(46,229,157,.7)}}
/* 3: benefit = growth */
#wk .mxv .mhr{padding:9px 16px 10px;border-radius:16px;border:1px solid rgba(46,229,157,.38);background:rgba(46,229,157,.07)}
#wk .mxv .mhr em{display:block;font:700 11px/1 'IBM Plex Mono',monospace;letter-spacing:.14em;text-transform:uppercase;font-style:normal;color:var(--green);margin-bottom:4px}
#wk .mxv .mhr .top{display:flex;align-items:center;gap:14px}
#wk .mxv .mhr .top b{font:700 clamp(28px,2.6vw,36px)/1 Unbounded,sans-serif;color:var(--green);text-shadow:0 0 28px rgba(46,229,157,.5);min-width:4.2ch}
#wk .mxv .mhr .top span{color:#eef1f5;font-weight:600;font-size:15px;line-height:1.35}
#wk .mxv .mgb{display:grid;gap:6px;margin-top:10px}
#wk .mxv .mgb div{display:grid;grid-template-columns:56px minmax(0,1fr) 46px;gap:10px;align-items:center;font-size:14px;color:var(--mut)}
#wk .mxv .mgb div b{font:700 13px/1 Unbounded,sans-serif;text-align:right;color:#ff7aa8}
#wk .mxv .mgb div+div b{color:var(--green)}
#wk .mxv .mgb i{display:block;height:10px;border-radius:6px;background:rgba(255,255,255,.07);overflow:hidden}
#wk .mxv .mgb i i{height:100%;width:0;border-radius:6px;background:#ff7aa8;transition:width 1.2s cubic-bezier(.2,.7,.2,1) .2s}
#wk .mxv .mgb div+div i i{background:linear-gradient(90deg,#22c3e6,#2ee59d);box-shadow:0 0 14px -2px rgba(46,229,157,.8);transition-delay:1s;transition-duration:1.6s}
#wk .mxv .mhr.on .mgb i i{width:var(--w)}
#wk .mxv .mgb small{grid-column:1/-1;color:var(--mut);font-size:14px}
#wk .mxv .mpl em{display:block;font:700 11px/1 'IBM Plex Mono',monospace;letter-spacing:.14em;text-transform:uppercase;font-style:normal;color:#22c3e6;margin:0 0 8px}
#wk .mxv .mpl ol{list-style:none;margin:0;padding:0;display:grid;gap:7px}
#wk .mxv .mpl li{display:grid;grid-template-columns:24px minmax(0,1fr);column-gap:11px;row-gap:2px;align-items:center;padding:8px 12px;border-radius:12px;border:1px solid rgba(255,255,255,.08);background:rgba(255,255,255,.03);transition:border-color .5s,background .5s}
#wk .mxv .mpl li.on{border-color:rgba(34,195,230,.35);background:rgba(34,195,230,.06)}
#wk .mxv .mpl li i{grid-row:1/3;display:grid;place-items:center;width:24px;height:24px;border-radius:50%;border:1.5px solid #22c3e6;color:#22c3e6;font:700 12px/1 Unbounded,sans-serif;font-style:normal}
#wk .mxv .mpl li b{color:#eef1f5;font-size:15px;font-weight:700;line-height:1.3}
#wk .mxv .mpl li span{color:var(--mut);font-size:13.5px;line-height:1.35}
#wk .mxv .mmt{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-auto-rows:1fr;gap:10px}
#wk .mxv .mmt>div{display:flex;flex-direction:column;justify-content:center;padding:11px 13px;border-radius:12px;border:1px solid rgba(255,255,255,.08);background:rgba(255,255,255,.03)}
#wk .mxv .mmt>div.on{border-color:rgba(46,229,157,.3)}
#wk .mxv .mmt small{display:block;color:#aab2bf;font-size:14px;line-height:1.3;margin-bottom:6px}
#wk .mxv .mmt .v{display:flex;align-items:baseline;gap:7px;flex-wrap:wrap}
#wk .mxv .mmt s{color:#ff7aa8;font-size:14px;text-decoration-color:rgba(255,122,168,.7)}
#wk .mxv .mmt .v i{font-style:normal;color:var(--mut);font-size:12px}
#wk .mxv .mmt b{color:var(--green);font:700 20px/1 Unbounded,sans-serif;opacity:0;transform:scale(.7);display:inline-block;transition:opacity .5s .9s,transform .5s cubic-bezier(.3,1.6,.5,1) .9s}
#wk .mxv .mmt .on b{opacity:1;transform:none}
#wk .mxv .mmt .gb{display:block;height:5px;border-radius:3px;background:rgba(255,255,255,.08);margin-top:8px;overflow:hidden}
#wk .mxv .mmt .gb i{display:block;height:100%;width:calc(var(--a)*1%);border-radius:3px;background:linear-gradient(90deg,#22c3e6,#2ee59d);transition:width 1.4s cubic-bezier(.2,.7,.2,1) .5s}
#wk .mxv .mmt .on .gb i{width:calc(var(--b)*1%)}
/* 4: launch */
#wk .mxv .mwf{display:grid;gap:7px}
#wk .mxv .mwf>div{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:12px;align-items:center;padding:11px 13px;border-radius:12px;border:1px solid rgba(255,255,255,.07);background:rgba(255,255,255,.03)}
#wk .mxv .mwf code{font:700 12px/1 'IBM Plex Mono',monospace;color:var(--c);padding:5px 7px;border-radius:7px;border:1px solid color-mix(in srgb,var(--c) 45%,transparent)}
#wk .mxv .mwf span{font-size:15px;line-height:1.4;color:#c9d0da}
#wk .mxv .mwf u{display:flex;align-items:center;gap:8px;text-decoration:none;font-size:12px;color:var(--mut);white-space:nowrap}
#wk .mxv .msw{position:relative;width:34px;height:20px;border-radius:12px;background:rgba(255,255,255,.13);transition:background .4s .8s}
#wk .mxv .msw::after{content:"";position:absolute;left:3px;top:3px;width:14px;height:14px;border-radius:50%;background:#cfd5de;transition:left .4s .8s,background .4s .8s}
#wk .mxv .mwf .on .msw{background:rgba(46,229,157,.55)}
#wk .mxv .mwf .on .msw::after{left:17px;background:#fff}
#wk .mxv .mwf u b{font-weight:700;color:var(--green);opacity:0;transition:opacity .4s 1.1s}
#wk .mxv .mwf .on u b{opacity:1}
#wk .mxv .mnt{color:#c9d0da;font-size:15px}
#wk .mxv .mnt::before{content:"✓ ";color:var(--green);font-weight:700}
@media(prefers-reduced-motion:reduce){#wk .mxv *{transition:none!important;animation:none!important}}
@media(max-width:760px){#wk .mxv .msn:not(.mact){display:none}#wk .mxv{margin-top:14px;padding:16px 15px 18px;border-radius:18px}
 #wk .mxv .mfl li{grid-template-columns:minmax(0,1fr);gap:2px}
 #wk .mxv .mwy div{flex-direction:column;gap:3px}#wk .mxv .mwy em{min-width:0}
 #wk .mxv .mmt{grid-template-columns:minmax(0,1fr)}}
#mxlab{position:fixed;left:16px;bottom:16px;z-index:10000;display:flex;gap:6px;align-items:center;padding:8px 10px;border-radius:16px;border:1px solid rgba(255,255,255,.12);background:rgba(10,13,19,.94);-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);font:600 12px/1 Manrope,sans-serif;color:#9aa3b2;box-shadow:0 10px 30px rgba(0,0,0,.45)}
#mxlab a{display:grid;place-items:center;min-width:30px;height:28px;border:1px solid rgba(255,255,255,.14);background:rgba(255,255,255,.05);color:#eef1f5;border-radius:9px;text-decoration:none;font-weight:700}
#mxlab a.on{border-color:#2ee59d;color:#2ee59d;background:rgba(46,229,157,.1)}
</style>'''

HTML = '''<section class="band" id="process">
  <div class="wrap">
    <div class="sh"><h2 id="wkh"></h2><p id="wks"></p></div>
    <div class="wk" id="wk"></div>
  </div>
</section>
<script>
(()=>{const w=document.getElementById('wk');if(!w)return;
w.addEventListener('click',e=>{if(e.target.closest('a')||e.target.closest('.mxv'))return;const a=e.target.closest('article.fold');if(!a)return;
 const o=!a.classList.contains('open'),b=a.querySelector('.nx');a.classList.toggle('open',o);b&&b.setAttribute('aria-expanded',o)});
})();
</script>'''

JS = r'''
/* each element of a scene has data-t: the second it appears; a row of the lead path gets ~3 s to be read */
const MVR=1.8,MVH=4,MVF=.5,MVD=7;
const MVS={k:0,t:0,last:0,hov:-1,vis:false,l:'ua'};
const mvFine=()=>matchMedia('(hover:hover) and (pointer:fine)').matches,mvNarrow=()=>matchMedia('(max-width:760px)').matches;
let mvOnce=false;
function mvPath(h,rows,k,good,tail,go){const T=i=>.5+i*MVR;
 return `<h4 class="mq" data-t="0">${h}</h4><ol class="mfl${good?' good':''}"><i class="ln"></i><i class="dt5"></i>${rows.map((r,i)=>`<li class="mq${r[2]?' mw':''}" data-t="${T(i)}"><b>${r[0]}</b><span>${r[1]}</span></li>`).join('')}</ol><div class="mkp mq${good?' good':''}" data-t="${T(rows.length)}">${k[2]?`<s>${k[2]}</s><i>→</i>`:''}<b>${k[0]}</b><span>${k[1]}</span>${tail?`<u>${tail}</u>`:''}${go?`<a class="mgo2" href="#contact">${go}</a>`:''}</div>`}
function mvPanel(l){const m=MV[l];
 const s1=mvPath(m.s1.h,m.s1.r,m.s1.k,false);
 const s2=`<div class="mbx msy mq" data-t=".3"><em>${m.s2.sy[0]}</em><p>${m.s2.sy[1]}</p></div><div class="mwy">${m.s2.w.map((w,i)=>`<div class="mq" data-t="${1.6+i*1.6}"><em>${w[0]}</em><p>${w[1]}</p></div>`).join('')}</div><div class="mbx mca mq" data-t="6.6"><em>${m.s2.c[0]}</em><p>${m.s2.c[1]}</p></div>`;
 const s3=`<div class="mhr mq" data-t=".4"><em>${m.s3.hl}</em><div class="top"><b class="mcnt" data-to="140" data-p="+" data-s="%">+0%</b><span>${m.s3.vs}</span></div>
</div>
  <div class="mpl"><em class="mq" data-t="2.6">${m.s3.ph}</em><ol>${m.s3.m.map((x,i)=>`<li class="mq" data-t="${3.2+i*1.8}"><i>${i+1}</i><b>${x[0]}</b><span>${x[1]}</span></li>`).join('')}</ol></div>`;
 const s4=`<h4 class="mq" data-t="0">${m.s4.h}</h4><div class="mwf">${m.s4.w.map((w,i)=>`<div class="mq" data-t="${.5+i*1.3}"><code>${w[0]}</code><span>${w[1]}</span><u><b>${m.s4.on}</b><i class="msw"></i></u></div>`).join('')}</div><div class="mnt mq" data-t="5.8">${m.s4.n}</div>`;
 const s5=mvPath(m.s5.h,m.s5.r,m.s5.k,true,m.s5.up,m.s5.go);
 return `<div class="anim mxv" id="mxv"><div class="mvh"><div><span class="mtg">${m.tag}</span><b>${m.cs}</b></div><a class="mvc" href="#voice">${m.cl}</a></div>
 <div class="msc">${[s1,s2,s3,s4,s5].map(h=>`<div class="msn">${h}</div>`).join('')}</div></div>`}
function wkR(l){l=l==='en'?'en':'ua';const d=WX[l],e=MXE[l];MVS.l=l;
 document.getElementById('wkh').textContent=e.h;document.getElementById('wks').textContent=!mvNarrow()?e.hd:e.hm;
 const wk=document.getElementById('wk');
 wk.innerHTML=d.steps.map((s,i)=>`<article class="rv fold" style="--c:${WC[i]}"><span class="num">${i+1}</span><div class="meta"><div class="lb">${d.sl} ${i+1} / 5</div><div class="dots">${[0,1,2,3,4].map(k=>`<i class="${k<=i?'f':''}${k===i?' cur':''}" style="${k<=i?'background:'+WC[k]:''}"></i>`).join('')}</div></div><h3>${s[0]}</h3><button type="button" class="nx" aria-expanded="false"><b class="nxl"><span>${d.mr}</span><span>${d.ls}</span></b><i aria-hidden="true">↓</i></button><div class="dt"><div><p>${s[1]}</p></div></div></article>`).join('')+mvPanel(l);
 if(mvOnce)wk.querySelectorAll('.rv').forEach(x=>x.classList.add('on'));mvOnce=true;
 const lb=document.getElementById('mxlab');if(lb)lb.querySelector('span').textContent=e.lab;
 AN=[];mvInit();requestAnimationFrame(wkFix)}
function mvArts(){return [...document.querySelectorAll('#wk article.fold')]}
function mvScene(){const p=document.getElementById('mxv');return p&&p.querySelectorAll('.msn')[MVS.k]}
/* fast mode: whatever the scene holds comes in, in order, within MVF s; the scene then stays MVD s (the dashed line fills) */
function mvFast(s){const E=[...s.querySelectorAll('[data-t]')].sort((a,b)=>a.dataset.t-b.dataset.t),n=E.length;E.forEach((e,i)=>e.dataset.f=n>1?(MVF*i/(n-1)).toFixed(3):0)}
function mvDur(s){return MVD}
function mvCount(el){const to=+el.dataset.to,p=el.dataset.p||'',s=el.dataset.s||'';if(RM){el.textContent=p+to+s;return}const k=MVS.k,t0=performance.now();
 (function f(n){if(MVS.k!==k)return;const q=Math.max(0,Math.min(1,(n-t0)/500));el.textContent=p+Math.round(to*ez(q))+s;if(q<1)requestAnimationFrame(f)})(t0)}
function mvShow(k){const p=document.getElementById('mxv');if(!p)return;const m=MV[MVS.l];MVS.k=k;MVS.t=0;
 p.style.setProperty('--c',WC[k]);
 mvArts().forEach((a,i)=>a.classList.toggle('mxon',i===k));
 p.querySelectorAll('.msn').forEach((s,i)=>{s.classList.toggle('mact',i===k);s.querySelectorAll('.on').forEach(e=>e.classList.remove('on'));s.querySelectorAll('.cur').forEach(e=>e.classList.remove('cur'));
  const fl=s.querySelector('.mfl');if(fl){fl.querySelector('.ln').style.height='0';const d=fl.querySelector('.dt5');d.style.opacity='0';d.style.top='6px'}
  s.querySelectorAll('.mcnt').forEach(c=>c.textContent=(c.dataset.p||'')+'0'+(c.dataset.s||''))});
 const s=mvScene();mvFast(s);mvFit();MVS.D=mvDur(s);if(RM)MVS.t=MVS.D;mvTick();mvBar()}
/* shows what is due at the scene's time MVS.t */
function mvTick(){const s=mvScene();if(!s)return;
 s.querySelectorAll('[data-t]').forEach(e=>{if(!e.classList.contains('on')&&MVS.t>=+(e.dataset.f??e.dataset.t)){e.classList.add('on');e.querySelectorAll('.mcnt').forEach(mvCount)}});
 const fl=s.querySelector('.mfl');if(fl){const li=[...fl.querySelectorAll('li.on')],c=li[li.length-1];
  fl.querySelectorAll('li').forEach(x=>x.classList.toggle('cur',x===c&&!s.querySelector('.mkp.on')));
  if(c){const y=c.offsetTop+c.offsetHeight/2-5,d=fl.querySelector('.dt5');d.style.opacity='1';d.style.top=y+'px';fl.querySelector('.ln').style.height=Math.max(0,y-1)+'px'}}}
/* the panel is as tall as the current scene: no empty space under a short scene */
function mvFit(){const p=document.getElementById('mxv'),s=mvScene();if(!p||!s)return;const sc=p.querySelector('.msc');if(mvNarrow()){sc.style.height='';return}
 const c=[...s.children],a=c[0],z=c[c.length-1];sc.style.height=(z.offsetTop+z.offsetHeight-a.offsetTop)+'px'}
function mvBar(){const p=document.getElementById('mxv');if(!p)return;const f=MVS.D?Math.min(1,MVS.t/MVS.D):0;const b=p.querySelector('.mdl>i');if(b)b.style.width=f*100+'%'}
function mvPlace(){const wk=document.getElementById('wk'),p=document.getElementById('mxv');if(!wk||!p)return;
 const o=mvNarrow()?mvArts().find(a=>a.classList.contains('open')):null,t=o?o.querySelector('.dt>div'):wk;if(p.parentNode!==t)t.appendChild(p)}
/* the scene stays (no auto next) while a step is hovered or opened */
function mvLocked(){return MVS.hov>=0||mvArts().some(a=>a.classList.contains('open'))}
function mvInit(){const wk=document.getElementById('wk'),p=document.getElementById('mxv');if(!wk||!p)return;
 p.addEventListener('click',e=>e.stopPropagation());
 if(!wk._mv){wk._mv=1;
  wk.addEventListener('mouseover',e=>{if(!mvFine()||mvNarrow())return;const a=e.target.closest('article.fold');if(!a)return;const k=mvArts().indexOf(a);if(k<0||k===MVS.hov)return;MVS.hov=k;if(k!==MVS.k)mvShow(k)});
  wk.addEventListener('mouseleave',()=>{if(MVS.hov<0)return;MVS.hov=-1;if(MVS.t>MVS.D-2)MVS.t=MVS.D-2});
  wk.addEventListener('click',e=>{if(e.target.closest('a')||e.target.closest('.mxv'))return;const a=e.target.closest('article.fold');if(!a)return;
   if(mvNarrow()&&a.classList.contains('open'))mvArts().forEach(x=>{if(x!==a&&x.classList.contains('open')){x.classList.remove('open');x.querySelector('.nx').setAttribute('aria-expanded',false)}});
   if(a.classList.contains('open')){const k=mvArts().indexOf(a);if(k!==MVS.k)mvShow(k)}else if(MVS.t>MVS.D-2)MVS.t=MVS.D-2;
   mvPlace()});
  if(window.IntersectionObserver)new IntersectionObserver(es=>{MVS.vis=es[es.length-1].isIntersecting},{threshold:.2}).observe(wk);else MVS.vis=true;
  addEventListener('resize',()=>{mvPlace();mvFit()});if(document.fonts)document.fonts.ready.then(mvFit);
  (function loop(now){requestAnimationFrame(loop);const dt=MVS.last?Math.min(.1,(now-MVS.last)/1000):0;MVS.last=now;
   if(!MVS.vis||RM)return;
   if(MVS.t<MVS.D){MVS.t+=dt;mvTick();mvBar()}else if(!mvLocked())mvShow((MVS.k+1)%5)})(performance.now())}
 mvShow(MVS.k);mvPlace()}
'''



def build(s, live=False):
    """live=True: the working site (index.html / tools/src.html) — no noindex, no test switcher."""
    if not live:
        s = s.replace('<head>', '<head>\n<meta name="robots" content="noindex, nofollow">', 1)
    # voice AI agent work card: +140% instead of 5% → 12% (tools/src.html has no case data: /*CASES*/)
    for a, b in (('"card":[["5% → 12%","заявок стають продажами"]', '"card":[["+140%","продажів з тих самих заявок"]'),
                 ('"card":[["5% → 12%","leads turn into sales"]', '"card":[["+140%","more sales from the same leads"]')):
        assert s.count(a) == (0 if '/*CASES*/' in s else 1), a
        s = s.replace(a, b)
    a, b = cut_section(s, 'expertise'); s = a + b
    a, b = cut_section(s, 'benefits'); s = a + b
    a, b = cut_section(s, 'process')
    # drop the original click script that followed #process (re-added in HTML with the panel excluded)
    k = b.find('</script>'); assert b.lstrip().startswith('<script>') and k >= 0
    b = b[k + len('</script>'):]
    s = a + b
    # hero headline without the tool name, simpler and about the result (his ask, test only)
    h_old = '<span data-en=" on n8n that handle leads, calls and support on their own — your team stops doing it by hand"> на n8n, які самі обробляють заявки, дзвінки й підтримку — ваша команда більше не робить це вручну</span>'
    assert s.count(h_old) == 1, 'hero'
    s = s.replace(h_old, '<span data-en=" that take over leads, calls and support, so you sell more">, які забирають на себе заявки, дзвінки й підтримку, щоб ви продавали більше</span>')
    # the expertise block goes right after the hero, before the works
    h = s.find('<header class="band" id="top"'); assert h >= 0
    h = s.find('</header>', h) + len('</header>')
    s = s[:h] + '\n' + CSS + '\n' + HTML + s[h:]
    # nav: expertise first, then works
    nav_a = '<a href="#cases" data-en="Work">Роботи</a>\n    <a href="#process" data-en="How I work">Як працюю</a>'
    assert s.count(nav_a) == 1
    s = s.replace(nav_a, '<a href="#process" data-en="Expertise">Експертиза</a>\n    <a href="#cases" data-en="Cases">Кейси</a>')
    # «Роботи» is now «Кейси» (his ask 22.12.2026): section title and the hero button
    for a, b in (('<h2 data-en="Work">Роботи</h2>', '<h2 data-en="Cases">Кейси</h2>'),
                 ('<span class="lb" data-en="View work">Дивитись роботи</span>', '<span class="lb" data-en="View cases">Дивитись кейси</span>')):
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    # stack: grouped small chips, tools taken from the cases (+ Zapier, Notion, ngrok he uses)
    t0 = s.find("const T=[['n8n'"); t1 = s.find('];', t0) + 2; assert t0 >= 0
    s = s[:t0] + """const T=[['Автоматизація','Automation',['n8n','Zapier','Webhooks']],['AI та LLM','AI and LLM',['OpenAI','Claude','OpenRouter','AI Agent']],['Голос і мова','Voice and speech',['Happ.tools','Zadarma SIP','Deepgram','AssemblyAI']],['CRM і маркетинг','CRM and marketing',['Zoho CRM','Klaviyo','Wix']],['Дані й повідомлення','Data and messages',['Google Sheets','Google Drive','Gmail','Telegram Bot','Notion']],['Інфраструктура','Infrastructure',['Docker','ngrok']]];""" + s[t1:]
    r_old = "tl.innerHTML=T.map(t=>`<div><b>${esc(t[0])}</b><span>${esc(L==='en'?t[2]:t[1])}</span></div>`).join('');"
    assert s.count(r_old) == 1
    s = s.replace(r_old, "tl.innerHTML=T.map(t=>`<div class=\"tg2\"><em>${esc(L==='en'?t[1]:t[0])}</em>${t[2].map(x=>`<i>${esc(x)}</i>`).join('')}</div>`).join('');")
    key = "addEventListener('resize',()=>requestAnimationFrame(wkFix));"
    i = s.find(key); assert i >= 0
    j = s.find('</script>', i) + len('</script>')
    s = s[:j] + f'\n<script>{DATA}{JS}</script>' + s[j:]
    s = s.replace("const S_SEL='#contact .ct,", "const S_SEL='#contact .ct,", 1)
    lab = ('<div id="mxlab"><span>Тест · варіант</span>' + ''.join(
        f'<a href="merge-lab-{k}.html" class="{"on" if k == 4 else ""}" onclick="this.href+=location.search">{k}</a>' for k in (1, 2, 3, 4))
        + '</div><script>try{document.querySelector("#mxlab span").textContent=MXE[document.documentElement.lang==="en"?"en":"ua"].lab}catch(e){}</script>')
    if not live:
        s = s.replace('</body>', lab + '\n</body>', 1)
    return s


if __name__ == '__main__':
    import sys
    if 'id="expertise"' not in SRC:
        sys.exit('index.html already has the merged layout (rolled out 22.12.2026): nothing to build from')
    (R / 'merge-lab-4.html').write_text(build(SRC), encoding='utf-8')
    print('merge-lab-4.html')
    if '--live' in sys.argv:  # roll out to the working site: index.html and tools/src.html
        for f in (R / 'index.html', R / 'tools' / 'src.html'):
            f.write_text(build(f.read_text(encoding='utf-8'), live=True), encoding='utf-8')
            print(f.name)
