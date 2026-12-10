# Portfolio art tools

Scripts that render the images of the AI Automator portfolio (Notion + website) in one style:
dark background `#07090d`, glow pink `#ff2e7e` / cyan `#22c3e6` / green `#2ee59d`,
**Unbounded** for headings and numbers, **IBM Plex Mono** for small text, rounded corners with a thin border.

## Setup (paths are hard-coded)

```bash
pip install playwright pillow --break-system-packages
mkdir -p /root/.fonts && cp -r tools/fonts/* /root/.fonts/
mkdir -p /home/claude/notion-art && cp tools/*.py tools/*.json tools/*.txt /home/claude/notion-art/
cd /home/claude/notion-art   # renders go to out/m/, rounded copies to out/td/ or out/r/
```

Rendering uses Chrome at `/usr/bin/google-chrome` (Playwright).

## Files

| File | What it does |
| --- | --- |
| `case_art.py` | base page template, colors, glow blobs |
| `mobile.py` | mobile-readable blocks: `flow_card`, `metrics_card` (auto-fit numbers), `header_m` (section header 1100×210), `summary_m`, `cover_m` (1800×360, content in the centre safe zone), `render()` |
| `mono_cmp.py` | `monoize(html, "ibm-plex-mono", keepU=True)` — swaps body font to IBM Plex Mono, keeps Unbounded |
| `roundify.py` | `roundify(src, dst)` — rounded corners (~3% radius) + thin 40-alpha white border, transparent PNG |
| `all_m.py` | data for 5 cases (UA/EN): plain-language steps, business metrics, before/after rows, bottom line |
| `cases_ua.py`, `cases_en.py` | data for the calls case |
| `cards_v2.py`, `cards_v3.py` | gallery cards 1200×675: title head/tail, 2 metrics with readable labels |
| `main_m.py` | main page banner and stats images |
| `calls_m.py` | calls case images incl. 8 section headers per language |
| `techdoc_*.py` | tech-doc covers and section headers (UA titles / EN titles) |
| `casedata.py`, `src.html` | website: case data JSON builder and page template (`/*CASES*/` placeholder → `index.html`) |
| `td_ids.txt`, `newids.txt`, `round_map.json` | Google Drive IDs of uploaded images |

## Publishing images to Notion

Upload PNG to Google Drive folder `1RvFL98GLRWS8NLghi7UmT161dx7o4Jn7` (anyone-with-link), then embed
`https://lh3.googleusercontent.com/d/<ID>=w1600` (covers `=w1800`). To swap an image, replace `d/<OLD>=` with `d/<NEW>=`.
After swapping an image that had a link (contacts), re-add the link in the Notion UI: "Add link to image".

## Main page: «Як я працюю» + «Ключова експертиза» (10.12.2026)

`main_blocks/build.py` renders UA/EN: section headers (1100×210), 5 step cards and 5 expertise cards (1000 wide, equal height per pair).
Run from `/home/claude/notion-art` after setup: `python3 exp/build.py ua en` (copy the script to `exp/`). Drive IDs: `main_blocks/drive_ids.json`.
Notion layout: header in 60/40 columns; cards in 50/50 pairs (1+2, 3+4); card 5 centred in 25/50/25 (later: card 5 left + animation square right).
Website: sections `#process` and `#expertise` are rendered by `wkR(lang)` from the `WX` data object in `index.html`.
