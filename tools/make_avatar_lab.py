"""Avatar with a calm ring and the name + role under it (23.12.2026), on his ask after the avatar tips:
- a calm, darker ring around the round avatar (dark teal → dark plum, no glow) instead of the bare edge;
- name and role under the photo, centred on the circle, both in the site's main font Unbounded, white, caps
  (his ask 23.12: role white, a bit larger, same style as the name, no short line between them);
  the name curved inside the photo is removed;
- the circle is a bit smaller (400/320/250 → 330/280/220 px) so the caption fits above the case panel;
- on a phone (avatar 96 px) only the name, in two short lines under the avatar.
The photo itself is the same (changing the T-shirt to a polo needs a new photo).
Run from repo root:
  python3 tools/make_avatar_lab.py         -> avatar-lab.html (noindex test page) from index.html
  python3 tools/make_avatar_lab.py --live  -> applies it to index.html and tools/src.html (done 23.12.2026, his OK;
                                              stops if they already have it)"""
import pathlib, re, sys

R = pathlib.Path(__file__).resolve().parent.parent

CAP = ('\n      <div class="avcap"><b>Pavlo <span>Konotopets</span></b>'
       '<i data-en="AI Automation Specialist">Спеціаліст з AI‑автоматизації</i></div>')

CSS = '''
<style>/* ===== AVATAR: calm ring, name and role under the photo (23.12.2026) ===== */
/* calm darker ring: dark teal to dark plum, a hairline of light on its inner edge, no glow */
.hero-tilt{padding:6px;background:linear-gradient(140deg,#17353a 0%,#1b2230 48%,#3a1d33 100%);box-shadow:inset 0 0 0 1px rgba(255,255,255,.06)}
.hero-tilt .hero-tg{box-shadow:0 0 0 1px rgba(0,0,0,.55)}
.hero-tilt::after{inset:6px}
/* the circle a bit smaller so the photo, the name and the role fit above «Ключова експертиза» panel */
#top{--av:330px}
@media(max-width:1280px){#top{--av:280px}}
@media(max-width:1060px){#top{--av:220px}}
/* name and role under the photo, centred on the circle (40 px wider on each side so the role stays on one line), same font and style (Unbounded, white, caps); non-breaking hyphen in «AI‑автоматизації» */
.avcap{width:calc(var(--av,400px) + 80px);margin-right:-40px;align-self:flex-end;display:flex;flex-direction:column;align-items:center;gap:7px;margin-top:10px;text-align:center}
.avcap b{font:600 clamp(13px,1.15vw,17px)/1.2 Unbounded,Manrope,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#e9edf2}
.avcap i{font:500 clamp(10.5px,.88vw,13px)/1.3 Unbounded,Manrope,sans-serif;font-style:normal;letter-spacing:.06em;text-transform:uppercase;color:#e9edf2}
@media(max-width:860px){
 .hero-tilt{padding:3px}.hero-tilt::after{inset:3px}
 .avcap{width:96px;margin-right:0;margin-top:8px;gap:0}
 .avcap b{font-size:9.5px;letter-spacing:.06em;line-height:1.35}
 .avcap b span{display:block}
 .avcap i{display:none}
}
</style>
</head>'''


def build(s, live):
    if 'class="avcap"' in s:
        sys.exit('already has the caption under the avatar: nothing to do')
    if not live:
        s = s.replace('<head>', '<head>\n<meta name="robots" content="noindex, nofollow">', 1)
    s, n = re.subn(r'<svg class="avc".*?</svg>', '', s, count=1, flags=re.S)  # name curved inside the photo
    assert n == 1, 'avc'
    anchor = '</a></div>\n      </div>\n    </div>'
    assert s.count(anchor) == 1, 'anchor'
    s = s.replace(anchor, '</a></div>\n      </div>' + CAP + '\n    </div>', 1)
    assert s.count('</head>') == 1
    return s.replace('</head>', CSS, 1)


if '--live' in sys.argv:
    for f in (R / 'index.html', R / 'tools' / 'src.html'):
        f.write_text(build(f.read_text(encoding='utf-8'), True), encoding='utf-8')
        print(f.name, 'updated')
else:
    (R / 'avatar-lab.html').write_text(build((R / 'index.html').read_text(encoding='utf-8'), False), encoding='utf-8')
    print('avatar-lab.html written')
