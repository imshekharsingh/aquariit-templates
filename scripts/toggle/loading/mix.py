NAME='loading';TT=9.0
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

# thick real gel runs round, faster in the middle; the ends meet with one wet touch and a real marimba bar
g=even(flt(load('391982'),200,5000),.35,.6)
E=lambda a,b:np.gradient(ease((t-a)/b),t)
v1=E(.02,4.6);v2=E(6.5,2.45);x=reach(g[int(.8*SR):int(9*SR)],T);x2=pitch(x,-4)[:N];x2=np.pad(x2,((0,N-len(x2)),(0,0)))
lay['paint']=x/rms(x)*((np.clip(v1,0,None)/v1.max())**.7)[:,None]*db(-24);lay['tail']=x2[::1]/rms(x2)*((np.clip(v2,0,None)/v2.max())**.7)[:,None]*db(-26)
dr=[start(flt(load(k),200,6000)) for k in('166317','166320','166325')]
def dot(k,s_,v_,d):
    x=pitch(np.pad(dr[k]/abs(dr[k]).max(),((0,9000),(0,0))),s_)[:int(.6*SR)];add('meet',x*db(v_),d)
dot(0,-6,-4,3.98);dot(2,1,-12,4.24)
mar=start(flt(load('373577'),110,5000));mar/=abs(mar).max()
for s_,d,v_ in((0,4.0,-9),(7,4.05,-14),(12,4.30,-15)):
    x=pitch(mar,s_)[:int(2.6*SR)].copy();u=np.arange(len(x))/SR;x*=(1-ss(1.6,2.6,u))[:,None];add('ring',x*db(v_),d)
dot(1,3,-13,8.62)
r=flt(load('207129')[8*SR:],150,900);X=int(.6*SR);r=reach(r,T+.7);b=r[:N].copy();u=np.linspace(0,1,X)[:,None];b[:X]=b[:X]*np.sqrt(u)+r[N:N+X]*np.sqrt(1-u);lay['room']=b/rms(b)*db(-54)
m=sum(lay.values());G=10**(float(open('gain').read())/20)
e=maximum_filter1d(abs(m*G).max(1),int(.060*SR),mode='wrap');q=uniform_filter1d(np.minimum(1,.70/np.maximum(e,1e-9)),int(.060*SR),mode='wrap');m=np.clip(m*G*q[:,None],-.76,.76)
assert np.isfinite(m).all();print('limiter',round(20*np.log10(q.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write('mix.wav',SR,(m*32767).astype('int16'))
for n,x in[*lay.items(),('all',m)]:print('%8s'%n,' '.join('%.0f'%(20*np.log10(rms(x[int(a*SR):int((a+.5)*SR)]))) for a in np.arange(0,T,.5)))
