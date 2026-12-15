"""Social preview image (Open Graph) for the website: 1200x630, saved to og.png in the repo root.
Run after the README setup: python3 tools/og.py  (from the repo root)."""
import asyncio, sys, shutil, pathlib
sys.path.insert(0, '/home/claude/notion-art')
from mobile import render, OUT
from case_art import page, PINK, CYAN, GREEN
from mono_cmp import monoize

REPO = pathlib.Path(__file__).resolve().parent.parent
AV = 'file:///home/claude/notion-art/hero_avatar.webp'

def og(pill, sub):
    return page(1200, 630, 120, [
        f"width:820px;height:820px;background:{PINK};opacity:.55;top:-480px;right:-260px",
        f"width:700px;height:700px;background:{CYAN};opacity:.40;bottom:-520px;left:330px",
        f"width:560px;height:560px;background:{GREEN};opacity:.30;top:120px;left:-400px"],
    f'''<div style="position:absolute;inset:0;display:flex;align-items:center;gap:56px;padding:0 70px">
<img src="{AV}" style="flex:0 0 360px;width:360px;height:420px;object-fit:cover;object-position:50% 22%;border-radius:32px;box-shadow:0 0 0 1.5px rgba(255,255,255,.10),0 30px 70px -20px rgba(0,0,0,.8)">
<div style="flex:1;min-width:0">
<div style="font-family:U;font-weight:700;font-size:64px;line-height:1.08">AI <span class="grad">Business<br>Automation</span></div>
<div style="font-family:M;font-weight:600;font-size:34px;color:#eef1f5;margin:26px 0 24px;letter-spacing:.02em">Pavlo Konotopets</div>
<span style="display:inline-flex;align-items:center;gap:10px;padding:9px 20px;border:1.5px solid rgba(255,46,126,.5);border-radius:99px;color:#ff6fa3;font-weight:600;font-size:22px;background:rgba(255,46,126,.08);white-space:nowrap"><i style="width:9px;height:9px;border-radius:50%;background:#ff2e7e;box-shadow:0 0 12px #ff2e7e"></i>{pill}</span>
<div style="font-family:M;font-size:21px;color:#8f97a6;margin-top:30px;white-space:nowrap">{sub}</div>
</div></div>''')

jobs = [("og", og("n8n &amp; AI-агенти · Voice AI · CRM", "6 кейсів з цифрами · Telegram @hi_write_to_me"), 1200, 630)]
asyncio.run(render([(n, monoize(h, "ibm-plex-mono", True), w, hh) for n, h, w, hh in jobs]))
shutil.copy(OUT / "og.png", REPO / "og.png"); print("ok", REPO / "og.png")
