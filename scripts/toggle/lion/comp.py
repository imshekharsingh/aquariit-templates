# the whole screen: one CC0 photograph (SOURCES.md), thrown out of focus the way a lens does it, light spread into discs, in linear light
import numpy as np
from PIL import Image
from scipy.fft import rfft2,irfft2
W,H,K,RM,P=1080,1920,28,92.,170
im=Image.open('photo.jpg').convert('RGB')     # already cropped to the face, with a mirrored border of P
a=(np.asarray(im,np.float32)/255)**2.2;MH,MW=a.shape[:2];Y,X=np.mgrid[0:MH,0:MW].astype(np.float32);X-=P+540;Y-=P+700
# night falls round the animal: the bright wall behind it goes dark, the face keeps the light
e=np.sqrt((X/470)**2+(np.where(Y<0,Y/640,Y/760))**2);k=.03+.97*np.clip(1-(e-.42)/.95,0,1)**1.7;blu=np.clip((a[...,2]/(a[...,0]+1e-3)-.62)/.35,0,1)*np.clip((abs(X)-300)/130,0,1)
lum=(a*np.array([.42,.46,.12],np.float32)).sum(2);lum=lum**1.18*1.5
eye=np.zeros_like(lum)
for x,y in((357,687),(722,701)):eye=np.maximum(eye,np.clip((38-np.hypot(X-(x-540),Y-(y-700)))/9,0,1))
g=(lum*k*(1-.93*blu))[...,None]*np.array([.74,.92,1.20],np.float32)          # moonlight: one cool colour, only the eyes keep theirs
a=g*(1-eye[...,None])+eye[...,None]*a*np.array([2.5,1.75,.7],np.float32)
d=np.hypot(X+P+540-MW//2,Y+P+700-MH//2);F=[rfft2(a[...,c],workers=4) for c in range(3)]
with open('view.bin','wb') as f:
    for k in range(K):
        r=RM*(k/(K-1))**1.6
        if r<.4:b=a
        else:
            D=np.clip(r+.5-d,0,1)*(1+.55*np.clip((d-r+.16*r+1)/(.16*r+1),0,1));D/=D.sum();G=rfft2(np.fft.ifftshift(D),workers=4)
            b=np.stack([irfft2(g*G,s=(MH,MW),workers=4) for g in F],2)
        np.clip(b[P:P+H,P:P+W],0,20).astype(np.float16).tofile(f)
