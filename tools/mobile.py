"""Mobile-friendly art: larger text, narrower aspect. Rendered for Notion columns (stack on phone)."""
import asyncio, sys, pathlib
sys.path.insert(0, '/home/claude/notion-art')
from playwright.async_api import async_playwright
from case_art import page, PINK, CYAN, GREEN

OUT = pathlib.Path('/home/claude/notion-art/out/m'); OUT.mkdir(parents=True, exist_ok=True)
COLS = ["#ff2e7e", "#c45aa8", "#22c3e6", "#2ec7b3", "#2ee59d"]
GL = [f"width:700px;height:700px;background:{PINK};opacity:.45;top:-420px;right:-260px",
      f"width:650px;height:650px;background:{CYAN};opacity:.35;bottom:-430px;left:-200px",
      f"width:450px;height:450px;background:{GREEN};opacity:.22;top:300px;left:-330px"]

def nb(s):
    return s.replace(' → ', ' → ').replace('–', '⁠–⁠').replace(' ≤ ', ' ≤ ').replace(' < ', ' < ')

def flow_card(title, steps, W=1000, H=1000):
    rows = ""
    for i, (a, b) in enumerate(steps):
        c = COLS[i % 5]
        line = '' if i == len(steps) - 1 else f'<div style="position:absolute;left:35px;top:78px;bottom:-30px;width:3px;background:linear-gradient({c},{COLS[(i+1)%5]});opacity:.55"></div>'
        rows += f'''<div style="position:relative;display:flex;gap:30px;align-items:flex-start">
{line}<div style="flex:0 0 72px;height:72px;border-radius:50%;border:3px solid {c};display:flex;align-items:center;justify-content:center;font-family:U;font-weight:700;font-size:34px;color:{c};background:#0b0f15;box-shadow:0 0 26px -6px {c}">{i+1}</div>
<div style="padding-top:2px"><div style="font-family:U;font-weight:600;font-size:46px;line-height:1.1;color:{c}">{a}</div>
<div style="font-size:40px;line-height:1.25;color:#d3d9e2;margin-top:6px">{nb(b)}</div></div></div>'''
    return page(W, H, 120, GL, f'''<div style="position:absolute;inset:60px 64px;display:flex;flex-direction:column;justify-content:space-between">
<div style="font-size:30px;font-weight:800;letter-spacing:.16em;text-transform:uppercase;color:#7fdcf0">{title}</div>{rows}</div>''')

def metrics_card(title, mets, W=1000, H=1000):
    cells = ""
    for v, l in mets:
        fs = 92 if len(v) <= 6 else (70 if len(v) <= 8 else (46 if len(v) <= 10 else 40))
        cells += f'''<div style="border-radius:30px;border:2px solid rgba(255,255,255,.12);background:rgba(255,255,255,.045);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:20px 18px">
<div class="grad fit" style="font-family:U;font-weight:700;font-size:{fs}px;line-height:1.05;white-space:nowrap">{nb(v)}</div>
<div style="font-size:40px;line-height:1.2;color:#d3d9e2;margin-top:16px">{l.replace(' у ',' у\u00a0').replace(' the ',' the\u00a0')}</div></div>'''
    return page(W, H, 120, GL[::-1], f'''<div style="position:absolute;inset:60px 64px;display:flex;flex-direction:column;gap:34px">
<div style="font-size:30px;font-weight:800;letter-spacing:.16em;text-transform:uppercase;color:#6ff0b6">{title}</div>
<div style="flex:1;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);grid-template-rows:minmax(0,1fr) minmax(0,1fr);gap:26px">{cells}</div></div>''')

def header_m(n, en, sub, W=1100, H=210):
    return page(W, H, 70, [
        f"width:420px;height:420px;background:{PINK};opacity:.38;top:-300px;right:40px",
        f"width:380px;height:380px;background:{CYAN};opacity:.32;bottom:-300px;right:-160px",
    ], f'''<div style="position:absolute;left:52px;right:40px;top:50%;transform:translateY(-50%);display:flex;align-items:center;gap:34px">
<div class="grad" style="font-family:U;font-weight:700;font-size:104px;line-height:1">{n}</div>
<div style="width:3px;height:110px;background:rgba(255,255,255,.16)"></div>
<div><div style="font-family:U;font-weight:600;font-size:62px;line-height:1.05">{en}</div>
<div style="font-size:44px;color:#c9d0da;margin-top:10px;line-height:1.1">{sub}</div></div></div>''')

def summary_m(lb, la, rows, main, W=1000):
    r = ""
    for i, (what, a, b) in enumerate(rows):
        r += f'''<div style="padding:26px 0;{'border-top:2px solid rgba(255,255,255,.08);' if i else ''}">
<div style="font-family:U;font-weight:600;font-size:40px;color:#eef1f5">{what}</div>
<div style="display:flex;align-items:baseline;gap:18px;margin-top:12px;flex-wrap:wrap">
<span style="font-size:38px;color:#ff7aa8;text-decoration:line-through;text-decoration-color:rgba(255,122,168,.5)">{nb(a)}</span>
<span style="font-size:40px;color:#6b7484">→</span>
<span class="grad" style="font-family:U;font-weight:700;font-size:42px">{nb(b)}</span></div></div>'''
    body = f'''<div style="padding:60px 60px 56px">
<div style="display:flex;gap:26px;font-size:30px;font-weight:800;letter-spacing:.16em;text-transform:uppercase;margin-bottom:8px"><span style="color:#ff7aa8">{lb}</span><span style="color:#6b7484">→</span><span style="color:#2ee59d">{la}</span></div>
{r}
<div style="margin-top:22px;padding:34px 36px;border-radius:30px;background:linear-gradient(120deg,rgba(255,46,126,.18),rgba(34,195,230,.13),rgba(46,229,157,.18));border:2px solid rgba(255,255,255,.14)">
<div class="grad" style="font-family:U;font-weight:700;font-size:40px">{main[0]}</div>
<div style="font-size:40px;line-height:1.35;color:#eef1f5;margin-top:12px">{main[1]}</div></div></div>'''
    return page(W, 3000, 120, GL, body)  # height trimmed by full-page screenshot of content

def cover_m(tags=(), W=1800, H=360):
    # 25.12.2026: no tag pills on the case covers any more (his ask) — call it without tags; result = notion/cover-case.png
    # all content inside central safe zone (~600 x 240) so phones (which crop to centre) see everything
    t = "".join(f'<span style="font-size:24px;font-weight:700;padding:9px 20px;border-radius:99px;background:rgba(255,255,255,.07);border:1.5px solid rgba(255,255,255,.16);color:#e6eaf0;white-space:nowrap">{x}</span>' for x in tags)
    return page(W, H, 110, [
        f"width:900px;height:900px;background:{PINK};opacity:.5;top:-560px;right:-120px",
        f"width:800px;height:800px;background:{CYAN};opacity:.35;bottom:-620px;left:420px",
        f"width:600px;height:600px;background:{GREEN};opacity:.25;top:-320px;left:-260px",
    ], f'<div style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:600px;display:flex;flex-wrap:wrap;justify-content:center;gap:14px">{t}</div>')

async def render(jobs):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        for name, html, w, h in jobs:
            f = OUT / f"{name}.html"; f.write_text(html, encoding="utf-8")
            pg = await b.new_page(viewport={"width": w, "height": h or 800})
            await pg.goto(f.as_uri()); await pg.evaluate("document.fonts.ready.then(()=>1)"); await pg.wait_for_timeout(600)
            await pg.evaluate("""document.querySelectorAll('.fit').forEach(e=>{const max=e.parentElement.clientWidth-44;let f=parseFloat(getComputedStyle(e).fontSize);while(e.scrollWidth>max&&f>30){f-=2;e.style.fontSize=f+'px';}})""")
            if h:
                await pg.screenshot(path=str(OUT / f"{name}.png"))
            else:  # auto height: measure content
                hh = await pg.evaluate("document.body.firstElementChild && Math.ceil(document.querySelector('body > div:last-child').getBoundingClientRect().height)")
                await pg.set_viewport_size({"width": w, "height": hh})
                await pg.evaluate(f"document.body.style.height='{hh}px'")
                await pg.screenshot(path=str(OUT / f"{name}.png"))
            await pg.close()
        await b.close()
