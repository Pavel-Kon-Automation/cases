"""Build matrix-tg.html (test page: Matrix rain inside the footer monitor) from tools/mtx_tg_src.html + the monitor from index.html."""
import re, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
s = (root / 'index.html').read_text()
a = re.search(r'<div class="egg wrap"[^>]*>.*?<div class="mon">(<a class="mtx".*?</a>)</div></div>', s, re.S).group(1)
t = (root / 'tools/mtx_tg_src.html').read_text().replace('/*MTX*/', a)
(root / 'matrix-tg.html').write_text(t)
print('matrix-tg.html', len(t))
