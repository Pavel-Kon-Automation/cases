"""Build avatar-lab.html (noindex test page, 23.12.2026), on his ask after the avatar tips:
- a calm, darker ring around the round avatar (dark teal → dark plum, no glow) instead of the bare edge;
- name and role written under the photo, centred on the circle, in the site fonts
  (name: Unbounded, role: Manrope, muted), instead of the name curved inside the photo;
- the circle is a bit smaller (400/320/250 → 330/280/220 px) so the caption fits above the case panel;
- on a phone (avatar 96 px) only the name, in two short lines under the avatar.
The photo itself is the same (changing the T-shirt to a polo needs a new photo).
Run from repo root: python3 tools/make_avatar_lab.py  (rebuild after index.html changes)."""
import pathlib, re

R = pathlib.Path(__file__).resolve().parent.parent
s = (R / 'index.html').read_text(encoding='utf-8')

s = s.replace('<head>', '<head>\n<meta name="robots" content="noindex, nofollow">', 1)

# drop the name curved inside the photo
s, n = re.subn(r'<svg class="avc".*?</svg>', '', s, count=1, flags=re.S)
assert n == 1, 'avc'

# caption under the avatar
cap = ('\n      <div class="avcap"><b>Pavlo <span>Konotopets</span></b>'
       '<i data-en="AI Automation Specialist">Спеціаліст з AI-автоматизації</i></div>')
anchor = '</a></div>\n      </div>\n    </div>'
assert s.count(anchor) == 1, 'anchor'
s = s.replace(anchor, '</a></div>\n      </div>' + cap + '\n    </div>', 1)

CSS = '''
<style>/* ===== AVATAR LAB (23.12.2026) ===== */
/* calm darker ring: dark teal to dark plum, a hairline of light on its inner edge, no glow */
.hero-tilt{padding:6px;background:linear-gradient(140deg,#17353a 0%,#1b2230 48%,#3a1d33 100%);box-shadow:inset 0 0 0 1px rgba(255,255,255,.06)}
.hero-tilt .hero-tg{box-shadow:0 0 0 1px rgba(0,0,0,.55)}
.hero-tilt::after{inset:6px}
/* the circle a bit smaller so the photo, the name and the role fit above «Ключова експертиза» panel */
#top{--av:330px}
@media(max-width:1280px){#top{--av:280px}}
@media(max-width:1060px){#top{--av:220px}}
/* name and role under the photo, centred on the circle */
.avcap{width:var(--av,400px);align-self:flex-end;display:flex;flex-direction:column;align-items:center;gap:5px;margin-top:10px;text-align:center}
.avcap b{font:600 clamp(13px,1.15vw,17px)/1.2 Unbounded,Manrope,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#e9edf2}
.avcap i{font:500 clamp(12px,.95vw,14px)/1.3 Manrope,sans-serif;font-style:normal;letter-spacing:.02em;color:var(--mut)}
.avcap i::before{content:"";display:block;width:28px;height:1px;margin:0 auto 7px;background:linear-gradient(90deg,#2a5552,#5a2c4c)}
@media(max-width:860px){
 .hero-tilt{padding:3px}.hero-tilt::after{inset:3px}
 .avcap{width:96px;margin-top:8px;gap:0}
 .avcap b{font-size:9.5px;letter-spacing:.06em;line-height:1.35}
 .avcap b span{display:block}
 .avcap i{display:none}
}
</style>
</head>'''
assert s.count('</head>') == 1
s = s.replace('</head>', CSS, 1)

(R / 'avatar-lab.html').write_text(s, encoding='utf-8')
print('avatar-lab.html written')
