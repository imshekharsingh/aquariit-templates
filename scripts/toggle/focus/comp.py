# the view through the lens: one CC0 photograph (SOURCES.md), thrown out of focus the way a lens does it, light spread into discs, in linear light
import numpy as np
from PIL import Image
from scipy.fft import rfft2,irfft2
N=1000;K=32;RM=78.
m=Image.open('photo.jpg').convert('RGB');s=4270/1500;x0,y0,w=200*s,0,889*s
P=int(140)                      # spare picture round the edge so the blur has something to draw from
q=w/N;box=(x0-P*q,y0-P*q,x0+w+P*q,y0+w+P*q);M=N+2*P
src=np.asarray(m,np.float32)/255;pad=[(int(max(0,-box[1]))+2,int(max(0,box[3]-src.shape[0]))+2),(int(max(0,-box[0]))+2,int(max(0,box[2]-src.shape[1]))+2),(0,0)]
src=np.pad(src,pad,'reflect');im=Image.fromarray((src*255).astype('uint8')).crop((int(box[0]+pad[1][0]),int(box[1]+pad[0][0]),int(box[2]+pad[1][0]),int(box[3]+pad[0][0]))).resize((M,M),Image.LANCZOS)
a=(np.asarray(im,np.float32)/255)**2.2;l=a.max(2,keepdims=True);a=a*(1+1.6*np.clip((l-.72)/.28,0,1)**2)        # lamps are far brighter than the photo could hold
Y,X=np.mgrid[0:M,0:M].astype(np.float32);d=np.hypot(X-M//2,Y-M//2);F=[rfft2(a[...,c],workers=4) for c in range(3)]
out=np.zeros((K,N,N,3),np.float16)
for k in range(K):
    r=RM*(k/(K-1))**1.6
    if r<.4:b=a
    else:
        D=np.clip(r+.5-d,0,1)*(1+.55*np.clip((d-r+.16*r+1)/(.16*r+1),0,1));D/=D.sum();G=rfft2(np.fft.ifftshift(D),workers=4)   # a disc with a slightly brighter rim
        b=np.stack([irfft2(f*G,s=(M,M),workers=4) for f in F],2)
    out[k]=np.clip(b[P:P+N,P:P+N],0,20)
out.tofile('view.bin')
