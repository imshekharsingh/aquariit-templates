# the view the phone is looking at: a cat on a window sill in front of the moon
import numpy as np, sys
from PIL import Image, ImageDraw, ImageFilter
W,H=720,1280
rng=np.random.default_rng(5)
B=[(rng.uniform(0,W),rng.uniform(760,985),rng.uniform(9,30),rng.choice(4),rng.uniform(.35,1)) for _ in range(75)]
def bg():
    y=np.linspace(0,1,H)[:,None,None]; a=(1-y)*np.array([10,20,62])+y*np.array([70,60,120]); a=np.repeat(a,W,1)
    yy,xx=np.mgrid[:H,:W]; d=np.hypot(xx-440,yy-400); a=a+np.exp(-(d/260)**2)[...,None]*np.array([95,105,120])
    im=Image.fromarray(np.clip(a,0,255).astype('uint8')); D=ImageDraw.Draw(im)
    x=0
    while x<W:
        w=rng.integers(50,110); h=rng.integers(90,270); D.rectangle([x,1000-h,x+w,1010],fill=(18,22,58)); x+=w
    im=im.filter(ImageFilter.GaussianBlur(5)); L=Image.new('RGB',(W,H)); D=ImageDraw.Draw(L)
    for x,y,r,c,b in B:
        col=np.array([(255,176,70),(255,110,60),(110,190,255),(255,225,160)][c])*b; D.ellipse([x-r,y-r,x+r,y+r],fill=tuple(int(v) for v in col))
    L=L.filter(ImageFilter.GaussianBlur(2)); im=Image.fromarray(np.clip(np.asarray(im).astype(int)+(np.asarray(L)*.85).astype(int),0,255).astype('uint8'))
    M=Image.new('RGBA',(W,H)); D=ImageDraw.Draw(M); D.ellipse([265,225,615,575],fill=(255,240,205,255))
    for x,y,r in((380,340,46),(470,440,62),(400,480,30),(520,330,26),(330,420,22)): D.ellipse([x-r,y-r,x+r,y+r],fill=(232,208,165,255))
    M=M.filter(ImageFilter.GaussianBlur(3)); im.paste(M,(0,0),M); return im
BG=bg()
def frame(t):
    im=BG.copy(); D=ImageDraw.Draw(im); k=(9,8,20)
    D.rectangle([0,0,34,H],fill=(38,20,16)); D.rectangle([W-34,0,W,H],fill=(38,20,16)); D.rectangle([0,0,W,34],fill=(38,20,16)); D.rectangle([0,1000,W,H],fill=(62,31,20)); D.rectangle([0,1000,W,1022],fill=(150,82,48))
    # tail
    s=np.sin(t*2.6); P=[(445,985),(560,1000),(640,950+20*s),(640-10*s,850),(600+45*s,780)]; u=np.linspace(0,1,60)[:,None]; P=np.array(P,float)
    from math import comb
    C=sum(comb(4,i)*u**i*(1-u)**(4-i)*P[i] for i in range(5))
    for j,(x,y) in enumerate(C): r=25-9*j/60; D.ellipse([x-r,y-r,x+r,y+r],fill=k)
    D.ellipse([235,660,505,1030],fill=k); D.ellipse([265,560,470,860],fill=k); D.rectangle([255,960,490,1004],fill=k)
    D.ellipse([258,440,472,630],fill=k)     # head
    e=6*max(0,np.sin(t*5)) if (t%2.2)<.6 else 0
    D.polygon([(266,520),(262-e,385),(350,455)],fill=k); D.polygon([(464,520),(470+e,385),(380,455)],fill=k)
    bl=1 if not 3.0<(t%4.2)<3.14 else .1
    for x in(322,408): D.ellipse([x-23,540-17*bl,x+23,540+17*bl],fill=(255,205,70)); D.ellipse([x-6,540-16*bl,x+6,540+16*bl],fill=(20,10,5))
    return im
if __name__=='__main__': frame(.3).save('img/cat.png'); frame(.3).resize((90,160),Image.BOX).resize((720,1280),0).save('img/c2.png')
