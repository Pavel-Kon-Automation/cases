"""Put the new hero buttons on the live site: hero markup (tools/make_btn_lab.hero_markup) + tools/btn_fx.html before </body>
in index.html and tools/src.html. Run from repo root after changing btn_fx.html: python3 tools/make_site_btn.py (then make_lab.py)"""
import pathlib, re, sys
R = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R / 'tools'))
from make_btn_lab import hero_markup, NEW_P
fx = (R / 'tools' / 'btn_fx.html').read_text(encoding='utf-8')
for name in ('index.html', 'tools/src.html'):
    p = R / name
    s = p.read_text(encoding='utf-8')
    if NEW_P not in s:
        s = hero_markup(s)
    s = re.sub(r'<!--BTNFX-->.*?<!--/BTNFX-->\n', '', s, flags=re.S)
    assert s.count('</body>') == 1
    s = s.replace('</body>', fx + '</body>')
    p.write_text(s, encoding='utf-8')
    print(name, len(s))
