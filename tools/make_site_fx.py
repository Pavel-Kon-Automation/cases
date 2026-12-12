"""Put the approved LAB effects on the live site.
Takes tools/lab_fx.html, hides the owner's FX panel, uses its own storage key,
and writes it between <!--FX--> and <!--/FX--> before </body> in index.html and tools/src.html.
Run from repo root after changing tools/lab_fx.html: python3 tools/make_site_fx.py  (then make_lab.py)"""
import pathlib, re
R = pathlib.Path(__file__).resolve().parent.parent
fx = (R / 'tools' / 'lab_fx.html').read_text(encoding='utf-8')
fx = fx.replace("'fxlabp'", "'fxsitep'").replace("'fxlab'", "'fxsite'")
fx = fx.replace('<style>', '<style>\n#fxp{display:none!important}', 1)
block = '<!--FX-->\n' + fx + '<!--/FX-->\n'
for name in ('index.html', 'tools/src.html'):
    p = R / name
    s = p.read_text(encoding='utf-8')
    s = re.sub(r'<!--FX-->.*?<!--/FX-->\n', '', s, flags=re.S)
    assert s.count('</body>') == 1
    s = s.replace('</body>', block + '</body>')
    p.write_text(s, encoding='utf-8')
    print(name, len(s))
