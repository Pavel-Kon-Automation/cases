"""Build font-lab.html (noindex test page, 23.12.2026), on his ask: two fonts on the site instead of three.
The small caps labels and other text set in IBM Plex Mono («КРОК 1 / 5», «НА ПРИКЛАДІ КЕЙСУ», «ЯК БУЛО»,
the stack group names, case-page labels, the case animations, the cursor tags) use Unbounded, the site's
main font, like the headings and the name under the avatar. Body text stays in Manrope.
Unbounded is much wider than the mono font, so the wide letter spacing of those labels is cut (×0.55)
and the size a little (×0.92). IBM Plex Mono is no longer loaded.
Run from repo root: python3 tools/make_font_lab.py  (rebuild after index.html changes)."""
import pathlib, re

R = pathlib.Path(__file__).resolve().parent.parent
s = (R / 'index.html').read_text(encoding='utf-8')
s = s.replace('<head>', '<head>\n<meta name="robots" content="noindex, nofollow">', 1)

# stop loading IBM Plex Mono
s = s.replace('&family=IBM+Plex+Mono:wght@400;700', '')

MONO = re.compile(r"""(['"]?)IBM Plex Mono\1(\s*,\s*(ui-monospace\s*,\s*)?monospace)?""")


def fix_rule(m):
    rule = m.group(0)
    rule = MONO.sub('Unbounded,Manrope,sans-serif', rule)
    rule = re.sub(r'letter-spacing:\s*\.(\d+)em',
                  lambda k: 'letter-spacing:%.3gem' % (float('.' + k.group(1)) * .55), rule)
    rule = re.sub(r'font:(\s*(?:italic\s+)?\d{3}\s+)(\d+(?:\.\d+)?)px',
                  lambda k: 'font:%s%.3gpx' % (k.group(1), float(k.group(2)) * .92), rule)
    return rule


n_before = len(MONO.findall(s))
# CSS rules (selector{...}) that use the mono font
s = re.sub(r'\{[^{}]*IBM Plex Mono[^{}]*\}', fix_rule, s)
# SVG attributes in the case art: font-family="IBM Plex Mono,monospace"
s = s.replace('font-family="IBM Plex Mono,monospace"', 'font-family="Unbounded,Manrope,sans-serif"')
left = s.count('IBM Plex Mono')
assert left == 0, f'{left} uses of IBM Plex Mono left'

(R / 'font-lab.html').write_text(s, encoding='utf-8')
print(f'font-lab.html written: {n_before} uses of IBM Plex Mono → Unbounded')
