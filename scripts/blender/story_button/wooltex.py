# Made the two wool textures stored beside this file (about 2 minutes; only needed to change the cloth): python wooltex.py
import os; D=os.path.dirname(os.path.abspath(__file__))+'/'
# herringbone wool: height (16 bit) + colour. 4096 px = 16 cm. Every yarn is twisted fibre, then loose fibres are felted over it.
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G, map_coordinates
rng=np.random.default_rng(4); N=4096; CM=16.; NT=128; p=N/NT
def noise(sx,sy,seed,oct=1):
    r=np.random.default_rng(seed).standard_normal((N,N),'f'); a=G(r,(sy,sx),mode='wrap'); return a/a.std()
wx=noise(70,70,1)*3.2+noise(14,14,2)*1.5; wy=noise(70,70,3)*3.2+noise(14,14,4)*1.5
Y,X=np.mgrid[0:N,0:N].astype('f'); X=X+wx; Y=Y+wy
i=np.floor(X/p).astype(int)%NT; j=np.floor(Y/p).astype(int)%NT
u=(X/p)%1*2-1; v=(Y/p)%1*2-1
W=16; tri=np.where((np.arange(NT)//W)%2==0, np.arange(NT)%W, W-1-(np.arange(NT)%W))      # herringbone, 16 threads a bar
ph=((Y/p)+tri[i])%4; pf=((X/p)*np.where((i//W)%2==0,1,-1)+0)%4
up=np.cos(np.pi*(ph-1)/2)                       # +1 = warp on top
thw=1+.16*rng.standard_normal(NT); thf=1+.16*rng.standard_normal(NT)
prof=lambda q,t: np.sqrt(np.clip(1.08-(q/t)**2,0,None))
hw=.62*prof(u,np.clip(thw[i],.75,1.2))+.42*up; hf=.62*prof(v,np.clip(thf[j],.75,1.2))-.42*up
warp=hw>hf; h=np.maximum(hw,hf)
# twisted fibre streaks inside each yarn: noise long in one slanted direction
def streak(a,seed):
    r=np.random.default_rng(seed).standard_normal((N,N),'f'); acc=np.zeros((N,N),'f'); L=11
    for k in range(-L,L+1): acc+=np.roll(r,(int(round(k*np.sin(a))),int(round(k*np.cos(a)))),(0,1))
    acc=G(acc,.8,mode='wrap'); return acc/acc.std()
sw=streak(np.radians(62),7); sf=streak(np.radians(28),8); fib=np.where(warp,sw,sf)
h=h+.10*fib; h=G(h,1.3,mode='wrap')
tone=np.where(warp,.30+.05*rng.standard_normal(NT)[i],.125+.025*rng.standard_normal(NT)[j])
tone=tone*(1+.30*fib)*(1+.10*noise(90,90,11))*(.55+.5*np.clip(h,0,1))
tone=G(tone,1.0,mode='wrap')
# felted loose fibres
nf=150000; L=rng.uniform(40,230,nf); a=rng.uniform(0,2*np.pi,nf); x0=rng.uniform(0,N,nf); y0=rng.uniform(0,N,nf); k=rng.normal(0,.010,nf); w1=rng.uniform(0,6.3,nf)
b=np.zeros(nf); lum=rng.choice([.55,.42,.3,.05,.03],nf,p=[.12,.25,.28,.2,.15]); x,y=x0.copy(),y0.copy()
cov=np.zeros(N*N,'f'); col=np.zeros(N*N,'f')
for s in range(230):
    m=L>s; ang=a+k*s+.5*np.sin(s*.035+w1); x=x+np.cos(ang); y=y+np.sin(ang)
    fx=np.floor(x[m]); fy=np.floor(y[m]); dx=x[m]-fx; dy=y[m]-fy
    for ox,oy,wt in((0,0,(1-dx)*(1-dy)),(1,0,dx*(1-dy)),(0,1,(1-dx)*dy),(1,1,dx*dy)):
        id=(((fy+oy)%N)*N+((fx+ox)%N)).astype(np.int64); cov+=np.bincount(id,wt,N*N); col+=np.bincount(id,wt*lum[m],N*N)
cov=cov.reshape(N,N); col=col.reshape(N,N); c=col/np.maximum(cov,1e-4); al=np.clip(cov,0,1)*.62
tone=tone*(1-al)+c*al; h=h+.13*np.clip(cov,0,1.6)
h=(h-h.min())/(h.max()-h.min()); q=(h*65535).reshape(2048,2,2048,2).mean((1,3)); Image.fromarray((np.round(q/32)*32).clip(0,65535).astype('uint16')).save(D+'wool-height.png',optimize=True)
warm=noise(5,5,21)*.03+noise(120,120,22)*.02
rgb=np.stack([tone*(1.05+warm),tone*1.0,tone*(.93-warm)],-1); rgb=np.clip(rgb,0,1)
s=np.where(rgb<.0031308,rgb*12.92,1.055*rgb**(1/2.4)-.055); Image.fromarray((s*255).astype('uint8')).resize((3072,3072),Image.LANCZOS).save(D+'wool-colour.jpg',quality=88,subsampling=2)
