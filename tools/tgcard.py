"""Notion contact card (Telegram) 1000x200: python3 tools/tgcard.py @username  -> /home/claude/tg_new.png (rounded). Run from /home/claude/notion-art after README setup."""
import asyncio, sys
from mobile import render, OUT
from case_art import page, PINK, CYAN, GREEN
from roundify import roundify
def card(user):
    return page(1000, 200, 70, [
        f"width:520px;height:420px;background:{CYAN};opacity:.45;top:-300px;right:-120px",
        f"width:300px;height:260px;background:{GREEN};opacity:.42;bottom:-230px;left:-150px"],
    f'''<div style="position:absolute;left:44px;top:47px;width:104px;height:104px;border-radius:24px;background:linear-gradient(135deg,#e2559a 0%,#2cbbe1 52%,#2ee59d 100%);display:flex;align-items:center;justify-content:center;font:58px 'Noto Color Emoji'">✈️</div>
<div style="position:absolute;left:178px;top:60px;font:600 21px M,sans-serif;letter-spacing:.15em;color:#8f97a6">TELEGRAM</div>
<div style="position:absolute;left:177px;top:90px;font:700 37.5px U,sans-serif;color:#fff;letter-spacing:-.005em">{user}</div>
<div style="position:absolute;right:44px;top:62px;width:78px;height:78px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;"><svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="#07090d" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15M13 6l6 6-6 6"/></svg></div>''')
u=sys.argv[1]
asyncio.run(render([("tgcard", card(u), 1000, 200)]))
roundify(OUT/"tgcard.png", "/home/claude/tg_new.png", radius=24)
