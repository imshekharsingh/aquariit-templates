NAME='like';TT=8.0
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

# one long real breath in, rubber tightening, a rest, one long breath out
br=flt(load('398944'),220,6500);br=br[int(.35*SR):int(1.65*SR)];br=even(br,.4,.75)
x=warp(reach(br,2.2),np.linspace(2**(-5/12),2**(3/12),int(2.45*SR)))[:int(2.4*SR)];u=np.arange(len(x))/SR;x*=(ss(0,.45,u)*(1-ss(1.95,2.4,u)))[:,None];add('breath',x/rms(x)*db(-24),.15)
ma=even(flt(load('128331'),180,2600),.3,.6);x=reach(ma[int(.25*SR):int(1.95*SR)],2.6);x=warp(x,np.linspace(.8,1.5,int(2.3*SR)));u=np.arange(len(x))/SR;x*=(ss(.3,1.7,u)*(1-ss(u[-1]-.35,u[-1],u)))[:,None];add('rubber',x/rms(x)*db(-27),.55)
q=start(flt(load('330247'),350,5000));q/=abs(q).max();x=q[:int(.7*SR)].copy();u=np.arange(len(x))/SR;x*=(1-ss(.4,.7,u))[:,None];add('squeak',x*db(-21),1.75)
# full and tight: two heartbeats, a real drum of rubber
el=start(flt(load('173054'),90,3000));el/=abs(el).max()
for d,s_,v_ in((2.74,-10,-6),(3.04,-7,-10),(3.88,-10,-6),(4.18,-7,-10)):
    x=pitch(el,s_)[:int(.9*SR)].copy();u=np.arange(len(x))/SR;x*=np.exp(-u/.16)[:,None];add('beat',x*db(v_),d)
x=warp(reach(br,2.8),np.linspace(2**(1/12),2**(-8/12),int(2.6*SR)))[:int(2.45*SR)];u=np.arange(len(x))/SR;x*=(ss(0,.3,u)*(1-ss(1.3,2.45,u)))[:,None];add('out',x/rms(x)*db(-26),5.05)
r=flt(load('207129')[8*SR:],150,900);X=int(.6*SR);r=reach(r,T+.7);b=r[:N].copy();u=np.linspace(0,1,X)[:,None];b[:X]=b[:X]*np.sqrt(u)+r[N:N+X]*np.sqrt(1-u);lay['room']=b/rms(b)*db(-54)
m=sum(lay.values());G=10**(float(open('gain').read())/20)
e=maximum_filter1d(abs(m*G).max(1),int(.060*SR),mode='wrap');q=uniform_filter1d(np.minimum(1,.70/np.maximum(e,1e-9)),int(.060*SR),mode='wrap');m=np.clip(m*G*q[:,None],-.76,.76)
assert np.isfinite(m).all();print('limiter',round(20*np.log10(q.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write('mix.wav',SR,(m*32767).astype('int16'))
for n,x in[*lay.items(),('all',m)]:print('%8s'%n,' '.join('%.0f'%(20*np.log10(rms(x[int(a*SR):int((a+.5)*SR)]))) for a in np.arange(0,T,.5)))
