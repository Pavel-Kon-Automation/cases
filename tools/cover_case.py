import asyncio, sys
from playwright.async_api import async_playwright
sys.path.insert(0,'.')
from case_art import page, PINK, CYAN, GREEN, OUT
def cover(tags):
    t = "".join(f'<span style="font-size:22px;font-weight:700;padding:9px 20px;border-radius:99px;background:rgba(255,255,255,.06);border:1.5px solid rgba(255,255,255,.14);color:#dfe4ea">{x}</span>' for x in tags)
    return page(1800, 360, 110, [
        f"width:900px;height:900px;background:{PINK};opacity:.5;top:-560px;right:-120px",
        f"width:800px;height:800px;background:{CYAN};opacity:.35;bottom:-620px;left:420px",
        f"width:600px;height:600px;background:{GREEN};opacity:.25;top:-320px;left:-260px",
    ], f'<div style="position:absolute;left:0;right:0;top:50%;transform:translateY(-50%);display:flex;justify-content:center;gap:14px">{t}</div>')
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        for name, tags in [("cover_voice_ua", ["🎙 Voice AI", "BANT", "Zoho CRM", "n8n", "AI-аналітика"]), ("cover_voice_en", ["🎙 Voice AI", "BANT", "Zoho CRM", "n8n", "AI analytics"])]:
            f = OUT / f"{name}.html"; f.write_text(cover(tags), encoding="utf-8")
            pg = await b.new_page(viewport={"width":1800,"height":360}); await pg.goto(f.as_uri()); await pg.wait_for_timeout(300)
            await pg.screenshot(path=str(OUT/f"{name}.png")); await pg.close()
        await b.close()
if __name__ == "__main__":
    asyncio.run(main())
