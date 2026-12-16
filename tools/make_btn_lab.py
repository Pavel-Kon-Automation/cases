"""Build btn-lab.html = index.html + new hero buttons (tools/btn_fx.html) + colour variants panel (tools/btn_variants.html).
Test page for choosing the colour of «Дивитись роботи». Run from repo root: python3 tools/make_btn_lab.py"""
import pathlib, re
R = pathlib.Path(__file__).resolve().parent.parent
TG_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M21.5 3.6 2.9 10.8c-1.3.5-1.3 1.2-.2 1.5l4.8 1.5 1.8 5.6c.2.6.4.8.9.8.4 0 .6-.2.9-.4l2.3-2.2 4.7 3.5c.9.5 1.5.2 1.7-.8l3.1-14.6c.3-1.3-.5-1.8-1.4-1.5zM9.4 14.6l-.4 3.5-1.2-3.9L18.5 7.6 9.4 14.6z"/></svg>'
OLD_P = '<a class="btn p" href="#cases" data-en="View work ↓">Дивитись роботи ↓</a>'
NEW_P = '<a class="btn p" href="#cases"><span class="lb" data-en="View work">Дивитись роботи</span><i class="ar" aria-hidden="true">↓</i></a>'
OLD_T = '<a class="btn" href="https://t.me/hi_write_to_me" data-en="Message on Telegram">Написати в Telegram</a>'
NEW_T = '<a class="btn htg" href="https://t.me/hi_write_to_me">' + TG_SVG + '<span class="lb" data-en="Message on Telegram">Написати в Telegram</span></a>'

def hero_markup(s):
    assert s.count(OLD_P) == 1 and s.count(OLD_T) == 1
    return s.replace(OLD_P, NEW_P).replace(OLD_T, NEW_T)

if __name__ == '__main__':
    s = (R / 'index.html').read_text(encoding='utf-8')
    s = re.sub(r'<!--BTNFX-->.*?<!--/BTNFX-->\n', '', s, flags=re.S)  # live copy; the test page adds its own
    if NEW_P not in s:
        s = hero_markup(s)
    fx = (R / 'tools' / 'btn_fx.html').read_text(encoding='utf-8')
    var = (R / 'tools' / 'btn_variants.html').read_text(encoding='utf-8')
    assert s.count('</body>') == 1 and s.count('<title>AI Automator Portfolio</title>') == 1
    s = s.replace('<title>AI Automator Portfolio</title>', '<title>BTN TEST · AI Automator</title>\n<meta name="robots" content="noindex, nofollow">')
    s = s.replace('</body>', fx + var + '</body>')
    (R / 'btn-lab.html').write_text(s, encoding='utf-8')
    print('btn-lab.html', len(s))
