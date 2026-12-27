NAME='cradle';TT=8.8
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

# china cups touching: one soft knock per swing, side to side, with a thread of moving air under it
def one(k,lo,hi,L=.5):
    x=start(flt(load(k),lo,hi));x=x[:int(L*SR)].copy();x/=abs(x).max();u=np.arange(len(x))/SR;x*=(1-ss(L*.5,L,u))[:,None];return x
c=one('214191',260,6500,.45);tea=one('60470',240,6000,.4);gl=one('346697',300,5000,.4)
mar=start(flt(load('373577'),110,5000));mar/=abs(mar).max()
av=flt(load('207129')[20*SR:],250,2200)
for n in range(8):
    d=(1.1*(n+1)-.33)%T;right=(n%2==0);p=.28 if right else -.28;pn=np.array([1-p,1+p])
    add('cup',pitch(np.pad(c,((0,4000),(0,0))),[-5,-7,-5,-8][n%4])[:int(.45*SR)]*pn*db(-6-(n%3)*.7),d);add('tea',pitch(np.pad(tea,((0,4000),(0,0))),[-2,0][n%2])*pn*db(-9),d+.012);add('glass',gl*pn*db(-19),d+.026)
    s_=[0,7,3,10,0,7,5,12][n];x=pitch(mar,s_)[:int(1.6*SR)].copy();u=np.arange(len(x))/SR;x*=(1-ss(.6,1.6,u))[:,None];add('note',x*pn*db(-19),d)
    w=reach(even(av),1.1)[:int(1.1*SR)];u=np.arange(len(w))/SR/1.1;w=w*(np.sin(np.pi*u)*abs(np.cos(np.pi*u))**.8)[:,None];add('air',w/rms(w)*pn*db(-37),d)
r=flt(load('207129')[8*SR:],150,900);X=int(.6*SR);r=reach(r,T+.7);b=r[:N].copy();u=np.linspace(0,1,X)[:,None];b[:X]=b[:X]*np.sqrt(u)+r[N:N+X]*np.sqrt(1-u);lay['room']=b/rms(b)*db(-54)
m=sum(lay.values());G=10**(float(open('gain').read())/20)
e=maximum_filter1d(abs(m*G).max(1),int(.060*SR),mode='wrap');q=uniform_filter1d(np.minimum(1,.70/np.maximum(e,1e-9)),int(.060*SR),mode='wrap');m=np.clip(m*G*q[:,None],-.76,.76)
assert np.isfinite(m).all();print('limiter',round(20*np.log10(q.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write('mix.wav',SR,(m*32767).astype('int16'))
for n,x in[*lay.items(),('all',m)]:print('%8s'%n,' '.join('%.0f'%(20*np.log10(rms(x[int(a*SR):int((a+.5)*SR)]))) for a in np.arange(0,T,.5)))
