import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt,resample_poly
from scipy.ndimage import uniform_filter1d,maximum_filter1d
SR=48000;T=6.8;N=int(round(T*SR));t=np.arange(N)/SR
def load(k):
    sr,a=wavfile.read(k+'.wav');a=a.astype(float)/32768;a=np.stack([a,a],1) if a.ndim==1 else a[:,:2];g=np.gcd(sr,SR);return resample_poly(a,SR//g,sr//g,axis=0)
flt=lambda x,lo,hi:sosfiltfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),x,axis=0)
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
rms=lambda x:np.sqrt((x**2).mean())+1e-9
db=lambda d:10**(d/20)
lay={}
def add(n,x,t0):
    b=lay.setdefault(n,np.zeros((N,2)));b[(int(t0*SR)+np.arange(len(x)))%N]+=x
X=int(.5*SR)
def loop(a,lo,hi):
    a=flt(a,lo,hi);b=a[:N].copy();w=np.linspace(0,1,X)[:,None];b[:X]=b[:X]*np.sqrt(w)+a[N:N+X]*np.sqrt(1-w);return b/rms(b)
def hit(k,at,n,lo,hi,sp=1.0):
    a=load(k);i=int(at*SR);p=i+abs(a[i:i+int(n*SR)]).max(1).argmax();p=max(0,p-int(.006*SR));x=flt(a[max(0,p-2000):p+int((n+.1)*SR)],lo,hi)[min(p,2000):][:int(n*SR)]
    if sp!=1:x=np.stack([np.interp(np.arange(0,len(x)-1,sp),np.arange(len(x)),x[:,c]) for c in(0,1)],1)
    m=len(x);x=x*np.minimum(1,np.arange(m)/60)[:,None]*(1-ss(.55*m,m,np.arange(m)))[:,None];return x/abs(x).max()
pan=lambda x,p:x.mean(1)[:,None]*np.array([np.sqrt(.5-.38*p),np.sqrt(.5+.38*p)])*1.41
# how much of the storm still gets in: the same clock as the light in the seam
a=np.array([.50,.605,.705,.80,.885,.965,1.035,1.10]);b=np.full(8,4.80)
O=np.mean([1-ss(x+.03,x+.10,t)+ss(y+.10,y+.85,t) for x,y in zip(a,b)],0)
D=O[:,None]
w=load('422866')[int(.80*SR):int(4.3*SR)];n=len(w);w=flt(w,180,6000);w*=(ss(0,.35*SR,np.arange(n))*(1-ss(n-.5*SR,n,np.arange(n))))[:,None];z=np.zeros((N,2));z[(int(4.75*SR)+np.arange(n))%N]+=w;lay['whistle']=z/rms(z[z[:,0]!=0])*db(-31)*D**1.2
lay['storm']=loop(load('423964')[int(1.*SR):],110,3500)*db(-29)*D**.8
lay['room']=loop(load('207129')[8*SR:],120,700)*db(-47)
# the brass turn: a real lock turning over, then its stop
c=hit('235661',.45,.30,250,7000);add('turn',c*db(-15),.28);add('turn',c[:int(.22*SR)]*db(-18),4.60)
s=hit('125343',2.30,.16,200,8000);add('turn',s*db(-14),.56);add('turn',s*db(-17),4.93)
# eight bolts, each heard from its own side
P=[-.35,.35,.9,.9,.35,-.35,-.9,-.9]
for i in range(8):
    k=hit('414763',.10,.20,90,6500,[1,.95,1.04,.97,1.02,.93,1.05,.90][i]);add('bolts',pan(k,P[i])*db(-13+i*.6),a[i]+.069)
for i in(1,6):add('bolts',pan(hit('414763',.10,.18,120,5000,[1.05,.92][i>1]),P[i])*db(-17),4.99+.012*(i>1))
# the door pulls tight
add('door',hit('34585',.25,.42,45,2500,.88)*db(-5),1.334);add('door',hit('34585',.25,.22,60,1800,1.0)*db(-19),5.12)
m=sum(lay.values());G=10**(float(open('gain').read())/20);e=maximum_filter1d(abs(m*G).max(1),int(.006*SR),mode='wrap');k=uniform_filter1d(np.minimum(1,.76/np.maximum(e,1e-9)),int(.006*SR),mode='wrap');m=np.clip(m*G*k[:,None],-.82,.82)
assert np.isfinite(m).all();wavfile.write('mix.wav',SR,(m*32767).astype('int16'));print('limiter',round(20*np.log10(k.min()),1),'seam',abs(m[0]-m[-1]).max())
for n,x in[*lay.items(),('all',m)]:print('%7s'%n,' '.join('%.0f'%(20*np.log10(rms(x[int(a*SR):int((a+.2)*SR)]))) for a in np.arange(0,T,.2)))
