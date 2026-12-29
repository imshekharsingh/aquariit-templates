"""Real 2D smoke: hot, moist air leaves the spout, rises, curls and thins. steam.py <frames> <out.npy>"""
import numpy as np, sys, time
from scipy.ndimage import map_coordinates, gaussian_filter
from scipy.fft import dctn, idctn
W,H=336,440                       # one cell = 5 px of the film
def run(n,src,seed=3,sub=4):
    rng=np.random.default_rng(seed); u=np.zeros((H,W)); v=np.zeros((H,W)); d=np.zeros((H,W)); T=np.zeros((H,W)); Y,X=np.mgrid[0:H,0:W].astype(float)
    kx=np.cos(np.pi*np.arange(W)/W); ky=np.cos(np.pi*np.arange(H)/H); L=(2*kx[None]-2)+(2*ky[:,None]-2); L[0,0]=1; out=[]; dt=1.6/sub; sx,sy=src; ph=rng.uniform(0,6.28,6)
    for f in range(n):
        for s in range(sub):
            t=(f*sub+s)/sub/30.; w=1+.25*np.sin(2.1*t+ph[0])+.2*np.sin(5.3*t+ph[1]); g=np.exp(-((X-sx)**2+(Y-sy)**2)/2./2.6**2); on=min(1,t/.5)
            d+=dt*g*.42*w*on; T+=dt*g*.50*w*on
            v+=dt*(-.30*T); u+=dt*(-.085*T*np.clip((sy-Y-20)/60.,0,1)+g*(.05+.16*np.sin(3.1*t+ph[2])+.10*np.sin(7.7*t+ph[3]))-.0016*np.sin(Y/31.+1.3*t+ph[4])*T*8-.02*T)
            c=(np.roll(v,-1,1)-np.roll(v,1,1)-np.roll(u,-1,0)+np.roll(u,1,0))/2; a=np.abs(c); gy,gx=np.gradient(a); m=np.hypot(gx,gy)+1e-4; u+=dt*.16*gy/m*c; v-=dt*.16*gx/m*c
            div=(np.gradient(u,axis=1)+np.gradient(v,axis=0)); p=idctn(dctn(div,type=2)/L,type=2); py,px=np.gradient(p); u-=px; v-=py
            wd=-.52*np.clip((sy-Y-34)/70.,0,1)*min(1,t/1.); up_=.62*np.clip((sy-Y-20)/60.,0,1)*min(1,t/1.); q=[Y-dt*(v-up_),X-dt*(u+wd)]; u,v,d,T=[map_coordinates(z,q,order=1,mode='constant') for z in(u,v,d,T)]
            d=gaussian_filter(d,.36)*.9975; T=gaussian_filter(T,.4)*.988; u*=.997; v*=.997
        out.append(d.astype('f4'))
    return np.array(out)
if __name__=='__main__':
    t=time.time(); a=run(int(sys.argv[1]),(60+174,56+257))[:,56:,60:276]; np.save(sys.argv[2],a); print(a.max(),round(time.time()-t,1))
    from PIL import Image
    k=[int(x) for x in np.linspace(20,len(a)-1,6)]; Image.fromarray(np.hstack([(255*(1-np.exp(-1.1*a[i]))).clip(0,255) for i in k]).astype('uint8')).save('/tmp/st.png')
