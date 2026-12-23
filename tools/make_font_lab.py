"""Build font-lab.html (noindex test page, 23.12.2026), on his ask: two fonts on the site instead of three.
The small caps labels and other text set in IBM Plex Mono («КРОК 1 / 5», «НА ПРИКЛАДІ КЕЙСУ», «ЯК БУЛО»,
the stack group names, case-page labels, the case animations, the cursor tags) use Unbounded, the site's
main font, like the headings and the name under the avatar. Body text stays in Manrope.
Unbounded is much wider than the mono font, so the wide letter spacing of those labels is cut (×0.55)
and the size a little (×0.92). IBM Plex Mono is no longer loaded.
Run from repo root:
  python3 tools/make_font_lab.py         -> font-lab.html (noindex test page) from index.html
  python3 tools/make_font_lab.py --live  -> applies it to index.html and tools/src.html (done 23.12.2026, his OK).
Older generators (layout_v2.py, make_merge_lab*.py, all_m.py, cta/eraser labs) still write IBM Plex Mono:
if one of them ever rebuilds index.html, run this with --live again (it does nothing when no mono font is left)."""
import pathlib, re

import sys
R = pathlib.Path(__file__).resolve().parent.parent

MONO = re.compile(r"""(['"]?)IBM Plex Mono\1(\s*,\s*(ui-monospace\s*,\s*)?monospace)?""")


def fix_rule(m):
    rule = m.group(0)
    rule = MONO.sub('Unbounded,Manrope,sans-serif', rule)
    rule = re.sub(r'letter-spacing:\s*\.(\d+)em',
                  lambda k: 'letter-spacing:%.3gem' % (float('.' + k.group(1)) * .55), rule)
    rule = re.sub(r'font:(\s*(?:italic\s+)?\d{3}\s+)(\d+(?:\.\d+)?)px',
                  lambda k: 'font:%s%.3gpx' % (k.group(1), float(k.group(2)) * .92), rule)
    return rule


def build(s, live):
    if not live:
        s = s.replace('<head>', '<head>\n<meta name="robots" content="noindex, nofollow">', 1)
    s = s.replace('&family=IBM+Plex+Mono:wght@400;700', '')
    n = len(MONO.findall(s))
    s = re.sub(r'\{[^{}]*IBM Plex Mono[^{}]*\}', fix_rule, s)
    s = s.replace('font-family="IBM Plex Mono,monospace"', 'font-family="Unbounded,Manrope,sans-serif"')
    left = s.count('IBM Plex Mono')
    assert left == 0, f'{left} uses of IBM Plex Mono left'
    return s, n


if '--live' in sys.argv:
    for f in (R / 'index.html', R / 'tools' / 'src.html'):
        s, n = build(f.read_text(encoding='utf-8'), True)
        f.write_text(s, encoding='utf-8')
        print(f.name, n, 'uses of IBM Plex Mono -> Unbounded')
    sys.exit()

s, n_before = build((R / 'index.html').read_text(encoding='utf-8'), False)
(R / 'font-lab.html').write_text(s, encoding='utf-8')
print(f'font-lab.html written: {n_before} uses of IBM Plex Mono → Unbounded')
