"""Build lab.html = index.html + experimental effects (tools/lab_fx.html). Run from repo root: python3 tools/make_lab.py"""
import pathlib
R = pathlib.Path(__file__).resolve().parent.parent
import re
s = (R / 'index.html').read_text(encoding='utf-8')
s = re.sub(r'<!--FX-->.*?<!--/FX-->\n', '', s, flags=re.S)  # live-site copy of the effects; LAB adds its own
import sys; sys.path.insert(0, str(R / 'tools'))
import layout_v2  # sales-first layout, tested on LAB first
s = layout_v2.transform(s)
fx = (R / 'tools' / 'lab_fx.html').read_text(encoding='utf-8')
assert s.count('</body>') == 1 and s.count('<title>AI Automator Portfolio</title>') == 1
s = s.replace('<title>AI Automator Portfolio</title>', '<title>LAB · AI Automator</title>\n<meta name="robots" content="noindex, nofollow">')
s = s.replace('</body>', fx + '</body>')
(R / 'lab.html').write_text(s, encoding='utf-8')
print('lab.html', len(s))
