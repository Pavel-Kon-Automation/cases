"""New order of the main page (25.12.2026, his ask after the headline review). Test page order-lab.html (noindex).
- Hero (his choice 25.12): «Будую AI-агентів, які самі ведуть ваших клієнтів 24/7» is the big line, what the agents do is the small line under it.
- New short block #help «Чим допоможу вашому бізнесу» right under the hero: 4 directions in the mentor's format
  (title + one sentence of business value, no numbers: the numbers live in the cases).
- Then the cases; «Ключова експертиза» (#process, the 5 steps with the panel) moves under them, unchanged.
- Menu follows the page: Кейси / Експертиза / Контакт.
Run from repo root:
  python3 tools/make_order_lab.py         -> order-lab.html from index.html
  python3 tools/make_order_lab.py --live  -> applies it to index.html and tools/src.html (only after his OK; stops if already there)"""
import pathlib, re, sys

R = pathlib.Path(__file__).resolve().parent.parent

H1 = ('<h1><span data-en="I build">Будую</span> <span class="shim" data-en="AI agents">AI-агентів</span>'
      '<span data-en=" that handle your clients on their own, 24/7">, які самі ведуть ваших клієнтів\u00a024/7</span></h1>')
LEAD = ('<p class="lead hl" data-en="They reply, process leads, log them in your CRM and keep everything under control">'
        'Відповідають, обробляють заявки, заносять їх у CRM і тримають усе під контролем</p>')

HEAD = ('Чим допоможу вашому бізнесу', 'How I help your business')
D = [
 ('mic', '#ff2e7e', 'Голосові AI-агенти', 'Voice AI agents',
  "Агент сам телефонує новому клієнту одразу після заявки, з'ясовує потребу й бюджет, і менеджер говорить уже з готовими купити.",
  'The agent calls a new client right after the request, finds out the need and budget, and your manager talks to people who are ready to buy.'),
 ('inbox', '#c45aa8', 'Заявки і CRM', 'Leads and CRM',
  'Кожна заявка з сайту й реклами сама потрапляє в CRM, менеджер одразу отримує сповіщення, і жоден клієнт не губиться.',
  'Every lead from your website and ads goes into the CRM by itself, the manager gets an instant alert, and no client gets lost.'),
 ('chat', '#22c3e6', 'Підтримка клієнтів', 'Customer support',
  'Агент сам відповідає на типові питання, а кожне складне звернення одразу отримує відповідального й термін відповіді.',
  'The agent answers typical questions itself, and every complex request gets an owner and a reply deadline right away.'),
 ('phone', '#2ee59d', 'Контроль дзвінків', 'Call quality control',
  'AI перевіряє кожну розмову й одразу попереджає керівника, якщо клієнт залишився незадоволеним.',
  'AI checks every call and alerts the manager right away if a client is unhappy.'),
]

CSS = '''
<style>/* ===== ORDER: headline + small line, short «how I help» block, cases before the expertise (25.12.2026) ===== */
.hero h1{font-size:clamp(28px,3.15vw,48px)!important;line-height:1.14!important;max-width:17em}
.hero .lead.hl{margin:0 0 6px!important;font-size:clamp(16px,1.25vw,18.5px);line-height:1.55;max-width:none;text-wrap:balance;color:#d3d9e2}
.hero h1 .shim{white-space:nowrap}
#help{padding-top:clamp(22px,3vw,40px)!important}
#help .sh{flex-direction:column;align-items:flex-start;gap:10px;padding-right:calc(var(--av,330px) + 40px);margin-bottom:20px}
#help h2{font-size:clamp(24px,2.3vw,35px)}
#help ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border:1px solid var(--line);border-radius:22px;background:var(--card)}
#help li{padding:20px 20px 22px}
#help li+li{border-left:1px solid var(--line)}
#help svg{display:block;width:26px;height:26px;fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;margin-bottom:12px}
#help h3{font-size:16px;line-height:1.3;margin:0 0 8px}
#help li p{margin:0;font-size:15px;line-height:1.5;color:#b6bdc9}
#process>.wrap>.sh{padding-right:0!important}
@media(max-width:1280px){#help .sh{padding-right:340px}}
@media(max-width:1060px){#help .sh{padding-right:280px}#help ul{grid-template-columns:repeat(2,minmax(0,1fr))}
 #help li+li{border-left:0}#help li:nth-child(even){border-left:1px solid var(--line)}#help li:nth-child(n+3){border-top:1px solid var(--line)}}
@media(max-width:860px){#help .sh{padding-right:0;margin-bottom:18px}.hero h1{font-size:clamp(22px,6.3vw,30px)!important}}
@media(min-width:701px) and (max-width:860px){.hero .lead.hl{padding-right:112px}}
@media(max-width:700px){.hero h1{min-height:148px}}
@media(max-width:620px){#help ul{grid-template-columns:minmax(0,1fr)}#help li,#help li:nth-child(even){border-left:0}#help li+li{border-top:1px solid var(--line)}
 #help li{display:grid;grid-template-columns:26px minmax(0,1fr);column-gap:14px;padding:15px 16px}
 #help svg{grid-row:1/3;margin:0}#help h3{font-size:15px;margin-bottom:5px}}
</style>
</head>'''


def esc(t):
    return t.replace('&', '&amp;').replace('"', '&quot;')


def build(s, live):
    if 'id="help"' in s:
        sys.exit('already has the new order: nothing to do')
    ico = dict(re.findall(r"(mic|inbox|chat|phone):'(<.*?)'", s[s.index('const ICO={'):][:6000]))
    s, n = re.subn(r'<h1><span data-en="I build">.*?</h1>', lambda m: H1 + '\n      ' + LEAD, s, count=1, flags=re.S)
    assert n == 1, 'h1'
    li = ''.join(f'\n      <li><svg viewBox="0 0 24 24" aria-hidden="true" style="stroke:{c}">{ico[k]}</svg>'
                 f'<h3 data-en="{esc(e)}">{u}</h3><p data-en="{esc(te)}">{tu}</p></li>' for k, c, u, e, tu, te in D)
    block = (f'<section class="band" id="help">\n  <div class="wrap">\n    <div class="sh"><h2 data-en="{HEAD[1]}">{HEAD[0]}</h2>'
             f'</div>\n    <ul class="rv">{li}\n    </ul>\n  </div>\n</section>\n\n')
    a = s.index('<section class="band" id="process">')
    b = s.index('<section class="band" id="cases">')
    proc = s[a:b]                                   # the section and its small script
    e = s.index('</section>', b) + len('</section>')
    s = s[:a] + block + s[b:e] + '\n\n' + proc.rstrip() + s[e:]
    x = '<a href="#process" data-en="Expertise">Експертиза</a>'
    y = '<a href="#cases" data-en="Cases">Кейси</a>'
    m = re.search(re.escape(x) + r'(\s*)' + re.escape(y), s)
    assert m, 'nav'
    s = s.replace(m[0], y + m[1] + x, 1)
    if not live:
        s = s.replace('<head>', '<head>\n<meta name="robots" content="noindex, nofollow">', 1)
    assert s.count('</head>') == 1
    return s.replace('</head>', CSS.lstrip('\n'), 1)


if '--live' in sys.argv:
    out = {f: build((R / f).read_text(encoding='utf-8'), True) for f in ('index.html', 'tools/src.html')}
    for f, t in out.items():
        (R / f).write_text(t, encoding='utf-8')
        print(f, 'updated')
else:
    (R / 'order-lab.html').write_text(build((R / 'index.html').read_text(encoding='utf-8'), False), encoding='utf-8')
    print('order-lab.html written')
