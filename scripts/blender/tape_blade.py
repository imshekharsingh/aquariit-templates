"""The printed face of the tape measure blade: 20 cm, 160 px a cm, hook end on the left."""
import os, tempfile
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont


def draw():
    W,H,P=20*160,400,160      # 20 cm of blade, 160 px a cm; hook end on the left
    F=lambda s: ImageFont.truetype(str(Path(__file__).resolve().parent.parent/'cover'/'InterDisplay-Bold.otf'),s)
    im=Image.new('RGB',(W,H),(252,196,84)); d=ImageDraw.Draw(im); ink=(18,32,44); red=(222,58,28)
    for mm in range(1,200):
        x=mm*P/10; L=112 if mm%10==0 else 92 if mm%5==0 else 66; w=7 if mm%10==0 else 4
        for y0,s in((0,1),(H,-1)): d.rectangle([x-w/2,min(y0,y0+s*L*(1 if s>0 else .62)),x+w/2,max(y0,y0+s*L*(1 if s>0 else .62))],fill=ink)
    for c in range(1,20):
        f=F(150); s=str(c); t=d.textlength(s,font=f); d.text((c*P-t/2,128),s,font=f,fill=red if c%10==0 else ink)
    out = os.path.join(tempfile.mkdtemp(), 'blade.png'); im.save(out); return out
