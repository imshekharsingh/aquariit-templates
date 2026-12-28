NAME='cup';TT=13.4
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt,resample_poly
from scipy.ndimage import uniform_filter1d,maximum_filter1d
SR=48000;T=TT;N=int(round(T*SR));t=np.arange(N)/SR
def load(k):
    sr,a=wavfile.read(k+'.wav');a=a.astype(float)/32768;a=np.stack([a,a],1) if a.ndim==1 else a[:,:2];g=np.gcd(sr,SR);return resample_poly(a,SR//g,sr//g,axis=0)
flt=lambda x,lo,hi:sosfiltfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),x,axis=0)
rms=lambda x:np.sqrt((x**2).mean())+1e-9
db=lambda d:10**(d/20)
def ease(x):
    x=np.clip(x,0,1);return x*x*x*(x*(6*x-15)+10)
def ss(a,b,x):
    u=np.clip((x-a)/(b-a),0,1);return u*u*(3-2*u)
lay={}
def add(n,x,t0):
    b=lay.setdefault(n,np.zeros((N,2)));np.add.at(b,(int(round(t0*SR))+np.arange(len(x)))%N,x)
def even(x,s=.25,p=.7):
    e=np.sqrt(uniform_filter1d((x**2).mean(1),int(s*SR)))+1e-5;return x*((e/np.median(e))**-p)[:,None]
def reach(x,n):
    M=int(n*SR);X=int(.35*SR);y=x.copy()
    while len(y)<M:
        u=np.linspace(0,1,X)[:,None];y=np.concatenate([y[:-X],y[-X:]*np.sqrt(1-u)+x[:X]*np.sqrt(u),x[X:]])
    return y[:M]
def pitch(x,semi):
    r=2**(semi/12);q=np.arange(0,len(x)-1,r);return np.stack([np.interp(q,np.arange(len(x)),x[:,c])for c in(0,1)],1)
def start(x):
    e=abs(x).max(1);return x[max(0,int(np.argmax(e>.25*e.max()))-int(.004*SR)):]

def warp(x,r):
    q=np.cumsum(r);q=q[q<len(x)-1];return np.stack([np.interp(q,np.arange(len(x)),x[:,c])for c in(0,1)],1)

# real hot coffee poured into a cup while it fills; one small sip as the level starts to drop and one at the end; one tick of an old clock for each hour that passes on the screen
c=flt(load('432775'),160,9000);n=int(2.75*SR);p=c[int(.35*SR):int(.35*SR)+n].copy();p=even(even(p,.20,.7),.03,.55);u=np.arange(n)/SR;p*=(ss(0,.10,u)*(1-ss(2.30,2.70,u)))[:,None];add('pour',p/rms(p)*db(-20),.27)
s=flt(load('320139'),200,7000);a=s[int(.28*SR):int(.56*SR)].copy();u=np.arange(len(a))/SR;a*=(ss(0,.03,u)*(1-ss(.20,.27,u)))[:,None];a/=abs(a).max()
for d,v_,k in((6.1,-12,0),(7.35,-11,-1),(8.75,-9,-2)):add('sip',pitch(np.pad(a,((0,6000),(0,0))),k)[:int(.30*SR)]*db(v_),d)
k=flt(load('426221'),200,8000);J=[0,2.7,4.8,7.0,8.9,10.4,12.1,13.4];M=[348,452,690,930,1125,1290,1500,1788]
def one(t0):
    j=int(t0*SR);x=k[j:j+int(.30*SR)];i=int(np.argmax(abs(x).max(1)));x=x[max(0,i-int(.006*SR)):][:int(.13*SR)].copy();u=np.arange(len(x))/SR;x*=(ss(0,.003,u)*(1-ss(.06,.125,u)))[:,None];return x/abs(x).max()
T_=[one(.65),one(1.72),one(2.72),one(3.72),one(4.72),one(5.72)]
for h_ in range(6,30):
    tt=float(np.interp(h_*60,M,J));x=T_[h_%6];add('tick',x*db(-11 if h_%2 else -13)*np.array([[1.1,.9]] if h_%2 else [[.9,1.1]]),tt%T)
lay['sip']*=db(4.5);lay['tick']*=db(3.5)
m=sum(lay.values());G=10**(float(open('gain').read())/20)
e=maximum_filter1d(abs(m*G).max(1),int(.060*SR),mode='wrap');q=uniform_filter1d(np.minimum(1,.70/np.maximum(e,1e-9)),int(.060*SR),mode='wrap');m=np.clip(m*G*q[:,None],-.76,.76)
assert np.isfinite(m).all();print('limiter',round(20*np.log10(q.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write('mix.wav',SR,(m*32767).astype('int16'))
for n,x in[*lay.items(),('all',m)]:print('%8s'%n,' '.join('%.0f'%(20*np.log10(rms(x[int(a*SR):int((a+.5)*SR)]))) for a in np.arange(0,T,.5)))
