# the mountains: one real photo (CC0), cut from its own sky so the sun can sink behind it; stone: one real photo
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter,gaussian_filter1d,median_filter
Image.MAX_IMAGE_PIXELS=None
m=Image.open('photo.jpg').convert('RGB');k=4.26;x0=5230-640*k;c=m.resize((1080,int(5612/k)),Image.LANCZOS,box=(x0,0,x0+1080*k,int(5612/k)*k));a=np.asarray(c).astype('f4')/255;H,W=a.shape[:2]
L=a@np.array([.3,.59,.11],'f4');Rb=a[...,0]/a[...,2]                     # the sky is warmer and lighter than the haze on the rock
s=gaussian_filter(L,1.2)+.8*gaussian_filter(Rb,1.2);line=np.zeros(W)
for x in range(W):
    q=s[:,x];b=None
    for y in range(290,H-20):
        if q[y+3:y+15].mean()<q[max(0,y-40):y-3].mean()-.045:b=y+1;break
    line[x]=b if b else 480
g=gaussian_filter(L,.8)
for x in range(W):
    y=int(line[x]);w=g[y-6:y+14,x];d=w[:-2]-w[2:];line[x]=y-6+1+d.argmax()+.6
line=median_filter(line,3);line[:3]=line[3];print('skyline',line[::90],H)
Y=np.arange(H)[:,None];al=np.clip((Y-line[None]+1.2)/2.4,0,1)
np.save('line.npy',line)
land=np.where(Y<line[None]+1.5,L[np.minimum(line+3,H-1).astype(int),np.arange(W)][None],L)
sk=np.where(Y<line[None]-3,L,np.nan);base=np.nanmean(sk[:200]);v=np.where(np.isnan(sk),0,1);sm=gaussian_filter(np.nan_to_num(sk),60)/np.maximum(gaussian_filter(v.astype('f4'),60),1e-3);cloud=np.where(v>0,L-sm,0)*gaussian_filter(v.astype('f4'),6)
o=np.stack([al,land,cloud],-1).astype('f4');print(o.shape,land[al>.9].min(),land.max(),cloud.std());o.tofile('plate.raw')
t=np.asarray(Image.open('stone.jpg').convert('L').resize((1024,1024),Image.LANCZOS)).astype('f4')/255;t/=gaussian_filter(t,60,mode='wrap');t=1+np.clip(t-1,-.07,.07)*(1-.5*(t<.93));t.astype('f4').tofile('stone.raw')
v=np.clip((o-[0,land.min(),-.1])/[1,land.max()-land.min(),.2],0,1);Image.fromarray((np.concatenate([v[...,i] for i in range(3)],1)*255).astype('u1')).save('plate.png')
