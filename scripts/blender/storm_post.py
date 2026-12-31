"""The storm film's last step, the same for every frame: light bleeds round the bolt and the lamps, rain is lit by what stands behind it, one soft grain over everything.
python storm_post.py in.png out.png <t seconds> [words] ; frames are drawn by storm.py"""
import sys,math,os
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter as gf
HERE=os.path.dirname(os.path.abspath(__file__)); FONT=HERE+'/../cover/InterDisplay-Bold.otf'
def blur(a,s): return np.stack([gf(a[...,i],s,mode='nearest') for i in range(3)],-1)
def rain(W,H,t,seed=3):
    "three depths of drops; each one a soft thread, short because the shutter is short. Returns how much each spot is covered"
    k=W/1080; out=np.zeros((H,W),np.float32); rg=np.random.default_rng(seed)
    for n,ln,wd,sp,al,bl in((2600,26,.8,1500,.42,.5),(620,62,1.3,2900,.62,.8),(60,190,2.8,5600,.42,2.4)):
        im=Image.new('L',(W*2,H*2),0); d=ImageDraw.Draw(im); x=rg.uniform(-.05,1.1,n)*W; y0=rg.uniform(0,1,n); L=ln*rg.uniform(.5,1.4,n)*k; a=rg.uniform(.35,1,n); s=rg.uniform(.85,1.15,n)*sp*k; w=wd*rg.uniform(.7,1.3,n)*k
        y=(y0*(H+400*k)+t*s)%(H+400*k)-200*k; x=x-.10*(y-H/2)
        for q in range(n): d.line([(2*x[q],2*y[q]),(2*(x[q]-.10*L[q]),2*(y[q]+L[q]))],fill=int(255*a[q]),width=max(1,round(2*w[q])))
        out=np.maximum(out,al*gf(np.asarray(im.resize((W,H),Image.BOX),np.float32)/255,bl*k))
    return out
def finish(im,t,words=None,wet=1.,gain=1.):
    a=np.asarray(im.convert('RGB'),np.float32)/255; H,W=a.shape[:2]; k=W/1080; lin=a**2.2*1.12*gain
    hot=np.clip((lin.min(-1,keepdims=True)-.80)/.25,0,1)*lin; g=blur(hot,3*k)*.55+blur(hot,14*k)*.75+blur(hot,60*k)*1.3+blur(hot,190*k)*2.2; lin=lin+g*np.array((.86,.93,1.12))
    # rain: brighter than the dark behind it only where there is light to catch
    back=blur(lin,(38*k)); up=blur(lin,90*k); q_=int(60*k); up=np.concatenate([up[q_:],np.repeat(up[-1:],q_,0)],0); c=rain(W,H,t)[...,None]*wet; lin=lin*(1-.35*c)+c*(back*.75+up*.75+.010)
    # a veil of falling water between you and the far things
    yy=np.linspace(0,1,H)[:,None,None]; veil=np.exp(-((yy-.44)/.13)**2)*.10*wet; lin=lin*(1-veil)+blur(lin,120*k)*veil*1.05
    X,Y=np.meshgrid(np.linspace(-1,1,W),np.linspace(-1,1,H)); lin*=(1-.30*np.clip((X**2*.6+Y**2*.75)-.35,0,1))[...,None]
    o=np.clip(lin,0,None); o=np.where(o>.8,.8+.2*np.tanh((o-.8)/.2),o)**(1/2.2); n=np.random.default_rng(int(t*1000)).normal(0,1,(H,W)); n=gf(n,.7*k+.2); n/=n.std(); o+=(n*.011*(1-.5*o.mean(-1)))[...,None]
    r=Image.fromarray((np.clip(o,0,1)*255+.5).astype(np.uint8)); return write(r,words,k) if words else r
def write(im,words,k,dark=.62):
    W,H=im.size; sh=Image.new('L',(W,H),0); m=Image.new('L',(W,H),0)
    for L in(sh,m):
        d=ImageDraw.Draw(L)
        for tx,x,y,s in words: d.text((x*k,y*k),tx,font=ImageFont.truetype(FONT,round(s*k)),fill=255,anchor='mm')
    s=gf(np.asarray(sh,np.float32)/255,12*k)*dark; a=np.asarray(im,np.float32)*(1-s[...,None]); m=np.asarray(m,np.float32)[...,None]/255; return Image.fromarray((a*(1-m)+np.array((255,252,246))*m).astype(np.uint8))
FIRST=[('Storm.',540,215,96),('Where do you go?',540,318,96),('1',165,655,84),('2',527,655,84),('3',868,655,84)]
if __name__=='__main__':
    a=sys.argv; finish(Image.open(a[1]),float(a[3]),FIRST if len(a)>4 else None).save(a[2])
