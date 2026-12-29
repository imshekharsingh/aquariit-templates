NAME='howmany';TT=15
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

# a real coin circling on a plate, slowed, for the marble going round its bowl; real taps on a glass jar for the five marks; a glass set down for the two pictures
r=pitch(flt(load('218465')[int(1.35*SR):int(6.5*SR)],240,7000),-4.5)
r=even(r,.12,.62);r=r/rms(r)
n=sosfiltfilt(butter(2,[1550,1850],'bp',fs=SR,output='sos'),r,axis=0);r=r-.55*n # the plate's own ring, held back
r=reach(r,15.6);x=r[:N].copy();X=int(.6*SR);u=np.linspace(0,1,X)[:,None];x[:X]=x[:X]*np.sqrt(u)+r[N:N+X]*np.sqrt(1-u)
w=2*np.pi*9/T*t;near=.5+.5*np.sin(w);pan=np.cos(w)*.35
lo=sosfiltfilt(butter(1,2600,fs=SR,output='sos'),x,axis=0);x=lo*(1-near[:,None]*.6)+x*(near[:,None]*.6)
small=ss(8.65,9.5,t)*(1-ss(14.1,14.95,t))
x=np.tanh(x/2.2)*2.2 # the odd hard knock held back
x*=(db(-4.5+4.5*near-4.5*small))[:,None]*np.stack([1-pan,1+pan],1);add('roll',x*db(-21),0)
g=flt(load('235497'),180,11000);h=flt(load('235496'),120,8000)
for i,(a,b) in enumerate(((1.78,2.04),(1.48,1.45),(.86,1.65),(1.18,1.84),(.55,1.25))):
    for s,q,k in((g,a,-10),(h,b,-12)):
        y=start(s[int((q-.03)*SR):int((q+.22)*SR)])[:int(.19*SR)].copy();v=np.arange(len(y))/SR;y*=(1-ss(.10,.188,v))[:,None];add('mark',y/abs(y).max()*db(k+(1.5 if i==4 else 0)),9.85+.5*i+.05)
z=flt(load('14240'),110,5000)
for a,p,k in((2.08,9.40,-13),(2.54,9.62,-14)):
    y=start(z[int((a-.03)*SR):int((a+.22)*SR)])[:int(.19*SR)].copy();v=np.arange(len(y))/SR;y*=(1-ss(.09,.188,v))[:,None];add('set',y/abs(y).max()*db(k),p)
m=sum(lay.values());G=10**(float(open('gain').read())/20)
e=maximum_filter1d(abs(m*G).max(1),int(.060*SR),mode='wrap');q=uniform_filter1d(np.minimum(1,.70/np.maximum(e,1e-9)),int(.060*SR),mode='wrap');m=np.clip(m*G*q[:,None],-.76,.76)
assert np.isfinite(m).all();print('limiter',round(20*np.log10(q.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write('mix.wav',SR,(m*32767).astype('int16'))
for n,x in[*lay.items(),('all',m)]:print('%8s'%n,' '.join('%.0f'%(20*np.log10(rms(x[int(a*SR):int((a+.5)*SR)]))) for a in np.arange(0,T,.5)))
