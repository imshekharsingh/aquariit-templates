import numpy as np
from PIL import Image,ImageOps
from scipy.ndimage import gaussian_filter
c=ImageOps.exif_transpose(Image.open('city.jpg')).convert('RGB');W,H=2400,2652
x0=790;c=c.crop((x0,0,x0+W,H));a=(np.asarray(c).astype('f4')/255)**2.2
# keep the streets, drop the brown haze of the lens
bg=np.stack([gaussian_filter(a[...,k],70) for k in range(3)],-1);a=np.clip(a-.75*np.minimum(bg,.05),0,1)
def save(n,a):(np.clip(a,0,1)**(1/2.2)*255+.5).astype('u1').tofile(n)
save('c0.raw',a);h=a[:H//2*2,:W//2*2].reshape(H//2,2,W//2,2,3).mean((1,3));save('c1.raw',h)
s2=np.stack([gaussian_filter(h[...,k],2.3) for k in range(3)],-1);save('cs.raw',s2*1.5)
q=h[:1324,:1200].reshape(331,4,300,4,3).mean((1,3));b=np.stack([gaussian_filter(q[...,k],7) for k in range(3)],-1);save('cb.raw',b/b.max()*.95);print('blur peak',b.max())
d=ImageOps.exif_transpose(Image.open('clouds.jpg')).convert('RGB');print(d.size);d=d.resize((1620,2160),3)
L=(np.asarray(d).astype('f4')/255@np.array([.35,.5,.15],'f4'));lo,hi=np.percentile(L,[.5,99.5]);L=np.clip((L-lo)/(hi-lo),0,1);loc=gaussian_filter(L,120);L=np.clip(L-.55*(loc-loc.mean()),0,1);(L*255+.5).astype('u1').tofile('d.raw');print(L.mean())

M=gaussian_filter(L,38);o=[]
for Y in range(60,1860,10):
    for X in range(50,1040,10):
        if 230<X<850 and 330<Y<1290 or 1350<Y<1560:continue
        o.append((M[1180+Y-1050,810+X-540],X,Y))
o.sort();k=[]
for m,X,Y in o:
    if all((X-a)**2+(Y-b)**2>330**2 for _,a,b in k):k.append((m,X,Y))
    if len(k)>7:break
print(k)
