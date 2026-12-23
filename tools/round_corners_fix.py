import sys
from PIL import Image, ImageDraw
def fix(src,dst,r=31):
    im=Image.open(src).convert("RGBA"); W,H=im.size; S=4
    m=Image.new("L",(W*S,H*S),0)
    ImageDraw.Draw(m).rounded_rectangle((0,0,W*S-1,H*S-1),r*S,fill=255)
    m=m.resize((W,H),Image.LANCZOS); im.putalpha(m); im.save(dst)
    bg=Image.new("RGBA",(W+80,H+80),(25,25,25,255)); bg.alpha_composite(im,(40,40))
    bg.convert("RGB").crop((0,0,200,200)).resize((600,600),Image.NEAREST).save(dst.replace(".png","_corner.png"))
    bg.convert("RGB").save(dst.replace(".png","_prev.png"))
fix(sys.argv[1],sys.argv[2])
