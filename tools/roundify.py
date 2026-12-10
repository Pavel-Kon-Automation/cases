import sys
from PIL import Image, ImageDraw
def roundify(src, dst, radius=None, border=True):
    im = Image.open(src).convert("RGBA")
    W, H = im.size
    r = radius or max(24, int(W * 0.03))
    S = 4  # supersample for smooth edges
    mask = Image.new("L", (W*S, H*S), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, W*S-1, H*S-1), r*S, fill=255)
    mask = mask.resize((W, H), Image.LANCZOS)
    if border:
        ov = Image.new("RGBA", (W*S, H*S), (0,0,0,0))
        bw = max(2, int(W/600))
        ImageDraw.Draw(ov).rounded_rectangle((0, 0, W*S-1, H*S-1), r*S, outline=(255,255,255,40), width=bw*S)
        ov = ov.resize((W, H), Image.LANCZOS)
        im = Image.alpha_composite(im, ov)
    im.putalpha(Image.composite(im.getchannel("A"), Image.new("L",(W,H),0), mask))
    im.save(dst)
if __name__ == "__main__":
    for s in sys.argv[1:]:
        import os; roundify(s, "/home/claude/notion-art/out/r/" + os.path.basename(s))
